# 论文目录

[Home](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning) · [English](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs#topics) · [中文](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/zh#topics) · [Code / 代码](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/code#code)

<a id="topics"></a>

| 研究方向 | 论文数 | 有代码 | 阅读问题 |
| :--- | ---: | ---: | :--- |
| [属性与物体表征](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/zh#topic-primitives) | 25 | 12 | 同一个属性遇到不同物体时，表征该怎样变化？ |
| [图、算子与组合结构](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/zh#topic-graphs) | 13 | 8 | 怎样把两个熟悉的基元组合成一个新概念？ |
| [提示学习与图文对齐](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/zh#topic-prompts) | 20 | 12 | 提示词与适配器怎样保留属性、物体各自的信息？ |
| [原型、检索与合成](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/zh#topic-prototypes) | 14 | 6 | 没见过某个配对，怎样为它构造视觉参照？ |
| [开放世界与可行性](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/zh#topic-open-world) | 10 | 5 | 从所有可能配对中怎样筛出合理候选？ |
| [测试时适配与增量学习](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/zh#topic-adaptation) | 7 | 2 | 看到测试样本或新的组合时，模型可以更新什么？ |
| [数据集、任务拓展与综述](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/zh#topic-benchmarks) | 12 | 7 | 换成未知基元、多属性、视频或三维部件后，任务有何变化？ |

<a id="topic-primitives"></a>

## 属性与物体表征

同一个属性遇到不同物体时，表征该怎样变化？

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| [Decoupling Primitive with Experts: Dynamic Feature Alignment for Compositional Zero-Shot Learning](https://openreview.net/forum?id=hUtTGobe1r) | ICLR 2026 | — |
| [DREAM-CZSL: Disengaged representation and alignment model for CZSL](https://doi.org/10.1016/j.eswa.2026.131680) | Expert Systems with Applications 2026 | — |
| [I2CD: An Invertible Causal Framework for Compositional Zero-Shot Learning via Disentangle-Compose-Disentangle](https://doi.org/10.1609/aaai.v40i15.38221) | AAAI 2026 | — |
| [Semi-Negative Contrastive Subclass Discriminative Network for Compositional Zero-Shot Learning](https://doi.org/10.1109/tip.2026.3671655) | IEEE TIP 2026 | — |
| [A Conditional Probability Framework for Compositional Zero-shot Learning](https://arxiv.org/abs/2507.17377) | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Wu_A_Conditional_Probability_Framework_for_Compositional_Zero-shot_Learning_ICCV_2025_paper.html) | — |
| [AOGN-CZSL: An Attribute- and Object-Guided Network for Compositional Zero-Shot Learning](https://doi.org/10.1016/j.inffus.2025.103096) | Information Fusion 2025 | [GitHub](https://github.com/ybyangjing/AOGN-CZSL) |
| [Disentangling Before Composing: Learning Invariant Disentangled Features for Compositional Zero-Shot Learning](https://doi.org/10.1109/TPAMI.2024.3487222) | IEEE TPAMI 2025 | [GitHub](https://github.com/PRIS-CV/Disentangling-before-Composing) |
| [Imaginary-Connected Embedding in Complex Space for Unseen Attribute-Object Discrimination](https://doi.org/10.1109/TPAMI.2024.3487631) | IEEE TPAMI 2025 | [GitHub](https://github.com/LanchJL/IMAX) |
| [Learning Dual-Stream Conditional Concepts in Compositional Zero-Shot Learning](https://doi.org/10.1109/tpami.2025.3597668) | IEEE TPAMI 2025 | — |
| [Mutual Balancing in State-Object Components for Compositional Zero-Shot Learning](https://arxiv.org/abs/2211.10647) | [Pattern Recognition 2024](https://doi.org/10.1016/j.patcog.2024.110451) | [GitHub](https://github.com/LanchJL/MUST) |
| [A Decomposable Causal View of Compositional Zero-Shot Learning](https://doi.org/10.1109/TMM.2022.3200578) | IEEE TMM 2023 | [GitHub](https://github.com/muliyangm/DeCa) |
| [Hierarchical Visual Primitive Experts for Compositional Zero-Shot Learning](https://arxiv.org/abs/2308.04016) | [ICCV 2023](https://openaccess.thecvf.com/content/ICCV2023/html/Kim_Hierarchical_Visual_Primitive_Experts_for_Compositional_Zero-Shot_Learning_ICCV_2023_paper.html) | [GitHub](https://github.com/HanjaeKim98/CoT) |
| [Isolating Features of Object and Its State for Compositional Zero-Shot Learning](https://doi.org/10.1109/TETCI.2022.3232816) | IEEE TETCI 2023 | — |
| [Learning Attention As Disentangler for Compositional Zero-Shot Learning](https://arxiv.org/abs/2303.15111) | [CVPR 2023](https://openaccess.thecvf.com/content/CVPR2023/html/Hao_Learning_Attention_As_Disentangler_for_Compositional_Zero-Shot_Learning_CVPR_2023_paper.html) | [GitHub](https://github.com/haoosz/ade-czsl) |
| [Learning Attention Propagation for Compositional Zero-Shot Learning](https://arxiv.org/abs/2210.11557) | [WACV 2023](https://openaccess.thecvf.com/content/WACV2023/html/Khan_Learning_Attention_Propagation_for_Compositional_Zero-Shot_Learning_WACV_2023_paper.html) | — |
| [Learning Conditional Attributes for Compositional Zero-Shot Learning](https://arxiv.org/abs/2305.17940) | [CVPR 2023](https://openaccess.thecvf.com/content/CVPR2023/html/Wang_Learning_Conditional_Attributes_for_Compositional_Zero-Shot_Learning_CVPR_2023_paper.html) | [GitHub](https://github.com/wqshmzh/CANet-CZSL) |
| [Leveraging Sub-class Discimination for Compositional Zero-Shot Learning](https://doi.org/10.1609/aaai.v37i1.25168) | AAAI 2023 | — |
| [Bi-Modal Compositional Network for Feature Disentanglement](https://doi.org/10.1109/ICIP46576.2022.9897457) | ICIP 2022 | — |
| [Disentangling Visual Embeddings for Attributes and Objects](https://arxiv.org/abs/2205.08536) | [CVPR 2022](https://openaccess.thecvf.com/content/CVPR2022/html/Saini_Disentangling_Visual_Embeddings_for_Attributes_and_Objects_CVPR_2022_paper.html) | [GitHub](https://github.com/nirat1606/OADis) |
| [Learning Invariant Visual Representations for Compositional Zero-Shot Learning](https://arxiv.org/abs/2206.00415) | [ECCV 2022](https://doi.org/10.1007/978-3-031-20053-3_20) | [GitHub](https://github.com/PRIS-CV/IVR) |
| [Siamese Contrastive Embedding Network for Compositional Zero-Shot Learning](https://arxiv.org/abs/2206.14475) | [CVPR 2022](https://openaccess.thecvf.com/content/CVPR2022/html/Li_Siamese_Contrastive_Embedding_Network_for_Compositional_Zero-Shot_Learning_CVPR_2022_paper.html) | [GitHub](https://github.com/Lxyu617/SCEN-master) |
| [A Contrastive Learning Approach for Compositional Zero-Shot Learning](https://doi.org/10.1145/3462244.3479904) | ICMI 2021 | — |
| [A causal view of compositional zero-shot recognition](https://arxiv.org/abs/2006.14610) | [NeurIPS 2020](https://proceedings.neurips.cc/paper_files/paper/2020/hash/1010cedf85f6a7e24b087e63235dc12e-Abstract.html) | [GitHub](https://github.com/NVlabs/causal_comp) |
| [Learning Unseen Concepts via Hierarchical Decomposition and Composition](https://openaccess.thecvf.com/content_CVPR_2020/html/Yang_Learning_Unseen_Concepts_via_Hierarchical_Decomposition_and_Composition_CVPR_2020_paper.html) | CVPR 2020 | — |
| [Adversarial Fine-Grained Composition Learning for Unseen Attribute-Object Recognition](https://openaccess.thecvf.com/content_ICCV_2019/html/Wei_Adversarial_Fine-Grained_Composition_Learning_for_Unseen_Attribute-Object_Recognition_ICCV_2019_paper.html) | ICCV 2019 | — |

<details>
<summary>阅读笔记</summary>

- **Decoupling Primitive with Experts: Dynamic Feature Alignment for Compositional Zero-Shot Learning** (Xiao Zhang, 2026). 通过专家路由学习多种基元表示，再从中选择与图像相符的语义变体。
- **DREAM-CZSL: Disengaged representation and alignment model for CZSL** (Chuanyue Xiong, 2026). 在视觉编码阶段分离属性和物体特征，再动态融合二者的文本语义。
- **I2CD: An Invertible Causal Framework for Compositional Zero-Shot Learning via Disentangle-Compose-Disentangle** (Zhaoquan Yuan, 2026). 通过可逆网络和反事实干预替换一个基元，同时保留另一个基元。
- **Semi-Negative Contrastive Subclass Discriminative Network for Compositional Zero-Shot Learning** (Yang Liu, 2026). 选择半负样本，并借助子类监督区分长尾数据中的细粒度组合。
- **A Conditional Probability Framework for Compositional Zero-shot Learning** (Peng Wu, 2025). 将组合概率分解成物体概率与给定物体后的属性条件概率。 [项目页](https://github.com/Pieux0/CPF)
- **AOGN-CZSL: An Attribute- and Object-Guided Network for Compositional Zero-Shot Learning** (Jing Yang, 2025). 分别学习属性之间和物体之间的依赖，再结合图像与文本线索识别组合。
- **Disentangling Before Composing: Learning Invariant Disentangled Features for Compositional Zero-Shot Learning** (Tian Zhang, 2025). 先学习基元的不变、解耦视觉特征，再将其组合用于识别。
- **Imaginary-Connected Embedding in Complex Space for Unseen Attribute-Object Discrimination** (Chenyi Jiang, 2025). 在复数空间编码组合，把属性和物体的辨别距离联系起来。
- **Learning Dual-Stream Conditional Concepts in Compositional Zero-Shot Learning** (Qingsheng Wang, 2025). 用视觉和语义两个分支，根据图像及搭配基元调整概念表示。
- **Mutual Balancing in State-Object Components for Compositional Zero-Shot Learning** (Chenyi Jiang, 2024). 根据状态与物体预测的不平衡程度，重新分配训练权重。
- **A Decomposable Causal View of Compositional Zero-Shot Learning** (Muli Yang, 2023，2022 年在线发表). DeCa 从图像生成的因果过程出发，分离识别属性与物体所需的信息。
- **Hierarchical Visual Primitive Experts for Compositional Zero-Shot Learning** (Hanjae Kim, 2023). 物体专家从末层提取特征，再用物体引导的注意力帮助属性专家读取不同层的特征。
- **Isolating Features of Object and Its State for Compositional Zero-Shot Learning** (Aditya Panda, 2023). 模型分两阶段识别物体与状态，从组合图像中分离各自的视觉线索。
- **Learning Attention As Disentangler for Compositional Zero-Shot Learning** (Shaozhe Hao, 2023). 通过跨注意力，从共享属性或共享物体的不同图像中提取对应基元。
- **Learning Attention Propagation for Compositional Zero-Shot Learning** (Muhammad Gul Zain Ali Khan, 2023). CAPE 在视觉与组合表示之间传播注意力，定位与给定属性和物体相关的图像区域。
- **Learning Conditional Attributes for Compositional Zero-Shot Learning** (Qingsheng Wang, 2023). 根据输入图像和识别到的物体生成属性表征，使同一属性可以随物体而变化。
- **Leveraging Sub-class Discimination for Compositional Zero-Shot Learning** (Xiaoming Hu, 2023). 对齐组合表征和解耦表征，使分类器能区分同一基元下的不同子类。
- **Bi-Modal Compositional Network for Feature Disentanglement** (Aditya Panda, 2022). 研究如何借助双模态表示，从组合图像中分离状态与物体线索。
- **Disentangling Visual Embeddings for Attributes and Objects** (Nirat Saini, 2022). OADis 通过相关图像对分离属性与物体的视觉特征，并提供 VAW-CZSL 划分。
- **Learning Invariant Visual Representations for Compositional Zero-Shot Learning** (Tian Zhang, 2022). IVR 研究一个基元与不同搭档组合时，哪些视觉特征仍然有助于识别。
- **Siamese Contrastive Embedding Network for Compositional Zero-Shot Learning** (Xiangyu Li, 2022). SCEN 在孪生嵌入网络中对比不同样本的表示，从组合中分离基元。
- **A Contrastive Learning Approach for Compositional Zero-Shot Learning** (Muhammad Umer Anwaar, 2021). 通过对比监督学习视觉表示，用于识别训练中未见的属性与物体配对。
- **A causal view of compositional zero-shot recognition** (Yuval Atzmon, 2020). 该方法用因果模型区分属性与物体的作用，并在合成 AO-CLEVr 场景上研究组合泛化。
- **Learning Unseen Concepts via Hierarchical Decomposition and Composition** (Muli Yang, 2020). 将概念表示分解为基元，再按层次重新组合以识别未见概念。
- **Adversarial Fine-Grained Composition Learning for Unseen Attribute-Object Recognition** (Kun Wei, 2019). 对抗式细粒度模型刻画同一属性在不同物体上的视觉差异。

</details>

[返回主题](#topics)

<a id="topic-graphs"></a>

## 图、算子与组合结构

怎样把两个熟悉的基元组合成一个新概念？

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| [Compositionality with Primitives: A Unified View from Euclidean to Hyperbolic Vision-Language Models](https://arxiv.org/abs/2610.29811) | WACV 2027 (accepted) | [GitHub](https://github.com/nis-research/Compositionality-with-Primitives) |
| [From Model Patterns to Abstract Semantics in Compositional Zero-Shot Learning](https://arxiv.org/abs/2609.15649) | ICME 2026 | — |
| [Progressive Reasoning with Primitive Correction for Compositional Zero-Shot Learning](https://arxiv.org/abs/2607.05911) | [IJCAI 2026](https://www.ijcai.org/proceedings/2026/115) | — |
| [Concept-Aware Graph Convolutional Network for Compositional Zero-Shot Learning](https://doi.org/10.1109/TNNLS.2025.3528885) | IEEE TNNLS 2025 | — |
| [GNN-based primitive recombination for compositional zero-shot learning](https://doi.org/10.1016/j.imavis.2025.105762) | Image and Vision Computing 2025 | — |
| [LOGICZSL: Exploring Logic-induced Representation for Compositional Zero-shot Learning](https://openaccess.thecvf.com/content/CVPR2025/html/Wu_LOGICZSL_Exploring_Logic-induced_Representation_for_Compositional_Zero-shot_Learning_CVPR_2025_paper.html) | CVPR 2025 | — |
| [Learning Single/Multi-Attribute of Object with Symmetry and Group](https://arxiv.org/abs/2110.04603) | [IEEE TPAMI 2022](https://doi.org/10.1109/TPAMI.2021.3119406) | [GitHub](https://github.com/DirtyHarryLYL/SymNet) |
| [Relation-aware Compositional Zero-shot Learning for Attribute-Object Pair Recognition](https://arxiv.org/abs/2108.04603) | [IEEE TMM 2022](https://doi.org/10.1109/TMM.2021.3104411) | [GitHub](https://github.com/daoyuan98/Relation-CZSL) |
| [Learning Graph Embeddings for Compositional Zero-Shot Learning](https://arxiv.org/abs/2102.01987) | [CVPR 2021](https://openaccess.thecvf.com/content/CVPR2021/html/Naeem_Learning_Graph_Embeddings_for_Compositional_Zero-Shot_Learning_CVPR_2021_paper.html) | [GitHub](https://github.com/ExplainableML/czsl) |
| [Symmetry and Group in Attribute-Object Compositions](https://openaccess.thecvf.com/content_CVPR_2020/html/Li_Symmetry_and_Group_in_Attribute-Object_Compositions_CVPR_2020_paper.html) | CVPR 2020 | [GitHub](https://github.com/DirtyHarryLYL/SymNet) |
| [Task-Driven Modular Networks for Zero-Shot Compositional Learning](https://openaccess.thecvf.com/content_ICCV_2019/html/Purushwalkam_Task-Driven_Modular_Networks_for_Zero-Shot_Compositional_Learning_ICCV_2019_paper.html) | ICCV 2019 | [GitHub](https://github.com/facebookresearch/taskmodularnets) |
| [Attributes as Operators: Factorizing Unseen Attribute-Object Compositions](https://arxiv.org/abs/1803.09851) | [ECCV 2018](https://doi.org/10.1007/978-3-030-01246-5_11) | [GitHub](https://github.com/Tushar-N/attributes-as-operators) |
| [From Red Wine to Red Tomato: Composition with Context](https://openaccess.thecvf.com/content_cvpr_2017/html/Misra_From_Red_Wine_CVPR_2017_paper.html) | CVPR 2017 | [GitHub](https://github.com/imisra/composing_cvpr17) |

<details>
<summary>阅读笔记</summary>

- **Compositionality with Primitives: A Unified View from Euclidean to Hyperbolic Vision-Language Models** (Puru Vaish, 2027). 在 MIT-States、VAW-CZSL、UT-Zappos50K 和 Clothing16K 的测试划分上，用全部属性–物体配对作候选，比较不同嵌入几何下的基元与组合表示。代码包含评测实现。
- **From Model Patterns to Abstract Semantics in Compositional Zero-Shot Learning** (Weize Li, 2026). 借助完形填空推理提取抽象语义，再据此重排候选组合。
- **Progressive Reasoning with Primitive Correction for Compositional Zero-Shot Learning** (Ziyi Chen, 2026). 训练多模态语言模型，利用分步奖励，让属性与物体的预测相互校正。
- **Concept-Aware Graph Convolutional Network for Compositional Zero-Shot Learning** (Yang Liu, 2025). 对共享基元的输入做交叉注意力，再用未见配对的可行性估计给概念图的边加权。
- **GNN-based primitive recombination for compositional zero-shot learning** (Fuqin Deng, 2025). 把视觉属性和物体特征映射到独立空间，在构造配对时通过图上的消息传递重组特征。
- **LOGICZSL: Exploring Logic-induced Representation for Compositional Zero-shot Learning** (Peng Wu, 2025). 把语言模型给出的基元关系转换成逻辑规则，并用训练样本约束这些规则。 [项目页](https://github.com/Pieux0/LOGICZSL)
- **Learning Single/Multi-Attribute of Object with Symmetry and Group** (Yong-Lu Li, 2022，2021 年在线发表). 将对称性建模从单个属性扩展到同一物体的多属性组合。
- **Relation-aware Compositional Zero-shot Learning for Attribute-Object Pair Recognition** (Ziwei Xu, 2022，2021 年在线发表). 利用属性和物体之间的关系，建模它们的表示怎样随组合上下文变化。
- **Learning Graph Embeddings for Compositional Zero-Shot Learning** (Muhammad Ferjad Naeem, 2021). CGE 通过图连接基元与组合，并引入组合识别基准 C-GQA。
- **Symmetry and Group in Attribute-Object Compositions** (Yong-Lu Li, 2020). SymNet 将添加与移除属性建模为作用在物体表示上的变换。
- **Task-Driven Modular Networks for Zero-Shot Compositional Learning** (Senthil Purushwalkam, 2019). 模型根据候选属性与物体组合选择计算模块，以适应不同组合的识别任务。
- **Attributes as Operators: Factorizing Unseen Attribute-Object Compositions** (Tushar Nagarajan, 2018). 将属性学习为作用在物体嵌入上的算子，使学到的变换可迁移至其他物体。
- **From Red Wine to Red Tomato: Composition with Context** (Ishan Misra, 2017). 把属性与物体的分类器组合起来，以识别训练中未见的配对。

</details>

[返回主题](#topics)

<a id="topic-prompts"></a>

## 提示学习与图文对齐

提示词与适配器怎样保留属性、物体各自的信息？

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| [Alignment and disentanglement with adaptive-weighted optimal transport for compositional zero-shot learning](https://doi.org/10.1016/j.knosys.2026.116566) | Knowledge-Based Systems 2026 | — |
| [Bridging the Modality Gap in Compositional Zero-Shot Learning via Sparse Alignment and Unimodal Memory Bank](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Bridging_the_Modality_Gap_in_Compositional_Zero-Shot_Learning_via_Sparse_CVPR_2026_paper.html) | CVPR 2026 | — |
| [DIFFCZSL: Compositional Zero-Shot Learning Regularized by Diffusion Representations](https://arxiv.org/abs/2608.19871) | arXiv 2026 | — |
| [Edge-Efficient Compositional Recognition via Disentangled Prompt Tuning of Frozen Vision-Language Models](https://www.sciltp.com/journals/eis/articles/2606004315) | Edge Intelligence and Systems 2026 | — |
| [Primitive Memory Networks with Qualified Prompts for Compositional Zero-Shot Learning](https://doi.org/10.1109/TIP.2026.3748354) | IEEE TIP 2026 | [GitHub](https://github.com/YtJin-git/PMNQP) |
| [Compositional Zero-shot Learning via Progressive Language-based Observations](https://arxiv.org/abs/2311.14749) | [ACM MM 2025](https://doi.org/10.1145/3746027.3755208) | — |
| [Compositional Zero-Shot Learning with Contextualized Cues and Adaptive Contrastive Training](https://arxiv.org/abs/2412.07161) | [ACM MM 2025](https://doi.org/10.1145/3746027.3755492) | — |
| [Leveraging MLLM Embeddings and Attribute Smoothing for Compositional Zero-Shot Learning](https://arxiv.org/abs/2411.12584) | [IJCAI 2025](https://www.ijcai.org/proceedings/2025/243) | [GitHub](https://github.com/xud-yan/Trident) |
| [MSCI: Addressing CLIP's Inherent Limitations for Compositional Zero-Shot Learning](https://arxiv.org/abs/2505.10289) | [IJCAI 2025](https://www.ijcai.org/proceedings/2025/224) | [GitHub](https://github.com/ltpwy/MSCI) |
| [Multi-Modal Prompts With Primitives Enhancement for Compositional Zero-Shot Learning](https://doi.org/10.1109/tcsvt.2025.3577246) | IEEE TCSVT 2025 | [GitHub](https://github.com/YtJin-git/MPPE) |
| [Preserving text space integrity for robust compositional zero-shot learning via mixture of pretrained experts](https://doi.org/10.1016/j.neucom.2024.128773) | Neurocomputing 2025 | — |
| [TsCA: On the Semantic Consistency Alignment via Conditional Transport for Compositional Zero-Shot Learning](https://arxiv.org/abs/2408.08703) | [IJCAI 2025](https://www.ijcai.org/proceedings/2025/624) | [GitHub](https://github.com/keepgoingjkg/TsCA) |
| [CAILA: Concept-Aware Intra-Layer Adapters for Compositional Zero-Shot Learning](https://arxiv.org/abs/2305.16681) | [WACV 2024](https://openaccess.thecvf.com/content/WACV2024/html/Zheng_CAILA_Concept-Aware_Intra-Layer_Adapters_for_Compositional_Zero-Shot_Learning_WACV_2024_paper.html) | [GitHub](https://github.com/zhaohengz/CAILA) |
| [GIPCOL: Graph-Injected Soft Prompting for Compositional Zero-Shot Learning](https://arxiv.org/abs/2311.05729) | [WACV 2024](https://openaccess.thecvf.com/content/WACV2024/html/Xu_GIPCOL_Graph-Injected_Soft_Prompting_for_Compositional_Zero-Shot_Learning_WACV_2024_paper.html) | [GitHub](https://github.com/HLR/GIPCOL) |
| [Prompting Language-Informed Distribution for Compositional Zero-Shot Learning](https://arxiv.org/abs/2305.14428) | [ECCV 2024](https://doi.org/10.1007/978-3-031-72630-9_7) | [GitHub](https://github.com/Cogito2012/PLID) |
| [Troika: Multi-Path Cross-Modal Traction for Compositional Zero-Shot Learning](https://arxiv.org/abs/2303.15230) | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Huang_Troika_Multi-Path_Cross-Modal_Traction_for_Compositional_Zero-Shot_Learning_CVPR_2024_paper.html) | [GitHub](https://github.com/bighuang624/Troika) |
| [Decomposed Soft Prompt Guided Fusion Enhancing for Compositional Zero-Shot Learning](https://arxiv.org/abs/2211.10681) | [CVPR 2023](https://openaccess.thecvf.com/content/CVPR2023/html/Lu_Decomposed_Soft_Prompt_Guided_Fusion_Enhancing_for_Compositional_Zero-Shot_Learning_CVPR_2023_paper.html) | [GitHub](https://github.com/shawnluxc/DFSP) |
| [DRPT: Disentangled and Recurrent Prompt Tuning for Compositional Zero-Shot Learning](https://arxiv.org/abs/2305.01239) | arXiv 2023 | [GitHub](https://github.com/shawnluxc/DRPT) |
| [Hierarchical Prompt Learning for Compositional Zero-Shot Recognition](https://ijcai.org/proceedings/2023/163) | IJCAI 2023 | — |
| [Learning to Compose Soft Prompts for Compositional Zero-Shot Learning](https://arxiv.org/abs/2204.03574) | [ICLR 2023](https://openreview.net/forum?id=S8-A2FXnIh) | [GitHub](https://github.com/BatsResearch/csp) |

<details>
<summary>阅读笔记</summary>

- **Alignment and disentanglement with adaptive-weighted optimal transport for compositional zero-shot learning** (Zhong Peng, 2026). 使用自适应加权最优传输同时完成基元解耦与跨模态对齐。
- **Bridging the Modality Gap in Compositional Zero-Shot Learning via Sparse Alignment and Unimodal Memory Bank** (Yang Zhang, 2026). 将图像块与文本基元稀疏对齐，并用单模态记忆库补充跨模态匹配。
- **DIFFCZSL: Compositional Zero-Shot Learning Regularized by Diffusion Representations** (Hangyu Tian, 2026). 训练时用扩散模型的中间特征监督 CLIP 图文对齐，推理仍使用原识别模型。
- **Edge-Efficient Compositional Recognition via Disentangled Prompt Tuning of Frozen Vision-Language Models** (Xiaocheng Lu, 2026). PDRPT 先分别更新物体与状态提示，再联合调整，同时保持与冻结的 CLIP 文本空间对齐。
- **PMNQP** (Yutang Jin, 2026). 将每个基元的多种文本描述与记录外观差异的视觉记忆结合起来。
- **Compositional Zero-shot Learning via Progressive Language-based Observations** (Lin Li, 2025). 先选择观察属性还是物体，再根据先观察到的基元预测组合。
- **Compositional Zero-Shot Learning with Contextualized Cues and Adaptive Contrastive Training** (Yun Li, 2025). 结合预测物体的上下文与自适应对比训练，加强属性与物体的绑定。
- **Leveraging MLLM Embeddings and Attribute Smoothing for Compositional Zero-Shot Learning** (Xudong Yan, 2025). 用多模态语言模型的嵌入与属性标签平滑辅助基元解耦。
- **MSCI: Addressing CLIP's Inherent Limitations for Compositional Zero-Shot Learning** (Yue Wang, 2025). 分阶段把 CLIP 视觉中间层的局部与全局信号注入文本表示。
- **Multi-Modal Prompts With Primitives Enhancement for Compositional Zero-Shot Learning** (Yutang Jin, 2025). 训练时用物体掩码引导视觉提示，再重组基元文本特征预测配对。
- **Preserving text space integrity for robust compositional zero-shot learning via mixture of pretrained experts** (Zehua Hao, 2025). 保留各专家的文本分类空间，用可学习门控融合冻结预训练专家的类别分数。
- **TsCA: On the Semantic Consistency Alignment via Conditional Transport for Compositional Zero-Shot Learning** (Miaoge Li, 2025). 在图像块、基元和组合之间做条件传输，用循环一致性约束三者的对齐。
- **CAILA: Concept-Aware Intra-Layer Adapters for Compositional Zero-Shot Learning** (Zhaoheng Zheng, 2024). CAILA 在 CLIP 编码器内部插入适配器，分别提取属性、物体与组合特征。
- **GIPCOL: Graph-Injected Soft Prompting for Compositional Zero-Shot Learning** (Guangyue Xu, 2024). 根据已见组合建图，更新 CLIP 软提示中的属性与物体嵌入。
- **Prompting Language-Informed Distribution for Compositional Zero-Shot Learning** (Wentao Bao, 2024). PLID 利用语言描述构造分布，让同一种属性与物体组合具有多种文本上下文。
- **Troika: Multi-Path Cross-Modal Traction for Compositional Zero-Shot Learning** (Siteng Huang, 2024). Troika 同时建立基元与组合预测路径，并利用图像特征调整文本表示。
- **Decomposed Soft Prompt Guided Fusion Enhancing for Compositional Zero-Shot Learning** (Xiaocheng Lu, 2023). DFSP 将文本提示分解为状态与物体特征，再分别与图像特征融合。
- **DRPT: Disentangled and Recurrent Prompt Tuning for Compositional Zero-Shot Learning** (Xiaocheng Lu, 2023). 该方法轮流更新状态词元和物体词元，以减轻两者在提示学习中的相互干扰。
- **Hierarchical Prompt Learning for Compositional Zero-Shot Recognition** (Henan Wang, 2023). 为状态、物体及其组合分别学习提示，再融合三路预测。
- **Learning to Compose Soft Prompts for Compositional Zero-Shot Learning** (Nihal V. Nayak, 2023). CSP 为每个基元学习一个词元，测试时将它们拼成未见组合的 CLIP 提示。

</details>

[返回主题](#topics)

<a id="topic-prototypes"></a>

## 原型、检索与合成

没见过某个配对，怎样为它构造视觉参照？

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| [FlowComposer: Composable Flows for Compositional Zero-Shot Learning](https://arxiv.org/abs/2603.16641) | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/He_FlowComposer_Composable_Flows_for_Compositional_Zero-Shot_Learning_CVPR_2026_paper.html) | — |
| [Learning clique-based inter-class affinity for compositional zero-shot learning](https://doi.org/10.1016/j.patcog.2025.112819) | Pattern Recognition 2026 | [GitHub](https://github.com/LanchJL/CIA-CZSL) |
| [LGPro: Language-Guided Prototype Discovery for Compositional Zero-Shot Learning](https://openreview.net/forum?id=WvvVykgPDL) | CompLearn Workshop at ICML 2026 | — |
| [Multi-Modal Primitive Retrieval for Compositional Zero-Shot Learning](https://link.springer.com/article/10.1007/s11263-026-02763-w) | IJCV 2026 | — |
| [Prototype-Conditioned Imagination for Compositional Zero-Shot Learning](https://link.springer.com/chapter/10.1007/978-3-032-37490-5_15) | ECCV 2026 | — |
| [Semantically guided dynamic visual prototype refinement for compositional zero-shot learning](https://arxiv.org/abs/2501.07114) | [Neurocomputing 2026](https://doi.org/10.1016/j.neucom.2026.132775) | — |
| [Shift by Analogy for Compositional Zero-Shot Learning](https://arxiv.org/abs/2611.30342) | arXiv 2026 | [GitHub](https://github.com/ashmentlzw/Shift-by-Analogy) |
| [Exploring Transferable Homogenous Groups for Compositional Zero-Shot Learning](https://www.ijcai.org/proceedings/2025/679) | IJCAI 2025 | — |
| [Learning Clustering-based Prototypes for Compositional Zero-Shot Learning](https://arxiv.org/abs/2502.06501) | [ICLR 2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/10b99813d5992673da90a499b6bcd5f0-Abstract-Conference.html) | [GitHub](https://github.com/quhongyu/ClusPro) |
| [Learning Visual Proxy for Compositional Zero-Shot Learning](https://arxiv.org/abs/2501.13859) | [ICCV 2025](https://openaccess.thecvf.com/content/ICCV2025/html/Zhang_Learning_Visual_Proxy_for_Compositional_Zero-Shot_Learning_ICCV_2025_paper.html) | [GitHub](https://github.com/zhangshiyu1209/VP_CMJL) |
| [MRSP: Learn Multi-Representations of Single Primitive for Compositional Zero-Shot Learning](https://www.ecva.net/papers/eccv_2024/papers_ECCV/html/8153_ECCV_2024_paper.php) | ECCV 2024 | — |
| [Retrieval-Augmented Primitive Representations for Compositional Zero-Shot Learning](https://doi.org/10.1609/aaai.v38i3.28043) | AAAI 2024 | [GitHub](https://github.com/jingchenchen/RAPR) |
| [Independent Prototype Propagation for Zero-Shot Compositionality](https://arxiv.org/abs/2106.00305) | [NeurIPS 2021](https://proceedings.neurips.cc/paper_files/paper/2021/hash/584b98aac2dddf59ee2cf19ca4ccb75e-Abstract.html) | [GitHub](https://github.com/FrankRuis/ProtoProp) |
| [Recognizing Unseen Attribute-Object Pair with Generative Model](https://doi.org/10.1609/aaai.v33i01.33018811) | AAAI 2019 | — |

<details>
<summary>阅读笔记</summary>

- **FlowComposer** (Zhenqi He, 2026). 在嵌入空间学习属性与物体各自的速度场，再将它们组合用于识别。 [项目页](https://hkust-longgroup.github.io/FlowComposer/)
- **Learning clique-based inter-class affinity for compositional zero-shot learning** (Chenyi Jiang, 2026). 用相关组合类别构造团结构，约束视觉与语义特征的对齐。
- **LGPro: Language-Guided Prototype Discovery for Compositional Zero-Shot Learning** (Anna-Alina Bondarets, 2026). 聚类各基元的语言描述，据此初始化视觉原型并分配每个基元的原型数量。
- **Multi-Modal Primitive Retrieval for Compositional Zero-Shot Learning** (Chenchen Jing, 2026). 从训练图像和基元文本描述中检索相关表征，增强待识别图像的特征。
- **Prototype-Conditioned Imagination for Compositional Zero-Shot Learning** (Yifan Zhu, 2026). 先对齐并分离基元，再用属性原型调制物体特征来生成组合表示。
- **Semantically guided dynamic visual prototype refinement for compositional zero-shot learning** (Zhong Peng, 2026). 以语义原型为固定锚点，更新用于区分类别的视觉原型。
- **Shift by Analogy** (Zanwu Liu, 2026). 从已见图文特征的残差中提取属性变化，将其迁移到目标物体，为未见组合构造视觉原型。
- **Exploring Transferable Homogenous Groups for Compositional Zero-Shot Learning** (Zhijie Rao, 2025). 把视觉性质相近的类别分组，为同一基元学习多个子群中心。
- **Learning Clustering-based Prototypes for Compositional Zero-Shot Learning** (Hongyu Qu, 2025). 在每个基元内部聚类，让同一属性或物体保留多个原型。
- **Learning Visual Proxy for Compositional Zero-Shot Learning** (Shiyu Zhang, 2025). 用文本初始化属性、物体和组合的视觉原型，再用图像特征细化。
- **MRSP: Learn Multi-Representations of Single Primitive for Compositional Zero-Shot Learning** (Dongyao Jiang, 2024). 让图像分别关注状态、物体和组合的多个候选表示。
- **Retrieval-Augmented Primitive Representations for Compositional Zero-Shot Learning** (Chenchen Jing, 2024). 从训练样本的属性库和物体库分别检索特征，补充查询图像的表示。
- **Independent Prototype Propagation for Zero-Shot Compositionality** (Frank Ruis, 2021). ProtoProp 传播类别原型，并显式鼓励基元表示相互独立。
- **Recognizing Unseen Attribute-Object Pair with Generative Model** (Zhixiong Nan, 2019). 为未见属性与物体组合生成表示，再利用这些表示进行识别。

</details>

[返回主题](#topics)

<a id="topic-open-world"></a>

## 开放世界与可行性

从所有可能配对中怎样筛出合理候选？

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| [Seeing the Unseen: Composing Outliers for Compositional Zero-Shot Learning](https://www.ijcai.org/proceedings/2025/143) | IJCAI 2025 | — |
| [Unified Framework for Open-World Compositional Zero-Shot Learning](https://arxiv.org/abs/2412.04083) | [WACV 2025](https://openaccess.thecvf.com/content/WACV2025/html/Jayasekara_Unified_Framework_for_Open-World_Compositional_Zero-Shot_Learning_WACV_2025_paper.html) | [GitHub](https://github.com/hirunima/OWCZSL) |
| [Context-based and Diversity-driven Specificity in Compositional Zero-Shot Learning](https://arxiv.org/abs/2402.17251) | [CVPR 2024](https://openaccess.thecvf.com/content/CVPR2024/html/Li_Context-based_and_Diversity-driven_Specificity_in_Compositional_Zero-Shot_Learning_CVPR_2024_paper.html) | — |
| [Learning Graph Embeddings for Open World Compositional Zero-Shot Learning](https://arxiv.org/abs/2105.01017) | [IEEE TPAMI 2024](https://doi.org/10.1109/TPAMI.2022.3163667) | [GitHub](https://github.com/ExplainableML/co-cge) |
| [ProCC: Progressive Cross-Primitive Compatibility for Open-World Compositional Zero-Shot Learning](https://arxiv.org/abs/2211.12417) | [AAAI 2024](https://doi.org/10.1609/aaai.v38i11.29164) | [GitHub](https://github.com/huofushuo/procc) |
| [Simple Primitives With Feasibility- and Contextuality-Dependence for Open-World Compositional Zero-Shot Learning](https://arxiv.org/abs/2211.02895) | [IEEE TPAMI 2024](https://doi.org/10.1109/TPAMI.2023.3323012) | — |
| [Distilled Reverse Attention Network for Open-world Compositional Zero-Shot Learning](https://arxiv.org/abs/2303.00404) | [ICCV 2023](https://openaccess.thecvf.com/content/ICCV2023/html/Li_Distilled_Reverse_Attention_Network_for_Open-world_Compositional_Zero-Shot_Learning_ICCV_2023_paper.html) | — |
| [KG-SP: Knowledge Guided Simple Primitives for Open World Compositional Zero-Shot Learning](https://arxiv.org/abs/2205.06784) | [CVPR 2022](https://openaccess.thecvf.com/content/CVPR2022/html/Karthik_KG-SP_Knowledge_Guided_Simple_Primitives_for_Open_World_Compositional_Zero-Shot_CVPR_2022_paper.html) | [GitHub](https://github.com/explainableml/kg-sp) |
| [On Leveraging Variational Graph Embeddings for Open World Compositional Zero-Shot Learning](https://arxiv.org/abs/2204.11848) | [ACM MM 2022](https://doi.org/10.1145/3503161.3547798) | — |
| [Open World Compositional Zero-Shot Learning](https://arxiv.org/abs/2101.12609) | [CVPR 2021](https://openaccess.thecvf.com/content/CVPR2021/html/Mancini_Open_World_Compositional_Zero-Shot_Learning_CVPR_2021_paper.html) | [GitHub](https://github.com/ExplainableML/czsl) |

<details>
<summary>阅读笔记</summary>

- **Seeing the Unseen: Composing Outliers for Compositional Zero-Shot Learning** (Chenchen Jing, 2025). 由训练基元合成未见组合的离群样本，学习对已见和未见配对采用不同识别策略。
- **Unified Framework for Open-World Compositional Zero-Shot Learning** (Hirunima Jayasekara, 2025). 融合独立的基元预测与联合配对分数，并缩小开放世界候选搜索范围。
- **Context-based and Diversity-driven Specificity in Compositional Zero-Shot Learning** (Yun Li, 2024). 根据上下文与搭配物体的多样性评估属性特异性，再筛选开放世界候选组合。
- **Learning Graph Embeddings for Open World Compositional Zero-Shot Learning** (Massimiliano Mancini, 2024，2022 年在线发表). Co-CGE 在图嵌入中引入组合可行性，为开放世界的完整候选集打分。
- **ProCC: Progressive Cross-Primitive Compatibility for Open-World Compositional Zero-Shot Learning** (Fushuo Huo, 2024). 用可训练记忆建模基元间的视觉相容性，逐步训练基元分类器。
- **Simple Primitives With Feasibility- and Contextuality-Dependence for Open-World Compositional Zero-Shot Learning** (Zhe Liu, 2024). 在开放世界评分中同时考虑组合可行性与基元之间的上下文依赖。
- **Distilled Reverse Attention Network for Open-world Compositional Zero-Shot Learning** (Yun Li, 2023). 反向注意力与知识蒸馏共同监督基元特征的分离，再用于开放世界识别。
- **KG-SP: Knowledge Guided Simple Primitives for Open World Compositional Zero-Shot Learning** (Shyamgopal Karthik, 2022). KG-SP 利用外部知识估计基元组合的可行性，处理开放候选集中的不合理组合。
- **On Leveraging Variational Graph Embeddings for Open World Compositional Zero-Shot Learning** (Muhammad Umer Anwaar, 2022). 该方法将组合的变分图嵌入与图像表示映射到同一空间，进行开放世界识别。
- **Open World Compositional Zero-Shot Learning** (Massimiliano Mancini, 2021). CompCos 估计组合的可行性，从而识别预先筛选的候选列表之外的配对。

</details>

[返回主题](#topics)

<a id="topic-adaptation"></a>

## 测试时适配与增量学习

看到测试样本或新的组合时，模型可以更新什么？

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| [Composition-Incremental Learning for Compositional Generalization](https://doi.org/10.1609/aaai.v40i8.37605) | AAAI 2026 | — |
| [MLDA: Test-Time Multi-Level Adaptation with Dynamic Alignment for Compositional Zero-Shot Learning](https://www.ijcai.org/proceedings/2026/149) | IJCAI 2026 | — |
| [PRISM: Primitive-Integrated Separable Modulation with Priority Visual Memory Queue for Compositional Zero-Shot Learning](https://arxiv.org/abs/2611.19828) | arXiv 2026 | — |
| [WARM-CAT: Warm-Started Test-Time Comprehensive Knowledge Accumulation for Compositional Zero-Shot Learning](https://arxiv.org/abs/2602.23114) | [IJCV 2026](https://link.springer.com/article/10.1007/s11263-026-03108-3) | — |
| [TOMCAT: Test-time Comprehensive Knowledge Accumulation for Compositional Zero-Shot Learning](https://arxiv.org/abs/2510.20162) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/87eaaa8605a1a472d9a9756e7500517b-Abstract-Conference.html) | [GitHub](https://github.com/xud-yan/TOMCAT) |
| [Continual Compositional Zero-Shot Learning](https://www.ijcai.org/proceedings/2024/191) | IJCAI 2024 | — |
| [Not Just Object, But State: Compositional Incremental Learning without Forgetting](https://proceedings.neurips.cc/paper_files/paper/2024/hash/deddcfbf08f57489b0088b71a00db640-Abstract-Conference.html) | NeurIPS 2024 | [GitHub](https://github.com/Yanyi-Zhang/CompILer) |

<details>
<summary>阅读笔记</summary>

- **Composition-Incremental Learning for Compositional Generalization** (Zhen Li, 2026). 研究训练组合逐步到来时，模型对未见组合的泛化能力。
- **MLDA: Test-Time Multi-Level Adaptation with Dynamic Alignment for Compositional Zero-Shot Learning** (Miaoge Li, 2026). 在测试流中累积组合与基元原型，并用最优传输对齐不同视觉视角和语言描述。
- **PRISM: Primitive-Integrated Separable Modulation with Priority Visual Memory Queue for Compositional Zero-Shot Learning** (Jianhua Wang, 2026). 在无标签测试流上分别更新组合、属性和物体原型，并使用容量受限的视觉记忆。
- **WARM-CAT** (Xudong Yan, 2026). 用已见样本和推断出的未见组合原型初始化测试记忆队列，并发布 C-Fashion 和重新整理的 MIT-States*。
- **TOMCAT: Test-time Comprehensive Knowledge Accumulation for Compositional Zero-Shot Learning** (Xudong Yan, 2025). 测试时用无标签观测和高置信图像队列更新图文原型。
- **Continual Compositional Zero-Shot Learning** (Yang Zhang, 2024). 提出持续组合零样本学习，按学习阶段逐渐扩大已知基元词表。
- **Not Just Object, But State: Compositional Incremental Learning without Forgetting** (Yanyi Zhang, 2024). 在相邻的增量识别协议中，每个阶段引入新的配对类别，基元可以再次出现。作者发布了服饰与鞋类两套阶段划分。

</details>

[返回主题](#topics)

<a id="topic-benchmarks"></a>

## 数据集、任务拓展与综述

换成未知基元、多属性、视频或三维部件后，任务有何变化？

| 论文 | 发表渠道 | 代码 |
| :--- | :--- | :--- |
| [MAC: A Benchmark for Multiple Attributes Compositional Zero-Shot Learning](https://arxiv.org/abs/2406.12757) | [IEEE TMM 2026](https://doi.org/10.1109/tmm.2026.3668471) | [GitHub](https://github.com/xs1317/MAC) |
| [Partially Supervised Compositional Zero-Shot Learning by Class-Balanced Distribution Alignment](https://doi.org/10.1109/tip.2026.3664762) | IEEE TIP 2026 | — |
| [Structure-aware Prompt Adaptation from Seen to Unseen for Open-Vocabulary Compositional Zero-Shot Learning](https://arxiv.org/abs/2603.03815) | [IEEE TMM 2026](https://doi.org/10.1109/TMM.2026.3710110) | [GitHub](https://github.com/ZHlo-404/SPA) |
| [Beyond Image Classification: A Video Benchmark and Dual-Branch Hybrid Discrimination Framework for Compositional Zero-Shot Learning](https://openaccess.thecvf.com/content/CVPR2025/html/Jiang_Beyond_Image_Classification_A_Video_Benchmark_and_Dual-Branch_Hybrid_Discrimination_CVPR_2025_paper.html) | CVPR 2025 | — |
| [Compositional Zero-Shot Learning: A Survey](https://arxiv.org/abs/2510.11106) | arXiv 2025 | — |
| [A Dynamic Learning Method towards Realistic Compositional Zero-Shot Learning](https://doi.org/10.1609/aaai.v38i3.28000) | AAAI 2024 | [GitHub](https://github.com/hxm97/Dynamic-RCZSL) |
| [Beyond Seen Primitive Concepts and Attribute-Object Compositional Learning](https://openaccess.thecvf.com/content/CVPR2024/html/Saini_Beyond_Seen_Primitive_Concepts_and_Attribute-Object_Compositional_Learning_CVPR_2024_paper.html) | CVPR 2024 | [GitHub](https://github.com/ov-czsl/ov-czsl) |
| [Revealing the Proximate Long-Tail Distribution in Compositional Zero-Shot Learning](https://arxiv.org/abs/2312.15923) | [AAAI 2024](https://doi.org/10.1609/aaai.v38i3.28026) | [GitHub](https://github.com/LanchJL/ProLT) |
| [Learning to Infer Unseen Single-/Multi-Attribute-Object Compositions With Graph Networks](https://doi.org/10.1109/TPAMI.2023.3273712) | IEEE TPAMI 2023 | — |
| [Reference-Limited Compositional Zero-Shot Learning](https://arxiv.org/abs/2208.10046) | [ICMR 2023](https://doi.org/10.1145/3591106.3592225) | — |
| [3D Compositional Zero-shot Learning with DeCompositional Consensus](https://arxiv.org/abs/2111.14673) | [ECCV 2022](https://www.ecva.net/papers/eccv_2022/papers_ECCV/html/933_ECCV_2022_paper.php) | [GitHub](https://github.com/ferjad/3DCZSL) |
| [Compositional Zero-Shot Learning via Fine-Grained Dense Feature Composition](https://proceedings.neurips.cc/paper_files/paper/2020/hash/e58cc5ca94270acaceed13bc82dfedf7-Abstract.html) | NeurIPS 2020 | [GitHub](https://github.com/hbdat/neurIPS20_CompositionZSL) |

<details>
<summary>阅读笔记</summary>

- **MAC: A Benchmark for Multiple Attributes Compositional Zero-Shot Learning** (Shuo Xu, 2026). 为同一物体标注多个属性，构建高阶组合识别基准并提供相应基线。
- **Partially Supervised Compositional Zero-Shot Learning by Class-Balanced Distribution Alignment** (Aditya Panda, 2026). 在训练图像只有状态标签或物体标签的条件下，使用类均衡分布对齐完成识别。
- **Structure-aware Prompt Adaptation from Seen to Unseen for Open-Vocabulary Compositional Zero-Shot Learning** (Yihang Duan, 2026). 将已见基元的提示结构迁移到新基元，在开放词表中识别属性与物体组合。
- **Beyond Image Classification: A Video Benchmark and Dual-Branch Hybrid Discrimination Framework for Compositional Zero-Shot Learning** (Dongyao Jiang, 2025). 提出 C-EgoExo 视频基准，并在图像和视频组合识别上验证双分支解码器。
- **Compositional Zero-Shot Learning: A Survey** (Ans Munir, 2025). 按分解与组合基元的方法梳理文献，并介绍任务设置与评测协议的演变。 [项目页](https://github.com/ans92/Compositional-Zero-Shot-Learning)
- **A Dynamic Learning Method towards Realistic Compositional Zero-Shot Learning** (Xiaoming Hu, 2024). 重新标注并扩展 MIT-States，在同一协议中测试新基元、新组合与新视觉域。
- **Beyond Seen Primitive Concepts and Attribute-Object Compositional Learning** (Nirat Saini, 2024). 在三个数据集上构造开放词表划分，测试含全新属性或物体的组合。 [项目页](https://ov-czsl.github.io/)
- **Revealing the Proximate Long-Tail Distribution in Compositional Zero-Shot Learning** (Chenyi Jiang, 2024). 从属性与物体配对的近似长尾分布分析组合预测偏差。
- **Learning to Infer Unseen Single-/Multi-Attribute-Object Compositions With Graph Networks** (Hui Chen, 2023). 将组合扩展到同一物体的多个属性，提出 MAD 数据集及严格、宽松两种匹配指标。
- **Reference-Limited Compositional Zero-Shot Learning** (Siteng Huang, 2023). 训练时只提供少数已见组合的少量样本。MetaCGL 在两个基准上测试从有限参考样本迁移到未见组合的能力。 [项目页](https://github.com/bighuang624/RL-CZSL)
- **3D Compositional Zero-shot Learning with DeCompositional Consensus** (Muhammad Ferjad Naeem, 2022). 论文构建 C-PartNet，测试模型能否把零件知识迁移到训练时未标注这些零件的物体类别。
- **Compositional Zero-Shot Learning via Fine-Grained Dense Feature Composition** (Dat Huynh, 2020). 通过组合局部视觉特征，为由属性描述的未见细粒度类别合成训练特征。

</details>

[返回主题](#topics)
