# V4 交接记录 · LaTeX（06-LaTeX）

日期 2026-12-21　｜　仓库 `ningzhanglab/LaTeX-for-Beginners`　｜　阶段：全量改版
基线 `75339db4587255af1391f4ce7424fc8dedb07637`　｜　分支 `v4/latex-course`　｜　PR 与 head SHA 见 PR 页面

本目录不进网站。分支名没有沿用 `v4/latex-pilot`：本次授权范围是全量改版，未单独做样板评审。

## 1. 入口与内容

| 入口 | 页面 |
|---|---|
| Overview | `index.html` |
| Learn | `learn/`：Quick start 1 页、Beginner 9 课加短报告、Intermediate 6 页、Advanced 7 页 |
| Topics | `topics/`（分组与 A–Z） |
| Reference | `resources/`、`cheatsheet/`、`reference/commands/`、`learn/troubleshooting/`、`reference/glossary/` |
| Examples | `examples/`、`examples/short-report/`、`templates/` |
| 手册网页版 | `learn/part-01/` … `learn/part-15/`，171 节 |

清单：根目录 `econ101.catalog.json`（schema 1）。建议主站引用的 ID：
`latex.first-document`、`latex.figures`、`latex.tables`、`latex.citations`、`latex.review-claims`。

## 2. 内容迁移表

| 原有 | 决定 | 现位置 / 说明 | 保留项 |
|---|---|---|---|
| `index.md` | 改写 | 同址 | 旧锚点；`course-pair`、`course-sheet`、`getting-started` |
| `first-document.md` | 改写 | 同址，主示例换成 80/52 文件；原标题作者练习移到页末 | 旧锚点 |
| `write-a-paragraph.md` | 扩充 | 加 `%` 实例与特殊字符 | 旧锚点 |
| `read-an-equation.md`、`read-a-table.md`、`cite-a-paper.md` | 保留，加链接与报错原文 | 同址 | 旧锚点 |
| `insert-a-figure.md` | 调整 | 主线改为本仓自带图和读者自己的图；Python 图移为可选 | 旧锚点、Python 链接 |
| `review-your-paper.md` | 扩充 | 加正文与表格不一致练习 | 旧锚点 |
| `go-deeper.md` | 保留 | 加章节页链接 | `#structure` … `#checks` |
| `cheatsheet.md` | 保留并加两页速查 | 12 页 PDF 原名保留 | 旧锚点 |
| `learn/troubleshooting.md` | 扩写 | 每个报错有稳定锚点 | 旧锚点含 `#bibliography` |
| `learn/index.md` | 改为已提交的生成文件 | 学习路径加手册目录 | `learn/` 地址 |
| `learn/path.md`、`resources.md`、`downloads.md`、`templates.md` | 保留，补链接与说明 | 同址 | 模板锚点与下载地址 |
| 手册 `.tex` / PDF | 不删内容 | 改正 `12{,}480` 解释和两处维护性语句 | 109 页、171 节 |
| Preamble 指南 | 改一条文献 | 补副标题（NBER w6670） | 22 页 |
| `SETUP_GUIDE.md` | 修正 | Markdown 指南链接、Overleaf 下载步骤 | 章节 |
| 四个模板、安装测试、编号目录 | 原样 | — | 全部 |

旧页面的全部锚点记录在 `scripts/published_anchors.json`，`check_pages.py` 逐个核对。

## 3. 共享阅读器

`docs/assets/textbook.js` 用主站 `184fc4e` 的 `lesson/build.py` 按其 README 重新生成，未手改。

`docs/assets/course.js` 是本仓脚本，只在独立版生效（页面里有 `script[data-textbook]` 时不动作）：

- 搜索框匹配命令、报错原文、别名和正文；
- 按清单排侧栏、上一页下一页、页码和顶栏四个入口；
- 去掉每页固定的 `\section{Results}` 双视图卡片，改正首页两条学习目标；
- 手册页的公式用 MathJax（CDN），加载失败时显示 LaTeX 源码。

主站阅读器读取清单后，前三项应删除。

`docs/assets/widgets.js` 驱动并排图页的宽度滑块（图由 `check_examples.py` 编译生成并校验换行位置），并在独立版把上一页、下一页限制到正文宽度。九课小测只用 HTML 和 CSS。

共享阅读器里的主题页脚黑条由 `extra.css` 隐藏。主站版的翻页按钮同样宽于正文，需在阅读器里改。

## 4. 需要主站配合

| # | 现状 | 建议 |
|---|---|---|
| H1 | 主站集成版搜索仍只匹配标题，`course.js` 在主站自动停用 | 阅读器读取 `econ101.catalog.json`（字面量优先），排序规则可参考 `course.js` 的 `rank` |
| H2 | 分组和顺序按网址写死，新页面全部归入 “Go deeper” | 按清单 `paths` 生成 |
| H3 | `design.py` 的 LaTeX 封面与 `reader.js` 首页目标仍说 “Put your name on a seminar paper” | 升 pin 时同步更新文案；首页示例现为 80/52 文件 |
| H4 | 阅读器强制浅色 | 保留原生暗色切换 |
| H5 | `design.py` 用非贪婪正则截取 `course-sheet`，内部有嵌套 `div` 会被截断 | 首页示例已避开嵌套；建议改为解析 |
| H6 | 升 pin 前请在主站跑 `smoke.py` | 本机没有 Node，未跑 |

回退：主站把 `courses.json` 的 latex 保持在 `75339db`；本仓可整体 revert 合并提交。
合并后的 main SHA：pending。

## 5. 测试命令

```bash
pip install -r requirements.txt
python3 scripts/prepare_site.py
python3 scripts/check_course.py --compile
python3 scripts/check_examples.py
mkdocs build --strict
python3 scripts/check_pages.py
python3 qa/check_catalog.py econ101.catalog.json --site site --full   # qa/ 来自 Handoff 包
```

验收结果（Q01–Q12、TX01–TX05）写在 PR 描述里。

## 6. 下一步

主站 Agent：读清单，升 latex pin，跑 `smoke.py`，复查 `\includegraphics`、`Undefined control sequence` 两个搜索词能否直达。
