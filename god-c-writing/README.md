<div align="center">

# God-C Writing

### 面向计算机科研论文的写作 Skill

**CCF-A 写作流程 · 五问主线 · 主张与证据链 · 去防御性表达 · 等义修辞微调**

[安装](#安装) · [快速使用](#快速使用) · [工作流程](#工作流程) · [来源与许可](#来源与许可)

</div>

`god-c-writing` 将四套论文写作资源整合为一个可独立安装的 Skill（兼容 Codex 与 Claude Code）。它可以根据研究材料起草或修改计算机论文，检查“主张—方法—证据”的连接，清理没有信息量的防御性措辞，并在用户明确要求时对成稿做严格等义的 LLM 审稿偏好微调。

Skill 的目标是让稿件准确、清楚、可核查。所有建议都以用户提供的研究事实、真实实验和必要披露为边界。

## 能帮你做什么

| 能力 | 适用任务 | 主要资源 |
| --- | --- | --- |
| **计算机论文写作** | 摘要、引言、方法、实验、相关工作、结论的起草、改写、压缩，以及审稿回复；按目标 CCF-A venue 的读者关注点调整叙述 | [CCF 写作模式](references/ccf-writing.md) 与 [分节资料](references/ccf/) |
| **论证链与章节模板** | 将核心主张、关键困难、设计和真实证据对应起来；为 AI 和 AI＋图形学论文选用七个章节的可填写模板 | [论证链](references/ai-graphics/argument-chain.md) 与 [模板索引](references/ai-graphics/templates.md) |
| **五问主线与分节写法** | What、Why、How、Finding、So what 连成一线，能用一句话说出发现及其意义；引言抛出谜题并收束于发现，相关工作按问题梳理而非流水账，方法按问题 → 直觉 → 形式化 → 实现展开，结果推进论证且结论与证据类型匹配，Discussion 提炼规律与意义；篇幅与科学任务匹配，符号统一，区分会议与期刊写法 | [五问主线与分节写法](references/section-craft.md) |
| **硬性文风规则** | 正文不用冒号、分号和括号，公式等必须写的情况除外；引用直接说，如 As shown in [12]；引用分散到每一句涉及已有工作的句子，模型引用紧跟其名称；相关工作写成有衔接的叙述；不用自创的连字符复合词 | [硬性文风规则](references/house-style.md) |
| **审稿人视角与 AI 稿自查** | 先讲为什么做再讲怎么做，引言挑战、方法、实验、结论一一对应；排查自造术语、未定义缩写、空洞图注、未引用的附录、未核实的参考文献、碎片化分段和绕圈表达 | [审稿人视角](references/reader-first.md) |
| **去防御性写作** | 删除空泛道歉、假想审稿人问答和自我削弱句，突出已被证据支持的贡献，同时保留实质局限与不利结果 | [去防御性写作](references/anti-defensive.md) |
| **LLM 审稿偏好微调** | 对已经完成普通修订的稿件，在科学含义不变的候选表达之间做小范围选择；逐处核对结果、比较对象、范围与不确定性 | [策略卡](references/reviewer/strategies.md) 与 [研究笔记](references/reviewer/research.md) |

可只使用其中一个能力。例如，要求“只改这段 Method”时无需重做全文规划；要求“只检查逻辑”时可仅交付诊断。

## 安装

本 Skill 是 [god-c-paper](../README.md) 仓库的一部分。安装方法（Codex 与 Claude Code）见[仓库首页的安装说明](../README.md#安装)。安装后在 Codex 中用 `$god-c-writing`、在 Claude Code 中用 `/god-c-writing` 调用。

## 快速使用

### 从研究材料写论文

```text
使用 $god-c-writing 帮我写论文的 Introduction 和 Experiments。

研究问题、输入与输出：[…]
最接近的已有工作及差异：[…，附可靠资料]
方法的核心设计：[…]
已经完成的实验、协议、数值和表格：[…]
不利结果与已知适用边界：[…]
目标 venue、年份、语言和篇幅：[…]

先建立简短的“主张 → 关键困难 → 设计 → 证据”链，再写正文。
缺少的事实请标记[待补]，不要编造引用或实验。
```

### 修改已有稿件

```text
使用 $god-c-writing 修改这份稿件的摘要和引言。
保留数值、引用键、比较条件与真实局限；调整段落逻辑，清理防御性表达。
请直接给替换文本，并说明哪些主张仍缺证据。
```

### 对成稿做严格等义微调

```text
使用 $god-c-writing 的 LLM 审稿偏好策略，检查这份已经定稿的摘要。
只在意思完全不变的表达之间做小幅改写；保留所有实验结果、范围、
比较对象、不确定性和不利发现。逐处列出改写前后及等义核对结果。
```

此模式处理表达选择，不预测实际审稿分数或录用概率。

## 工作流程

1. 确认交付物、目标读者、现有稿件及证据；只读取当前任务相关的参考资料。
2. 对起草或结构修订建立“主张 → 关键困难 → 设计 → 证据”链，并让章节、图表和实验各自承担明确的论证职责。
3. 检查冗余的防御性表达，同时保留读者判断结论所需的限制、负面结果和关键假设。
4. 仅在明确请求完整融合流程或 LLM 审稿偏好微调时，对已完成的稿件应用局部等义改写，并逐处核对科学含义。
5. 核对跨章节一致性、引文、数值、LaTeX 结构和目标 venue 的**当年官方**格式与政策。

可选脚本会标出值得人工复核的机械或防御性表达，不会修改原稿，也不以零告警证明论文质量：

```bash
python scripts/check_prose_quality.py paper.tex --scope paper
```

## 文件结构

```text
god-c-writing/
├── SKILL.md                         # 入口、任务路由与科学写作边界
├── references/
│   ├── ccf-writing.md               # 计算机论文写作流程
│   ├── ccf/                         # 分节、venue、实验与压缩资料
│   ├── ai-graphics/                 # 论证链、七章模板与参考资料
│   ├── anti-defensive.md            # 去防御性表达
│   ├── reader-first.md              # 审稿人视角与 AI 稿典型问题
│   ├── section-craft.md             # 五问主线与分节写法
│   ├── house-style.md               # 硬性文风规则
│   └── reviewer/                    # 等义修辞策略及研究笔记
├── scripts/check_prose_quality.py  # 只读文风检查
└── licenses/                        # 上游来源与许可说明
```

## 科学写作边界

- 不编造实验、数值、文献、基线或已完成的工作；区分事实、推断和计划。
- 不通过删去不利结果、关键假设或实质局限来制造优势。
- “可能”“初步”“仅在某条件下”等词若承载科学含义，不作为普通赘词删除。
- 目标 venue 的页数、匿名、模板和 AI 使用政策会变化，提交前须以对应年份的官方要求核验。

## 来源与许可

本 Skill 整合了用户已有的 CCF-A 写作 Skill 家族，以及 [AI Paper Writing Skill](https://github.com/Fasuiker/ai-graphics-paper-writing)、[Game the LLM Reviewer](https://github.com/Michael-Jiahao-Zhang/game-the-llm-reviewer) 和 [Anti-Defensive Writing](https://github.com/Adkid-Zephyr/anti-defensive-writing-Skill) 的适用写作资源。各部分的来源、改编情况和随附许可见 [licenses/SOURCES.md](licenses/SOURCES.md)。随附的上游许可文件分别适用于其对应的来源材料；本组合仓库没有统一许可证。

本仓库没有对审稿结果、评分或录用率作出保证。
