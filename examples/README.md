# 示例简历（Demo）

本目录是一个**示例输出**，用来说明 `resume-maker` 这个 skill 生成的简历长什么样。

## 重要说明

- 简历中的**所有信息均为虚构**：姓名「王小明」、电话「13800000000」、邮箱「wangxiaoming@example.com」、学校/专业/项目等均为占位示例，不对应任何真实人物。
- 证件照为程序生成的**占位剪影**，不是真人照片。

## 文件

- `demo-resume.html` — 简历的 HTML 源文件（自包含，证件照已内嵌为 base64）
- `demo-resume.pdf` — 由 HTML 渲染出的成品 PDF（A4 两页）

## 如何复现

1. 复制 `../assets/resume-template.html`，把占位内容替换成真实简历内容。
2. 用 Edge / Chrome 无头模式渲染成 PDF（详见 `../SKILL.md` 第 3 步）。
3. 运行 `../scripts/self_check.py` 自检（详见 `../SKILL.md` 第 4 步）。
