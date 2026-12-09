# Abstract：可填写模板与原文依据

本章面向 AI 与 AI＋图形学论文，不要求研究对象是 CAD。下面的英文为**依据已核对论证功能抽象的填空模板**，不是原文引句，也不声称论文共有完全相同的句数。方括号填写真实研究内容；编号方便逐句规划，净稿去掉编号。句子可按实际信息合并或拆开。

每个段落都列出支持其功能的证据记录。原文具体写法与通用化后的填空表达是两层：前者可核对，后者是写作工具。当前语料集中于 AI＋图形学；迁移到一般 AI 时仅使用任务、缺口、机制、监督、评估等不依赖几何对象的功能，不将几何约束或图形学指标作为必选项。

## 如何选择
A 用于问题／瓶颈驱动；B 用于监督资源驱动；C 用于表示或方法本身就是主要新意。A/B 有多篇功能支持；C 以 MASH 的方法开篇为单篇参照。默认一个摘要段，不把表内各行写成独立段。无论哪种模板，摘要都应依次用一两句话回答五问：What（问题）、Why（现有认识的不足）、How（方法）、Finding（发现，不只是提升数字）、So what（新认识或意义），见 [五问主线](../../section-craft.md#一五问主线)。

## 可直接填写的模板

#### ABS-A · 问题—机制—证据

归纳依据：[a01](../template-evidence.md#a01)、[a02](../template-evidence.md#a02)、[a06](../template-evidence.md#a06)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 任务及已有能力 | [Task] aims to [goal] and supports [specific use]. |
| S2 | 具体缺口 | Despite progress in [existing capability], current approaches struggle with [failure] under [condition]. |
| S3 | 方法和核心洞察 | We introduce [method], which addresses this issue by [central idea]. |
| S4 | 机制解释；必要时按实际模块拆句 | Specifically, [component or operation] uses [information] to [effect linked to the gap]. |
| S5 | 真实评估及条件 | Experiments on [data/tasks] show [verified finding] compared with [baselines] under [protocol]. |

#### ABS-B · 监督条件—学习信号—评估

归纳依据：[a04](../template-evidence.md#a04)、[a05](../template-evidence.md#a05)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 现有学习设定 | Existing approaches to [task] typically rely on [supervision or training condition]. |
| S2 | 现实资源与代价 | Obtaining [required information] is [specific difficulty], limiting their use in [target setting]. |
| S3 | 本文设定 | We propose [method], which learns from [actually available data or signals]. |
| S4 | 学习机制 | The method [operation that produces or refines the signal] to train [predictor]. |
| S5 | 按资源条件报告结果 | Evaluation under [label budget/domain setting] demonstrates [verified result]. |

#### ABS-C · 表示／方法先行

归纳依据：[a03](../template-evidence.md#a03)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 直接定义贡献 | We introduce [name], a [representation or method] for [task]. |
| S2 | 核心构造与启发 | Motivated by [observed property], it represents [target] as [construction]. |
| S3 | 具体操作 | We use [mechanism] to [purpose supported by the construction]. |
| S4 | 学习或求解 | A [learning/optimization procedure] converts [input] into [output]. |
| S5 | 验证 | Experiments demonstrate [supported capability] across [evaluated tasks]. |

## 附：证据与原文实例



### 问题先行的摘要

证据等级：**多篇重复动作**。样本：[Drawing2CAD / a01](../template-evidence.md#a01)、[MV2MV / a02](../template-evidence.md#a02)、[Texture-GS / a06](../template-evidence.md#a06)。

| 可归纳的共同动作 | 对应记录 |
|---|---|
| 任务或已有能力→具体缺口 | [a01](../template-evidence.md#a01)、[a02](../template-evidence.md#a02)、[a06](../template-evidence.md#a06) |
| 方法与机制解释→评估 | [a01](../template-evidence.md#a01)、[a02](../template-evidence.md#a02)、[a06](../template-evidence.md#a06) |

共同的是信息功能；Drawing2CAD 把数据与实验合在一句，MV2MV 展开三个机制，Texture-GS 将三个组件写入一个长句。没有共同的固定句数。

### 监督资源入口

证据等级：**多篇重复动作**。样本：[PointNorm-Net / a04](../template-evidence.md#a04)、[SelfRefining / a05](../template-evidence.md#a05)。

| 可归纳的共同动作 | 对应记录 |
|---|---|
| 先说明监督设定和数据困难 | [a04](../template-evidence.md#a04)、[a05](../template-evidence.md#a05) |
| 框架与学习信号→与设定对应的评估 | [a04](../template-evidence.md#a04)、[a05](../template-evidence.md#a05) |

自监督与半监督条件不同。只迁移信号来源和评估范围的交代，不复制特定分布理论。

### 直接从新表示开篇

证据等级：**单篇完整实例**。样本：[MASH / a03](../template-evidence.md#a03)。

MASH 摘要直接介绍表示，并非先背景再缺口。现阶段仅保留该篇六句实例，不把它宣称为多篇确认的固定模板。

## 各样本实际顺序

### a01 · Drawing2CAD

**位置：**Abstract，PDF p1。**粒度：**原摘要句序 S1—S8。[证据定位](../template-evidence.md#a01)。

1. CAD 生成的应用背景
2. 现有多种输入的进展
3. 这些输入与工程图工作流程的差异
4. 明确尚未充分探索的二维矢量图到参数 CAD 任务
5. 将任务重述为序列到序列学习的洞察
6. 引出方法并在同一句列出三个技术组成
7. 数据集与实验验证
8. 代码和数据入口

边界／反例：原文数据与实验同句；不拆成强制两个段落。

### a02 · MV2MV

**位置：**Abstract，PDF p1—2。**粒度：**原摘要句序 S1—S8。[证据定位](../template-evidence.md#a02)。

1. 图像翻译任务
2. 单视图扩散方法的进展
3. 成对数据与视角一致性两个障碍
4. 提出统一框架
5. 自监督信号策略
6. 潜空间多视角一致模块
7. 联合优化策略
8. 多任务评估结果

### a06 · Texture-GS

**位置：**Abstract，PDF p1。**粒度：**原摘要句序 S1—S5。[证据定位](../template-evidence.md#a06)。

1. 3DGS 重建与渲染能力
2. 属性耦合妨碍编辑
3. 提出纹理分离表示
4. 一个长句解释映射模块三个组成
5. 数据、编辑与运行能力的评估

边界／反例：对应早期会议预印本，不替代最终版。

### a04 · PointNorm-Net

**位置：**Abstract，PDF p1。**粒度：**原摘要句序 S1—S5。[证据定位](../template-evidence.md#a04)。

1. 监督模型在真实数据上的域差距
2. 真实法向标注成本
3. 提出自监督框架
4. 三阶段分布估计及可嵌入其他框架的能力
5. 真实数据集上的泛化评估

### a05 · SelfRefining

**位置：**Abstract，PDF p1。**粒度：**原摘要句序 S1—S7。[证据定位](../template-evidence.md#a05)。

1. 形状分割任务
2. 数据驱动分割通常需要全标注
3. 面级人工标注成本
4. 明确少量全标注加稀疏涂鸦的框架
5. 辅助网络产生初始监督
6. 主网络预测逐渐改进监督
7. 相对半监督及监督方法的实验定位

### a03 · MASH

**位置：**Abstract，PDF p1。**粒度：**原摘要句序 S1—S6。[证据定位](../template-evidence.md#a03)。

1. 直接定义新表示 MASH
2. 解释多视角启发和局部表面表示
3. 球谐编码与空间遮罩
4. 可微拟合算法
5. 多种下游任务的实验结论
6. 资源入口

边界／反例：与问题先行摘要不同，开篇没有独立背景句和缺口句。


<!-- FIVE-YEAR-EXPANSION -->

## 五年扩充：AI／AI＋图形学填写模块

这些槽位是对已核对论证功能的可操作抽象，并非原文引用或固定句数。允许合并、拆分、删除不适用句。跨章表达变体见[表达库](../expressions.md)，原文定位见[扩充证据](../expansion/evidence.md)。

### X-A1 · 质量—成本双目标摘要

适用：有真实成本瓶颈且同时评估质量与成本；不预设一定全面占优。

依据：E05-introduction, E07-introduction, E08-introduction。多篇对应功能；不是相同原句序或独立复现证明。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 任务与成本 | [Task/model family] offers [capability], but its [measured cost] limits [use case]. |
| S2 | 已有解法缺口 | Existing [approaches] improve [axis A] while leaving [axis B] unresolved under [condition]. |
| S3 | 核心机制 | We introduce [method], which [specific transformation] by exploiting [observed property]. |
| S4 | 实现桥梁（可选） | To realize this benefit on [platform], [implementation] reduces [identified overhead]. |
| S5 | 受限结果 | On [benchmark and hardware], the method achieves [quality result] with [cost result] relative to [baseline]. |

### X-A2 · 资源—协议—发现摘要

适用：数据集或基准是实际贡献；不要求虚构新网络。

依据：E09-abstract, E10-introduction。多篇对应功能；不是相同原句序或独立复现证明。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 需求缺口 | Evaluating [capability] requires [coverage/protocol], which is missing from [existing resources]. |
| S2 | 资源定义 | We introduce [resource], containing [units/modalities] collected under [conditions]. |
| S3 | 任务覆盖 | The benchmark evaluates [task families] using [shared protocol]. |
| S4 | 核心发现 | Across [settings], the results reveal [specific contrast or dependency]. |
| S5 | 使用价值 | The resource supports studying [research question] within [coverage boundary]. |

### X-A3 · 结构洞察—算法摘要

适用：有可表述的结构或形式化结果；理论保证句是可选槽。

依据：E01-introduction, E02-introduction。多篇对应功能；不是相同原句序或独立复现证明。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 瓶颈 | [Existing procedure] incurs [cost/error] when [condition]. |
| S2 | 洞察 | We identify [structural property] that enables [reformulation]. |
| S3 | 算法 | The resulting [algorithm] computes [part A] and approximates [part B] using [rule]. |
| S4 | 保证（有证明才用） | Under [assumptions], we establish [precise property] for [defined object]. |
| S5 | 经验范围 | Experiments on [settings] show [result] at [budget]. |

