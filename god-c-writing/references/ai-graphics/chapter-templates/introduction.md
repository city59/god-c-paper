# Introduction：可填写模板与原文依据

本章面向 AI 与 AI＋图形学论文，不要求研究对象是 CAD。下面的英文为**依据已核对论证功能抽象的填空模板**，不是原文引句，也不声称论文共有完全相同的句数。方括号填写真实研究内容；编号方便逐句规划，净稿去掉编号。句子可按实际信息合并或拆开。

每个段落都列出支持其功能的证据记录。原文具体写法与通用化后的填空表达是两层：前者可核对，后者是写作工具。当前语料集中于 AI＋图形学；迁移到一般 AI 时仅使用任务、缺口、机制、监督、评估等不依赖几何对象的功能，不将几何约束或图形学指标作为必选项。

## 如何选择
选择一条主线，不把五套串起来。无论哪种入口，都要做到：关键问题段具体且有文献或数据支撑，不为制造动机凭空贬低已有工作；收束处概括主要发现及其意义，让读者知道本文增加了什么新知识（见 I-END 的 S3/S4）。检验：读完引言，读者是否自然想知道作者如何解决这个缺口。总体写法见 [五问主线与分节写法](../../section-craft.md#二引言抛出谜题建立冲突)。A 工作流程／任务输入；B 技术瓶颈；C 表示；D 监督与泛化；E 完整系统。A—D 是多篇共有功能加实际段落实例，E 暂为单篇抽象。下列段落数量是可填写组织方案，依据与调序说明明确给出；不是所有论文的段数统计。

## 可直接填写的模板

### A. 工作流程／任务入口

适合新的输入输出关系、交互方式或实际工作流程。保留 Drawing2CAD 的“任务—路径—挑战—方法—能力—证据”主线；Text2VDM 支持从使用需求进入，但它先总体方案再局部诊断，可据实际贡献调序。

#### IA-P1 · 场景到具体任务

归纳依据：[i01](../template-evidence.md#i01)、[i09](../template-evidence.md#i09)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 任务地位 | [Task] is an important step in [specific workflow]. |
| S2 | 现有流程 | Practitioners typically start from [input] and use [current process] to obtain [output]. |
| S3 | 成本 | This step requires [specific effort or expertise], making [desired use] difficult. |
| S4 | 本文边界 | We study [precise input-to-output task] in this setting. |

#### IA-P2 · 已有路径与任务差异

归纳依据：[i01](../template-evidence.md#i01)、[i02](../template-evidence.md#i02)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 已有能力及引用 | Existing approaches generate or predict [output] from [inputs] [citations]. |
| S2 | 不匹配之处 | These approaches assume [condition], whereas the target workflow provides or requires [different condition]. |
| S3 | 对本文的影响 | This difference leaves [specific requirement] unresolved. |

#### IA-P3 · 机会与实际挑战

归纳依据：[i01](../template-evidence.md#i01)、[i02](../template-evidence.md#i02)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 可利用信息 | [Input or representation] provides [useful information] for [target]. |
| S2 | 难点 | Using this information requires addressing [specific challenge]. |
| S3 | 条件性补充：确有第二问题时保留 | A further difficulty is [another independently supported challenge]. |

#### IA-P4 · 洞察与方案

归纳依据：[i01](../template-evidence.md#i01)、[i02](../template-evidence.md#i02)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 洞察 | Our key idea is to formulate [task] as [formulation]. |
| S2 | 方法 | We introduce [method], which [overall operation]. |
| S3 | 对应机制 | [Component] uses [information] to address [challenge], while [other component, if present] handles [other requirement]. |

#### IA-P5 · 已支持的能力

归纳依据：[i01](../template-evidence.md#i01)、[i02](../template-evidence.md#i02)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 与流程的联系 | The resulting [output or interface] supports [specific workflow operation]. |
| S2 | 输入或控制范围 | It accepts [supported inputs or controls] and produces [demonstrated output]. |

#### IA-P6 · 验证与独立产物

归纳依据：[i01](../template-evidence.md#i01)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 有数据贡献时填写，否则删句 | To support this task, we construct [dataset/resource] containing [verified contents]. |
| S2 | 评估 | Experiments compare [relevant choices] and evaluate [method] on [tasks]. |
| S3 | 结果 | The results demonstrate [verified finding within conditions]. |

### B. 技术瓶颈入口

以 MV2MV 的“任务—已有路线—机会与障碍—对应方法”抽象；局部诊断段使用 Text2VDM 的五句功能。诊断放在方案前还是后取决于解释是否需要先知道方案，不能机械调序。

#### IB-P1 · 任务与失败条件

归纳依据：[i03](../template-evidence.md#i03)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 任务 | [Task] transforms [input] into [output] while preserving [required property]. |
| S2 | 进展 | Recent [approaches] achieve [established capability] [citations]. |
| S3 | 限制场景 | When applied to [target condition], however, they exhibit [observed failure]. |

#### IB-P2 · 已有解决路线的取舍

归纳依据：[i03](../template-evidence.md#i03)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 已有路线 | A common strategy uses [approach] to address this problem [citations]. |
| S2 | 具体限制 | Its reliance on [assumption or mechanism] limits [capability] under [condition]. |
| S3 | 机会 | The capabilities of [available model or principle] motivate [alternative direction]. |

#### IB-P3 · 局部诊断与洞察

归纳依据：[i10](../template-evidence.md#i10)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 观察 | We observe that [operation] leads to [failure] in [setting]. |
| S2 | 具体例子 | For example, [actual example that makes the failure concrete]. |
| S3 | 直接办法及其实际不足 | A direct approach is to [alternative], but [documented observation] shows [remaining problem]. |
| S4 | 替代机制 | We instead [core operation]. |
| S5 | 作用 | This [supported mechanism-level effect]. |

#### IB-P4 · 对应机制

归纳依据：[i03](../template-evidence.md#i03)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 方案 | We propose [method] for [task]. |
| S2 | 机制一 | To address [challenge A], we [operation A]. |
| S3 | 确有第二机制才保留 | To address [challenge B], we [operation B]. |
| S4 | 确有联合阶段才保留 | The components are [joint procedure] to balance [relevant objectives]. |

### C. 表示创新入口

由 MASH 和 DTGBrepGen 的共同功能抽象。不能把“表示”限定为几何：可填写特征、潜变量、序列或结构化输出；具体有效性要求只在真实任务需要时出现。

#### IC-P1 · 表示要求

归纳依据：[i04](../template-evidence.md#i04)、[i05](../template-evidence.md#i05)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 对象及任务 | Representing [target] is central to [task]. |
| S2 | 信息需求 | The representation needs to capture [task-relevant relationships or properties]. |
| S3 | 已有表示取舍 | Existing [representation] supports [capability] but incurs [specific limitation] [citations]. |

#### IC-P2 · 新组织原则

归纳依据：[i04](../template-evidence.md#i04)、[i05](../template-evidence.md#i05)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 结构观察 | We exploit the observation that [property of the target]. |
| S2 | 表示设计 | This motivates a representation that organizes [information] as [construction]. |
| S3 | 理由 | The construction enables [operation] while addressing [identified limitation]. |

#### IC-P3 · 从表示到方法

归纳依据：[i04](../template-evidence.md#i04)、[i05](../template-evidence.md#i05)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 引出方法 | We introduce [method] based on this representation. |
| S2 | 关键处理 | [Operation A] establishes [information or structure], after which [operation B] produces [output]. |
| S3 | 能力与机制联系 | This organization supports [demonstrated use] through [specific property]. |

### D. 监督资源／泛化入口

共同骨架来自 PointNorm-Net 与 Self Refining。理论性质段只在作者确有理论分析时采用；不能向普通半监督稿件补造定理。

#### ID-P1 · 学习能力与数据条件

归纳依据：[i06](../template-evidence.md#i06)、[i07](../template-evidence.md#i07)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 任务 | [Task] supports [specific downstream use]. |
| S2 | 已有成绩 | Supervised approaches achieve [established capability] under [training condition] [citations]. |
| S3 | 资源问题 | In [target setting], [labels or matching training data] are [specific difficulty]. |

#### ID-P2 · 现有替代的边界

归纳依据：[i06](../template-evidence.md#i06)、[i07](../template-evidence.md#i07)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 替代路径 | [Alternative class] reduces reliance on [resource] [citations]. |
| S2 | 不足 | However, [observed limitation] restricts its use under [condition]. |
| S3 | 研究设定 | We therefore consider [task] with [available supervision]. |

#### ID-P3 · 信号和框架

归纳依据：[i06](../template-evidence.md#i06)、[i07](../template-evidence.md#i07)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 可用信号 | Our approach obtains [training signal] from [available information]. |
| S2 | 机制 | [Mechanism] transforms or refines this signal to train [predictor]. |
| S3 | 训练使用区别 | During inference, [actual inference procedure]. |

#### ID-P4 · 有条件的评估定位

归纳依据：[i06](../template-evidence.md#i06)、[i07](../template-evidence.md#i07)、[e08](../template-evidence.md#e08)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 评估设定 | We evaluate [method] under [supervision and domain conditions]. |
| S2 | 结果 | The results show [verified advantage] on [setting]. |
| S3 | 有反向结果时写 | Under [other condition], [comparison or trade-off]. |

### E. 完整系统入口

单篇 Imaginarium 的功能抽象，不能宣称系统论文统一如此。资产库可替换为真实系统资源，但没有资源建设贡献时删去对应段。

#### IE-P1 · 用户目标与已有路线

归纳依据：[i08](../template-evidence.md#i08)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 目标 | Producing [complete output] from [user input] requires [desired qualities]. |
| S2 | 路线一 | Existing [approach A] relies on [resource or rules], which [specific cost] [citations]. |
| S3 | 路线二 | [Approach B] provides [capability] but is limited by [different bottleneck] [citations]. |

#### IE-P2 · 资源问题与机会

归纳依据：[i08](../template-evidence.md#i08)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 实际资源限制 | Available [resources] lack [necessary property]. |
| S2 | 有资源贡献时写 | We construct [resource] to support [requirement]. |
| S3 | 系统原则 | Advances in [relevant models] enable us to [core system idea]. |

#### IE-P3 · 系统信息流

归纳依据：[i08](../template-evidence.md#i08)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 输入处理 | The system first converts [input] into [intermediate output]. |
| S2 | 中间阶段 | It then uses [analysis or retrieval] to obtain [next representation]. |
| S3 | 关键协调 | [Mechanism] enforces [actual constraints or relationships]. |
| S4 | 最终输出 | The resulting [output] supports [demonstrated capability]. |

### 可复用收束段／贡献项

各入口按需要复用一次。MV2MV 在贡献后总结实验，Drawing2CAD 在贡献前介绍数据与结果；不固定列表在最后，也不强制三项。

#### I-END · 评估与贡献

归纳依据：[i01](../template-evidence.md#i01)、[i03](../template-evidence.md#i03)、[i04](../template-evidence.md#i04)、[i07](../template-evidence.md#i07)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 证据预告 | Experiments on [tasks/data] evaluate [main claims] and demonstrate [supported result]. |
| S2 | 贡献项句式，可对真实独立贡献重复 | We introduce [specific artifact or mechanism] that enables [verified capability]. |
| S3 | 主要发现（Finding） | Our results show that [central finding] under [conditions]. |
| S4 | 新认识（So what） | This finding suggests [how it changes the understanding of the original problem or informs a concrete decision]. |

## 附：证据与原文实例



### 工作流程入口

证据等级：**多篇重复动作；完整顺序不相同**。样本：[Drawing2CAD / i01](../template-evidence.md#i01)、[Text2VDM / i02](../template-evidence.md#i02)、[Drawing2CAD / i09](../template-evidence.md#i09)。

| 可归纳的共同动作 | 对应记录 |
|---|---|
| 具体制作需求与现有生成路径不匹配 | [i01](../template-evidence.md#i01)、[i02](../template-evidence.md#i02) |
| 方案与能力／验证收束 | [i01](../template-evidence.md#i01)、[i02](../template-evidence.md#i02) |

Drawing2CAD 的六个正文段和贡献块不能压成固定五段。Text2VDM 在总体方案之后才细讲语义耦合；照实际贡献选择先后。

### 失败机制入口

证据等级：**多篇重复动作；保留局部段示例**。样本：[MV2MV / i03](../template-evidence.md#i03)、[Text2VDM / i02](../template-evidence.md#i02)、[Text2VDM / i10](../template-evidence.md#i10)。

| 可归纳的共同动作 | 对应记录 |
|---|---|
| 具体障碍→机制与作用 | [i03](../template-evidence.md#i03)、[i10](../template-evidence.md#i10) |

MV2MV 在贡献列表之后还有实验段。Text2VDM 的五句诊断段只是引言局部，不能冒充整篇引言。

### 表示入口

证据等级：**多篇重复动作**。样本：[MASH / i04](../template-evidence.md#i04)、[DTGBrepGen / i05](../template-evidence.md#i05)。

| 可归纳的共同动作 | 对应记录 |
|---|---|
| 现有表示的不足→新组织方式 | [i04](../template-evidence.md#i04)、[i05](../template-evidence.md#i05) |
| 说明组织方式怎样支持目标任务 | [i04](../template-evidence.md#i04)、[i05](../template-evidence.md#i05) |

MASH 使用观察锚点与局部表面；DTGBrepGen 使用拓扑几何解耦。重复的是解释表示选择，而非某种解耦或统一策略总是更好。

### 监督资源入口

证据等级：**多篇重复动作**。样本：[PointNorm-Net / i06](../template-evidence.md#i06)、[SelfRefining / i07](../template-evidence.md#i07)。

| 可归纳的共同动作 | 对应记录 |
|---|---|
| 监督成本或数据分布困难→学习设定 | [i06](../template-evidence.md#i06)、[i07](../template-evidence.md#i07) |
| 信号与框架→评估定位 | [i06](../template-evidence.md#i06)、[i07](../template-evidence.md#i07) |

PointNorm-Net 有采样性质和单峰／多峰分析；Self Refining 没有这一理论链，不补入。

### 系统组织入口

证据等级：**单篇结构实例**。样本：[Imaginarium / i08](../template-evidence.md#i08)。

Imaginarium 作为清华曾龙与刘利刚等合作样本。单篇不足以得出“系统型引言必须如此”；按其资产限制—视觉机会—流程的顺序作案例参照。

## 各样本实际顺序

### i01 · Drawing2CAD

**位置：**§1，PDF p2；版面复核。**粒度：**原章节顺序；六个正文段＋贡献块。[证据定位](../template-evidence.md#i01)。

1. 工程流程、参数化价值、人工转换成本、任务边界
2. 已有输入路径与工程图流程差异
3. 栅格缺陷、SVG 机会、三个具体挑战
4. 序列到序列方案及三个组成
5. 另段说明流程匹配、精确表示和视图配置的优势
6. 另段说明数据和实验
7. 贡献引导及四项贡献

边界／反例：p2-b10 与 p2-b3 是同段跨栏。没有为了五段而合并优势和数据段。

### i02 · Text2VDM

**位置：**§1，PDF p1—2；工作流程后的关键段。**粒度：**已核对的引言后半段顺序。[证据定位](../template-evidence.md#i02)。

1. 列出现有图像和三维生成用于 VDM 的三个障碍
2. 先给出三维变形、初始化、平滑和区域控制的方案
3. 随后专段诊断语义耦合并提出词语义强化
4. 实验与软件集成能力
5. 贡献列表

边界／反例：这是工作流程与技术瓶颈的混合实例；不能强改为必须先诊断、后提出完整方案。

### i09 · Drawing2CAD

**位置：**§1 首段，PDF p2。**粒度：**原段句序 S1—S6。[证据定位](../template-evidence.md#i09)。

1. CAD 应用定位
2. 参数化表示的迭代价值
3. 工程图作为工业输入
4. 二维到三维建模步骤
5. 人工成本
6. 本文的 SVG 到参数 CAD 任务

### i03 · MV2MV

**位置：**§1，PDF p2；版面复核。**粒度：**原章节顺序；五个正文段及中间贡献块。[证据定位](../template-evidence.md#i03)。

1. 图像翻译范围与逐视图一致性问题
2. NeRF 间接翻译路线及限制
3. 扩散模型机会、提出问题、两个挑战
4. CAS、一致模块、联合优化依次对应挑战
5. 两项贡献
6. 贡献之后再概括多任务实验

边界／反例：实验预告在贡献块之后；上一版统一将贡献放末尾不符合这一稿。

### i10 · Text2VDM

**位置：**§1 语义耦合段，PDF p2。**粒度：**原段句序 S1—S5。[证据定位](../template-evidence.md#i10)。

1. 观察 SDS 对局部结构的语义耦合
2. 举出部件与整物体混淆例子
3. 负提示这一直接方案及实验中的不足
4. 改为强化部件词语义
5. 解释目标分布与梯度方面的作用

边界／反例：原段第三句同时包含直接方案和失败；不拆成假定的两句。

### i04 · MASH

**位置：**§1，PDF p1—2；p2 版面复核。**粒度：**原章节论证顺序。[证据定位](../template-evidence.md#i04)。

1. 现有表示与 SDF 的信息效率不足
2. 多视角观察提高每个锚点的信息量
3. 引入 MASH，解释参数化和局部边界难点及设计
4. 表示特性与可微优化
5. 从表示特性推导重建、生成和编辑用途
6. 三项贡献
7. 最后补实验概括

边界／反例：p2-b8 合并了两个物理段；证据块不是段落编号。不能将此样本套进 B-rep 拓扑生成步骤。

### i05 · DTGBrepGen

**位置：**§1，PDF p1—2。**粒度：**章节主要论证链。[证据定位](../template-evidence.md#i05)。

1. 定义 B-rep 组成及价值
2. 回顾间接序列与直接生成路线，定位拓扑问题
3. 提出先拓扑后几何的方法，同时解释约束与 B-spline 选择
4. 贡献列表

边界／反例：来源为中科大陈发来合作工作，非刘利刚署名。此例比五段模板更紧凑。

### i06 · PointNorm-Net

**位置：**§1，PDF p1—2。**粒度：**已核对的正文链，不包含完整贡献列表。[证据定位](../template-evidence.md#i06)。

1. 法向任务、监督进展与真实数据域差距
2. 标注难度与传统方法取舍
3. 提出框架和采样性质，解释单峰与多峰情形
4. 预测网络、三阶段估计、训练信号与前向推断
5. 真实与合成数据表现及去噪扩展

边界／反例：理论洞察是该篇核心，不能要求所有半监督论文插入理论命题。

### i07 · SelfRefining

**位置：**§1，PDF p1—2。**粒度：**主要正文与贡献顺序。[证据定位](../template-evidence.md#i07)。

1. 任务与下游用途
2. 传统处理及深度方法进展
3. 全标注需求造成成本
4. 明确两类训练集合
5. 介绍辅助、主网络和细化框架
6. 贡献与章节导航

边界／反例：与 PointNorm-Net 共享监督成本入口，但没有其采样定理与多峰分布叙事。

### i08 · Imaginarium

**位置：**§1，PDF p2—3；p2 版面复核。**粒度：**单篇系统引言结构。[证据定位](../template-evidence.md#i08)。

1. 场景布局目标
2. 传统规则路线的人工代价
3. 深度生成的数据限制及语言模型空间限制
4. 资产库限制与新数据
5. 视觉基础模型带来的方案机会
6. 完整处理流水线
7. 能力优势与结果
8. 贡献

边界／反例：只有此篇完成本轮系统主线复核；保留单篇案例，不声称多篇系统论文共同模板。


<!-- FIVE-YEAR-EXPANSION -->

## 五年扩充：AI／AI＋图形学填写模块

这些槽位是对已核对论证功能的可操作抽象，并非原文引用或固定句数。允许合并、拆分、删除不适用句。跨章表达变体见[表达库](../expressions.md)，原文定位见[扩充证据](../expansion/evidence.md)。

### X-I1 · 数学结构／未决设计选择

适用：接在任务背景之后；可用于算法或架构问题，不强求公式。

依据：E01-introduction, E02-introduction, E03-introduction。多篇对应功能；不是相同原句序或独立复现证明。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 承认进展 | Recent [methods] have improved [objective] through [common mechanism]. |
| S2 | 定位未决选择 | However, it remains unclear how [design choice] affects [outcome] under [setting]. |
| S3 | 结构观察 | Examining [object] reveals [property] that these methods do not explicitly use. |
| S4 | 推导设计 | This observation motivates [reformulation/design], in which [division of responsibilities]. |
| S5 | 可检验预期 | We evaluate whether this change improves [outcome] while keeping [controls] fixed. |

### X-I2 · 算法改进—部署障碍—系统响应

适用：适用于算法上看似有效、实现时又引入成本的工作。

依据：E06-introduction, E07-introduction, E08-introduction。多篇对应功能；不是相同原句序或独立复现证明。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 朴素方案 | A direct way to reduce [cost] is to [operation]. |
| S2 | 新障碍 | Yet this introduces [overhead or quality failure], which offsets [expected benefit]. |
| S3 | 关键观察 | We observe [reusable structure/asymmetry] in [measured setting]. |
| S4 | 算法响应 | Our method uses this property to [mechanism]. |
| S5 | 系统响应 | We implement [execution strategy] so that [new cost] does not dominate [saved cost]. |
| S6 | 验证路线 | We assess both [output quality] and [measured deployment outcome] on [scope]. |

### X-I3 · 基准需求与知识缺口

适用：资源型论文主线；两个需求只有真实存在才保留。

依据：E09-abstract, E10-introduction。多篇对应功能；不是相同原句序或独立复现证明。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 现有范围 | Existing studies examine [capability] using [current data and settings]. |
| S2 | 比较障碍 | Differences in [coverage/protocol] make it difficult to determine [research question]. |
| S3 | 数据需求 | Addressing this question requires [missing observations]. |
| S4 | 评估需求 | It also requires [standardized task or comparison]. |
| S5 | 贡献配对 | We provide [dataset] and [benchmark protocol] to meet these needs. |
| S6 | 知识产出 | The evaluation identifies [finding], clarifying [when/why a capability matters]. |

### X-I4 · 成熟范式迁移到异质领域

适用：有先验/预训练迁移机会，但目标域条件有差异；两篇机制并不相同。

依据：E04-introduction, E11-introduction。多篇对应功能；不是相同原句序或独立复现证明。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 迁移机会 | [Paradigm] has enabled [capability] in [source setting]. |
| S2 | 目标域障碍 | Applying it to [target setting] is complicated by [data/physical/structural difference]. |
| S3 | 具体后果 | In particular, [difference] prevents [naive adaptation] from [desired behavior]. |
| S4 | 本工作响应 | We adapt [source knowledge] through [mechanism suited to the target]. |
| S5 | 验证边界 | We test this approach on [target conditions], focusing on [specific scope]. |

