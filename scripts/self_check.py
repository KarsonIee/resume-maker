#!/usr/bin/env python3
"""简历 PDF 自检脚本。

检查项：
1. 页数是否等于预期
2. 必备关键词是否全部存在（忽略空白后匹配，规避换行误报）
3. 每页文字是否溢出内容区下边界
4. 图片（证件照）是否与文字重叠

用法：
    python self_check.py --pdf resume.pdf --expect-pages 2 --required keywords.json

keywords.json 为字符串数组，例如：
    ["姓名", "专业名称", "项目A", "DeepSeek", "ComfyUI"]

依赖：pip install pymupdf
"""
import argparse
import json
import re
import sys


def flat(s: str) -> str:
    """去掉所有空白（空格/换行/全角空格/不间断空格）。"""
    return re.sub(r"\s+", "", s).replace(" ", "").replace("　", "")


def check_page_count(doc, expect):
    ok = doc.page_count == expect
    return ok, f"页数 = {doc.page_count}（预期 {expect}）"


def check_required(doc, phrases):
    alltext = flat("".join(p.get_text() for p in doc))
    missing = [p for p in phrases if flat(p) not in alltext]
    ok = not missing
    msg = "必备关键词全部存在" if ok else f"缺失关键词：{missing}"
    return ok, msg


def check_overflow(doc, content_bottom):
    problems = []
    for i, p in enumerate(doc):
        words = p.get_text("words")
        if not words:
            continue
        maxy = max(w[3] for w in words)   # w[3] 为文字框底部 y
        maxx = max(w[2] for w in words)   # w[2] 为文字框右边界 x
        if maxy > content_bottom:
            problems.append(f"第{i+1}页文字到底部 y={maxy:.0f}，超过内容区下边界 {content_bottom:.0f}")
        if maxx > p.rect.width - 20:      # 右边界也留一点余量
            problems.append(f"第{i+1}页文字到右边界 x={maxx:.0f}，页面宽 {p.rect.width:.0f}")
    ok = not problems
    msg = "无文字溢出" if ok else "；".join(problems)
    return ok, msg


def check_image_overlap(doc):
    problems = []
    for i, p in enumerate(doc):
        for img in p.get_image_info():
            bx0, by0, bx1, by1 = img["bbox"]
            for w in p.get_text("words"):
                x0, y0, x1, y1 = w[:4]
                if x0 < bx1 and x1 > bx0 and y0 < by1 and y1 > by0:
                    problems.append(f"第{i+1}页图片与文字「{w[4]}」重叠")
                    break
    ok = not problems
    msg = "图片与文字无重叠" if ok else "；".join(problems)
    return ok, msg


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--pdf", required=True, help="要检查的 PDF 路径")
    ap.add_argument("--expect-pages", type=int, default=2, help="预期页数，默认 2")
    ap.add_argument("--required", help="必备关键词 JSON 数组文件路径")
    ap.add_argument("--content-bottom", type=float, default=808.0,
                    help="内容区下边界(pt)，A4(842pt)减 12mm 下边距≈808，默认 808")
    args = ap.parse_args()

    import fitz  # pymupdf
    doc = fitz.open(args.pdf)

    phrases = []
    if args.required:
        with open(args.required, encoding="utf-8") as f:
            phrases = json.load(f)

    checks = [
        ("页数", check_page_count(doc, args.expect_pages)),
    ]
    if phrases:
        checks.append(("内容完整性", check_required(doc, phrases)))
    checks.append(("溢出", check_overflow(doc, args.content_bottom)))
    checks.append(("图片重叠", check_image_overlap(doc)))

    doc.close()

    all_ok = True
    for name, (ok, msg) in checks:
        print(f"[{'PASS' if ok else 'FAIL'}] {name}: {msg}")
        all_ok = all_ok and ok

    print("=" * 40)
    print("自检", "通过" if all_ok else "未通过")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
