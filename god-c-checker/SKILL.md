---
name: god-c-checker
description: >-
  Final pre-submission check for computer-science papers targeting a named venue (CCF-A conferences and journals). Audits typos, missing punctuation, LaTeX errors and warnings, figure/table mention order, capitalization and title case, margins and template integrity, references (authors, order, title, venue, year, volume, pages, DOI; cited-but-unlisted and listed-but-uncited), acronyms defined at first use, terminology and math-symbol consistency, author and anonymity information, cross-section logic and number consistency, captions, equations, appendices and supplementary material, filler and repetition, defensive writing, and desk-reject risks under the target venue's current official rules. Use for 投稿前检查, 最后检查, 终稿检查, desk reject 风险, 格式检查, 参考文献核对, camera-ready check.
---

# God-C Checker

投稿前的最后一道检查。把稿件当成要交给审稿人和程序委员会的成品，逐项核对，不放过任何会让人质疑作者严谨性的细节。默认**只报告，不改稿**；用户明确要求修复时，才对已列出的问题做最小修改。

## 不变量

1. **以目标 venue 当年官方规则为准。** 先确认会议/期刊、年份、track、投稿阶段（review / camera-ready）。本地 [venue 指南](references/venue-guides/index.md) 只作线索；页数、模板、匿名、补充材料、LLM 使用、必需章节（如 limitations、checklist、ethics）等结论必须用官方 Call for Papers / Author Guidelines 核实，并在报告中记录 URL 与查阅日期。无法联网或查不到时，标为“未核验”，不猜。
2. **区分四种状态：** 通过 / 不通过 / 不适用 / 未核验。缺工具、缺文件、缺官方信息都不等于通过。
3. **不编造。** 参考文献核对以出版社、会议或期刊官网、DBLP、DOI 解析的正式记录为准，Google Scholar 条目不可直接信任。查不到的条目报告“无法核实”，不自行补全字段。数据问题只报告矛盾与位置，不替作者决定哪个数字是对的。
4. **问题要可定位、可操作。** 每个问题给出文件与行号（或 PDF 页码）、原文片段、问题类型、依据（官方规则、日志、交叉位置）和具体改法。
5. **不提交、不上传。** 检查完成不代表已投稿。

## 工作流程

1. **确认输入。** 目标 venue 名称、年份、track、阶段；主 `.tex` 文件及其 `\input`/`\include`、`.bib`、`.sty/.cls`、图片目录、补充材料、编译出的 PDF。用户没给 venue 时先问；没给 PDF 时尝试编译。
2. **取得官方规则。** 读 [venue 指南索引](references/venue-guides/index.md) 与对应指南，再查官方页面核实：页数（正文/参考文献/附录分别怎么算）、模板与选项、字号与页边距、匿名要求、补充材料规则、必需声明或 checklist、LLM 使用政策、标题与引用格式。整理成“本次适用规则”表。
3. **编译与自动检查。**
   - 用项目自带的构建方式（`latexmk` 等）编译；读 `.log`，不要因为 PDF 存在就认定编译成功。
   - 运行 `python scripts/check_tex.py <main.tex> [--log main.log] [--bib refs.bib]`：未定义引用/引文、重复 label、Overfull/Underfull box、图表首次提及顺序、未被引用的图表/附录、缩写首次出现未写全称、引用了却没列出与列出了却没引用的文献、常见标点与大小写问题、重复词。
   - 运行 `python scripts/check_prose_quality.py <file.tex>` 辅助定位防御性与套话表达。
   - 有 PDF 时用 `pdfinfo` 查页数与纸张尺寸，用 `pdffonts` 查字体是否全部嵌入、有无 Type 3 字体。
   - 脚本结果是线索，逐条结合语境确认后再写入报告。
4. **逐项人工检查。** 按 [检查清单](references/checklist.md) 的 14 个类别逐一过：错别字与标点、LaTeX、图表顺序与内容、大小写与标题格式、页面与模板、参考文献、缩写、术语与数学符号、作者与匿名、逻辑与数据一致性、套话与重复、防御性写作、图表公式与补充材料、最终 PDF 通读。格式类问题按 [venue 格式核对](references/venue-format.md) 判断。
5. **Desk reject 风险筛查。** 按 [desk reject 清单](references/desk-reject.md) 逐条判定。任何一条“不通过”都放在报告最前面。
6. **输出报告**（见下）。用户要求修复时，先修 desk reject 与必须修改项，修复后重新编译并只复查受影响部分。

## 报告格式

```text
# 投稿前检查报告
目标：<venue> <year> <track>，<review / camera-ready>
官方规则：<URL>（查阅日期 YYYY-MM-DD）｜未核验项：<列出>
检查文件：<tex/bib/pdf/补充材料>
编译状态：<成功/失败，错误数，警告数>｜页数：<正文 x / 上限 y>

## 一、Desk reject 风险（逐条：通过/不通过/不适用/未核验）
## 二、必须修改（会被审稿人直接指出或影响可信度）
## 三、建议修改
## 四、细节问题（错别字、标点、大小写、排版）
## 五、防御性写作与套话（数量统计 + 典型例子 + 改法）
## 六、术语与数学符号对照表（术语/符号 → 含义 → 出现位置 → 是否统一）
## 七、参考文献核对表（条目 → 问题字段 → 正式记录来源）
## 八、未能检查的项目及原因
```

每个问题一行：`[位置] 原文片段 → 问题 → 依据 → 建议改法`。同类小问题（如大量连字符或大小写）可以合并为一条并列出全部位置。短稿件或只查某一项时，只输出相关部分。

## 防御性写作的判定

只标记削弱贡献、且不承载必要限定的表达：每个结论后急着解释“这不意味着……”、“仅能说明……而不能证明……”、回应没人提出的质疑、同一免责声明在多处重复、用“仅/只是/初步/有限”等词贬低已有证据支持的结果。必要的适用范围、假设与局限应保留在其自然位置（通常是实验设置或 Limitations），不算防御性写作。报告给出总数、集中出现的章节和最典型的 3–5 处改写示例。
