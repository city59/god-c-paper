# Discussion / Limitations：可填写模板与原文依据

本章面向 AI 与 AI＋图形学论文，不要求研究对象是 CAD。下面的英文为**依据已核对论证功能抽象的填空模板**，不是原文引句，也不声称论文共有完全相同的句数。方括号填写真实研究内容；编号方便逐句规划，净稿去掉编号。句子可按实际信息合并或拆开。

每个段落都列出支持其功能的证据记录。原文具体写法与通用化后的填空表达是两层：前者可核对，后者是写作工具。当前语料集中于 AI＋图形学；迁移到一般 AI 时仅使用任务、缺口、机制、监督、评估等不依赖几何对象的功能，不将几何约束或图形学指标作为必选项。

## 如何选择
Discussion 不是重复 Results，而要回答这些结果改变了我们对问题的什么认识。先按实际情况使用 D-INSIGHT、D-POSITION、D-MECH、D-IMPACT 提炼发现、定位、机制与意义，再用下列限制段落说明局限；检验标准是读者读完后比只读 Results 理解得更深一层。总体写法见 [五问主线与分节写法](../../section-craft.md#六discussion不是重复而是升华)。限制段落使用通用问题段；根据实际限制选信息条件、依赖模型或适用域。可放独立章节、实验末尾或结论后，不强制增加章节。

## 可直接填写的模板

#### D-INSIGHT · 提炼一般规律

依据：写作原则抽象，不是样本统计；D-POSITION、D-MECH、D-IMPACT 同。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 核心发现 | Taken together, our results indicate that [general pattern] under [conditions]. |
| S2 | 超出单个实验的含义 | Rather than [narrow reading], this points to [broader regularity supported by multiple results]. |

#### D-POSITION · 与已有认识的关系

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 支持、修正或挑战 | This finding [supports / refines / challenges] the view that [prior understanding] [citations]. |
| S2 | 具体差别 | In particular, [prior assumption] does not hold when [condition], as shown in [evidence]. |

#### D-MECH · 潜在机制

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 已验证部分 | [Controlled evidence] shows that [verified effect]. |
| S2 | 合理解释 | We hypothesize that [mechanism], which is consistent with [theory or observation] and could be confirmed by [test]. |

#### D-IMPACT · 具体意义

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 决策或设计启示 | For [practitioners or researchers working on X], this suggests [concrete decision or design choice]. |
| S2 | 值得做的后续问题 | A direct next question is whether [specific open question], which requires [evidence]. |

#### D-FAIL · 实际失败及原因

归纳依据：[d01](../template-evidence.md#d01)、[d02](../template-evidence.md#d02)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 条件 | The method struggles when [specific condition]. |
| S2 | 表现 | As shown in Fig. [reference], this leads to [observed failure]. |
| S3 | 原因 | [Established mechanism] explains this behavior. / We hypothesize that [unverified explanation]. |
| S4 | 影响 | This limits [specific capability] in [setting]. |

#### D-DEPEND · 依赖模型的限制

归纳依据：[d03](../template-evidence.md#d03)、[d04](../template-evidence.md#d04)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 依赖 | Our method relies on [upstream component]. |
| S2 | 传播 | When this component produces [error], the error affects [downstream output]. |
| S3 | 例子 | For example, [actual failure case]. |
| S4 | 方向 | Improving [relevant component or constraint] may help address this issue. |

#### D-SCOPE · 适用条件与下一步

归纳依据：[d05](../template-evidence.md#d05)、[d06](../template-evidence.md#d06)。

| 句槽 | 这一句写什么 | 可填写句式 |
|---|---|---|
| S1 | 边界 | The current formulation assumes [actual condition] and does not explicitly handle [uncovered case]. |
| S2 | 后续 | An extension could use [plausible information or mechanism] to address [this limitation]. |

## 附：证据与原文实例



### 按实际失败问题组织

证据等级：**多篇重复动作**。样本：[Drawing2CAD / d01](../template-evidence.md#d01)、[NeRF-Texture / d02](../template-evidence.md#d02)。

| 可归纳的共同动作 | 对应记录 |
|---|---|
| 用明确场景／阶段界定限制 | [d01](../template-evidence.md#d01)、[d02](../template-evidence.md#d02) |
| 解释表现与机制或信息条件的关系 | [d01](../template-evidence.md#d01)、[d02](../template-evidence.md#d02) |

Drawing2CAD 按参数、视图与信息缺失分；NeRF-Texture 按捕获和合成分。没有固定局限条数。

### 依赖模型的错误传播

证据等级：**多篇重复动作**。样本：[MV2MV / d03](../template-evidence.md#d03)、[Text2VDM / d04](../template-evidence.md#d04)。

| 可归纳的共同动作 | 对应记录 |
|---|---|
| 指出基础模型或翻译器的限制 | [d03](../template-evidence.md#d03)、[d04](../template-evidence.md#d04) |
| 说明它如何影响目标结果 | [d03](../template-evidence.md#d03)、[d04](../template-evidence.md#d04) |
| 提出相关改进方向 | [d03](../template-evidence.md#d03)、[d04](../template-evidence.md#d04) |

方向仍是展望，不是已实现能力。

### 适用域与数据条件

证据等级：**多篇重复动作**。样本：[SelfRefining / d05](../template-evidence.md#d05)、[PointNorm-Net / d06](../template-evidence.md#d06)。

| 可归纳的共同动作 | 对应记录 |
|---|---|
| 说明未覆盖的几何／数据条件 | [d05](../template-evidence.md#d05)、[d06](../template-evidence.md#d06) |
| 给出对应后续方向 | [d05](../template-evidence.md#d05)、[d06](../template-evidence.md#d06) |

Self Refining 的跨类别限制不能转写成 PointNorm-Net 的限制。

### 系统限制实例

证据等级：**单篇结构实例**。样本：[Imaginarium / d07](../template-evidence.md#d07)。

保留复杂场景一致性和遮挡姿态两类问题。与普通单模型论文合并的依据不足。

## 各样本实际顺序

### d01 · Drawing2CAD

**位置：**§6，PDF p8。**粒度：**按实际问题分类的限制结构。[证据定位](../template-evidence.md#d01)。

1. 用失败图引出限制
2. 参数容差导致尺寸偏差并提出改进
3. 不同视图的信息取舍
4. 多视图冲突
5. 所有视图均不可见的结构无法恢复

### d02 · NeRF-Texture

**位置：**§5，PDF p11—12。**粒度：**实际分类及其因果解释。[证据定位](../template-evidence.md#d02)。

1. 按捕获与合成阶段区分挑战
2. 捕获：基底范围太小，难以采集块
3. 捕获：复杂拓扑造成基底近似问题
4. 合成：局部贪心匹配破坏结构
5. 合成：缺乏语义约束导致内容错配

边界／反例：不是统一“局限三点”；保留任务阶段分类。

### d03 · MV2MV

**位置：**Limitations，PDF p10。**粒度：**段落动作，末句有跨页续文。[证据定位](../template-evidence.md#d03)。

1. 说明继承单视图翻译器的限制
2. 用错误编辑案例说明影响
3. 解释一次编辑及大视角变化下的不一致
4. 将原因归到二维翻译器
5. 提出更好翻译器或三维约束的方向

### d04 · Text2VDM

**位置：**Limitations，PDF p8。**粒度：**实际段落动作。[证据定位](../template-evidence.md#d04)。

1. SDS 的多视图不一致
2. 提出视角一致模型方向
3. 基础图像模型错误影响三维结果
4. 由可复用笔刷提出模块化生成展望

边界／反例：与 J04 重复出现“依赖模型的限制向下传播”，并非同一句式。

### d05 · SelfRefining

**位置：**§V，PDF p11。**粒度：**原段句序 S1—S5。[证据定位](../template-evidence.md#d05)。

1. 声明限制
2. 手工描述符要求流形输入
3. 拟扩展非流形
4. 训练与测试类别需一致
5. 拟研究跨类别泛化

### d06 · PointNorm-Net

**位置：**§7 末段，PDF p15。**粒度：**实际段落动作；块末有续文。[证据定位](../template-evidence.md#d06)。

1. 未明确处理薄结构与非均匀采样
2. 提出利用点密度的方向
3. 更广泛的自监督研究方向

### d07 · Imaginarium

**位置：**Limitations，PDF p12。**粒度：**单篇系统限制结构。[证据定位](../template-evidence.md#d07)。

1. 复杂场景多对象一致性
2. 遮挡导致姿态歧义
3. 指向失败附录
4. 视觉模型与多视图方向
5. 数据生成和编辑能力展望


<!-- FIVE-YEAR-EXPANSION -->

## 五年扩充：AI／AI＋图形学填写模块

这些槽位是对已核对论证功能的可操作抽象，并非原文引用或固定句数。允许合并、拆分、删除不适用句。跨章表达变体见[表达库](../expressions.md)，原文定位见[扩充证据](../expansion/evidence.md)。

### X-D1 · 现象—假说—未证实机制

适用：适用于解释性文字；已有严格验证时可升级，但须给证据。

依据：E03-experiments, E11-discussion, E12-experiments。多篇对应功能；不是相同原句序或独立复现证明。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 具体观察 | We observe [unexpected or conditional behavior] in [figure/table]. |
| S2 | 可能机制 | One possible explanation is [mechanism]. |
| S3 | 依据 | This explanation is consistent with [additional observation or cited finding]. |
| S4 | 未排除因素 | However, the current experiment does not isolate [alternative factor]. |
| S5 | 后续验证（可选） | A targeted test of [variable] could distinguish these explanations. |

### X-D2 · 表示／数据覆盖的边界

适用：局限须连接真实失败或范围，不写所有论文通用空话。

依据：E13-discussion, E12-discussion。多篇对应功能；不是相同原句序或独立复现证明。

| 句槽 | 功能 | 可填写英文 |
|---|---|---|
| S1 | 依赖 | The method relies on [representation, annotation, or initialization]. |
| S2 | 失败条件 | When [condition violates this dependency], it can produce [observed failure]. |
| S3 | 机制联系 | This is related to [missing constraint or coverage limitation]. |
| S4 | 当前范围 | Our current evidence is limited to [tested domain]. |
| S5 | 扩展方向（可选） | Addressing [specific missing capability] is a direction for extending this scope. |

