# Method：可填写模板与原文依据

本章面向 AI 与 AI＋图形学论文，不要求研究对象是 CAD。下面的英文为**依据已核对论证功能抽象的填空模板**，不是原文引句，也不声称论文共有完全相同的句数。方括号填写真实研究内容；编号方便逐句规划，净稿去掉编号。句子可按实际信息合并或拆开。

每个段落都列出支持其功能的证据记录。原文具体写法与通用化后的填空表达是两层：前者可核对，后者是写作工具。当前语料集中于 AI＋图形学；迁移到一般 AI 时仅使用任务、缺口、机制、监督、评估等不依赖几何对象的功能，不将几何约束或图形学指标作为必选项。

## 如何选择
先选研究机制，再使用相应段落。每引入一个重要设计，说明它解决什么具体问题、为什么需要、与整体框架的关系、需要什么条件；顺序是先讲问题和直觉，再给形式化定义，最后描述算法实现，复杂方法可先用简单例子说明（见 M-DESIGN）。起草时同步维护符号表，规则见 [五问主线与分节写法](../../section-craft.md#八数学符号与术语统一)。通用总览适用于一般 AI；序列、表示、监督、优化和系统是可选分支。以下表达抽象到输入、信号、变量和输出，不把 CAD、网格或渲染当作所有研究的前提。详细技术公式由真实方法提供，不能从写作模板推导算法。

## 可直接填写的模板

#### M-DESIGN · 单个设计：问题 → 直觉 → 形式化 → 关系与条件

依据：写作原则抽象，不是样本统计。可在每个核心设计开头使用，句子可合并。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 具体问题 | Directly applying [existing operation] fails when [condition], because [reason]. |
| S2 | 直觉或简单例子 | Intuitively, [observation or toy example] suggests that [idea]. |
| S3 | 形式化 | We formalize this as [definition], given in Eq. [equation], where [symbols defined]. |
| S4 | 与框架的关系及条件 | This component supplies [output] to [next stage] and assumes [condition]. |

#### M-OV · 通用总览

归纳依据：[m01](../template-evidence.md#m01)、[m06](../template-evidence.md#m06)、[m07](../template-evidence.md#m07)、[m08](../template-evidence.md#m08)、[m10](../template-evidence.md#m10)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 输入和目标 | Given [input], our goal is to obtain [output] with [required property]. |
| S2 | 总体表示或框架 | Our approach uses [representation/framework] to [overall operation], as shown in Fig. [figure]. |
| S3 | 第一阶段 | [Stage A] produces [intermediate result] from [available information]. |
| S4 | 后续阶段 | [Stage B] uses this result to [next operation or objective]. |

### A. 序列预测／结构化输出

从 Drawing2CAD 的总览和损失动机抽象；CAD 命令是原例，不是必需输出。若依赖输出语法或执行器，按真实定义填写。

#### MA-P1 · 输入、编码与预测依赖

归纳依据：[m01](../template-evidence.md#m01)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 输入形式 | We represent [input] as [sequence or structured elements]. |
| S2 | 编码 | The encoder maps [encoded elements] to [latent representation]. |
| S3 | 预测 | [Decoder] predicts [output fields] from this representation. |
| S4 | 确有字段依赖时 | Predicted [field A] conditions [field B] to preserve [required correspondence]. |

#### MA-P2 · 输出与执行

归纳依据：[m01](../template-evidence.md#m01)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 输出组合 | We combine [predicted fields] into [complete output]. |
| S2 | 确有执行阶段时 | [Executor or postprocessor] converts this output into [final result]. |

#### MA-P3 · 任务特定损失的动机

归纳依据：[m02](../template-evidence.md#m02)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 已有目标 | The training objective includes [loss terms]. |
| S2 | 旧目标的假设 | The conventional [term] treats [condition] as [assumption]. |
| S3 | 任务差异 | In our task, [actual property] makes this assumption inappropriate for [case]. |
| S4 | 本文定义 | We therefore use [modified objective], defined in Eq. [equation], where [variable definitions]. |

### B. 表示／潜空间／结构建模

共同操作是说明结构、构造和学习关系。约束分支来自 DTGBrepGen；表示难点分支来自 MASH；不要把二者全部变成每篇必须包含的步骤。

#### MB-P1 · 对象与结构定义

归纳依据：[m03](../template-evidence.md#m03)、[m04](../template-evidence.md#m04)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 对象 | We represent [target] by [elements or variables]. |
| S2 | 关系 | [Relations] encode [task-relevant information]. |
| S3 | 确有约束时 | A valid representation satisfies [actual conditions]. |

#### MB-P2 · 构造选择

归纳依据：[m03](../template-evidence.md#m03)、[m04](../template-evidence.md#m04)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 设计目标 | The representation should [specific design requirement]. |
| S2 | 直接构造的问题 | Directly using [construction] leads to [supported difficulty]. |
| S3 | 本文构造 | We use [construction or parameterization] to address this issue. |
| S4 | 精确定义 | The resulting representation is defined by [variables/equation], with [definitions]. |

#### MB-P3 · 确有分解生成时

归纳依据：[m03](../template-evidence.md#m03)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 依赖 | We first generate [structure A] and then condition [structure B] on it. |
| S2 | 保证与剩余问题 | This construction satisfies [actually guaranteed conditions], while [remaining requirement] is handled by [actual procedure]. |

### C. 先验指导优化／神经表示学习

C1 对应 Text2VDM 的优化逻辑；C2 对应 Texture-GS 的欠约束与两阶段学习。它们是两条实际路径，不能把 MV2MV 的模型训练默认改成冻结先验。

#### MC1 · 先验指导优化

归纳依据：[m05](../template-evidence.md#m05)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 初始化 | We initialize [optimization variables] from [input or initial state]. |
| S2 | 目标来源 | [Model or prior] provides [guidance] for optimizing [variables]. |
| S3 | 关键修正 | To address [specific failure], we modify [signal or objective] using [mechanism]. |
| S4 | 输出；此功能在原例流程图中 | After optimization, [actual conversion] produces [final output]. |

#### MC2 · 欠约束驱动的分阶段学习

归纳依据：[m07](../template-evidence.md#m07)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 变量 | The model consists of [component A] and [component B]. |
| S2 | 困难 | Jointly learning them is under-constrained because [actual ambiguity]. |
| S3 | 第一阶段 | We first estimate [A] using [constraint or supervision]. |
| S4 | 第二阶段 | We then learn [B] with [objective and any actual approximation]. |

### D. 监督信号与训练框架

从两类学习论文共有的“可用信息—信号—预测网络”抽象；原文中的候选分布、稀疏标签或教师网络只在实际方法使用时出现。

#### MD-P1 · 监督设定与信号

归纳依据：[m09](../template-evidence.md#m09)、[m10](../template-evidence.md#m10)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 可用数据 | Training uses [available data and annotation conditions]. |
| S2 | 信号获取 | [Mechanism] obtains [training signal] from [information]. |
| S3 | 信号改进 | [Filtering/refinement operation] addresses [actual signal problem]. |

#### MD-P2 · 训练职责与目标

归纳依据：[m09](../template-evidence.md#m09)、[m10](../template-evidence.md#m10)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 网络职责 | The predictor maps [input] to [target]. |
| S2 | 信号与学习联系 | We train it using [objective based on the available signal]. |
| S3 | 有额外模块时 | [Auxiliary component] is used for [actual role] during [training stage]. |

### E. 多阶段处理／完整系统

NeRF-Texture 与 Imaginarium 都用中间表示串联操作，但步骤不同；用相同段落写法逐个说明实际存在的阶段，不规定系统必须有检索或物理优化。

#### ME-P · 每个阶段的接口段

归纳依据：[m08](../template-evidence.md#m08)、[m11](../template-evidence.md#m11)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 阶段输入 | This stage takes [intermediate input] produced by [preceding stage]. |
| S2 | 处理 | We apply [operation] to obtain [intermediate output]. |
| S3 | 接口 | The output supplies [information] for [next operation]. |

#### ME-TRAIN · 模型学习与联合处理

归纳依据：[m06](../template-evidence.md#m06)、[m08](../template-evidence.md#m08)、[m11](../template-evidence.md#m11)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 学习对象 | We train or optimize [actual variables/models] using [data and signals]. |
| S2 | 顺序或联合关系 | [Components] are [trained sequentially/jointly as actually implemented] to [purpose]. |
| S3 | 实现定义 | The objective is [actual equation], where [definitions]. |

## 附：证据与原文实例



### 序列 CAD：预备知识、总览和损失动机

证据等级：**单篇结构实例**。样本：[Drawing2CAD / m01](../template-evidence.md#m01)、[Drawing2CAD / m02](../template-evidence.md#m02)。

Drawing2CAD 的原文总览是九句；损失说明围绕软参数容差展开。旧版通用解码段中没有来源绑定的句槽已撤下。

### B-rep：定义与拓扑约束先行

证据等级：**单篇结构实例**。样本：[DTGBrepGen / m03](../template-evidence.md#m03)。

仅对应 DTGBrepGen，不能代替所有 B-rep 方法。保留中科大陈发来合作样本的准确作者归属。

### 形状表示：构造难点推动表示定义

证据等级：**单篇结构实例**。样本：[MASH / m04](../template-evidence.md#m04)。

MASH 的球谐不连续问题引出遮罩，属于该表示的实际推导顺序；从旧版 B-rep 泛化分支中独立出来。

### 扩散指导与多视图模型：保留两种实际流程

证据等级：**两个不同实例；不合并训练流程**。样本：[Text2VDM / m05](../template-evidence.md#m05)、[MV2MV / m06](../template-evidence.md#m06)。

Text2VDM 是变形优化，MV2MV 训练多视图模型并联合优化 3DGS。旧版“固定先验→仅优化场景”的统一模板不适合后者。

### 表示与渲染：从输入目标到表示与优化

证据等级：**多篇共有总览动作；顺序各自保留**。样本：[Texture-GS / m07](../template-evidence.md#m07)、[NeRF-Texture / m08](../template-evidence.md#m08)。

| 可归纳的共同动作 | 对应记录 |
|---|---|
| 给定输入并说明目标表示 | [m07](../template-evidence.md#m07)、[m08](../template-evidence.md#m08) |
| 解释表示、学习／优化及后续用途的联系 | [m07](../template-evidence.md#m07)、[m08](../template-evidence.md#m08) |

Texture-GS 解释欠约束并采用两阶段学习；NeRF-Texture 明确按表示—合成—优化展开。不能合并成固定的四个详细段。

### 监督学习：资源／候选信号与网络职责

证据等级：**多篇共有动作；机制不同**。样本：[PointNorm-Net / m09](../template-evidence.md#m09)、[SelfRefining / m10](../template-evidence.md#m10)。

| 可归纳的共同动作 | 对应记录 |
|---|---|
| 先交代学习信号或候选的来源 | [m09](../template-evidence.md#m09)、[m10](../template-evidence.md#m10) |
| 解释关键机制如何形成训练信号 | [m09](../template-evidence.md#m09)、[m10](../template-evidence.md#m10) |

前者通过分布和共识形成信号，后者通过两类数据和两网络细化。只有各自确有的步骤进入迁移稿。

### 系统：按阶段接口展开

证据等级：**单篇结构实例**。样本：[Imaginarium / m11](../template-evidence.md#m11)。

按 Imaginarium 的实际 §3.1—3.4 组织；不沿用原段“三阶段”与四小节之间的数字表述。

## 各样本实际顺序

### m01 · Drawing2CAD

**位置：**§3 与 §4.1 总览，PDF p3。**粒度：**预备知识＋总览原句功能；总览九句。[证据定位](../template-evidence.md#m01)。

1. 先定义 CAD 与 SVG 序列及操作范围
2. 总览段：输入配置和输出
3. 指向架构图
4. 矢量表示
5. 训练时嵌入与编码
6. 潜变量进入双解码器
7. 命令与参数各自生成
8. 命令引导参数
9. 合并并通过 CAD 内核执行
10. 指出训练目标改进

边界／反例：注意原文总览把损失放在最后，但详细方法中数据集也单设小节。

### m02 · Drawing2CAD

**位置：**§4.5 损失说明，PDF p5—6。**粒度：**公式前后论证动作。[证据定位](../template-evidence.md#m02)。

1. 先说明沿用命令与参数两项损失
2. 指出参数项的改动
3. 解释硬分类要求
4. 说明参数小变化的容忍性
5. 引出软目标
6. 公式之后解释序列、参数、类别与容差参数

边界／反例：不是通用六句模块模板；公式切断的块需联合阅读。

### m03 · DTGBrepGen

**位置：**§3.1—3.3，PDF p2—3。**粒度：**形式化及拓扑模块动作。[证据定位](../template-evidence.md#m03)。

1. 定义对象的拓扑与几何
2. 限定闭合模型、预处理和三条约束
3. 定义分布学习目标
4. 选择最小且适合生成的邻接关系
5. 说明哪些约束由表示满足
6. 安排边面与边顶点的先后生成

边界／反例：只证明本篇的先拓扑后几何组织；不推广为所有 B-rep 模型结构。

### m04 · MASH

**位置：**§3 表示，PDF p3。**粒度：**表示构建局部论证。[证据定位](../template-evidence.md#m04)。

1. 从锚点的可见区域定义球面距离
2. 提出紧凑参数化目标
3. 解释不连续妨碍球谐逼近
4. 引入遮罩
5. 定义参数组并指向图
6. 展开可参数化视锥

边界／反例：与 DTGBrepGen 的有效性约束出发点不同，两者不能合并成同一生成流程。

### m05 · Text2VDM

**位置：**§3 开头及 Fig.3，PDF p3。**粒度：**正文总览三句＋图中输出说明。[证据定位](../template-evidence.md#m05)。

1. VDM 初始化为稠密网格
2. 扩散指导 Sobolev 预条件变形
3. 词语义强化损失处理局部结构耦合
4. 流程图明确最终将位移烘焙为 VDM

边界／反例：输出烘焙来自流程图，不能伪称总览正文第四句。

### m06 · MV2MV

**位置：**§3.1 总览，PDF p3。**粒度：**原总览论证动作。[证据定位](../template-evidence.md#m06)。

1. 目标多视图翻译任务
2. 总览图
3. CAS 伪真值生成与双重监督
4. 潜在 3DGS 一致模块与去噪网络接口
5. 模型和 3DGS 联合优化

边界／反例：此模型包含训练生成模型；不能统一描述成只优化场景且先验全部冻结。

### m07 · Texture-GS

**位置：**§4.1，总览，PDF p5。**粒度：**原段句序 S1—S4。[证据定位](../template-evidence.md#m07)。

1. 给定多视图与几何外观分离目标
2. 定义 UV MLP 与可学习纹理两个组成
3. 指出联合学习欠约束
4. 因此先学习映射、再学习纹理与高效近似

边界／反例：这篇从欠约束解释两阶段学习；不遵循上一版先渲染再统一损失的四段结构。

### m08 · NeRF-Texture

**位置：**§3 开头，PDF p3。**粒度：**原段句序 S1—S5。[证据定位](../template-evidence.md#m08)。

1. 提出获取、建模、合成及应用任务
2. 指向总览图
3. 输入与基底／细节分解
4. 隐式块采样、合成更大纹理并应用
5. 按表示、合成、优化三个小节展开

### m09 · PointNorm-Net

**位置：**§3—4 概览，PDF p3。**粒度：**原章节技术展开。[证据定位](../template-evidence.md#m09)。

1. 列出候选初始化、过滤、主模态估计
2. 解释随机候选与平滑表面条件
3. 指出尖锐处违反单峰条件
4. 解释多样本共识过滤及主模态目标
5. 交代网络和辅助损失的位置

边界／反例：理论与失败条件共同驱动机制，不能向无理论工作的模板补入证明段。

### m10 · SelfRefining

**位置：**§III.A，PDF p4。**粒度：**总览动作。[证据定位](../template-evidence.md#m10)。

1. 定义两类训练集合
2. 以图引出三个模块
3. 主网络的预测职责
4. 辅助网络从稀疏标注产生训练信号
5. 细化模块组合两网络的预测

边界／反例：此篇没有 PointNorm-Net 的采样定理。共同处仅是先定义监督条件再介绍模块。

### m11 · Imaginarium

**位置：**§3 总览，PDF p4。**粒度：**总览按原小节指向展开。[证据定位](../template-evidence.md#m11)。

1. 系统总览并指图
2. 数据与 Flux 微调（§3.1）
3. 图像语义几何和场景图分析（§3.2）
4. 资产检索与姿态（§3.3）
5. 布局关系与物理优化（§3.4）

边界／反例：原段称三阶段却列到 §3.4；保存实际小节链，不继承阶段数字作为规范。


<!-- FIVE-YEAR-EXPANSION -->

## 五年扩充：AI／AI＋图形学填写模块

这些槽位是对已核对论证功能的可操作抽象，并非原文引用或固定句数。允许合并、拆分、删除不适用句。跨章表达变体见[表达库](../expressions.md)，原文定位见[扩充证据](../expansion/evidence.md)。

### X-M1 · 结构分解与理论算法

适用：不同于网络流水线；保证必须有已提供的定理与假设。

依据：E01-method, E02-method。多篇对应功能；不是相同原句序或独立复现证明。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 定义对象 | Let [symbol] denote [object] under [assumptions]. |
| S2 | 分解 | We express [quantity] as [tractable part] plus [remaining part]. |
| S3 | 精确部分 | The first term can be evaluated [analytically/exactly] because [property]. |
| S4 | 近似部分 | We approximate the remaining term using [algorithm and approximation order]. |
| S5 | 保证与定位（可选） | [Theorem reference] establishes [property] under [conditions], and [appendix] provides the proof. |
| S6 | 实践条件 | In implementation, [step/parameter choice] controls [tradeoff]. |

### X-M2 · 动机实验到可部署设计

适用：动机用的理想化操作不一定是最终实现。

依据：E05-method, E06-method, E08-experiments。多篇对应功能；不是相同原句序或独立复现证明。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 观察设定 | To examine [hypothesis], we first measure [quantity] under [controlled intervention]. |
| S2 | 观察结果 | The result indicates that [subset/property] contributes disproportionately to [effect]. |
| S3 | 理想方案局限 | Directly using this intervention would require [impractical operation]. |
| S4 | 可执行替代 | We instead implement [transformation], which preserves [desired effect] while allowing [supported operation]. |
| S5 | 必要检验 | We separately evaluate [approximation quality] and [execution cost]. |

### X-M3 · 数据构造与测量协议

适用：单篇采集实例抽象；详细QA/许可要求属于检查清单，不谎称原文每项都有。

依据：E10-method。单篇实例抽象，尚未证明是跨论文惯例。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 采集单位 | For each [unit], we acquire [measurements] using [equipment or source]. |
| S2 | 选择规则 | We select [positions/examples] according to [coverage criteria]. |
| S3 | 环境控制 | During acquisition, [conditions] are controlled to limit [confound]. |
| S4 | 对应关系 | The [modalities/labels] are aligned through [synchronization or association rule]. |
| S5 | 输出记录 | Each released sample contains [fields] and [relevant metadata]. |

### X-M4 · 异质数据到训练策略

适用：用于多任务预训练；不把PDE专用Fourier机制强加给一般AI。

依据：E04-method。单篇实例抽象，尚未证明是跨论文惯例。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 输入差异 | The training sources differ in [shape, sequence length, channels, or other actual axes]. |
| S2 | 统一接口 | We map them to [common interface] using [preprocessing]. |
| S3 | 训练困难 | A direct [training scheme] encounters [specific mismatch]. |
| S4 | 训练机制 | We use [objective/perturbation/sampling] to address this mismatch. |
| S5 | 适配方式 | For downstream [tasks], we [freeze/fine-tune/adapt] [components] using [available supervision]. |

