# 数据集与评测

[Home](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning) · [English](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/benchmarks) · [中文](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/zh/benchmarks)

## 测试时有哪些候选组合？

**闭世界。** 候选标签来自基准指定的已见和留出配对，测试图像可以属于其中任一类。

**开放世界。** 从训练属性与物体的笛卡尔积出发，候选中包含不合理配对。应说明是否使用可行性过滤，以及阈值如何选择。

**开放词表。** 测试图像可以包含一个全新的基元。报告划分时要注明是属性未见、物体未见，还是两者都未见。 [CompCos](https://github.com/ExplainableML/czsl) · [OV-CZSL](https://github.com/ov-czsl/ov-czsl)

## 怎样读 S、U、HM 和 AUC

改变校准偏置会改变模型对已见与未见配对的预测倾向。S 和 U 分别是两组的准确率。在同一偏置下取调和平均数得到 HM。Best HM 是扫描偏置所得的最高 HM，AUC 是整条已见–未见准确率曲线下的面积。两组各自的最高准确率可能出现在不同偏置。

以下 AUC 均来自 DFSP（CVPR 2023）原文的 **t2i** 版本。表 1、表 2 给出了相应候选协议下的结果。

| 候选协议 | MIT-States | UT-Zappos | C-GQA |
| :--- | ---: | ---: | ---: |
| [闭世界 · 表 1](https://openaccess.thecvf.com/content/CVPR2023/papers/Lu_Decomposed_Soft_Prompt_Guided_Fusion_Enhancing_for_Compositional_Zero-Shot_Learning_CVPR_2023_paper.pdf#page=7) | 20.6 | 36.0 | 10.5 |
| [开放世界 · 表 2](https://openaccess.thecvf.com/content/CVPR2023/papers/Lu_Decomposed_Soft_Prompt_Guided_Fusion_Enhancing_for_Compositional_Zero-Shot_Learning_CVPR_2023_paper.pdf#page=8) | 6.8 | 30.3 | 2.40 |

跨论文比较时，还要核对图像编码器、数据划分、适配预算，以及模型是否利用无标签测试图像更新。C-GQA 还需对齐数据版本。 [C-GQA revision](https://github.com/ExplainableML/czsl/issues/3)

## 数据集与划分来源

| 数据集或划分 | 识别任务 | 来源 |
| :--- | :--- | :--- |
| MIT-States | 自然图像中的物体状态。原始数据和 CZSL 划分使用的标签集合不同。 | [论文](https://openaccess.thecvf.com/content_cvpr_2015/html/Isola_Discovering_States_and_2015_CVPR_paper.html) · [数据与划分](https://web.mit.edu/phillipi/Public/states_and_transformations/index.html) |
| UT-Zappos50K | 鞋的材质与类别。复现时使用基线分发的组合划分。 | [论文](https://openaccess.thecvf.com/content_cvpr_2014/html/Yu_Fine-Grained_Visual_Comparisons_2014_CVPR_paper.html) · [数据与划分](https://vision.cs.utexas.edu/projects/finegrained/utzap50k/) |
| C-GQA | 识别场景裁剪图中的属性与物体组合。作者在初版发布后更新过数据。 | [论文](https://openaccess.thecvf.com/content/CVPR2021/html/Naeem_Learning_Graph_Embeddings_for_Compositional_Zero-Shot_Learning_CVPR_2021_paper.html) · [数据与划分](https://github.com/ExplainableML/czsl) |
| AO-CLEVr | 在合成场景中控制颜色与形状的组合。 | [论文](https://proceedings.neurips.cc/paper/2020/hash/1010cedf85f6a7e24b087e63235dc12e-Abstract.html) · [数据与划分](https://github.com/NVlabs/causal_comp) |
| VAW-CZSL | 基于 Visual Attributes in the Wild 构建的属性–物体组合划分。 | [论文](https://arxiv.org/abs/2205.08536) · [数据与划分](https://github.com/nirat1606/OADis) |
| Compositional PartNet | 在三维点云中识别新的物体–部件组合。 | [论文](https://arxiv.org/abs/2111.14673) · [数据与划分](https://github.com/ferjad/3DCZSL) |
| OV-CZSL splits | 部分测试组合包含训练时没有见过的属性或物体。作者公开了 MIT-States、C-GQA、VAW-CZSL 的相应划分。 | [论文](https://openaccess.thecvf.com/content/CVPR2024/html/Saini_Beyond_Seen_Primitive_Concepts_and_Attribute-Object_Compositional_Learning_CVPR_2024_paper.html) · [数据与划分](https://github.com/ov-czsl/ov-czsl) |
| C-Fashion | WARM-CAT 工作发布的服饰组合识别数据。 | [论文](https://doi.org/10.1007/s11263-026-03108-3) · [数据与划分](https://huggingface.co/datasets/BJTUYXD/C-Fashion) |
| MIT-States\* | WARM-CAT 作者发布的清洗版 MIT-States，报告结果时应标明版本。 | [论文](https://doi.org/10.1007/s11263-026-03108-3) · [数据与划分](https://huggingface.co/datasets/BJTUYXD/MIT-States_star) |
| MAC | 测试多个属性和物体的组合。作者同时提供数据、训练代码和评测实现。 | [论文](https://doi.org/10.1109/TMM.2026.3668471) · [数据与划分](https://github.com/xs1317/MAC) |
