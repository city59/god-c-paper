# 五年扩充：论证功能证据

页码是所下载PDF的物理页码；块序不是段落顺序。以下是中文功能归纳，非原文翻译或逐句引用。填写槽数不声称等于原段句数。

## E01-introduction

[DPM-Solver](https://proceedings.neurips.cc/paper_files/paper/2022/file/260a14acce2a89dad36adc8eefe7c59e-Paper-Conference.pdf)，PDF p.1,2。

定位：`E01-p1-b8`, `E01-p2-b3`, `E01-p2-b4`, `E01-p2-b5`。

采样开销→有训练/免训练路线→未利用的半线性结构→精确处理与数值近似分工→求解器及适用范围。

## E01-method

[DPM-Solver](https://proceedings.neurips.cc/paper_files/paper/2022/file/260a14acce2a89dad36adc8eefe7c59e-Paper-Conference.pdf)，PDF p.4。

定位：`E01-p4-b9`, `E01-p4-b24`。

先辨认可精确计算部分，再用变量变换简化剩余积分；不要把所有模块都写成黑盒网络。

## E01-experiments

[DPM-Solver](https://proceedings.neurips.cc/paper_files/paper/2022/file/260a14acce2a89dad36adc8eefe7c59e-Paper-Conference.pdf)，PDF p.8,9。

定位：`E01-p8-b21`, `E01-p9-b56`, `E01-p9-b60`。

定义NFE及质量指标，分别组织连续/离散模型比较，明确是否额外训练。

## E02-introduction

[DPM-Solver-v3](https://proceedings.neurips.cc/paper_files/paper/2023/file/ada8de994b46571bdcd7eeff2d3f9cff-Paper-Conference.pdf)，PDF p.1,2。

定位：`E02-p1-b9`, `E02-p2-b2`, `E02-p2-b3`。

先承认现有免训练求解器进展，再定位未解决的参数化选择，提出可计算的统计量与求解器。

## E02-method

[DPM-Solver-v3](https://proceedings.neurips.cc/paper_files/paper/2023/file/ada8de994b46571bdcd7eeff2d3f9cff-Paper-Conference.pdf)，PDF p.3,5。

定位：`E02-p3-b29`, `E02-p5-b31`。

新公式→高阶求解器→实际处理；理论保证有对象，经验设计有独立说明。

## E02-experiments

[DPM-Solver-v3](https://proceedings.neurips.cc/paper_files/paper/2023/file/ada8de994b46571bdcd7eeff2d3f9cff-Paper-Conference.pdf)，PDF p.8。

定位：`E02-p8-b64`。

比较步数区间；解释主要基线和额外结果的选择边界，不能将未重跑结果写成同协议结果。

## E03-introduction

[U-ViT](https://openaccess.thecvf.com/content/CVPR2023/papers/Bao_All_Are_Worth_Words_A_ViT_Backbone_for_Diffusion_Models_CVPR_2023_paper.pdf)，PDF p.2。

定位：`E03-p2-b9`, `E03-p2-b17`, `E03-p2-b19`, `E03-p2-b22`。

从既有骨干的必要性提出研究问题→保留关键连接的替代设计→受控比较→收束为有范围的设计启示。

## E03-method

[U-ViT](https://openaccess.thecvf.com/content/CVPR2023/papers/Bao_All_Are_Worth_Words_A_ViT_Backbone_for_Diffusion_Models_CVPR_2023_paper.pdf)，PDF p.2。

定位：`E03-p2-b25`, `E03-p2-b30`。

定义输入输出与token化，再用预测任务的特性解释跨层连接。

## E03-experiments

[U-ViT](https://openaccess.thecvf.com/content/CVPR2023/papers/Bao_All_Are_Worth_Words_A_ViT_Backbone_for_Diffusion_Models_CVPR_2023_paper.pdf)，PDF p.4,7,8。

定位：`E03-p4-b11`, `E03-p7-b8`, `E03-p8-b15`, `E03-p8-b17`。

控制骨干外因素；报告扩容不再获益的区间；视觉现象与解释假说分开。

## E04-introduction

[DPOT](https://raw.githubusercontent.com/mlresearch/v235/main/assets/hao24d/hao24d.pdf)，PDF p.1,2。

定位：`E04-p1-b18`, `E04-p2-b2`, `E04-p2-b7`, `E04-p2-b9`。

数据成本→成熟领域预训练对照→目标域异质性→策略/架构/数据三项回应。

## E04-method

[DPOT](https://raw.githubusercontent.com/mlresearch/v235/main/assets/hao24d/hao24d.pdf)，PDF p.3。

定位：`E04-p3-b13`。

按训练分布偏移和输入形状异质性组织问题，对应去噪、预处理和骨干设计。

## E04-conclusion

[DPOT](https://raw.githubusercontent.com/mlresearch/v235/main/assets/hao24d/hao24d.pdf)，PDF p.8。

定位：`E04-p8-b37`。

概括训练策略与架构，回到多任务预训练的证据范围及应用方向。

## E05-introduction

[SmoothQuant](https://proceedings.mlr.press/v202/xiao23c/xiao23c.pdf)，PDF p.1,2。

定位：`E05-p1-b11`, `E05-p2-b26`, `E05-p2-b29`。

精度与硬件兼容性的两难→激活/权重差异的观察→等价变换→实现与测量。

## E05-method

[SmoothQuant](https://proceedings.mlr.press/v202/xiao23c/xiao23c.pdf)，PDF p.2,3,4。

定位：`E05-p2-b28`, `E05-p3-b8`, `E05-p4-b4`。

先说明硬件算子所需精度组合；权衡参数联系两侧量化难度，并说明模型差异。

## E05-conclusion

[SmoothQuant](https://proceedings.mlr.press/v202/xiao23c/xiao23c.pdf)，PDF p.9。

定位：`E05-p9-b10`。

量化机制→实现框架→延迟和内存收益→服务成本意义。

## E06-introduction

[AWQ](https://proceedings.mlsys.org/paper_files/paper/2024/file/42a452cbafa9dd64e9ba4aa95cc1ef21-Paper-Conference.pdf)，PDF p.2。

定位：`E06-p2-b5`, `E06-p2-b6`, `E06-p2-b8`。

重要权重观察→可执行缩放策略→部署引擎→模型质量和实测速率分开报告。

## E06-related-work

[AWQ](https://proceedings.mlsys.org/paper_files/paper/2024/file/42a452cbafa9dd64e9ba4aa95cc1ef21-Paper-Conference.pdf)，PDF p.2。

定位：`E06-p2-b4`, `E06-p2-b7`, `E06-p2-b9`。

量化类别→本工作的位宽/负载范围→最接近方法→低位宽系统支持，算法和实现分层综述。

## E06-method

[AWQ](https://proceedings.mlsys.org/paper_files/paper/2024/file/42a452cbafa9dd64e9ba4aa95cc1ef21-Paper-Conference.pdf)，PDF p.2,3。

定位：`E06-p3-b51`, `E06-p3-b41`, `E06-p2-b6`。

先验证保留少量权重的动机，再承认混合精度实现障碍；动机实验不等于最终方法。

## E07-introduction

[DistriFusion](https://openaccess.thecvf.com/content/CVPR2024/papers/Li_DistriFusion_Distributed_Parallel_Inference_for_High-Resolution_Diffusion_Models_CVPR_2024_paper.pdf)，PDF p.2。

定位：`E07-p2-b27`, `E07-p2-b5`, `E07-p2-b21`。

单样本延迟与批量并行区分→朴素分块破坏交互→恢复交互又有通信开销→跨步复用与异步实现。

## E07-experiments

[DistriFusion](https://openaccess.thecvf.com/content/CVPR2024/papers/Li_DistriFusion_Distributed_Parallel_Inference_for_High-Resolution_Diffusion_Models_CVPR_2024_paper.pdf)，PDF p.5,7。

定位：`E07-p5-b60`, `E07-p7-b13`。

质量与效率并列；总MACs与单设备开销不同；基于真值和原模型样本的指标参照不同。

## E07-discussion

[DistriFusion](https://openaccess.thecvf.com/content/CVPR2024/papers/Li_DistriFusion_Distributed_Parallel_Inference_for_High-Resolution_Diffusion_Models_CVPR_2024_paper.pdf)，PDF p.5。

定位：`E07-p5-b62`。

近似统计量有效，但少量负方差案例需要回退路径；局部异常与具体处理一同交代。

## E07-conclusion

[DistriFusion](https://openaccess.thecvf.com/content/CVPR2024/papers/Li_DistriFusion_Distributed_Parallel_Inference_for_High-Resolution_Diffusion_Models_CVPR_2024_paper.pdf)，PDF p.8。

定位：`E07-p8-b19`。

复述并行机制，限定模型与硬件，再报告加速。

## E08-introduction

[SVDQuant](https://arxiv.org/pdf/2411.05007)，PDF p.2。

定位：`E08-p2-b23`, `E08-p2-b24`。

低位宽硬件机会→计算受限负载→旧方法在更激进位宽失效→低秩分解；新增分支仍须处理开销。

## E08-related-work

[SVDQuant](https://arxiv.org/pdf/2411.05007)，PDF p.4。

定位：`E08-p4-b14`。

同一部署目标下比较训练成本、归一化兼容性和运行时旋转开销。

## E08-experiments

[SVDQuant](https://arxiv.org/pdf/2411.05007)，PDF p.10。

定位：`E08-p10-b16`。

对照朴素量化、仅分解、平滑和误差补偿；用机制解释组合效果，不只列完整模型最高。

## E08-conclusion

[SVDQuant](https://arxiv.org/pdf/2411.05007)，PDF p.10。

定位：`E08-p10-b19`。

分别总结算法与引擎，再分列质量、内存、延迟。

## E09-abstract

[ObjectFolder 2.0](https://openaccess.thecvf.com/content/CVPR2022/papers/Gao_ObjectFolder_2.0_A_Multisensory_Object_Dataset_for_Sim2Real_Transfer_CVPR_2022_paper.pdf)，PDF p.1。

定位：`E09-p1-b22`。

已有资源规模与质量限制→新资源→规模、逼真度、真实迁移三类贡献。

## E09-related-work

[ObjectFolder 2.0](https://openaccess.thecvf.com/content/CVPR2022/papers/Gao_ObjectFolder_2.0_A_Multisensory_Object_Dataset_for_Sim2Real_Transfer_CVPR_2022_paper.pdf)，PDF p.2。

定位：`E09-p2-b7`, `E09-p2-b6`, `E09-p2-b9`。

数据集/神经表示/多感知学习分层；按资源模态和使用目的说明差别。

## E09-experiments

[ObjectFolder 2.0](https://openaccess.thecvf.com/content/CVPR2022/papers/Gao_ObjectFolder_2.0_A_Multisensory_Object_Dataset_for_Sim2Real_Transfer_CVPR_2022_paper.pdf)，PDF p.7。

定位：`E09-p7-b17`, `E09-p7-b18`。

按具体任务对比单模态及组合；同时给随机或平均等简单基线。

## E10-introduction

[ObjectFolder Benchmark](https://openaccess.thecvf.com/content/CVPR2023/papers/Gao_The_ObjectFolder_Benchmark_Multisensory_Learning_With_Neural_and_Real_Objects_CVPR_2023_paper.pdf)，PDF p.1,2。

定位：`E10-p1-b6`, `E10-p1-b8`, `E10-p1-b10`, `E10-p2-b16`, `E10-p2-b18`。

分散任务与模拟资源不足→真实采集资源+统一任务集→跨任务发现，非单纯规模宣传。

## E10-method

[ObjectFolder Benchmark](https://openaccess.thecvf.com/content/CVPR2023/papers/Gao_The_ObjectFolder_Benchmark_Multisensory_Learning_With_Neural_and_Real_Objects_CVPR_2023_paper.pdf)，PDF p.3,4。

定位：`E10-p3-b7`, `E10-p3-b9`, `E10-p4-b6`。

写采集环境、采样标准、测量同步和模态对应；数据构造本身承担方法章节功能。

## E10-related-work

[ObjectFolder Benchmark](https://openaccess.thecvf.com/content/CVPR2023/papers/Gao_The_ObjectFolder_Benchmark_Multisensory_Learning_With_Neural_and_Real_Objects_CVPR_2023_paper.pdf)，PDF p.2。

定位：`E10-p2-b17`, `E10-p2-b19`。

先定位资源覆盖，再专门说明与最近前作的关系。

## E10-conclusion

[ObjectFolder Benchmark](https://openaccess.thecvf.com/content/CVPR2023/papers/Gao_The_ObjectFolder_Benchmark_Multisensory_Learning_With_Neural_and_Real_Objects_CVPR_2023_paper.pdf)，PDF p.8。

定位：`E10-p8-b18`。

概括任务套件与真实资源，给未来使用方向；没有强行声称本方法SOTA。

## E11-introduction

[PhysDreamer](https://arxiv.org/pdf/2404.13026)，PDF p.1,2。

定位：`E11-p1-b8`, `E11-p2-b5`, `E11-p2-b6`, `E11-p2-b7`。

目标交互区别于无条件运动→物性监督难得→视频先验假说→可微模拟与渲染→限定弹性对象。

## E11-experiments

[PhysDreamer](https://arxiv.org/pdf/2404.13026)，PDF p.10,12。

定位：`E11-p10-b3`, `E11-p12-b10`, `E11-p12-b11`, `E11-p12-b12`。

解释配对、视角、初始条件；分别测运动真实性和画面质量；异常偏好须考虑人类知觉偏差。

## E11-discussion

[PhysDreamer](https://arxiv.org/pdf/2404.13026)，PDF p.12。

定位：`E11-p12-b12`。

报告反直觉结果→明确是可能解释→联系模拟近似及已有知觉研究，避免把偏好当物性真值。

## E13-introduction

[SceneHGN](https://arxiv.org/pdf/2302.10237)，PDF p.1,2。

定位：`E13-p1-b10`, `E13-p1-b13`, `E13-p2-b10`, `E13-p2-b1`。

局部子任务进展→布局/几何耦合→联合层次建模→中间功能区域控制复杂度。

## E13-method

[SceneHGN](https://arxiv.org/pdf/2302.10237)，PDF p.3,8。

定位：`E13-p3-b8`, `E13-p8-b10`。

总览层次与条件，明确复用已有部件编码器，只详写新增的对象到房间路径。

## E13-experiments

[SceneHGN](https://arxiv.org/pdf/2302.10237)，PDF p.10,12,15。

定位：`E13-p10-b21`, `E13-p12-b6`, `E13-p15-b9`。

披露基线输入适配；指标解释其测量对象；消融同时考察重建与生成。

## E13-discussion

[SceneHGN](https://arxiv.org/pdf/2302.10237)，PDF p.15,16。

定位：`E13-p15-b13`, `E13-p16-b8`。

依赖标注与表示覆盖边界→可见失败类型→具体设计缺口。

## E14-introduction

[NeuMesh++](https://arxiv.org/pdf/2606.19316)，PDF p.1,2。

定位：`E14-p1-b11`, `E14-p1-b12`, `E14-p2-b19`, `E14-p2-b18`。

创作流程所需编辑能力→表示不兼容→可操作表示→逐项技术困难和设计回应。

## E14-method

[NeuMesh++](https://arxiv.org/pdf/2606.19316)，PDF p.4。

定位：`E14-p4-b55`, `E14-p4-b67`。

先定义每顶点状态及解码，再将表示能力对应编辑操作和实现路径。

## E14-experiments

[NeuMesh++](https://arxiv.org/pdf/2606.19316)，PDF p.8,9。

定位：`E14-p8-b7`, `E14-p9-b13`, `E14-p9-b14`。

区分可编辑基线与纯重建参照；标明非官方实现；几何与纹理编辑分任务检验。

## E14-conclusion

[NeuMesh++](https://arxiv.org/pdf/2606.19316)，PDF p.15。

定位：`E14-p15-b8`。

回到流程兼容与编辑能力，以表示要素解释这些能力的来源。

## E12-introduction

[LayoutVLM](https://openaccess.thecvf.com/content/CVPR2025/papers/Sun_LayoutVLM_Differentiable_Optimization_of_3D_Layout_via_Vision-Language_Models_CVPR_2025_paper.pdf)，PDF p.2。

定位：`E12-p2-b7`, `E12-p2-b9`。

物理合理性与语义一致性双目标→各路线缺口→互补表示及联合优化。

## E12-experiments

[LayoutVLM](https://openaccess.thecvf.com/content/CVPR2025/papers/Sun_LayoutVLM_Differentiable_Optimization_of_3D_Layout_via_Vision-Language_Models_CVPR_2025_paper.pdf)，PDF p.8。

定位：`E12-p8-b17`, `E12-p8-b23`。

微调对照与未见资产范围明确；去模块对照后，解释性因果语言保留不确定性。

## E12-discussion

[LayoutVLM](https://openaccess.thecvf.com/content/CVPR2025/papers/Sun_LayoutVLM_Differentiable_Optimization_of_3D_Layout_via_Vision-Language_Models_CVPR_2025_paper.pdf)，PDF p.8。

定位：`E12-p8-b22`。

简短总结后指出初始化失败，并给更复杂场景的后续方向。

