<div align="center">

# God-C Paper

### 面向计算机科研论文的写作与投稿检查 Skills

**写作：主张与证据链 · 审稿人视角 · 去防御性表达 ｜ 检查：格式 · 参考文献 · desk reject 风险**

[包含的 Skills](#包含的-skills) · [安装](#安装) · [快速使用](#快速使用) · [文件结构](#文件结构) · [来源与许可](#来源与许可)

</div>

`god-c-paper` 收录两个配合使用的 Skill，覆盖一篇计算机论文从写作到投稿的最后两步：用 `god-c-writing` 把论文写清楚、写扎实，再用 `god-c-checker` 在投稿前逐项排查会让审稿人或程序委员会挑出毛病的问题。两个 Skill 都兼容 Codex 和 Claude Code，可单独安装。

## 包含的 Skills

| Skill | 用途 | 主要能力 |
| --- | --- | --- |
| [**god-c-writing**](god-c-writing/) | 起草、修改、压缩、重构 CCF-A 与 AI/AI＋图形学论文 | “主张 → 关键困难 → 设计 → 证据”论证链；审稿人视角写作（先讲为什么再讲怎么做、全文一条主线、不为显得创新堆复杂度）；AI 稿九类典型问题自查；去防御性表达；成稿后的等义修辞微调 |
| [**god-c-checker**](god-c-checker/) | 投稿前的最后检查，默认只出报告不改稿 | 按目标会议当年官方规则核对页数、模板、匿名、标题大小写、图表名与参考文献格式；desk reject 风险筛查；错别字、标点、LaTeX 错误、图表提及顺序、缩写全称、术语与数学符号统一、数据与逻辑一致性、参考文献逐条核实、套话与防御性写作统计 |

`god-c-checker` 附带只读脚本 `scripts/check_tex.py`，可自动发现未定义引用、文字溢出页边距、图表首次提及顺序颠倒、未被引用的图表与附录、缩写首次出现未写全称、引用缺失或多余的文献、模板版式被修改、可能泄露身份的写法等问题；脚本结果作为线索，由 Skill 结合上下文人工确认。

## 安装

需要 Git。克隆仓库后，把需要的 Skill 文件夹复制到对应工具的个人 skills 目录，使 `SKILL.md` 位于 `<skills 目录>/<skill 名>/SKILL.md`。

| 工具 | 个人 skills 目录 |
| --- | --- |
| Codex | `$CODEX_HOME/skills`，未设置时为 `~/.codex/skills` |
| Claude Code | `~/.claude/skills` |

**macOS / Linux**

```bash
git clone https://github.com/city59/god-c-paper.git
# Codex
mkdir -p "${CODEX_HOME:-$HOME/.codex}/skills"
cp -r god-c-paper/god-c-writing god-c-paper/god-c-checker "${CODEX_HOME:-$HOME/.codex}/skills/"
# Claude Code
mkdir -p ~/.claude/skills
cp -r god-c-paper/god-c-writing god-c-paper/god-c-checker ~/.claude/skills/
```

**Windows PowerShell**

```powershell
git clone https://github.com/city59/god-c-paper.git
# Codex
$codexSkills = if ($env:CODEX_HOME) { Join-Path $env:CODEX_HOME 'skills' } else { Join-Path $HOME '.codex\skills' }
New-Item -ItemType Directory -Path $codexSkills -Force | Out-Null
Copy-Item -Recurse god-c-paper\god-c-writing, god-c-paper\god-c-checker $codexSkills
# Claude Code
$claudeSkills = Join-Path $HOME '.claude\skills'
New-Item -ItemType Directory -Path $claudeSkills -Force | Out-Null
Copy-Item -Recurse god-c-paper\god-c-writing, god-c-paper\god-c-checker $claudeSkills
```

如果目标目录已有同名 Skill，请先保留其中的个人修改再覆盖。安装后重新打开会话：Codex 中用 `$god-c-writing` / `$god-c-checker` 调用，Claude Code 中用 `/god-c-writing` / `/god-c-checker` 调用，也可以直接描述需求让其自动触发。核心内容是 Markdown 指令和参考资料；可选脚本需要 Python 3.9+，`god-c-checker` 的编译与 PDF 检查需要本地 TeX 发行版（`latexmk`、`pdfinfo`、`pdffonts`）。

## 快速使用

### 写作与修改（god-c-writing）

```text
使用 god-c-writing 修改这份稿件的摘要和引言。
保留数值、引用键、比较条件与真实局限；按审稿人视角检查主线是否贯通，
清理防御性表达。请直接给替换文本，并说明哪些主张仍缺证据。
```

更多用法见 [god-c-writing 说明](god-c-writing/README.md)。

### 投稿前检查（god-c-checker）

```text
使用 god-c-checker 对 D:\papers\mypaper 做投稿前最后检查，
目标会议 CVPR 2027，review 阶段。
检查错别字、标点遗漏、LaTeX 错误、图表按顺序提及、大小写、页边距、
参考文献、缩写全称、图表与数据错误；核对标题大小写、图表名格式和
参考文献格式是否符合该会议要求；排查 desk reject 风险和防御性写作。
```

单独运行检查脚本：

```bash
python god-c-checker/scripts/check_tex.py main.tex --log main.log --bib refs.bib
```

## 文件结构

```text
god-c-paper/
├── god-c-writing/
│   ├── SKILL.md                     # 入口、任务路由与科学写作边界
│   ├── README.md                    # 写作 Skill 详细说明
│   ├── references/                  # CCF 写作、论证链、审稿人视角、去防御性、等义修辞
│   ├── scripts/check_prose_quality.py
│   └── licenses/                    # 上游来源与许可说明
└── god-c-checker/
    ├── SKILL.md                     # 检查流程、判定规则与报告格式
    ├── references/
    │   ├── checklist.md             # 14 类逐项检查清单
    │   ├── desk-reject.md           # desk reject 风险清单
    │   ├── venue-format.md          # 标题大小写、图表名、参考文献格式惯例
    │   └── venue-guides/            # 110 个会议的本地格式指南
    └── scripts/
        ├── check_tex.py             # LaTeX 机械检查（只读）
        └── check_prose_quality.py   # 套话与防御性表达检查（只读）
```

## 使用边界

- 不编造实验、数值、文献或已完成的工作；查不到的参考文献标为“无法核实”，不自行补全字段。
- 不通过删去不利结果、关键假设或实质局限来制造优势；必要的限定不算防御性写作。
- 会议的页数、匿名、模板、补充材料和 AI 使用政策每年都会变化，结论必须以目标年份的官方要求核验；本地 venue 指南只作线索。
- `god-c-checker` 只检查，不提交、不上传；不对审稿结果、评分或录用率作出任何保证。

## 来源与许可

`god-c-writing` 整合了作者已有的 CCF-A 写作 Skill 家族，以及 [AI Paper Writing Skill](https://github.com/Fasuiker/ai-graphics-paper-writing)、[Game the LLM Reviewer](https://github.com/Michael-Jiahao-Zhang/game-the-llm-reviewer) 和 [Anti-Defensive Writing](https://github.com/Adkid-Zephyr/anti-defensive-writing-Skill) 的适用写作资源，来源与随附许可见 [god-c-writing/licenses/SOURCES.md](god-c-writing/licenses/SOURCES.md)。`god-c-checker` 基于作者已有的 CCF 投稿检查 Skill 与其 venue 指南重写扩展。随附的上游许可文件分别适用于其对应的来源材料；本组合仓库没有统一许可证。
