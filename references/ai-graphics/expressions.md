# 按论证功能选表达

这里有两类材料：42条从已读PDF核对的短搭配，以及60条按相应功能独立写出的可填写变体。变体不是原文摘句，也不是对应论文的逐句模板。引用证据见[定位表](expansion/evidence.md)。

先选句子承担的功能，再选措辞。准确的技术名词应保持稳定；不要为了避免重复，把latent code、feature、embedding无依据地轮换。每段不必同时用多个版本。

## 功能句式与语义边界

### 任务界定

- `We study [task] under [constraint].`
- `Our goal is to [operation] given [input].`
- `The setting considered here requires [capability].`

用法：用study/consider界定研究；aim to表示目标，不表示已经达到。

功能依据：E01-introduction,E10-introduction。

### 已有进展

- `Recent approaches achieve [result] through [mechanism] [citations].`
- `[Research line] has made progress on [specific objective] [citations].`
- `[Method] provides an effective solution when [condition] [citation].`

用法：先承认有效范围，再定位差距；避免统称所有前作失败。

功能依据：E02-introduction,E03-introduction。

### 条件性缺口

- `This strategy becomes less effective when [condition].`
- `Its dependence on [assumption] limits its use in [setting].`
- `The remaining challenge is to [requirement] without [undesired cost].`

用法：less effective需对照；cannot仅在明确不可行时用。

功能依据：E04-introduction,E08-introduction。

### 双目标张力

- `Improving [A] alone does not ensure [B].`
- `Existing designs trade [benefit] for [cost].`
- `The target setting requires both [A] and [B].`

用法：trade-off意味着存在权衡证据，不能仅有两个指标就称trade-off。

功能依据：E05-introduction,E12-introduction。

### 观察引出设计

- `Our design follows the observation that [fact].`
- `Inspection of [data/object] reveals [pattern].`
- `We use this property to [operation].`

用法：observation需要测量或可验证结构；intuition可以是解释，二者分开。

功能依据：E01-introduction,E06-introduction。

### 重述计算问题

- `We rewrite [expression] in terms of [variables].`
- `This formulation separates [component A] from [component B].`
- `The resulting expression permits [computation].`

用法：rewrite/reformulate不是approximate；等价与近似要区分。

功能依据：E01-method,E02-method。

### 定义与符号

- `Let [symbol] represent [quantity].`
- `We denote the [object] by [symbol].`
- `Here, [symbol] specifies [meaning and units].`

用法：define用于本工作定义；denote用于记号指代。

功能依据：E01-method,E14-method。

### 解释设计

- `We use [component] because [task-specific reason].`
- `[Component] provides [information] needed for [operation].`
- `This choice allows [effect] while retaining [property].`

用法：because应有根据；假说原因用may/help/suggest。

功能依据：E03-method,E04-method。

### 阶段过渡

- `Given [intermediate result], we next compute [output].`
- `The resulting [representation] is passed to [stage].`
- `After [operation], [module] updates [state].`

用法：阶段顺序按真实执行写，不预设所有方法三阶段。

功能依据：E02-method,E14-method。

### 区分复用与贡献

- `We retain [existing component] and modify [new component].`
- `Following [citation], we use [technique] for [role].`
- `Our extension concerns [specific difference].`

用法：adapt说明改动；adopt说明采用；extend需说清新增。

功能依据：E13-method,E06-related-work。

### 设置公平比较

- `All variants share [controlled settings].`
- `We match [budget] and report [remaining difference].`
- `For [baseline], we use [implementation/version].`

用法：fair不是充分说明；直接写匹配了什么、仍差什么。

功能依据：E03-experiments,E14-experiments。

### 报告数值

- `[Metric] changes from [a] to [b] on [dataset].`
- `At [budget], our method obtains [value] versus [baseline value].`
- `The improvement is [absolute difference] in [units].`

用法：百分比与百分点分开；降低指标时用reduction而非不明方向的gain。

功能依据：E01-experiments,E07-experiments。

### 报告成本

- `Latency falls from [a] to [b] under [configuration].`
- `The method requires [memory] for [workload].`
- `We obtain a [factor] speedup relative to [baseline] on [device].`

用法：speedup=a/b；不要用faster by模糊比值。

功能依据：E05-conclusion,E08-conclusion。

### 相近与未获益

- `The two variants achieve similar [metric] under [setting].`
- `Increasing [budget] yields no further gain in [experiment].`
- `We do not observe an improvement on [subset].`

用法：未显著差异需统计检验；similar不等于统计等效。

功能依据：E03-experiments,E02-experiments。

### 视觉证据

- `Figure [n] shows [specific visible feature].`
- `Compared with [baseline], [detail] is better preserved in [example].`
- `The artifact is most evident in [region or condition].`

用法：别只写looks better；从图例不能推总体频率。

功能依据：E14-experiments,E11-experiments。

### 消融解释

- `Removing [component] reduces [outcome] under [controls].`
- `Replacing [A] with [B] changes [behavior].`
- `This comparison supports the role of [component] in [function].`

用法：supports比proves适合经验结果；单次消融不自动证明因果机制。

功能依据：E08-experiments,E12-experiments。

### 限定推断

- `These observations suggest [bounded interpretation].`
- `One possible explanation is [hypothesis].`
- `The pattern is consistent with [mechanism], although [alternative] remains possible.`

用法：suggest/consistent with不会将相关性升级为唯一原因。

功能依据：E11-discussion,E03-experiments。

### 泛化范围

- `We evaluate on [unseen axis] while keeping [other axis] unchanged.`
- `The model transfers from [source] to [target] using [adaptation].`
- `The gain persists across [tested settings].`

用法：跨资产、跨类别、跨域、免微调不是同义词。

功能依据：E12-experiments,E09-experiments。

### 失败与依赖

- `The method can fail when [condition].`
- `Its reliance on [input] limits [capability].`
- `Figure [n] illustrates [failure] caused by or associated with [factor].`

用法：原因未确定时用associated with；只在证实后用caused by。

功能依据：E13-discussion,E12-discussion。

### 结尾意义

- `The results support [specific practical use].`
- `This resource enables controlled studies of [question].`
- `Extending the approach to [uncovered setting] remains future work.`

用法：避免每篇都用pave the way/unlock potential；落到具体用途和未覆盖范围。

功能依据：E10-conclusion,E08-conclusion。

## 原文短搭配（非推荐逐字复制整句）

| 短搭配 | 用途/边界 | 原文位置 |
|---|---|---|
| convergence order guarantee | 理论保证；需证明 | [E01](expansion/cards/E01.md)，`E01-p1-b6` |
| function evaluations | 计算预算；不等于运行时 | [E01](expansion/cards/E01.md)，`E01-p1-b6` |
| semi-linear structure | 结构观察 | [E01](expansion/cards/E01.md)，`E01-p2-b4` |
| empirical model statistics | 统计量定义 | [E02](expansion/cards/E02.md)，`E02-p2-b3` |
| first-order discretization error | 误差对象 | [E02](expansion/cards/E02.md)，`E02-p1-b5` |
| comparable performance | 相近表现；不是完全相等 | [E02](expansion/cards/E02.md)，`E02-p1-b5` |
| long skip connections | 结构组件 | [E03](expansion/cards/E03.md)，`E03-p2-b17` |
| similar size | 比较条件 | [E03](expansion/cards/E03.md)，`E03-p2-b19` |
| We hypothesize | 机制假说 | [E03](expansion/cards/E03.md)，`E03-p4-b11` |
| data-scarce | 数据条件 | [E04](expansion/cards/E04.md)，`E04-p1-b18` |
| downstream tasks | 迁移任务 | [E04](expansion/cards/E04.md)，`E04-p2-b9` |
| distribution gap | 训练测试差异 | [E04](expansion/cards/E04.md)，`E04-p3-b13` |
| mathematically equivalent | 等价变换，需成立条件 | [E05](expansion/cards/E05.md)，`E05-p2-b29` |
| memory footprint | 内存占用 | [E05](expansion/cards/E05.md)，`E05-p9-b10` |
| hardware support | 实现适用条件 | [E05](expansion/cards/E05.md)，`E05-p2-b20` |
| salient weights | 由重要性定义支持 | [E06](expansion/cards/E06.md)，`E06-p2-b5` |
| measured speedup | 实测加速 | [E06](expansion/cards/E06.md)，`E06-p2-b6` |
| calibration set | 校准数据 | [E06](expansion/cards/E06.md)，`E06-p2-b5` |
| communication overhead | 成本来源 | [E07](expansion/cards/E07.md)，`E07-p2-b21` |
| asynchronous communication | 执行机制 | [E07](expansion/cards/E07.md)，`E07-p2-b21` |
| visual fidelity | 视觉质量维度 | [E07](expansion/cards/E07.md)，`E07-p2-b24` |
| low-rank branch | 结构分支 | [E08](expansion/cards/E08.md)，`E08-p2-b24` |
| redundant data movement | 额外访存 | [E08](expansion/cards/E08.md)，`E08-p10-b19` |
| quality degradation | 质量退化 | [E08](expansion/cards/E08.md)，`E08-p10-b16` |
| real-world counterparts | 模拟到真实对象 | [E09](expansion/cards/E09.md)，`E09-p1-b22` |
| contact localization | 任务定义 | [E09](expansion/cards/E09.md)，`E09-p1-b22` |
| geometric cues | 信息来源 | [E09](expansion/cards/E09.md)，`E09-p7-b17` |
| systematic benchmarking | 统一评测 | [E10](expansion/cards/E10.md)，`E10-p1-b7` |
| surface points | 采样单位 | [E10](expansion/cards/E10.md)，`E10-p4-b6` |
| baseline approaches | 评测参照 | [E10](expansion/cards/E10.md)，`E10-p2-b16` |
| We hypothesize | 假说标记 | [E11](expansion/cards/E11.md)，`E11-p2-b6` |
| potential explanation | 解释不确定性 | [E11](expansion/cards/E11.md)，`E11-p12-b12` |
| motion realism | 感知维度 | [E11](expansion/cards/E11.md)，`E11-p12-b10` |
| physical plausibility | 目标一 | [E12](expansion/cards/E12.md)，`E12-p2-b7` |
| semantic coherence | 目标二 | [E12](expansion/cards/E12.md)，`E12-p2-b7` |
| suboptimal VLM initializations | 明确失败来源 | [E12](expansion/cards/E12.md)，`E12-p8-b22` |
| functional regions | 中间建模层 | [E13](expansion/cards/E13.md)，`E13-p2-b10` |
| conditional latent | 生成条件 | [E13](expansion/cards/E13.md)，`E13-p3-b8` |
| failure cases | 失败证据 | [E13](expansion/cards/E13.md)，`E13-p16-b8` |
| mesh-based workflow | 使用流程 | [E14](expansion/cards/E14.md)，`E14-p1-b11` |
| spatial-aware optimization | 论文原用法；自己写时优先spatially aware optimization | [E14](expansion/cards/E14.md)，`E14-p2-b18` |
| unofficial implementation | 基线实现披露 | [E14](expansion/cards/E14.md)，`E14-p8-b7` |

## 用词选择：不是强度越高越好

| 要表达的区别 | 选词 | 所需内容或不能混淆的地方 |
|---|---|---|
| 定义任务/提出实现 | formulate / introduce / design / implement | formulate给形式化问题；introduce引入对象；design给结构；implement给执行 |
| 实证/理论 | observe / show empirically / establish / prove | prove留给有证明的命题；表格优胜不能证明普适最优 |
| 减轻/消除 | mitigate / reduce / eliminate | eliminate要求目标问题确实消失；少数测试零失败不足以证明普遍消除 |
| 保留质量 | preserve / maintain / match | 写明指标与容差；不能将平均分相近写成逐样本无损 |
| 复用/调整/联合设计 | reuse / adapt / co-design | co-design须有算法和执行约束互相影响的具体机制 |
| 算法代价/实测成本 | complexity / operation count / latency / throughput | 复杂度、操作量、延迟、吞吐不能互换；增加GPU可降低延迟而不减少总计算 |
| 成本载体 | parameters / storage / peak memory / bandwidth | 参数量不是峰值显存；量化模型文件缩小不必然加速 |
| 消融/灵敏度/稳健性 | ablation / sensitivity analysis / robustness evaluation | 去模块、扫参数、受扰动分别回答不同问题 |
| 泛化/适配 | generalize / transfer / fine-tune | 显式写训练数据、目标数据和是否更新参数 |
| 精确/近似 | equivalent / exact / approximate | 代数等价不代表离散化无误差；近似质量要给范围 |
| 整体/局部 | overall / per-task / per-instance | overall需说明聚合；局部图例不能支持总体优胜 |
| 依赖/相关/因果 | depends on / is associated with / results from | results from比相关更强，不能仅凭并行变化就使用 |

## 修改一段话时的执行规则

1. 先标每句是事实、设计、结果、解释还是范围；保留原主张强度。
2. 用功能变体替换空泛开头，例如将“Extensive experiments demonstrate effectiveness”展开成实际任务、对照、指标和发现。
3. 需要反复出现的核心术语保持一致；改变句子信息结构，不堆砌生僻同义词。
4. 不自动加入novel、first、significant、robust、optimal。首次性需检索范围，显著性需统计支持，最优性需明确命题。
5. 顶会原文也可能夸张或用词不够严谨。库中出现的democratize、prove superiority等不作为必须模仿的风格。
