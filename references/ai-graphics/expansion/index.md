# 五年论文扩充与写作归纳

检索日期：2026-09-10。窗口按2022—2026自然年；2026未结束。本批新增14篇：12篇会议、2篇TPAMI。会议包括MLSys这一机器学习系统专门会议，不把它伪装成CVPR/NeurIPS。实际出版年份覆盖2022—2025；已有基础库含2026工作。本轮没有为凑齐年份加入未确认录用的新预印本。

这些是持续发表团队的目的性写作样本，并非证明每位作者每年都发表的完整统计；共同署名也不能确定是谁执笔。14篇PDF已在构建语料库中保存（skill内保留公开下载链接），核对文本的相关段落，未逐句审阅全部证明或附录。

## 新增论文

| ID | 论文 | 发表 | 研究线 | PDF与写作卡 |
|---|---|---|---|---|
| E01 | DPM-Solver | NeurIPS 2022 | Jun Zhu / TSAIL | [PDF](https://proceedings.neurips.cc/paper_files/paper/2022/file/260a14acce2a89dad36adc8eefe7c59e-Paper-Conference.pdf) · [卡片](cards/E01.md) |
| E02 | DPM-Solver-v3 | NeurIPS 2023 | Jun Zhu / TSAIL | [PDF](https://proceedings.neurips.cc/paper_files/paper/2023/file/ada8de994b46571bdcd7eeff2d3f9cff-Paper-Conference.pdf) · [卡片](cards/E02.md) |
| E03 | U-ViT | CVPR 2023 | Jun Zhu / TSAIL | [PDF](https://openaccess.thecvf.com/content/CVPR2023/papers/Bao_All_Are_Worth_Words_A_ViT_Backbone_for_Diffusion_Models_CVPR_2023_paper.pdf) · [卡片](cards/E03.md) |
| E04 | DPOT | ICML 2024 | Jun Zhu / TSAIL and collaborators | [PDF](https://raw.githubusercontent.com/mlresearch/v235/main/assets/hao24d/hao24d.pdf) · [卡片](cards/E04.md) |
| E05 | SmoothQuant | ICML 2023 | Song Han / MIT HAN Lab and NVIDIA | [PDF](https://proceedings.mlr.press/v202/xiao23c/xiao23c.pdf) · [卡片](cards/E05.md) |
| E06 | AWQ | MLSys 2024 | Song Han / MIT HAN Lab and collaborators | [PDF](https://proceedings.mlsys.org/paper_files/paper/2024/file/42a452cbafa9dd64e9ba4aa95cc1ef21-Paper-Conference.pdf) · [卡片](cards/E06.md) |
| E07 | DistriFusion | CVPR 2024 | Song Han / MIT HAN Lab and collaborators | [PDF](https://openaccess.thecvf.com/content/CVPR2024/papers/Li_DistriFusion_Distributed_Parallel_Inference_for_High-Resolution_Diffusion_Models_CVPR_2024_paper.pdf) · [卡片](cards/E07.md) |
| E08 | SVDQuant | ICLR 2025 | Song Han / MIT HAN Lab and collaborators | [PDF](https://arxiv.org/pdf/2411.05007) · [卡片](cards/E08.md) |
| E09 | ObjectFolder 2.0 | CVPR 2022 | Jiajun Wu / Stanford and collaborators | [PDF](https://openaccess.thecvf.com/content/CVPR2022/papers/Gao_ObjectFolder_2.0_A_Multisensory_Object_Dataset_for_Sim2Real_Transfer_CVPR_2022_paper.pdf) · [卡片](cards/E09.md) |
| E10 | ObjectFolder Benchmark | CVPR 2023 | Jiajun Wu / Stanford and collaborators | [PDF](https://openaccess.thecvf.com/content/CVPR2023/papers/Gao_The_ObjectFolder_Benchmark_Multisensory_Learning_With_Neural_and_Real_Objects_CVPR_2023_paper.pdf) · [卡片](cards/E10.md) |
| E11 | PhysDreamer | ECCV 2024 | Jiajun Wu / Stanford, MIT, Columbia, Cornell collaboration | [PDF](https://arxiv.org/pdf/2404.13026) · [卡片](cards/E11.md) |
| E12 | LayoutVLM | CVPR 2025 | Jiajun Wu / Stanford and collaborators | [PDF](https://openaccess.thecvf.com/content/CVPR2025/papers/Sun_LayoutVLM_Differentiable_Optimization_of_3D_Layout_via_Vision-Language_Models_CVPR_2025_paper.pdf) · [卡片](cards/E12.md) |
| E13 | SceneHGN | TPAMI 2023 | Lin Gao / CAS and collaborators | [PDF](https://arxiv.org/pdf/2302.10237) · [卡片](cards/E13.md) |
| E14 | NeuMesh++ | TPAMI 2025 | Guofeng Zhang, Zhaopeng Cui / ZJU and collaborators | [PDF](https://arxiv.org/pdf/2606.19316) · [卡片](cards/E14.md) |

## 这些样本怎样改变模板

| 研究线及公开来源 | 反复出现的论证功能 | 应用到写作 | 避免过度推广 |
|---|---|---|---|
| [朱军/TSAIL](https://ml.cs.tsinghua.edu.cn/~jun/publications.shtml)：E01—E04 | 定位结构或设计选择；让公式/架构回应问题；实验按预算或控制因素展开 | X-I1、X-M1、X-E1；DPOT补异质预训练X-M4 | 求解器有证明，不代表架构论文也需定理；DPOT不是DPM续作 |
| [韩松/HAN Lab](https://hanlab.mit.edu/songhan)：E05—E08 | 质量和部署成本双约束；算法洞察之后再处理实现开销 | X-I2、X-M2、X-E2；算法与系统分别收束X-C1 | LLM与扩散模型的计算瓶颈不同，不能直接搬位宽和硬件结论 |
| [吴佳俊及合作者](https://jiajunwu.org/)：E09—E12 | 从资源不足到可测任务；从生成输出到物理/语义/感知分目标验证 | X-I3、X-M3、X-E4、X-E5、X-C2 | ObjectFolder是连续研究线；PhysDreamer/LayoutVLM是不同合作项目 |
| [中科院高林及合作者](https://github.com/tommaoer/SceneHGN)：E13，加已有J07 | 表示层次与操作需求对应；解释中间层为何必要；多指标与应用支撑 | 补强既有联合表示分支，新增X-R3和X-D2 | 两篇不同任务不足以宣称全组固定文风 |
| [浙大张国锋/崔兆鹏及合作者](https://y-u-a-n-l-i.github.io/)：E14 | 从创作流程与编辑能力倒推表示，逐项技术困难对应机制 | 补强现有工作流程引言、表示方法和编辑评估 | NeuMesh++是NeuMesh扩展；本批只有一篇，属于实例 |

一个重要归纳：相对稳定的是“句子承担的论证工作”，不是每章必须几段几句。相同团队也会随算法、系统、数据集或应用任务调整组织。填空句式是便于执行的抽象，均明确区别于原句。

## 版本与表达质量提醒

- SVDQuant使用arXiv v4（2025-11-08），是ICLR 2025后的修订稿；不假装是会议最终稿。PhysDreamer使用2024-10-07的v2。
- NeuMesh++出版为TPAMI 2025，所取arXiv稿在2026上传；不能据此算一篇新2026成果。
- DPOT网页摘要与所下载PDF的最大模型规模不同；写作归纳不合并其数值。
- 顶会文章中也有夸张因果、宣传式收尾、术语/数字口径差异。收集“可复用功能”不等于推荐照搬其全部措辞。

## 可直接使用

- [七章模板索引](../templates.md)：新增模块仍放各自章节内部。
- [表达库](../expressions.md)：42条原文短搭配、60条功能句式变体、12组用词边界。
- [证据定位](evidence.md)与[模块映射](modules.json)：区分多篇功能归纳和单篇实例。
- [检查清单](../checklist.md)：新增算法、预训练、效率、数据集与知觉评估条目。
