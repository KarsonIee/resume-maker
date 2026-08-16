# resume-maker（简历制作 Skill）

一个 Claude Code 的 Skill：把简历内容制作成排版干净的**蓝色调 A4 两页中文简历**，交付 PDF + HTML 源文件，并在交付前自动自检（防文字错误、图片/布局重叠）。

## 功能特点

- 简洁蓝色调配色，A4 两页，证件照置于右上角（等比缩放不变形）
- 内容逐字精确保留，只优化排版与配色，不擅自增删改
- 交付两份文件：PDF（成品）+ HTML（可继续编辑的源文件）
- 内置 pymupdf 自检脚本，逐项检查：页数、必备关键词完整性、文字溢出、图片重叠

## 安装

把本仓库的 `resume-maker` 目录复制到 Claude Code 的 skills 目录：

- macOS / Linux：`~/.claude/skills/`
- Windows：`C:\Users\<用户名>\.claude\skills\`

## 使用

在 Claude Code 里直接说，例如：

- "帮我做一份蓝色调简历"
- "把我的简历优化成两页 PDF"
- "帮我把这些经历整理成简历"

Skill 会自动触发，按规范流程执行：

1. 提取简历内容（支持 PDF 文字层 / 图片型 / 文本）
2. 用蓝色 A4 两页模板生成 HTML
3. 用 Edge / Chrome 无头模式渲染成 PDF
4. 运行自检脚本，修正文字错误或布局重叠
5. 交付 PDF + HTML

## 依赖

- Python 3 + [PyMuPDF](https://pypi.org/project/PyMuPDF/)（内容提取 + 自检）
- Microsoft Edge 或 Google Chrome（HTML 转 PDF）

## 目录结构

```
resume-maker/
├── SKILL.md                     # Skill 主说明（工作流程 + 设计规范 + 踩坑表）
├── assets/
│   └── resume-template.html     # 蓝色 A4 两页模板（含占位符）
└── scripts/
    └── self_check.py            # pymupdf 自检脚本
```

## License

[MIT](./LICENSE)
