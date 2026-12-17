# 硬性文风规则：标点、括号、引用、相关工作叙述与连字符复合词

适用于本 Skill 起草或修改的所有正文，中英文稿件均适用。这些规则优先于本 Skill 其他文件中较宽松的文风建议，例如“分号密度只作提示”。用户在具体请求中给出的不同要求仍然优先。改写时不改变科学含义、数值、引用键和必要限定。

## 1. 正文不用冒号和分号

把冒号和分号改写成完整句子或用连接词组织。英文用 because、therefore、which、while、whereas、in particular、for example 等；中文用“因此”“而”“其中”“具体而言”“例如”等，或直接拆成两句。

| 原写法 | 改写 |
| --- | --- |
| Our method has two parts: an encoder and a planner. | Our method consists of an encoder and a planner. |
| A improves accuracy; B reduces latency. | A improves accuracy, whereas B reduces latency. |
| 本文的关键观察是：局部误差会沿层传播。 | 本文的关键观察是局部误差会沿层传播。 |
| 该方法速度快；但内存开销较大。 | 该方法速度快，但内存开销较大。 |

**必须保留的情况**：行间公式与行内数学（如比例 $1{:}2$、集合定义、映射 $f: X \to Y$）；代码、URL、时间与 LaTeX 标签（`fig:overview`）；被引文献的原标题；定理、定义等环境的标准格式；模板自动生成的图表前缀（如 `Figure 1:`）；编号列表或表格中确需的键值格式。本文标题含冒号时，指出并给出改法，由用户决定是否修改。

## 2. 引用分散到句子，模型引用紧跟其名称

- 每一句陈述已有工作、已知事实、数据集、指标或借用方法的句子，都带上支持它的引用。不要把整段的引用堆在段末，也不要让一句话挂一长串 `[1-8]`，应按每篇文献支持的具体内容拆开。
- 句中引用是正常写法。提到某个模型、方法或数据集时，引用直接放在它的名称后面，例如 “ResNet [12] introduces residual connections” 和 “built on CLIP [5] and BLIP [8]”。
- 陈述本文贡献、本文结果或推理过程的句子不需要引用。“最好每句都有”针对的是涉及已有工作和外部事实的句子，不能为凑数添加无关引用；缺少来源时标 `[CITE: 具体需要]`，不编造文献。

## 3. 正文不用括号，引用直接说

- 不用括号插入补充说明、举例或缩写以外的解释。把括号内容改成从句、同位语或单独一句。例如 “several baselines (e.g., A and B)” 改为 “several baselines, for example A and B,”。
- 需要指明出处时直接说出来源，例如 “As shown in [12], ...”、“As Smith et al. [12] demonstrate, ...”、“As reported by CLIP [5], ...”、“正如文献 [12] 所示，……”。作者名或方法名可以作句子主语。
- 作者-年份引用格式（natbib）中，`\citep` 会生成括号，改用 `\citet` 把引用写进句子，例如 “As Smith et al. (2020) show”；年份括号由引用格式自动生成，不算违规。
- **必须保留的情况**：数学表达与公式编号引用（如 Eq. (3)）；子图编号（如 Fig. 2(a)）；缩写首次定义的 “Full Name (ACR)” 形式，也可改写为 “ACR, short for Full Name,”；venue 模板强制的格式。

## 4. 相关工作要有叙述性，模型之间有衔接

- 每条研究线写成一段连贯的发展叙述，而不是“A [1] 提出了……。B [2] 提出了……。C [3] 提出了……。”式的罗列。
- 相邻模型之间写出衔接句，说明后者与前者的关系：继承了什么、为解决前者的什么局限而改动了什么、或在什么假设上采取了不同路线。常用衔接：To address [limitation of A], B [2] ...；Building on this idea, C [3] ...；In contrast to [line], D [4] ...；“为缓解 A 的……问题，B [2] ……”“沿着这一思路，C [3] 进一步……”“与上述方法不同，D [4] ……”。
- 段首用一句话交代这条研究线要解决的问题，段尾说明这条线目前推进到哪里、还有什么未解决。只在与本文最相关的一两条研究线点明与本文的关系。
- 相关工作中不使用列表或表格代替叙述；对比表格可以放在正文其他位置或附录。

## 5. 不用自创的连字符复合词

AI 稿常把几个词用连字符拼成新的修饰语，例如 `structure-aware`、`geometry-consistent`、`token-level-guided`、`physics-informed-adaptive`。这类词读者需要自行拆解，含义也不精确。改写成短语或从句，把关系说清楚。

| 原写法 | 改写 |
| --- | --- |
| a structure-aware encoder | an encoder that accounts for the input structure |
| a geometry-consistent loss | a loss that enforces geometric consistency |
| the uncertainty-guided sampling strategy | a sampling strategy guided by prediction uncertainty |
| 结构-语义-协同模块 | 同时利用结构信息与语义信息的模块 |

**可以保留的情况**：
- 领域通用的标准写法，如 `state-of-the-art`、`end-to-end`、`real-time`、`large-scale`、`fine-tuning`、`zero-shot`、`few-shot`、`self-supervised`、`pre-trained`、`multi-head`、`cross-attention`、`trade-off`、`ground-truth`、`encoder-decoder`、`real-world`。判断标准是该写法在目标领域的多篇论文中以同一形式出现，而不是本文第一次组合。
- 已有的专有名称，如 `GPT-4`、`BERT-base`、`Mask R-CNN`、`k-means`。
- 本文正式定义并全文统一使用的方法名或模块名。即便如此，也优先选择不需要连字符的名称。
- 英语语法要求的前置复合修饰，例如数字加单位 `a 3-layer network`。

## 6. 自查

起草或修改完成后运行 `scripts/check_prose_quality.py`。它会逐处标出正文中的冒号、分号、括号以及集中在段末或单句堆叠的引用，并列出不在常用标准词表中的连字符复合词，结合上下文判断是否属于上面的保留情况。相关工作的叙述性与衔接需要人工通读检查。
