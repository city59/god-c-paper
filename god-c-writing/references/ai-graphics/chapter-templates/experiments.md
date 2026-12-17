# Experiments：可填写模板与原文依据

本章面向 AI 与 AI＋图形学论文，不要求研究对象是 CAD。下面的英文为**依据已核对论证功能抽象的填空模板**，不是原文引句，也不声称论文共有完全相同的句数。方括号填写真实研究内容；编号方便逐句规划，净稿去掉编号。句子可按实际信息合并或拆开。

每个段落都列出支持其功能的证据记录。原文具体写法与通用化后的填空表达是两层：前者可核对，后者是写作工具。当前语料集中于 AI＋图形学；迁移到一般 AI 时仅使用任务、缺口、机制、监督、评估等不依赖几何对象的功能，不将几何约束或图形学指标作为必选项。

## 如何选择
Results 不是图表说明书：定位图表后，还要说明最重要的现象、是否符合原假设、不同条件下是否一致、可能的解释，以及它对后续问题意味着什么（见 E-RESULT 的 S5—S8，按实际情况取用）。结论须与证据类型匹配，例如仅有性能差异时不能宣称证明了内在机制，对照表见 [五问主线与分节写法](../../section-craft.md#五结果让证据逐步推进论证)。通用实验段落可以直接填；整章顺序根据主张选择：输入／协议先行，或先展示应用再比较。不得因为模板存在就声称完成了消融、用户研究或泛化实验。

## 可直接填写的模板

#### E-PLAN · 评估路线图，可省略独立段

归纳依据：[e01](../template-evidence.md#e01)、[e02](../template-evidence.md#e02)、[e03](../template-evidence.md#e03)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 目标 | We evaluate whether [method] achieves [main claims]. |
| S2 | 主要证据 | We first examine [primary question] through [actual experiment]. |
| S3 | 补充证据 | We then evaluate [additional questions] using [actual comparisons or ablations]. |

#### E-SET · 设置与比较条件

归纳依据：[e03](../template-evidence.md#e03)、[e04](../template-evidence.md#e04)、[e05](../template-evidence.md#e05)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 数据设定 | We evaluate on [datasets] using [training/test split and input conditions]. |
| S2 | 基线 | We compare with [baselines], adapting [necessary components] for [target task]. |
| S3 | 可比条件 | All compared methods use [shared conditions], and [actual differences] are reported separately. |

#### E-RESULT · 结果段

归纳依据：[e05](../template-evidence.md#e05)、[e08](../template-evidence.md#e08)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 定位结果 | Table/Fig. [reference] compares [methods] under [condition]. |
| S2 | 主要观察 | [Method] achieves [verified result] on [metric or outcome]. |
| S3 | 确有取舍时 | Under [other condition/metric], however, [verified trade-off]. |
| S4 | 解释范围 | These observations support [bounded conclusion tied to the task]. |
| S5 | 与原假设的关系 | This is consistent with / contrary to our hypothesis that [hypothesis]. |
| S6 | 跨条件一致性 | The trend holds across [conditions] / reverses when [condition]. |
| S7 | 可能解释（标明证据强度） | A likely explanation is [mechanism], supported by [evidence] / which we have not verified. |
| S8 | 推进论证 | This suggests [implication for the next question], which we examine in Sec. [reference]. |

#### E-ABL · 消融／设计选择段

归纳依据：[e06](../template-evidence.md#e06)、[e07](../template-evidence.md#e07)、[e09](../template-evidence.md#e09)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 问题 | We examine the effect of [component or design choice] on [claimed capability]. |
| S2 | 比较 | We compare [actual variants] under [controlled conditions]. |
| S3 | 观察 | Table/Fig. [reference] shows [observed change]. |
| S4 | 解释 | This result indicates [supported interpretation], although [remaining uncertainty, if material]. |

#### E-DOMAIN · 域内与域外比较

归纳依据：[e08](../template-evidence.md#e08)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 条件 | Both methods are trained on [source data] and evaluated on [target domains]. |
| S2 | 域内 | On [matched domain], [verified comparison]. |
| S3 | 域外 | On [different domain], [verified comparison]. |
| S4 | 结论 | The difference highlights [supported generalization finding]. |

#### E-TIME · 计算成本

归纳依据：[e11](../template-evidence.md#e11)、[e12](../template-evidence.md#e12)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 条件 | Experiments run on [hardware/software] with [problem size]. |
| S2 | 阶段 | We measure [training/inference/optimization or other actual stage] separately from [other stage]. |
| S3 | 开销 | [Stage] requires [measured time/memory/throughput] under these conditions. |
| S4 | 有测量依据才写 | The additional cost comes from [measured or documented operation]. |

#### E-USER · 用户研究，仅实际实施时

归纳依据：[e10](../template-evidence.md#e10)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 问题 | We conducted a user study to assess [evaluated qualities]. |
| S2 | 任务 | Participants answered [actual questions] about [presented outputs]. |
| S3 | 参与者 | The study included [actual participant composition]. |
| S4 | 程序 | Outputs were presented in [actual order/control procedure], and participants [actual response task]. |
| S5 | 结果 | Table [reference] reports [observed outcome]. |

## 附：证据与原文实例



### 整章组织：并列保留四种原文顺序

证据等级：**多个实例；不归纳统一顺序**。样本：[Drawing2CAD / e01](../template-evidence.md#e01)、[NeRF-Texture / e02](../template-evidence.md#e02)、[Text2VDM / e03](../template-evidence.md#e03)、[SelfRefining / e04](../template-evidence.md#e04)。

Drawing2CAD 从输入比较起步；NeRF-Texture 先应用；Text2VDM 先定性再定量；Self Refining 按数据与划分开始。旧版通用 P1—P4 不再冒充共同顺序。

### 比较结果与条件化解释

证据等级：**多篇重复动作**。样本：[Drawing2CAD / e05](../template-evidence.md#e05)、[PointNorm-Net / e08](../template-evidence.md#e08)。

| 可归纳的共同动作 | 对应记录 |
|---|---|
| 定位比较条件与结果 | [e05](../template-evidence.md#e05)、[e08](../template-evidence.md#e08) |
| 解释优势发生的条件及反向结果 | [e05](../template-evidence.md#e05)、[e08](../template-evidence.md#e08) |

这是多篇中的结果段做法，不保证每个结果段都有反向结果；没有取舍证据时不能制造取舍。

### 组件／超参数证据

证据等级：**多篇重复动作**。样本：[MV2MV / e06](../template-evidence.md#e06)、[NeRF-Texture / e07](../template-evidence.md#e07)、[Imaginarium / e09](../template-evidence.md#e09)。

| 可归纳的共同动作 | 对应记录 |
|---|---|
| 明确被检查的机制或设计选择 | [e06](../template-evidence.md#e06)、[e07](../template-evidence.md#e07)、[e09](../template-evidence.md#e09) |
| 描述变化或比较并解释其影响 | [e06](../template-evidence.md#e06)、[e07](../template-evidence.md#e07)、[e09](../template-evidence.md#e09) |

判别器展望、存储取舍、过拟合评估分别属于各自样本，不统一要求全部出现。

### 用户研究的具体写法

证据等级：**单篇逐句实例**。样本：[Text2VDM / e10](../template-evidence.md#e10)。

Text2VDM 的五句跨页段只支持实际目标、问题、参与者、随机偏好选择及结果；不添加未报告的盲法。

### 效率分阶段说明

证据等级：**多篇重复动作**。样本：[SelfRefining / e11](../template-evidence.md#e11)、[NeRF-Texture / e12](../template-evidence.md#e12)。

| 可归纳的共同动作 | 对应记录 |
|---|---|
| 明确计算阶段与实现条件 | [e11](../template-evidence.md#e11)、[e12](../template-evidence.md#e12) |
| 报告各阶段开销或特定运行瓶颈 | [e11](../template-evidence.md#e11)、[e12](../template-evidence.md#e12) |

训练／推断时间和渲染 FPS 是不同量。保留各文真正测量的阶段。

## 各样本实际顺序

### e01 · Drawing2CAD

**位置：**§5 开头，PDF p6。**粒度：**原段句序 S1—S7。[证据定位](../template-evidence.md#e01)。

1. 提出矢量图到参数 CAD 框架的定位
2. 缺少可直接比较的方法
3. 解释设计评估的必要性
4. 先比较输入格式
5. 再比较方法及视觉质量
6. 再做组件消融
7. 最后分析不理想与失败情况

### e02 · NeRF-Texture

**位置：**§4 开头，PDF p8。**粒度：**原段句序 S1—S5。[证据定位](../template-evidence.md#e02)。

1. 宣布评估用途
2. 先展示纹理合成和应用
3. 再比较新视角合成质量
4. 再比较二维纹理与本文表示
5. 最后与 NeRF-Tex 比较并安排潜特征约束消融

边界／反例：§4 开头的路线图不涵盖随后所有额外诊断；仅据此归纳已列顺序。

### e03 · Text2VDM

**位置：**§4，PDF p5—7。**粒度：**实际实验组织。[证据定位](../template-evidence.md#e03)。

1. 先说明定性定量及消融目标
2. 定性部分解释改造的基线及相同初始化、掩码条件
3. 定量区分文本一致与自交
4. 用户偏好研究
5. 语义损失及控制项消融

边界／反例：定性在定量前；不是固定先主结果数表。

### e04 · SelfRefining

**位置：**§IV.A—D，PDF p6—10。**粒度：**原小节标题顺序。[证据定位](../template-evidence.md#e04)。

1. 实验数据
2. 训练集合拆分
3. 结果与比较
4. 消融

边界／反例：这里只对齐章节级，不能据标题声称内部每句已经分析。

### e05 · Drawing2CAD

**位置：**§5 比较，PDF p6—7。**粒度：**结果论证动作。[证据定位](../template-evidence.md#e05)。

1. 解释 DeepCAD 基线适配
2. 比较矢量与栅格输入
3. 用表和图描述差异
4. 解释表示优势
5. 再比较完整模型
6. 说明单视图 CD 变差与无效率及统计分母的关系

边界／反例：原文先写全指标领先再承认 CD 例外，表述不完全一致；只继承明确取舍，不复制笼统领先。

### e08 · PointNorm-Net

**位置：**跨域讨论，PDF p14，Tab.8 邻近。**粒度：**跨块续文中的完整动作。[证据定位](../template-evidence.md#e08)。

1. 指出跨域时监督模型的相对不足
2. 提出进一步研究泛化的需要
3. 引入同训练集比较
4. 报告域内 DeepFit 较好
5. 报告另一数据域 PointNorm-Net 较好

边界／反例：块开头是前句续文；不冒充完整五句段落。

### e06 · MV2MV

**位置：**§5.5.2，PDF p9。**粒度：**原段动作。[证据定位](../template-evidence.md#e06)。

1. 说明对抗损失旨在恢复高频细节
2. 引用表图报告移除后的模糊与指标变化
3. 解释缺少高质量监督
4. 说明加入后的细节能力
5. 说明判别器选择
6. 承认不同判别器的可能影响和后续方向

边界／反例：末尾的主观预期不视为实验证据。

### e07 · NeRF-Texture

**位置：**块分辨率消融，PDF p10。**粒度：**原段句序 S1—S5。[证据定位](../template-evidence.md#e07)。

1. 说明超参数值得检查
2. 引用块尺寸捕获结构与拼接的取舍
3. 报告采用分辨率的观察
4. 说明更高分辨率未明显改善但增加存储
5. 据此交代实际选择

边界／反例：不能推广为所有实验都应选这一分辨率。

### e09 · Imaginarium

**位置：**§4.4.1，PDF p9—10。**粒度：**组件与风险证据的实际组织。[证据定位](../template-evidence.md#e09)。

1. 提出微调作用问题
2. 说明目标是改善检索姿态且保持多样性
3. 相同提示的图示比较
4. 指向姿态结果
5. 提出检索、过拟合和多样性三方面检查
6. 过拟合段定义视觉与布局相似指标并解释结果

边界／反例：不能把姿态、检索和多样性压成一项效果。

### e10 · Text2VDM

**位置：**§4.2 User Study，PDF p6—7。**粒度：**原段跨页的五句功能。[证据定位](../template-evidence.md#e10)。

1. 研究目标
2. 表单中的几何质量和文本一致性问题
3. 参与者组成
4. 随机顺序选择偏好
5. 结果及表格指向

边界／反例：来源只说明实际随机顺序，不能补成双盲实验。

### e11 · SelfRefining

**位置：**Implementation，PDF p11。**粒度：**原段句序 S1—S6。[证据定位](../template-evidence.md#e11)。

1. 语言实现
2. 机器配置
3. 区分训练与测试
4. 训练耗时
5. 单形状测试耗时
6. 整类流水线耗时

### e12 · NeRF-Texture

**位置：**运行分析，PDF p11。**粒度：**相邻段动作。[证据定位](../template-evidence.md#e12)。

1. 先指出快速组件
2. 定位 KNN 与投影的额外成本
3. 解释工程加速
4. 给出实现并行条件
5. 与基线比较 FPS 并承认速度取舍

边界／反例：FPS 的完整比较结论有跨页续文；本记录不补写未定位的数值。


<!-- FIVE-YEAR-EXPANSION -->

## 五年扩充：AI／AI＋图形学填写模块

这些槽位是对已核对论证功能的可操作抽象，并非原文引用或固定句数。允许合并、拆分、删除不适用句。跨章表达变体见[表达库](../expressions.md)，原文定位见[扩充证据](../expansion/evidence.md)。

### X-E1 · 架构替换的受控比较

适用：需要明确比较控制，不能仅参数量相近就声称完全公平。

依据：E03-experiments。单篇实例抽象，尚未证明是跨论文惯例。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 研究问题 | We test whether [architecture choice] improves [task outcome]. |
| S2 | 控制 | We replace [component] while keeping [data, objective, and training settings] fixed. |
| S3 | 资源条件 | The compared models use [parameter/compute budgets], with [remaining difference] reported separately. |
| S4 | 结果 | Under this protocol, [method] obtains [metric] compared with [baseline value]. |
| S5 | 有限结论 | This comparison supports [bounded claim] in [tested setting]. |

### X-E2 · 质量与真实效率双证据

适用：加速结论必须带硬件、负载、基线；额外细节来自复现检查，不保证原文全部报告。

依据：E05-conclusion, E07-experiments, E08-conclusion。多篇对应功能；不是相同原句序或独立复现证明。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 测量条件 | We measure [latency/throughput/memory] on [hardware] with [batch, input size, precision, and implementation]. |
| S2 | 计时边界 | The measurement includes [stages] and excludes [stages, if any]. |
| S3 | 效率结果 | Relative to [baseline configuration], [method] changes [cost] from [a] to [b]. |
| S4 | 质量结果 | Under the same [evaluation protocol], [quality metric] changes from [c] to [d]. |
| S5 | 范围 | The gain is largest in [condition] and is reduced when [observed bottleneck]. |

### X-E3 · 机制型消融

适用：逐个对照回答设计问题；如果交互未经测试，不断言独立贡献。

依据：E08-experiments, E12-experiments, E13-experiments。多篇对应功能；不是相同原句序或独立复现证明。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 假设 | We examine whether [component] is responsible for [expected behavior]. |
| S2 | 干预 | We compare the full method with [removal/replacement], keeping [controls] fixed. |
| S3 | 现象 | Removing [component] changes [metric/visible behavior] by [result]. |
| S4 | 解释 | This result is consistent with [mechanistic explanation]. |
| S5 | 交互（已测试才用） | The joint variant [result], suggesting that [components] interact under [condition]. |

### X-E4 · 基准中的任务差异

适用：基准论文可以贡献规律，无须每个任务新SOTA。

依据：E09-experiments, E10-introduction。多篇对应功能；不是相同原句序或独立复现证明。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 任务定义 | For [task], the input is [input] and the target is [output]. |
| S2 | 对照维度 | We compare [single-source variants] and [combined variant] using [metric/protocol]. |
| S3 | 观察 | [Variant] performs best on [task/subset], whereas [other variant] is stronger on [other condition]. |
| S4 | 解释 | This pattern suggests that [information source] is useful when [task requirement]. |
| S5 | 边界 | The finding applies to [evaluated data and protocol], rather than all [broader tasks]. |

### X-E5 · 人类偏好与物理真实性

适用：用户研究，不把更多偏好票自动解释为物理参数准确。

依据：E11-experiments, E11-discussion。单篇实例抽象，尚未证明是跨论文惯例。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 评估目标 | Participants compare [criterion A] and [criterion B] separately. |
| S2 | 配对协议 | Each pair uses matched [viewpoints/initial conditions], with [randomization]. |
| S3 | 样本口径 | The study includes [participants] and [judgments], with repeated responses handled by [analysis]. |
| S4 | 结果 | [Proportion/estimate] favors [method] for [criterion]. |
| S5 | 解释边界 | This indicates a perceptual preference under the study protocol, since [physical quantity] is not directly measured. |

