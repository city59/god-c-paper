# 章节模板—原文证据对照

本轮从现有 22 篇中选择 10 篇作定位复核，共 58 条记录。7 篇为刘利刚署名合作文章，另有高林合作的 NeRF-Texture、清华张松海合作的 Texture-GS，以及中科大陈发来合作的 DTGBrepGen。共同署名不等于同一执笔者，也不据此声称某位教师有固定句式。

记录基于实际下载版本。PDF 页码从文件第 1 页开始；`pN-bM` 为本次 PyMuPDF 文本块定位，带边框与哈希，**不是段落或句子编号**。双栏可能出现块顺序交错、跨页、多个段合块，因此分析中的顺序由阅读恢复，不根据 b 编号排序。本轮另检查了 C04/J04/C06/J10 的 PDF 第 2 页版面。

原句序条目是人工核对的功能释义，不保存整段原文或通用英文仿写。其他记录只覆盖标明的章节或片段，不冒称所有全文逐句标注。全部原 PDF、全文和文本块留在研究目录；skill 只携带释义、位置和来源。

<a id="a01"></a>

## a01 · Drawing2CAD · abstract

发表：ACM MM 2025。版本：arXiv v5，含 ACM MM 2025 发表信息。

位置：Abstract，PDF p1。粒度：原摘要句序 S1—S8。

[公开 PDF](https://arxiv.org/pdf/2508.18733) · [发表来源](https://doi.org/10.1145/3746027.3755782)

证据块：C04-p1-b60、C04-p1-b57。

1. CAD 生成的应用背景
2. 现有多种输入的进展
3. 这些输入与工程图工作流程的差异
4. 明确尚未充分探索的二维矢量图到参数 CAD 任务
5. 将任务重述为序列到序列学习的洞察
6. 引出方法并在同一句列出三个技术组成
7. 数据集与实验验证
8. 代码和数据入口

边界／反例：原文数据与实验同句；不拆成强制两个段落。

<a id="a02"></a>

## a02 · MV2MV · abstract

发表：TOG 2024。版本：作者项目公开 TOG 稿；卷期 DOI 含占位值，以出版元数据为准。

位置：Abstract，PDF p1—2。粒度：原摘要句序 S1—S8。

[公开 PDF](https://youchengcai.github.io/MV2MV/paper/mv2mv_finally.pdf) · [发表来源](https://youchengcai.github.io/MV2MV/)

证据块：J04-p1-b10、J04-p2-b2。

1. 图像翻译任务
2. 单视图扩散方法的进展
3. 成对数据与视角一致性两个障碍
4. 提出统一框架
5. 自监督信号策略
6. 潜空间多视角一致模块
7. 联合优化策略
8. 多任务评估结果

<a id="a03"></a>

## a03 · MASH · abstract

发表：SIGGRAPH Conference Papers 2025。版本：arXiv v3，含 SIGGRAPH Conference Papers 2025 发表信息。

位置：Abstract，PDF p1。粒度：原摘要句序 S1—S6。

[公开 PDF](https://arxiv.org/pdf/2504.09149) · [发表来源](https://doi.org/10.1145/3721238.3730610)

证据块：C06-p1-b4、C06-p1-b5。

1. 直接定义新表示 MASH
2. 解释多视角启发和局部表面表示
3. 球谐编码与空间遮罩
4. 可微拟合算法
5. 多种下游任务的实验结论
6. 资源入口

边界／反例：与问题先行摘要不同，开篇没有独立背景句和缺口句。

<a id="a04"></a>

## a04 · PointNorm-Net · abstract

发表：TPAMI 2025。版本：作者公开稿 arXiv 2304.04884v2（2025-04）；不能用 v1 的年份代替期刊年份。

位置：Abstract，PDF p1。粒度：原摘要句序 S1—S5。

[公开 PDF](https://arxiv.org/pdf/2304.04884) · [发表来源](https://github.com/MinghuiNie/PointNorm-Net)

证据块：J08-p1-b6。

1. 监督模型在真实数据上的域差距
2. 真实法向标注成本
3. 提出自监督框架
4. 三阶段分布估计及可嵌入其他框架的能力
5. 真实数据集上的泛化评估

<a id="a05"></a>

## a05 · SelfRefining · abstract

发表：TIP 2024。版本：IEEE accepted author version。

位置：Abstract，PDF p1。粒度：原摘要句序 S1—S7。

[公开 PDF](https://nia.nbt.edu.cn/PDF/43_Semi-supervised_3D_Shape_Segmentation_via_Self_Refining.pdf) · [发表来源](https://doi.org/10.1109/TIP.2024.3374200)

证据块：J09-p1-b8。

1. 形状分割任务
2. 数据驱动分割通常需要全标注
3. 面级人工标注成本
4. 明确少量全标注加稀疏涂鸦的框架
5. 辅助网络产生初始监督
6. 主网络预测逐渐改进监督
7. 相对半监督及监督方法的实验定位

<a id="a06"></a>

## a06 · Texture-GS · abstract

发表：ECCV 2024。版本：arXiv v1（2024-03），非最终 ECCV 排版版。

位置：Abstract，PDF p1。粒度：原摘要句序 S1—S5。

[公开 PDF](https://arxiv.org/pdf/2403.10050) · [发表来源](https://yukunlai.github.io/)

证据块：C09-p1-b8。

1. 3DGS 重建与渲染能力
2. 属性耦合妨碍编辑
3. 提出纹理分离表示
4. 一个长句解释映射模块三个组成
5. 数据、编辑与运行能力的评估

边界／反例：对应早期会议预印本，不替代最终版。

<a id="i01"></a>

## i01 · Drawing2CAD · introduction

发表：ACM MM 2025。版本：arXiv v5，含 ACM MM 2025 发表信息。

位置：§1，PDF p2；版面复核。粒度：原章节顺序；六个正文段＋贡献块。

[公开 PDF](https://arxiv.org/pdf/2508.18733) · [发表来源](https://doi.org/10.1145/3746027.3755782)

证据块：C04-p2-b4、C04-p2-b6、C04-p2-b9、C04-p2-b10、C04-p2-b3、C04-p2-b5、C04-p2-b7、C04-p2-b11。

1. 工程流程、参数化价值、人工转换成本、任务边界
2. 已有输入路径与工程图流程差异
3. 栅格缺陷、SVG 机会、三个具体挑战
4. 序列到序列方案及三个组成
5. 另段说明流程匹配、精确表示和视图配置的优势
6. 另段说明数据和实验
7. 贡献引导及四项贡献

边界／反例：p2-b10 与 p2-b3 是同段跨栏。没有为了五段而合并优势和数据段。

<a id="i02"></a>

## i02 · Text2VDM · introduction

发表：ICCV 2025。版本：CVF 录用版。

位置：§1，PDF p1—2；工作流程后的关键段。粒度：已核对的引言后半段顺序。

[公开 PDF](https://openaccess.thecvf.com/content/ICCV2025/papers/Meng_Text2VDM_Text_to_Vector_Displacement_Maps_for_Expressive_and_Interactive_ICCV_2025_paper.pdf) · [发表来源](https://openaccess.thecvf.com/content/ICCV2025/html/Meng_Text2VDM_Text_to_Vector_Displacement_Maps_for_Expressive_and_Interactive_ICCV_2025_paper.html)

证据块：C07-p2-b4、C07-p2-b8、C07-p2-b9、C07-p2-b10、C07-p2-b6。

1. 列出现有图像和三维生成用于 VDM 的三个障碍
2. 先给出三维变形、初始化、平滑和区域控制的方案
3. 随后专段诊断语义耦合并提出词语义强化
4. 实验与软件集成能力
5. 贡献列表

边界／反例：这是工作流程与技术瓶颈的混合实例；不能强改为必须先诊断、后提出完整方案。

<a id="i03"></a>

## i03 · MV2MV · introduction

发表：TOG 2024。版本：作者项目公开 TOG 稿；卷期 DOI 含占位值，以出版元数据为准。

位置：§1，PDF p2；版面复核。粒度：原章节顺序；五个正文段及中间贡献块。

[公开 PDF](https://youchengcai.github.io/MV2MV/paper/mv2mv_finally.pdf) · [发表来源](https://youchengcai.github.io/MV2MV/)

证据块：J04-p2-b10、J04-p2-b12、J04-p2-b15、J04-p2-b3、J04-p2-b8、J04-p2-b11、J04-p2-b13。

1. 图像翻译范围与逐视图一致性问题
2. NeRF 间接翻译路线及限制
3. 扩散模型机会、提出问题、两个挑战
4. CAS、一致模块、联合优化依次对应挑战
5. 两项贡献
6. 贡献之后再概括多任务实验

边界／反例：实验预告在贡献块之后；上一版统一将贡献放末尾不符合这一稿。

<a id="i04"></a>

## i04 · MASH · introduction

发表：SIGGRAPH Conference Papers 2025。版本：arXiv v3，含 SIGGRAPH Conference Papers 2025 发表信息。

位置：§1，PDF p1—2；p2 版面复核。粒度：原章节论证顺序。

[公开 PDF](https://arxiv.org/pdf/2504.09149) · [发表来源](https://doi.org/10.1145/3721238.3730610)

证据块：C06-p1-b14、C06-p2-b2、C06-p2-b8、C06-p2-b10、C06-p2-b11、C06-p2-b3、C06-p2-b5、C06-p2-b6。

1. 现有表示与 SDF 的信息效率不足
2. 多视角观察提高每个锚点的信息量
3. 引入 MASH，解释参数化和局部边界难点及设计
4. 表示特性与可微优化
5. 从表示特性推导重建、生成和编辑用途
6. 三项贡献
7. 最后补实验概括

边界／反例：p2-b8 合并了两个物理段；证据块不是段落编号。不能将此样本套进 B-rep 拓扑生成步骤。

<a id="i05"></a>

## i05 · DTGBrepGen · introduction

发表：CVPR 2025。版本：CVF 录用版。

位置：§1，PDF p1—2。粒度：章节主要论证链。

[公开 PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Li_DTGBrepGen_A_Novel_B-rep_Generative_Model_through_Decoupling_Topology_and_CVPR_2025_paper.pdf) · [发表来源](https://openaccess.thecvf.com/content/CVPR2025/html/Li_DTGBrepGen_A_Novel_B-rep_Generative_Model_through_Decoupling_Topology_and_CVPR_2025_paper.html)

证据块：C03-p1-b11、C03-p1-b8、C03-p1-b14、C03-p2-b3。

1. 定义 B-rep 组成及价值
2. 回顾间接序列与直接生成路线，定位拓扑问题
3. 提出先拓扑后几何的方法，同时解释约束与 B-spline 选择
4. 贡献列表

边界／反例：来源为中科大陈发来合作工作，非刘利刚署名。此例比五段模板更紧凑。

<a id="i06"></a>

## i06 · PointNorm-Net · introduction

发表：TPAMI 2025。版本：作者公开稿 arXiv 2304.04884v2（2025-04）；不能用 v1 的年份代替期刊年份。

位置：§1，PDF p1—2。粒度：已核对的正文链，不包含完整贡献列表。

[公开 PDF](https://arxiv.org/pdf/2304.04884) · [发表来源](https://github.com/MinghuiNie/PointNorm-Net)

证据块：J08-p1-b11、J08-p1-b10、J08-p1-b15、J08-p1-b17、J08-p2-b6、J08-p2-b7。

1. 法向任务、监督进展与真实数据域差距
2. 标注难度与传统方法取舍
3. 提出框架和采样性质，解释单峰与多峰情形
4. 预测网络、三阶段估计、训练信号与前向推断
5. 真实与合成数据表现及去噪扩展

边界／反例：理论洞察是该篇核心，不能要求所有半监督论文插入理论命题。

<a id="i07"></a>

## i07 · SelfRefining · introduction

发表：TIP 2024。版本：IEEE accepted author version。

位置：§1，PDF p1—2。粒度：主要正文与贡献顺序。

[公开 PDF](https://nia.nbt.edu.cn/PDF/43_Semi-supervised_3D_Shape_Segmentation_via_Self_Refining.pdf) · [发表来源](https://doi.org/10.1109/TIP.2024.3374200)

证据块：J09-p1-b12、J09-p1-b14、J09-p1-b11、J09-p1-b13、J09-p1-b18、J09-p1-b22、J09-p2-b7、J09-p2-b10、J09-p2-b12。

1. 任务与下游用途
2. 传统处理及深度方法进展
3. 全标注需求造成成本
4. 明确两类训练集合
5. 介绍辅助、主网络和细化框架
6. 贡献与章节导航

边界／反例：与 PointNorm-Net 共享监督成本入口，但没有其采样定理与多峰分布叙事。

<a id="i08"></a>

## i08 · Imaginarium · introduction

发表：TOG 2025。版本：TOG 作者稿 arXiv v1，含正式 DOI，文章号空缺。

位置：§1，PDF p2—3；p2 版面复核。粒度：单篇系统引言结构。

[公开 PDF](https://arxiv.org/pdf/2510.15564) · [发表来源](https://github.com/HiHiAllen/Imaginarium)

证据块：J10-p2-b9、J10-p2-b11、J10-p2-b15、J10-p2-b2、J10-p2-b3、J10-p2-b7、J10-p2-b10、J10-p2-b12、J10-p3-b2。

1. 场景布局目标
2. 传统规则路线的人工代价
3. 深度生成的数据限制及语言模型空间限制
4. 资产库限制与新数据
5. 视觉基础模型带来的方案机会
6. 完整处理流水线
7. 能力优势与结果
8. 贡献

边界／反例：只有此篇完成本轮系统主线复核；保留单篇案例，不声称多篇系统论文共同模板。

<a id="i09"></a>

## i09 · Drawing2CAD · introduction

发表：ACM MM 2025。版本：arXiv v5，含 ACM MM 2025 发表信息。

位置：§1 首段，PDF p2。粒度：原段句序 S1—S6。

[公开 PDF](https://arxiv.org/pdf/2508.18733) · [发表来源](https://doi.org/10.1145/3746027.3755782)

证据块：C04-p2-b4。

1. CAD 应用定位
2. 参数化表示的迭代价值
3. 工程图作为工业输入
4. 二维到三维建模步骤
5. 人工成本
6. 本文的 SVG 到参数 CAD 任务

<a id="i10"></a>

## i10 · Text2VDM · introduction

发表：ICCV 2025。版本：CVF 录用版。

位置：§1 语义耦合段，PDF p2。粒度：原段句序 S1—S5。

[公开 PDF](https://openaccess.thecvf.com/content/ICCV2025/papers/Meng_Text2VDM_Text_to_Vector_Displacement_Maps_for_Expressive_and_Interactive_ICCV_2025_paper.pdf) · [发表来源](https://openaccess.thecvf.com/content/ICCV2025/html/Meng_Text2VDM_Text_to_Vector_Displacement_Maps_for_Expressive_and_Interactive_ICCV_2025_paper.html)

证据块：C07-p2-b9。

1. 观察 SDS 对局部结构的语义耦合
2. 举出部件与整物体混淆例子
3. 负提示这一直接方案及实验中的不足
4. 改为强化部件词语义
5. 解释目标分布与梯度方面的作用

边界／反例：原段第三句同时包含直接方案和失败；不拆成假定的两句。

<a id="r01"></a>

## r01 · Drawing2CAD · related-work

发表：ACM MM 2025。版本：arXiv v5，含 ACM MM 2025 发表信息。

位置：§2，PDF p3。粒度：原小节顺序及各段动作。

[公开 PDF](https://arxiv.org/pdf/2508.18733) · [发表来源](https://doi.org/10.1145/3746027.3755782)

证据块：C04-p3-b7、C04-p3-b11、C04-p3-b16、C04-p3-b4。

1. 参数 CAD 序列：方法演进、输入形态、逆向工程与设计输入差异
2. 草图 CAD：传统到图像学习路线、栅格局限、SVG 机会
3. 矢量图：格式和代表工作、后续生成、CAD 应用未覆盖

边界／反例：说明这篇如何选三个主题，不要求所有 CAD 论文使用同样三个标题。

<a id="r02"></a>

## r02 · MASH · related-work

发表：SIGGRAPH Conference Papers 2025。版本：arXiv v3，含 SIGGRAPH Conference Papers 2025 发表信息。

位置：§2，PDF p2—3。粒度：原主题段顺序。

[公开 PDF](https://arxiv.org/pdf/2504.09149) · [发表来源](https://doi.org/10.1145/3721238.3730610)

证据块：C06-p2-b9、C06-p2-b12、C06-p3-b2、C06-p3-b3、C06-p3-b7。

1. 显式表示各自的能力与代价
2. 隐式和参数化表示的取舍
3. 说明 MASH 如何结合其特性
4. 单独比较最接近的 ARO-Net
5. 三维生成按二维先验和直接学习表示组织，并定位本文

边界／反例：最接近工作可以单列短段，并不需要每段末尾都重复本文优势。

<a id="r03"></a>

## r03 · MV2MV · related-work

发表：TOG 2024。版本：作者项目公开 TOG 稿；卷期 DOI 含占位值，以出版元数据为准。

位置：§2.2，PDF p3。粒度：小节内论证动作。

[公开 PDF](https://youchengcai.github.io/MV2MV/paper/mv2mv_finally.pdf) · [发表来源](https://youchengcai.github.io/MV2MV/)

证据块：J04-p3-b9、J04-p3-b12、J04-p3-b3。

1. 从单视图无法直接扩展引出 NeRF 路线
2. 恢复任务代表方法及从专用到通用的发展
3. 编辑路线及最接近 GenN2N，最后明确编辑对象域差异

边界／反例：不是按模型年份单轴列清单。

<a id="r04"></a>

## r04 · PointNorm-Net · related-work

发表：TPAMI 2025。版本：作者公开稿 arXiv 2304.04884v2（2025-04）；不能用 v1 的年份代替期刊年份。

位置：§2，PDF p2—3。粒度：主题组织与比较动作。

[公开 PDF](https://arxiv.org/pdf/2304.04884) · [发表来源](https://github.com/MinghuiNie/PointNorm-Net)

证据块：J08-p2-b9、J08-p2-b12、J08-p3-b8、J08-p3-b10、J08-p3-b12。

1. 传统优化方法及鲁棒性效率取舍
2. 深度方法的预测形式、进展及域差距
3. 半监督与自监督信号来源，明确本文使用多候选分布而非单伪标签
4. 去噪相关信号与法向估计任务的差异

<a id="r05"></a>

## r05 · NeRF-Texture · related-work

发表：TPAMI 2024。版本：TPAMI accepted author version，arXiv 2412.10004v1。

位置：§2，PDF p2—3。粒度：主题内动作；非逐句模板。

[公开 PDF](https://arxiv.org/pdf/2412.10004) · [发表来源](https://doi.org/10.1109/TPAMI.2024.3382198)

证据块：J07-p2-b7、J07-p2-b13、J07-p3-b38、J07-p3-b42。

1. 神经场及纹理表示相关能力
2. 比较最接近纹理方法的参数化、几何及采集假设
3. 传统纹理合成按像素、块、优化演进
4. 神经纹理合成路线

边界／反例：不从这些篇目推出所有 Related Work 都有五句。

<a id="m01"></a>

## m01 · Drawing2CAD · method

发表：ACM MM 2025。版本：arXiv v5，含 ACM MM 2025 发表信息。

位置：§3 与 §4.1 总览，PDF p3。粒度：预备知识＋总览原句功能；总览九句。

[公开 PDF](https://arxiv.org/pdf/2508.18733) · [发表来源](https://doi.org/10.1145/3746027.3755782)

证据块：C04-p3-b9、C04-p3-b13。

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

<a id="m02"></a>

## m02 · Drawing2CAD · method

发表：ACM MM 2025。版本：arXiv v5，含 ACM MM 2025 发表信息。

位置：§4.5 损失说明，PDF p5—6。粒度：公式前后论证动作。

[公开 PDF](https://arxiv.org/pdf/2508.18733) · [发表来源](https://doi.org/10.1145/3746027.3755782)

证据块：C04-p5-b55、C04-p6-b13、C04-p6-b16。

1. 先说明沿用命令与参数两项损失
2. 指出参数项的改动
3. 解释硬分类要求
4. 说明参数小变化的容忍性
5. 引出软目标
6. 公式之后解释序列、参数、类别与容差参数

边界／反例：不是通用六句模块模板；公式切断的块需联合阅读。

<a id="m03"></a>

## m03 · DTGBrepGen · method

发表：CVPR 2025。版本：CVF 录用版。

位置：§3.1—3.3，PDF p2—3。粒度：形式化及拓扑模块动作。

[公开 PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Li_DTGBrepGen_A_Novel_B-rep_Generative_Model_through_Decoupling_Topology_and_CVPR_2025_paper.pdf) · [发表来源](https://openaccess.thecvf.com/content/CVPR2025/html/Li_DTGBrepGen_A_Novel_B-rep_Generative_Model_through_Decoupling_Topology_and_CVPR_2025_paper.html)

证据块：C03-p2-b15、C03-p3-b23、C03-p3-b24、C03-p3-b21、C03-p3-b28。

1. 定义对象的拓扑与几何
2. 限定闭合模型、预处理和三条约束
3. 定义分布学习目标
4. 选择最小且适合生成的邻接关系
5. 说明哪些约束由表示满足
6. 安排边面与边顶点的先后生成

边界／反例：只证明本篇的先拓扑后几何组织；不推广为所有 B-rep 模型结构。

<a id="m04"></a>

## m04 · MASH · method

发表：SIGGRAPH Conference Papers 2025。版本：arXiv v3，含 SIGGRAPH Conference Papers 2025 发表信息。

位置：§3 表示，PDF p3。粒度：表示构建局部论证。

[公开 PDF](https://arxiv.org/pdf/2504.09149) · [发表来源](https://doi.org/10.1145/3721238.3730610)

证据块：C06-p3-b27、C06-p3-b6、C06-p3-b26。

1. 从锚点的可见区域定义球面距离
2. 提出紧凑参数化目标
3. 解释不连续妨碍球谐逼近
4. 引入遮罩
5. 定义参数组并指向图
6. 展开可参数化视锥

边界／反例：与 DTGBrepGen 的有效性约束出发点不同，两者不能合并成同一生成流程。

<a id="m05"></a>

## m05 · Text2VDM · method

发表：ICCV 2025。版本：CVF 录用版。

位置：§3 开头及 Fig.3，PDF p3。粒度：正文总览三句＋图中输出说明。

[公开 PDF](https://openaccess.thecvf.com/content/ICCV2025/papers/Meng_Text2VDM_Text_to_Vector_Displacement_Maps_for_Expressive_and_Interactive_ICCV_2025_paper.pdf) · [发表来源](https://openaccess.thecvf.com/content/ICCV2025/html/Meng_Text2VDM_Text_to_Vector_Displacement_Maps_for_Expressive_and_Interactive_ICCV_2025_paper.html)

证据块：C07-p3-b32、C07-p3-b30。

1. VDM 初始化为稠密网格
2. 扩散指导 Sobolev 预条件变形
3. 词语义强化损失处理局部结构耦合
4. 流程图明确最终将位移烘焙为 VDM

边界／反例：输出烘焙来自流程图，不能伪称总览正文第四句。

<a id="m06"></a>

## m06 · MV2MV · method

发表：TOG 2024。版本：作者项目公开 TOG 稿；卷期 DOI 含占位值，以出版元数据为准。

位置：§3.1 总览，PDF p3。粒度：原总览论证动作。

[公开 PDF](https://youchengcai.github.io/MV2MV/paper/mv2mv_finally.pdf) · [发表来源](https://youchengcai.github.io/MV2MV/)

证据块：J04-p3-b5、J04-p3-b10。

1. 目标多视图翻译任务
2. 总览图
3. CAS 伪真值生成与双重监督
4. 潜在 3DGS 一致模块与去噪网络接口
5. 模型和 3DGS 联合优化

边界／反例：此模型包含训练生成模型；不能统一描述成只优化场景且先验全部冻结。

<a id="m07"></a>

## m07 · Texture-GS · method

发表：ECCV 2024。版本：arXiv v1（2024-03），非最终 ECCV 排版版。

位置：§4.1，总览，PDF p5。粒度：原段句序 S1—S4。

[公开 PDF](https://arxiv.org/pdf/2403.10050) · [发表来源](https://yukunlai.github.io/)

证据块：C09-p5-b14。

1. 给定多视图与几何外观分离目标
2. 定义 UV MLP 与可学习纹理两个组成
3. 指出联合学习欠约束
4. 因此先学习映射、再学习纹理与高效近似

边界／反例：这篇从欠约束解释两阶段学习；不遵循上一版先渲染再统一损失的四段结构。

<a id="m08"></a>

## m08 · NeRF-Texture · method

发表：TPAMI 2024。版本：TPAMI accepted author version，arXiv 2412.10004v1。

位置：§3 开头，PDF p3。粒度：原段句序 S1—S5。

[公开 PDF](https://arxiv.org/pdf/2412.10004) · [发表来源](https://doi.org/10.1109/TPAMI.2024.3382198)

证据块：J07-p3-b37。

1. 提出获取、建模、合成及应用任务
2. 指向总览图
3. 输入与基底／细节分解
4. 隐式块采样、合成更大纹理并应用
5. 按表示、合成、优化三个小节展开

<a id="m09"></a>

## m09 · PointNorm-Net · method

发表：TPAMI 2025。版本：作者公开稿 arXiv 2304.04884v2（2025-04）；不能用 v1 的年份代替期刊年份。

位置：§3—4 概览，PDF p3。粒度：原章节技术展开。

[公开 PDF](https://arxiv.org/pdf/2304.04884) · [发表来源](https://github.com/MinghuiNie/PointNorm-Net)

证据块：J08-p3-b4、J08-p3-b6、J08-p3-b7、J08-p3-b9、J08-p3-b13。

1. 列出候选初始化、过滤、主模态估计
2. 解释随机候选与平滑表面条件
3. 指出尖锐处违反单峰条件
4. 解释多样本共识过滤及主模态目标
5. 交代网络和辅助损失的位置

边界／反例：理论与失败条件共同驱动机制，不能向无理论工作的模板补入证明段。

<a id="m10"></a>

## m10 · SelfRefining · method

发表：TIP 2024。版本：IEEE accepted author version。

位置：§III.A，PDF p4。粒度：总览动作。

[公开 PDF](https://nia.nbt.edu.cn/PDF/43_Semi-supervised_3D_Shape_Segmentation_via_Self_Refining.pdf) · [发表来源](https://doi.org/10.1109/TIP.2024.3374200)

证据块：J09-p4-b7。

1. 定义两类训练集合
2. 以图引出三个模块
3. 主网络的预测职责
4. 辅助网络从稀疏标注产生训练信号
5. 细化模块组合两网络的预测

边界／反例：此篇没有 PointNorm-Net 的采样定理。共同处仅是先定义监督条件再介绍模块。

<a id="m11"></a>

## m11 · Imaginarium · method

发表：TOG 2025。版本：TOG 作者稿 arXiv v1，含正式 DOI，文章号空缺。

位置：§3 总览，PDF p4。粒度：总览按原小节指向展开。

[公开 PDF](https://arxiv.org/pdf/2510.15564) · [发表来源](https://github.com/HiHiAllen/Imaginarium)

证据块：J10-p4-b35。

1. 系统总览并指图
2. 数据与 Flux 微调（§3.1）
3. 图像语义几何和场景图分析（§3.2）
4. 资产检索与姿态（§3.3）
5. 布局关系与物理优化（§3.4）

边界／反例：原段称三阶段却列到 §3.4；保存实际小节链，不继承阶段数字作为规范。

<a id="e01"></a>

## e01 · Drawing2CAD · experiments

发表：ACM MM 2025。版本：arXiv v5，含 ACM MM 2025 发表信息。

位置：§5 开头，PDF p6。粒度：原段句序 S1—S7。

[公开 PDF](https://arxiv.org/pdf/2508.18733) · [发表来源](https://doi.org/10.1145/3746027.3755782)

证据块：C04-p6-b17。

1. 提出矢量图到参数 CAD 框架的定位
2. 缺少可直接比较的方法
3. 解释设计评估的必要性
4. 先比较输入格式
5. 再比较方法及视觉质量
6. 再做组件消融
7. 最后分析不理想与失败情况

<a id="e02"></a>

## e02 · NeRF-Texture · experiments

发表：TPAMI 2024。版本：TPAMI accepted author version，arXiv 2412.10004v1。

位置：§4 开头，PDF p8。粒度：原段句序 S1—S5。

[公开 PDF](https://arxiv.org/pdf/2412.10004) · [发表来源](https://doi.org/10.1109/TPAMI.2024.3382198)

证据块：J07-p8-b28。

1. 宣布评估用途
2. 先展示纹理合成和应用
3. 再比较新视角合成质量
4. 再比较二维纹理与本文表示
5. 最后与 NeRF-Tex 比较并安排潜特征约束消融

边界／反例：§4 开头的路线图不涵盖随后所有额外诊断；仅据此归纳已列顺序。

<a id="e03"></a>

## e03 · Text2VDM · experiments

发表：ICCV 2025。版本：CVF 录用版。

位置：§4，PDF p5—7。粒度：实际实验组织。

[公开 PDF](https://openaccess.thecvf.com/content/ICCV2025/papers/Meng_Text2VDM_Text_to_Vector_Displacement_Maps_for_Expressive_and_Interactive_ICCV_2025_paper.pdf) · [发表来源](https://openaccess.thecvf.com/content/ICCV2025/html/Meng_Text2VDM_Text_to_Vector_Displacement_Maps_for_Expressive_and_Interactive_ICCV_2025_paper.html)

证据块：C07-p5-b18、C07-p5-b33、C07-p6-b13、C07-p6-b14、C07-p7-b6、C07-p7-b15。

1. 先说明定性定量及消融目标
2. 定性部分解释改造的基线及相同初始化、掩码条件
3. 定量区分文本一致与自交
4. 用户偏好研究
5. 语义损失及控制项消融

边界／反例：定性在定量前；不是固定先主结果数表。

<a id="e04"></a>

## e04 · SelfRefining · experiments

发表：TIP 2024。版本：IEEE accepted author version。

位置：§IV.A—D，PDF p6—10。粒度：原小节标题顺序。

[公开 PDF](https://nia.nbt.edu.cn/PDF/43_Semi-supervised_3D_Shape_Segmentation_via_Self_Refining.pdf) · [发表来源](https://doi.org/10.1109/TIP.2024.3374200)

证据块：J09-p6-b11、J09-p6-b21、J09-p7-b6、J09-p10-b14。

1. 实验数据
2. 训练集合拆分
3. 结果与比较
4. 消融

边界／反例：这里只对齐章节级，不能据标题声称内部每句已经分析。

<a id="e05"></a>

## e05 · Drawing2CAD · experiments

发表：ACM MM 2025。版本：arXiv v5，含 ACM MM 2025 发表信息。

位置：§5 比较，PDF p6—7。粒度：结果论证动作。

[公开 PDF](https://arxiv.org/pdf/2508.18733) · [发表来源](https://doi.org/10.1145/3746027.3755782)

证据块：C04-p6-b42、C04-p7-b24。

1. 解释 DeepCAD 基线适配
2. 比较矢量与栅格输入
3. 用表和图描述差异
4. 解释表示优势
5. 再比较完整模型
6. 说明单视图 CD 变差与无效率及统计分母的关系

边界／反例：原文先写全指标领先再承认 CD 例外，表述不完全一致；只继承明确取舍，不复制笼统领先。

<a id="e06"></a>

## e06 · MV2MV · experiments

发表：TOG 2024。版本：作者项目公开 TOG 稿；卷期 DOI 含占位值，以出版元数据为准。

位置：§5.5.2，PDF p9。粒度：原段动作。

[公开 PDF](https://youchengcai.github.io/MV2MV/paper/mv2mv_finally.pdf) · [发表来源](https://youchengcai.github.io/MV2MV/)

证据块：J04-p9-b16。

1. 说明对抗损失旨在恢复高频细节
2. 引用表图报告移除后的模糊与指标变化
3. 解释缺少高质量监督
4. 说明加入后的细节能力
5. 说明判别器选择
6. 承认不同判别器的可能影响和后续方向

边界／反例：末尾的主观预期不视为实验证据。

<a id="e07"></a>

## e07 · NeRF-Texture · experiments

发表：TPAMI 2024。版本：TPAMI accepted author version，arXiv 2412.10004v1。

位置：块分辨率消融，PDF p10。粒度：原段句序 S1—S5。

[公开 PDF](https://arxiv.org/pdf/2412.10004) · [发表来源](https://doi.org/10.1109/TPAMI.2024.3382198)

证据块：J07-p10-b12。

1. 说明超参数值得检查
2. 引用块尺寸捕获结构与拼接的取舍
3. 报告采用分辨率的观察
4. 说明更高分辨率未明显改善但增加存储
5. 据此交代实际选择

边界／反例：不能推广为所有实验都应选这一分辨率。

<a id="e08"></a>

## e08 · PointNorm-Net · experiments

发表：TPAMI 2025。版本：作者公开稿 arXiv 2304.04884v2（2025-04）；不能用 v1 的年份代替期刊年份。

位置：跨域讨论，PDF p14，Tab.8 邻近。粒度：跨块续文中的完整动作。

[公开 PDF](https://arxiv.org/pdf/2304.04884) · [发表来源](https://github.com/MinghuiNie/PointNorm-Net)

证据块：J08-p14-b24。

1. 指出跨域时监督模型的相对不足
2. 提出进一步研究泛化的需要
3. 引入同训练集比较
4. 报告域内 DeepFit 较好
5. 报告另一数据域 PointNorm-Net 较好

边界／反例：块开头是前句续文；不冒充完整五句段落。

<a id="e09"></a>

## e09 · Imaginarium · experiments

发表：TOG 2025。版本：TOG 作者稿 arXiv v1，含正式 DOI，文章号空缺。

位置：§4.4.1，PDF p9—10。粒度：组件与风险证据的实际组织。

[公开 PDF](https://arxiv.org/pdf/2510.15564) · [发表来源](https://github.com/HiHiAllen/Imaginarium)

证据块：J10-p9-b18、J10-p10-b24。

1. 提出微调作用问题
2. 说明目标是改善检索姿态且保持多样性
3. 相同提示的图示比较
4. 指向姿态结果
5. 提出检索、过拟合和多样性三方面检查
6. 过拟合段定义视觉与布局相似指标并解释结果

边界／反例：不能把姿态、检索和多样性压成一项效果。

<a id="e10"></a>

## e10 · Text2VDM · experiments

发表：ICCV 2025。版本：CVF 录用版。

位置：§4.2 User Study，PDF p6—7。粒度：原段跨页的五句功能。

[公开 PDF](https://openaccess.thecvf.com/content/ICCV2025/papers/Meng_Text2VDM_Text_to_Vector_Displacement_Maps_for_Expressive_and_Interactive_ICCV_2025_paper.pdf) · [发表来源](https://openaccess.thecvf.com/content/ICCV2025/html/Meng_Text2VDM_Text_to_Vector_Displacement_Maps_for_Expressive_and_Interactive_ICCV_2025_paper.html)

证据块：C07-p6-b14、C07-p7-b6。

1. 研究目标
2. 表单中的几何质量和文本一致性问题
3. 参与者组成
4. 随机顺序选择偏好
5. 结果及表格指向

边界／反例：来源只说明实际随机顺序，不能补成双盲实验。

<a id="e11"></a>

## e11 · SelfRefining · experiments

发表：TIP 2024。版本：IEEE accepted author version。

位置：Implementation，PDF p11。粒度：原段句序 S1—S6。

[公开 PDF](https://nia.nbt.edu.cn/PDF/43_Semi-supervised_3D_Shape_Segmentation_via_Self_Refining.pdf) · [发表来源](https://doi.org/10.1109/TIP.2024.3374200)

证据块：J09-p11-b27。

1. 语言实现
2. 机器配置
3. 区分训练与测试
4. 训练耗时
5. 单形状测试耗时
6. 整类流水线耗时

<a id="e12"></a>

## e12 · NeRF-Texture · experiments

发表：TPAMI 2024。版本：TPAMI accepted author version，arXiv 2412.10004v1。

位置：运行分析，PDF p11。粒度：相邻段动作。

[公开 PDF](https://arxiv.org/pdf/2412.10004) · [发表来源](https://doi.org/10.1109/TPAMI.2024.3382198)

证据块：J07-p11-b15、J07-p11-b17。

1. 先指出快速组件
2. 定位 KNN 与投影的额外成本
3. 解释工程加速
4. 给出实现并行条件
5. 与基线比较 FPS 并承认速度取舍

边界／反例：FPS 的完整比较结论有跨页续文；本记录不补写未定位的数值。

<a id="d01"></a>

## d01 · Drawing2CAD · discussion

发表：ACM MM 2025。版本：arXiv v5，含 ACM MM 2025 发表信息。

位置：§6，PDF p8。粒度：按实际问题分类的限制结构。

[公开 PDF](https://arxiv.org/pdf/2508.18733) · [发表来源](https://doi.org/10.1145/3746027.3755782)

证据块：C04-p8-b48、C04-p8-b45。

1. 用失败图引出限制
2. 参数容差导致尺寸偏差并提出改进
3. 不同视图的信息取舍
4. 多视图冲突
5. 所有视图均不可见的结构无法恢复

<a id="d02"></a>

## d02 · NeRF-Texture · discussion

发表：TPAMI 2024。版本：TPAMI accepted author version，arXiv 2412.10004v1。

位置：§5，PDF p11—12。粒度：实际分类及其因果解释。

[公开 PDF](https://arxiv.org/pdf/2412.10004) · [发表来源](https://doi.org/10.1109/TPAMI.2024.3382198)

证据块：J07-p11-b14、J07-p12-b9、J07-p12-b13、J07-p12-b7。

1. 按捕获与合成阶段区分挑战
2. 捕获：基底范围太小，难以采集块
3. 捕获：复杂拓扑造成基底近似问题
4. 合成：局部贪心匹配破坏结构
5. 合成：缺乏语义约束导致内容错配

边界／反例：不是统一“局限三点”；保留任务阶段分类。

<a id="d03"></a>

## d03 · MV2MV · discussion

发表：TOG 2024。版本：作者项目公开 TOG 稿；卷期 DOI 含占位值，以出版元数据为准。

位置：Limitations，PDF p10。粒度：段落动作，末句有跨页续文。

[公开 PDF](https://youchengcai.github.io/MV2MV/paper/mv2mv_finally.pdf) · [发表来源](https://youchengcai.github.io/MV2MV/)

证据块：J04-p10-b16。

1. 说明继承单视图翻译器的限制
2. 用错误编辑案例说明影响
3. 解释一次编辑及大视角变化下的不一致
4. 将原因归到二维翻译器
5. 提出更好翻译器或三维约束的方向

<a id="d04"></a>

## d04 · Text2VDM · discussion

发表：ICCV 2025。版本：CVF 录用版。

位置：Limitations，PDF p8。粒度：实际段落动作。

[公开 PDF](https://openaccess.thecvf.com/content/ICCV2025/papers/Meng_Text2VDM_Text_to_Vector_Displacement_Maps_for_Expressive_and_Interactive_ICCV_2025_paper.pdf) · [发表来源](https://openaccess.thecvf.com/content/ICCV2025/html/Meng_Text2VDM_Text_to_Vector_Displacement_Maps_for_Expressive_and_Interactive_ICCV_2025_paper.html)

证据块：C07-p8-b15。

1. SDS 的多视图不一致
2. 提出视角一致模型方向
3. 基础图像模型错误影响三维结果
4. 由可复用笔刷提出模块化生成展望

边界／反例：与 J04 重复出现“依赖模型的限制向下传播”，并非同一句式。

<a id="d05"></a>

## d05 · SelfRefining · discussion

发表：TIP 2024。版本：IEEE accepted author version。

位置：§V，PDF p11。粒度：原段句序 S1—S5。

[公开 PDF](https://nia.nbt.edu.cn/PDF/43_Semi-supervised_3D_Shape_Segmentation_via_Self_Refining.pdf) · [发表来源](https://doi.org/10.1109/TIP.2024.3374200)

证据块：J09-p11-b30。

1. 声明限制
2. 手工描述符要求流形输入
3. 拟扩展非流形
4. 训练与测试类别需一致
5. 拟研究跨类别泛化

<a id="d06"></a>

## d06 · PointNorm-Net · discussion

发表：TPAMI 2025。版本：作者公开稿 arXiv 2304.04884v2（2025-04）；不能用 v1 的年份代替期刊年份。

位置：§7 末段，PDF p15。粒度：实际段落动作；块末有续文。

[公开 PDF](https://arxiv.org/pdf/2304.04884) · [发表来源](https://github.com/MinghuiNie/PointNorm-Net)

证据块：J08-p15-b20。

1. 未明确处理薄结构与非均匀采样
2. 提出利用点密度的方向
3. 更广泛的自监督研究方向

<a id="d07"></a>

## d07 · Imaginarium · discussion

发表：TOG 2025。版本：TOG 作者稿 arXiv v1，含正式 DOI，文章号空缺。

位置：Limitations，PDF p12。粒度：单篇系统限制结构。

[公开 PDF](https://arxiv.org/pdf/2510.15564) · [发表来源](https://github.com/HiHiAllen/Imaginarium)

证据块：J10-p12-b18。

1. 复杂场景多对象一致性
2. 遮挡导致姿态歧义
3. 指向失败附录
4. 视觉模型与多视图方向
5. 数据生成和编辑能力展望

<a id="c01"></a>

## c01 · NeRF-Texture · conclusion

发表：TPAMI 2024。版本：TPAMI accepted author version，arXiv 2412.10004v1。

位置：§6，PDF p12。粒度：原段句序 S1—S4。

[公开 PDF](https://arxiv.org/pdf/2412.10004) · [发表来源](https://doi.org/10.1109/TPAMI.2024.3382198)

证据块：J07-p12-b11。

1. 命名方法与完成的任务
2. 核心粗细分解表示
3. 基于表示的块匹配合成
4. 聚类约束改善合成

边界／反例：没有独立实验总结句，没有在此段再写限制。

<a id="c02"></a>

## c02 · Text2VDM · conclusion

发表：ICCV 2025。版本：CVF 录用版。

位置：§5，PDF p8。粒度：原段句序 S1—S6。

[公开 PDF](https://openaccess.thecvf.com/content/ICCV2025/papers/Meng_Text2VDM_Text_to_Vector_Displacement_Maps_for_Expressive_and_Interactive_ICCV_2025_paper.pdf) · [发表来源](https://openaccess.thecvf.com/content/ICCV2025/html/Meng_Text2VDM_Text_to_Vector_Displacement_Maps_for_Expressive_and_Interactive_ICCV_2025_paper.html)

证据块：C07-p8-b11。

1. 方法与任务
2. 重新解释 VDM 对图像生成的困难
3. 把任务重述为扩散引导变形
4. 语义强化机制
5. 区域与形状控制
6. 软件兼容及应用

边界／反例：不是单纯任务—结果—限制三句收尾。

<a id="c03"></a>

## c03 · MV2MV · conclusion

发表：TOG 2024。版本：作者项目公开 TOG 稿；卷期 DOI 含占位值，以出版元数据为准。

位置：§6，PDF p10。粒度：原段句序 S1—S6。

[公开 PDF](https://youchengcai.github.io/MV2MV/paper/mv2mv_finally.pdf) · [发表来源](https://youchengcai.github.io/MV2MV/)

证据块：J04-p10-b12。

1. 方法与任务范围
2. 与 NeRF 路线区别及图像域优势
3. 两个挑战与对应机制
4. 联合优化的作用
5. 多任务实验概括
6. 可行路径判断

边界／反例：下一限制段独立；不把它强塞成本段第七句。

<a id="c04"></a>

## c04 · Imaginarium · conclusion

发表：TOG 2025。版本：TOG 作者稿 arXiv v1，含正式 DOI，文章号空缺。

位置：§5，PDF p12。粒度：原段句序 S1—S4。

[公开 PDF](https://arxiv.org/pdf/2510.15564) · [发表来源](https://github.com/HiHiAllen/Imaginarium)

证据块：J10-p12-b8。

1. 系统任务及耗时对比
2. Flux 与资产适配
3. 图像引导姿态及能力
4. 用户研究及比较结论

边界／反例：具体时间与人数仅为原文内容，迁移时不可复制。

<a id="c05"></a>

## c05 · Drawing2CAD · conclusion

发表：ACM MM 2025。版本：arXiv v5，含 ACM MM 2025 发表信息。

位置：§7，PDF p8—9。粒度：原段句序 S1—S6。

[公开 PDF](https://arxiv.org/pdf/2508.18733) · [发表来源](https://doi.org/10.1145/3746027.3755782)

证据块：C04-p8-b47、C04-p9-b3。

1. 方法与 SVG 到 CAD 任务
2. 序列到序列洞察
3. 矢量和栅格比较结论
4. 架构与损失的效果
5. 数据集产物
6. 整体研究意义

边界／反例：限制已经在 §6；结论没有重复限制段。

<a id="c06"></a>

## c06 · PointNorm-Net · conclusion

发表：TPAMI 2025。版本：作者公开稿 arXiv 2304.04884v2（2025-04）；不能用 v1 的年份代替期刊年份。

位置：§7，PDF p15。粒度：原段句序 S1—S8。

[公开 PDF](https://arxiv.org/pdf/2304.04884) · [发表来源](https://github.com/MinghuiNie/PointNorm-Net)

证据块：J08-p15-b18。

1. 采样性质
2. 主模态估计机制
3. 处理理论未覆盖的尖锐结构
4. 三阶段组成
5. 优化与学习两种实现
6. 真实数据表现
7. 适用于其他点云任务
8. 去噪扩展的验证

边界／反例：理论复述需结合前文条件，不能移植为无条件定理。

<a id="r06"></a>

## r06 · MASH · related-work

发表：SIGGRAPH Conference Papers 2025。版本：arXiv v3，含 SIGGRAPH Conference Papers 2025 发表信息。

位置：§2 最接近工作段，PDF p3。粒度：原段句序 S1—S4。

[公开 PDF](https://arxiv.org/pdf/2504.09149) · [发表来源](https://doi.org/10.1145/3721238.3730610)

证据块：C06-p3-b3。

1. 指出最接近工作及共同的锚点观察思想
2. 说明其查询占据预测且不含参数化或优化
3. 说明本文直接优化显式参数表示
4. 说明由该表示提取曲面

