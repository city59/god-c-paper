# Related Work：可填写模板与原文依据

本章面向 AI 与 AI＋图形学论文，不要求研究对象是 CAD。下面的英文为**依据已核对论证功能抽象的填空模板**，不是原文引句，也不声称论文共有完全相同的句数。方括号填写真实研究内容；编号方便逐句规划，净稿去掉编号。句子可按实际信息合并或拆开。

每个段落都列出支持其功能的证据记录。原文具体写法与通用化后的填空表达是两层：前者可核对，后者是写作工具。当前语料集中于 AI＋图形学；迁移到一般 AI 时仅使用任务、缺口、机制、监督、评估等不依赖几何对象的功能，不将几何约束或图形学指标作为必选项。

## 如何选择
使用通用主题段即可，不另造领域分类模板。按问题、研究路线或关键假设划分已有工作，每类说明：试图解决什么问题、共同思想、已获得的重要认识、有实质意义的边界、与本文的关系。不写“A 提出、B 改进、C 又提出”的流水账；不在每段末尾机械补一句“然而，这项研究没有考虑我们的问题”。RW-P 的 S4 只在与本文最相关的一两条研究线使用，其余主题段以 S3 收束。逐个介绍模型时使用 RW-NARR，让相邻模型之间有衔接句，引用紧跟模型名称，不用括号和分号，见 [硬性文风规则](../../house-style.md#4-相关工作要有叙述性模型之间有衔接)。详见 [五问主线与分节写法](../../section-craft.md#三文献综述梳理前人走过的路)。主题由最相关的设计选择决定，例如表示、监督或控制方式；每个主题通常使用一个或多个下列段落。

## 可直接填写的模板

#### RW-P · 主题段

归纳依据：[r01](../template-evidence.md#r01)、[r02](../template-evidence.md#r02)、[r03](../template-evidence.md#r03)、[r04](../template-evidence.md#r04)、[r05](../template-evidence.md#r05)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 界定研究线 | Research on [relevant topic] has followed [approach family A] [citations for A] and [approach family B] [citations for B]. |
| S2 | 代表性能力 | [Representative approaches] use [principle] to achieve [supported capability] [citations]. |
| S3 | 发展或取舍 | [Other approaches] address [requirement], with [documented assumption or trade-off] [citations]. |
| S4 | 与本文实质联系（仅用于最相关的一两条研究线） | Our setting differs in [input/output/supervision/assumption], motivating [specific design choice]. |

#### RW-NARR · 研究线的发展叙述

依据：写作原则抽象，不是样本统计。S2、S3 可按研究线中的模型数重复，每次都要说明与上一个模型的关系。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 研究线的起点 | Early work on [problem] relies on [idea], as in [Model A] [cite A], which [what it achieves]. |
| S2 | 局限推动下一步 | To address [specific limitation of A], [Model B] [cite B] introduces [change], which [effect]. |
| S3 | 延续或分岔 | Building on this idea, [Model C] [cite C] further [operation]. / In contrast to [previous line], [Model D] [cite D] takes [different route] to avoid [issue]. |
| S4 | 推进到哪里 | As shown in [cite], this line now supports [capability], whereas [open question] remains unresolved. |

#### RW-CLOSE · 最接近工作的比较段

归纳依据：[r06](../template-evidence.md#r06)、[r03](../template-evidence.md#r03)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 共同点 | [Prior work] is closely related to ours in its use of [shared principle] [citation]. |
| S2 | 差异 | It targets [prior setting] using [prior operation], whereas our task requires [different requirement]. |
| S3 | 本文操作 | We [actual operation] to satisfy this requirement. |
| S4 | 结果形式 | This produces [output or supported capability]. |

## 附：证据与原文实例



### 按与本文有关的研究线组织

证据等级：**多篇重复动作**。样本：[Drawing2CAD / r01](../template-evidence.md#r01)、[MASH / r02](../template-evidence.md#r02)、[MV2MV / r03](../template-evidence.md#r03)、[PointNorm-Net / r04](../template-evidence.md#r04)、[NeRF-Texture / r05](../template-evidence.md#r05)。

| 可归纳的共同动作 | 对应记录 |
|---|---|
| 主题内概括方法能力与设计取舍 | [r01](../template-evidence.md#r01)、[r02](../template-evidence.md#r02)、[r03](../template-evidence.md#r03)、[r04](../template-evidence.md#r04)、[r05](../template-evidence.md#r05) |
| 比较最接近工作与本文的实质差别 | [r02](../template-evidence.md#r02)、[r03](../template-evidence.md#r03)、[r04](../template-evidence.md#r04)、[r05](../template-evidence.md#r05) |

原文章节标题与分类轴差异很大；共同处不包含固定三小节、五句话或每段都批评前人。

### 最接近工作的独立比较段

证据等级：**单篇逐句实例；多篇有同类比较动作**。样本：[MASH / r06](../template-evidence.md#r06)。

MASH 的四句段：共同点—差异—本文操作—输出；只在存在相同论证需要时借鉴，不强制其他主题段照抄。

## 各样本实际顺序

### r01 · Drawing2CAD

**位置：**§2，PDF p3。**粒度：**原小节顺序及各段动作。[证据定位](../template-evidence.md#r01)。

1. 参数 CAD 序列：方法演进、输入形态、逆向工程与设计输入差异
2. 草图 CAD：传统到图像学习路线、栅格局限、SVG 机会
3. 矢量图：格式和代表工作、后续生成、CAD 应用未覆盖

边界／反例：说明这篇如何选三个主题，不要求所有 CAD 论文使用同样三个标题。

### r02 · MASH

**位置：**§2，PDF p2—3。**粒度：**原主题段顺序。[证据定位](../template-evidence.md#r02)。

1. 显式表示各自的能力与代价
2. 隐式和参数化表示的取舍
3. 说明 MASH 如何结合其特性
4. 单独比较最接近的 ARO-Net
5. 三维生成按二维先验和直接学习表示组织，并定位本文

边界／反例：最接近工作可以单列短段，并不需要每段末尾都重复本文优势。

### r03 · MV2MV

**位置：**§2.2，PDF p3。**粒度：**小节内论证动作。[证据定位](../template-evidence.md#r03)。

1. 从单视图无法直接扩展引出 NeRF 路线
2. 恢复任务代表方法及从专用到通用的发展
3. 编辑路线及最接近 GenN2N，最后明确编辑对象域差异

边界／反例：不是按模型年份单轴列清单。

### r04 · PointNorm-Net

**位置：**§2，PDF p2—3。**粒度：**主题组织与比较动作。[证据定位](../template-evidence.md#r04)。

1. 传统优化方法及鲁棒性效率取舍
2. 深度方法的预测形式、进展及域差距
3. 半监督与自监督信号来源，明确本文使用多候选分布而非单伪标签
4. 去噪相关信号与法向估计任务的差异

### r05 · NeRF-Texture

**位置：**§2，PDF p2—3。**粒度：**主题内动作；非逐句模板。[证据定位](../template-evidence.md#r05)。

1. 神经场及纹理表示相关能力
2. 比较最接近纹理方法的参数化、几何及采集假设
3. 传统纹理合成按像素、块、优化演进
4. 神经纹理合成路线

边界／反例：不从这些篇目推出所有 Related Work 都有五句。

### r06 · MASH

**位置：**§2 最接近工作段，PDF p3。**粒度：**原段句序 S1—S4。[证据定位](../template-evidence.md#r06)。

1. 指出最接近工作及共同的锚点观察思想
2. 说明其查询占据预测且不含参数化或优化
3. 说明本文直接优化显式参数表示
4. 说明由该表示提取曲面


<!-- FIVE-YEAR-EXPANSION -->

## 五年扩充：AI／AI＋图形学填写模块

这些槽位是对已核对论证功能的可操作抽象，并非原文引用或固定句数。允许合并、拆分、删除不适用句。跨章表达变体见[表达库](../expressions.md)，原文定位见[扩充证据](../expansion/evidence.md)。

### X-R1 · 算法与系统分层综述

适用：系统或效率工作；不把算法指标当运行时收益。

依据：E06-related-work, E08-related-work。多篇对应功能；不是相同原句序或独立复现证明。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 技术类别 | Prior [compression/acceleration] methods operate through [categories with citations]. |
| S2 | 选定范围 | We focus on [setting] because [workload requirement]. |
| S3 | 算法差别 | The closest approaches use [mechanism], whereas ours changes [specific component]. |
| S4 | 实现条件 | Their practical benefit depends on [kernel/hardware/data-movement condition]. |
| S5 | 本工作定位 | Our implementation addresses [remaining execution constraint] through [strategy]. |

### X-R2 · 资源覆盖与最近前作

适用：先比覆盖维度，再解释最近数据集的关系，不按论文逐篇罗列。

依据：E09-related-work, E10-related-work。多篇对应功能；不是相同原句序或独立复现证明。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 分类维度 | Existing datasets cover [axis A], [axis B], or [axis C] [citations]. |
| S2 | 承认能力 | [Closest resource] provides [valuable coverage] and supports [tasks]. |
| S3 | 条件差别 | Its [data acquisition/evaluation condition] differs from the [target condition] considered here. |
| S4 | 新增内容 | Our resource adds [observations/protocols], enabling [previously unavailable comparison]. |

### X-R3 · 已有模块与新增模块的边界

适用：避免把复用编码器/工具写成原创；可放在方法的相关设计段。

依据：E13-method, E14-experiments。多篇对应功能；不是相同原句序或独立复现证明。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 复用 | We adopt [component] from [citation] for [function]. |
| S2 | 必要变化 | The target setting additionally requires [capability]. |
| S3 | 新增 | We therefore introduce [new component], which [mechanism]. |
| S4 | 比较范围 | We compare [systems] on [shared capability], and treat [nonmatching systems] as references for [limited purpose]. |

