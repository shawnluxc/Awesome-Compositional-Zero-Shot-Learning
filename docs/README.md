# Paper catalog

[Home](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning) · [English](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs#topics) · [中文](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/zh#topics) · [Code / 代码](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/code#code)

<a id="topics"></a>

| Topic | Papers | With code | Reading question |
| :--- | ---: | ---: | :--- |
| [Learning attributes and objects](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs#topic-primitives) | 25 | 12 | How can the same attribute vary with the object it describes? |
| [Graphs, operators and compositional structure](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs#topic-graphs) | 13 | 8 | What rule combines two familiar primitives into a new pair? |
| [Prompts and vision–language alignment](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs#topic-prompts) | 20 | 12 | Where do CLIP prompts or adapters carry information about each primitive? |
| [Prototypes, retrieval and synthesis](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs#topic-prototypes) | 14 | 6 | How can a model construct a visual reference for a pair it has never seen? |
| [Open-world recognition and feasibility](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs#topic-open-world) | 10 | 5 | Which of the many possible pairs are plausible candidates for the image? |
| [Test-time and incremental adaptation](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs#topic-adaptation) | 7 | 2 | What can change as test images or new compositions arrive? |
| [Benchmarks, task extensions and surveys](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs#topic-benchmarks) | 12 | 7 | What changes with new primitives, multiple attributes, video or 3D parts? |

<a id="topic-primitives"></a>

## Learning attributes and objects

How can the same attribute vary with the object it describes?

| Paper | Venue | Code |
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
<summary>Reading notes</summary>

- **Decoupling Primitive with Experts: Dynamic Feature Alignment for Compositional Zero-Shot Learning** (Xiao Zhang, 2026). Routes tokens across experts and selects the semantic variant of a primitive that matches the image.
- **DREAM-CZSL: Disengaged representation and alignment model for CZSL** (Chuanyue Xiong, 2026). Separates attribute and object features early, then fuses their textual semantics dynamically.
- **I2CD: An Invertible Causal Framework for Compositional Zero-Shot Learning via Disentangle-Compose-Disentangle** (Zhaoquan Yuan, 2026). Uses an invertible network and counterfactual interventions to swap one primitive while preserving the other.
- **Semi-Negative Contrastive Subclass Discriminative Network for Compositional Zero-Shot Learning** (Yang Liu, 2026). Selects semi-negative examples and uses subclass supervision to discriminate compositions in long-tailed data.
- **A Conditional Probability Framework for Compositional Zero-shot Learning** (Peng Wu, 2025). Factorizes a pair score into an object likelihood and an attribute likelihood conditioned on that object. [Project](https://github.com/Pieux0/CPF)
- **AOGN-CZSL: An Attribute- and Object-Guided Network for Compositional Zero-Shot Learning** (Jing Yang, 2025). Learns relationships among attributes and among objects separately before combining visual and textual evidence for recognition.
- **Disentangling Before Composing: Learning Invariant Disentangled Features for Compositional Zero-Shot Learning** (Tian Zhang, 2025). Learns invariant visual features of the constituent primitives before recombining them for recognition.
- **Imaginary-Connected Embedding in Complex Space for Unseen Attribute-Object Discrimination** (Chenyi Jiang, 2025). Embeds compositions in complex space to connect distances for attribute and object discrimination.
- **Learning Dual-Stream Conditional Concepts in Compositional Zero-Shot Learning** (Qingsheng Wang, 2025). Conditions concept representations on the visual input and its companion primitive in visual and semantic streams.
- **Mutual Balancing in State-Object Components for Compositional Zero-Shot Learning** (Chenyi Jiang, 2024). Measures the imbalance between state and object predictions and reweights training accordingly.
- **A Decomposable Causal View of Compositional Zero-Shot Learning** (Muli Yang, 2023, online 2022). DeCa models the image-generation process to separate the information needed for attribute and object recognition.
- **Hierarchical Visual Primitive Experts for Compositional Zero-Shot Learning** (Hanjae Kim, 2023). An object expert reads the last visual layer. Its attention guides an attribute expert across the hierarchy.
- **Isolating Features of Object and Its State for Compositional Zero-Shot Learning** (Aditya Panda, 2023). A two-stage recognition procedure isolates the visual evidence for the object and its state.
- **Learning Attention As Disentangler for Compositional Zero-Shot Learning** (Shaozhe Hao, 2023). Cross-attention isolates the attribute and object from images containing different combinations of those primitives.
- **Learning Attention Propagation for Compositional Zero-Shot Learning** (Muhammad Gul Zain Ali Khan, 2023). CAPE propagates attention between visual and compositional representations to identify the image regions supporting a pair.
- **Learning Conditional Attributes for Compositional Zero-Shot Learning** (Qingsheng Wang, 2023). Conditions the attribute embedding on both the image and the recognized object so that an attribute can change appearance across objects.
- **Leveraging Sub-class Discimination for Compositional Zero-Shot Learning** (Xiaoming Hu, 2023). Aligns composed and disentangled representations to retain distinctions between subclasses.
- **Bi-Modal Compositional Network for Feature Disentanglement** (Aditya Panda, 2022). Studies how bimodal representations can separate the state and object evidence in a compositional image.
- **Disentangling Visual Embeddings for Attributes and Objects** (Nirat Saini, 2022). OADis uses related image pairs to separate visual attributes from objects and introduces the VAW-CZSL split.
- **Learning Invariant Visual Representations for Compositional Zero-Shot Learning** (Tian Zhang, 2022). IVR tests which visual representations of a primitive stay useful when its compositional partner changes.
- **Siamese Contrastive Embedding Network for Compositional Zero-Shot Learning** (Xiangyu Li, 2022). SCEN contrasts representations in a Siamese embedding network to separate primitive concepts.
- **A Contrastive Learning Approach for Compositional Zero-Shot Learning** (Muhammad Umer Anwaar, 2021). Uses contrastive supervision to learn visual representations for unseen attribute–object pairs.
- **A causal view of compositional zero-shot recognition** (Yuval Atzmon, 2020). A causal model disentangles attribute and object contributions and uses synthetic AO-CLEVr scenes to study compositional generalization.
- **Learning Unseen Concepts via Hierarchical Decomposition and Composition** (Muli Yang, 2020). Decomposes concept representations into primitives and composes new ones hierarchically.
- **Adversarial Fine-Grained Composition Learning for Unseen Attribute-Object Recognition** (Kun Wei, 2019). An adversarial fine-grained model handles how the same attribute appears on different objects.

</details>

[Back to topics](#topics)

<a id="topic-graphs"></a>

## Graphs, operators and compositional structure

What rule combines two familiar primitives into a new pair?

| Paper | Venue | Code |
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
<summary>Reading notes</summary>

- **Compositionality with Primitives: A Unified View from Euclidean to Hyperbolic Vision-Language Models** (Puru Vaish, 2027). Compares primitive and pair representations across embedding geometries on MIT-States, VAW-CZSL, UT-Zappos50K and Clothing16K test splits, using the full attribute–object product in the open-world setting. The code includes evaluation.
- **From Model Patterns to Abstract Semantics in Compositional Zero-Shot Learning** (Weize Li, 2026). Uses cloze reasoning to model abstract semantics, then reranks candidate compositions.
- **Progressive Reasoning with Primitive Correction for Compositional Zero-Shot Learning** (Ziyi Chen, 2026). Trains a multimodal language model to revise attributes and objects in both directions with step-level rewards.
- **Concept-Aware Graph Convolutional Network for Compositional Zero-Shot Learning** (Yang Liu, 2025). Weights edges in a concept graph by the estimated feasibility of each unseen pair, using cross-attention on inputs that share a primitive.
- **GNN-based primitive recombination for compositional zero-shot learning** (Fuqin Deng, 2025). Extracts visual attribute and object features into separate spaces and passes messages between them when constructing a pair.
- **LOGICZSL: Exploring Logic-induced Representation for Compositional Zero-shot Learning** (Peng Wu, 2025). Converts language-model knowledge about primitives into logical rules and grounds them on training examples. [Project](https://github.com/Pieux0/LOGICZSL)
- **Learning Single/Multi-Attribute of Object with Symmetry and Group** (Yong-Lu Li, 2022, online 2021). Extends the symmetry formulation to single- and multi-attribute compositions of an object.
- **Relation-aware Compositional Zero-shot Learning for Attribute-Object Pair Recognition** (Ziwei Xu, 2022, online 2021). Uses relations among attributes and objects to model how their representations change with context.
- **Learning Graph Embeddings for Compositional Zero-Shot Learning** (Muhammad Ferjad Naeem, 2021). CGE connects primitives and compositions in a graph and introduces C-GQA as a compositional recognition benchmark.
- **Symmetry and Group in Attribute-Object Compositions** (Yong-Lu Li, 2020). SymNet treats adding and removing an attribute as transformations of the object representation.
- **Task-Driven Modular Networks for Zero-Shot Compositional Learning** (Senthil Purushwalkam, 2019). Task-conditioned routing selects modules for a candidate attribute–object composition.
- **Attributes as Operators: Factorizing Unseen Attribute-Object Compositions** (Tushar Nagarajan, 2018). Learns attributes as operators applied to an object embedding so a learned transformation can be reused for another object.
- **From Red Wine to Red Tomato: Composition with Context** (Ishan Misra, 2017). Composes classifiers for an attribute and an object to predict a pair withheld from training.

</details>

[Back to topics](#topics)

<a id="topic-prompts"></a>

## Prompts and vision–language alignment

Where do CLIP prompts or adapters carry information about each primitive?

| Paper | Venue | Code |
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
<summary>Reading notes</summary>

- **Alignment and disentanglement with adaptive-weighted optimal transport for compositional zero-shot learning** (Zhong Peng, 2026). Uses adaptive-weighted optimal transport for both primitive disentanglement and cross-modal alignment.
- **Bridging the Modality Gap in Compositional Zero-Shot Learning via Sparse Alignment and Unimodal Memory Bank** (Yang Zhang, 2026). Pairs sparse alignment between image patches and text primitives with a unimodal memory bank to address CLIP’s modality gap.
- **DIFFCZSL: Compositional Zero-Shot Learning Regularized by Diffusion Representations** (Hangyu Tian, 2026). Aligns intermediate diffusion features with CLIP image and text embeddings during training, leaving the test-time model unchanged.
- **Edge-Efficient Compositional Recognition via Disentangled Prompt Tuning of Frozen Vision-Language Models** (Xiaocheng Lu, 2026). PDRPT first separates object and state updates, then jointly refines the prompts while preserving alignment with the frozen CLIP text space.
- **PMNQP** (Yutang Jin, 2026). Combines several descriptions for each primitive with visual memory of its different appearances.
- **Compositional Zero-shot Learning via Progressive Language-based Observations** (Lin Li, 2025). Chooses whether to observe the attribute or object first, then uses that observation to predict the pair.
- **Compositional Zero-Shot Learning with Contextualized Cues and Adaptive Contrastive Training** (Yun Li, 2025). Uses context from the predicted object and adapts contrastive training to strengthen attribute–object binding.
- **Leveraging MLLM Embeddings and Attribute Smoothing for Compositional Zero-Shot Learning** (Xudong Yan, 2025). Uses multimodal language-model embeddings and attribute label smoothing when disentangling primitives.
- **MSCI: Addressing CLIP's Inherent Limitations for Compositional Zero-Shot Learning** (Yue Wang, 2025). Feeds local and global signals from intermediate CLIP image layers into text representations in stages.
- **Multi-Modal Prompts With Primitives Enhancement for Compositional Zero-Shot Learning** (Yutang Jin, 2025). Uses object masks to guide a visual prompt and recombines primitive text features for pair prediction.
- **Preserving text space integrity for robust compositional zero-shot learning via mixture of pretrained experts** (Zehua Hao, 2025). Fuses the class scores of frozen pretrained experts with a learned gate while keeping each text classifier fixed.
- **TsCA: On the Semantic Consistency Alignment via Conditional Transport for Compositional Zero-Shot Learning** (Miaoge Li, 2025). Uses conditional transport between patches, primitives and compositions, with cycle consistency across the three sets.
- **CAILA: Concept-Aware Intra-Layer Adapters for Compositional Zero-Shot Learning** (Zhaoheng Zheng, 2024). CAILA places concept-specific adapters inside CLIP encoders to learn separate object, attribute, and composition features.
- **GIPCOL: Graph-Injected Soft Prompting for Compositional Zero-Shot Learning** (Guangyue Xu, 2024). Uses a graph of seen combinations to update attribute and object embeddings inside CLIP soft prompts.
- **Prompting Language-Informed Distribution for Compositional Zero-Shot Learning** (Wentao Bao, 2024). PLID builds distributions from language descriptions to give the same composition multiple textual contexts.
- **Troika: Multi-Path Cross-Modal Traction for Compositional Zero-Shot Learning** (Siteng Huang, 2024). Troika builds primitive and composition paths, then adjusts the text representation with visual features.
- **Decomposed Soft Prompt Guided Fusion Enhancing for Compositional Zero-Shot Learning** (Xiaocheng Lu, 2023). DFSP decomposes the text prompt into state and object features, then fuses each with image features.
- **DRPT: Disentangled and Recurrent Prompt Tuning for Compositional Zero-Shot Learning** (Xiaocheng Lu, 2023). The prompt-tuning schedule alternates updates to the state and object tokens.
- **Hierarchical Prompt Learning for Compositional Zero-Shot Recognition** (Henan Wang, 2023). Learns separate prompts for states, objects and their compositions, then combines the three predictions.
- **Learning to Compose Soft Prompts for Compositional Zero-Shot Learning** (Nihal V. Nayak, 2023). CSP learns a token for each primitive and combines the tokens into CLIP prompts for unseen pairs.

</details>

[Back to topics](#topics)

<a id="topic-prototypes"></a>

## Prototypes, retrieval and synthesis

How can a model construct a visual reference for a pair it has never seen?

| Paper | Venue | Code |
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
<summary>Reading notes</summary>

- **FlowComposer** (Zhenqi He, 2026). Learns attribute and object velocity fields in embedding space and combines them to predict a composition. [Project](https://hkust-longgroup.github.io/FlowComposer/)
- **Learning clique-based inter-class affinity for compositional zero-shot learning** (Chenyi Jiang, 2026). Builds cliques of related composition classes to constrain visual–semantic alignment.
- **LGPro: Language-Guided Prototype Discovery for Compositional Zero-Shot Learning** (Anna-Alina Bondarets, 2026). Clusters language descriptions of each primitive to initialize visual prototypes and choose how many prototypes to allocate.
- **Multi-Modal Primitive Retrieval for Compositional Zero-Shot Learning** (Chenchen Jing, 2026). Retrieves representations of training images and primitive descriptions to augment a query image.
- **Prototype-Conditioned Imagination for Compositional Zero-Shot Learning** (Yifan Zhu, 2026). Aligns and separates primitive features, then conditions an object representation on an attribute prototype to synthesize the composition.
- **Semantically guided dynamic visual prototype refinement for compositional zero-shot learning** (Zhong Peng, 2026). Keeps semantic prototypes as anchors while adapting the visual prototypes that define class boundaries.
- **Shift by Analogy** (Zanwu Liu, 2026). Transfers an attribute change between seen image–text residuals to build a visual proxy for an unseen pair.
- **Exploring Transferable Homogenous Groups for Compositional Zero-Shot Learning** (Zhijie Rao, 2025). Learns multiple subgroup centers for a primitive by grouping categories whose visual properties are similar.
- **Learning Clustering-based Prototypes for Compositional Zero-Shot Learning** (Hongyu Qu, 2025). Clusters examples within each primitive to learn several prototypes for the same attribute or object.
- **Learning Visual Proxy for Compositional Zero-Shot Learning** (Shiyu Zhang, 2025). Initializes visual proxies for attributes, objects and pairs from text, then refines them against image features.
- **MRSP: Learn Multi-Representations of Single Primitive for Compositional Zero-Shot Learning** (Dongyao Jiang, 2024). Lets an image attend to several candidate representations of its state, object and composition.
- **Retrieval-Augmented Primitive Representations for Compositional Zero-Shot Learning** (Chenchen Jing, 2024). Retrieves attribute and object features from separate banks of training examples to augment a query image.
- **Independent Prototype Propagation for Zero-Shot Compositionality** (Frank Ruis, 2021). ProtoProp propagates class prototypes while explicitly encouraging independence between the primitives.
- **Recognizing Unseen Attribute-Object Pair with Generative Model** (Zhixiong Nan, 2019). Generates representations for unseen attribute–object pairs and uses them for recognition.

</details>

[Back to topics](#topics)

<a id="topic-open-world"></a>

## Open-world recognition and feasibility

Which of the many possible pairs are plausible candidates for the image?

| Paper | Venue | Code |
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
<summary>Reading notes</summary>

- **Seeing the Unseen: Composing Outliers for Compositional Zero-Shot Learning** (Chenchen Jing, 2025). Builds synthetic unseen-pair outliers from training primitives to learn distinct recognition strategies for seen and unseen pairs.
- **Unified Framework for Open-World Compositional Zero-Shot Learning** (Hirunima Jayasekara, 2025). Combines separate primitive predictions with joint pair scores and narrows the open-world candidate search.
- **Context-based and Diversity-driven Specificity in Compositional Zero-Shot Learning** (Yun Li, 2024). Scores attribute specificity from its context and the diversity of objects it describes, then filters open-world pairs.
- **Learning Graph Embeddings for Open World Compositional Zero-Shot Learning** (Massimiliano Mancini, 2024, online 2022). Co-CGE combines graph embeddings with composition feasibility to score a full open-world candidate set.
- **ProCC: Progressive Cross-Primitive Compatibility for Open-World Compositional Zero-Shot Learning** (Fushuo Huo, 2024). Uses trainable memory to model visual compatibility between primitives and trains their classifiers progressively.
- **Simple Primitives With Feasibility- and Contextuality-Dependence for Open-World Compositional Zero-Shot Learning** (Zhe Liu, 2024). Estimates feasibility and contextual dependence when scoring primitives for open-world recognition.
- **Distilled Reverse Attention Network for Open-world Compositional Zero-Shot Learning** (Yun Li, 2023). Reverse attention and knowledge distillation supervise the separation of primitive features for open-world recognition.
- **KG-SP: Knowledge Guided Simple Primitives for Open World Compositional Zero-Shot Learning** (Shyamgopal Karthik, 2022). KG-SP uses external knowledge to estimate which primitive combinations are plausible when the candidate set is open.
- **On Leveraging Variational Graph Embeddings for Open World Compositional Zero-Shot Learning** (Muhammad Umer Anwaar, 2022). A variational graph model embeds compositions and images into a common space for open-world recognition.
- **Open World Compositional Zero-Shot Learning** (Massimiliano Mancini, 2021). CompCos estimates composition feasibility to handle pairings beyond a curated candidate list.

</details>

[Back to topics](#topics)

<a id="topic-adaptation"></a>

## Test-time and incremental adaptation

What can change as test images or new compositions arrive?

| Paper | Venue | Code |
| :--- | :--- | :--- |
| [Composition-Incremental Learning for Compositional Generalization](https://doi.org/10.1609/aaai.v40i8.37605) | AAAI 2026 | — |
| [MLDA: Test-Time Multi-Level Adaptation with Dynamic Alignment for Compositional Zero-Shot Learning](https://www.ijcai.org/proceedings/2026/149) | IJCAI 2026 | — |
| [PRISM: Primitive-Integrated Separable Modulation with Priority Visual Memory Queue for Compositional Zero-Shot Learning](https://arxiv.org/abs/2611.19828) | arXiv 2026 | — |
| [WARM-CAT: Warm-Started Test-Time Comprehensive Knowledge Accumulation for Compositional Zero-Shot Learning](https://arxiv.org/abs/2602.23114) | [IJCV 2026](https://link.springer.com/article/10.1007/s11263-026-03108-3) | — |
| [TOMCAT: Test-time Comprehensive Knowledge Accumulation for Compositional Zero-Shot Learning](https://arxiv.org/abs/2510.20162) | [NeurIPS 2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/87eaaa8605a1a472d9a9756e7500517b-Abstract-Conference.html) | [GitHub](https://github.com/xud-yan/TOMCAT) |
| [Continual Compositional Zero-Shot Learning](https://www.ijcai.org/proceedings/2024/191) | IJCAI 2024 | — |
| [Not Just Object, But State: Compositional Incremental Learning without Forgetting](https://proceedings.neurips.cc/paper_files/paper/2024/hash/deddcfbf08f57489b0088b71a00db640-Abstract-Conference.html) | NeurIPS 2024 | [GitHub](https://github.com/Yanyi-Zhang/CompILer) |

<details>
<summary>Reading notes</summary>

- **Composition-Incremental Learning for Compositional Generalization** (Zhen Li, 2026). Studies compositional generalization when training compositions arrive incrementally.
- **MLDA: Test-Time Multi-Level Adaptation with Dynamic Alignment for Compositional Zero-Shot Learning** (Miaoge Li, 2026). Accumulates pair and primitive prototypes over a test stream and aligns visual and language views using optimal transport.
- **PRISM: Primitive-Integrated Separable Modulation with Priority Visual Memory Queue for Compositional Zero-Shot Learning** (Jianhua Wang, 2026). Adapts prototypes over an unlabeled stream at the pair, attribute and object levels, with a bounded visual memory.
- **WARM-CAT** (Xudong Yan, 2026). Initializes a test-time memory with seen examples and inferred unseen prototypes. The authors also release C-Fashion and a cleaned MIT-States split.
- **TOMCAT: Test-time Comprehensive Knowledge Accumulation for Compositional Zero-Shot Learning** (Xudong Yan, 2025). Updates text and image prototypes at test time using unlabeled observations and a queue of confident images.
- **Continual Compositional Zero-Shot Learning** (Yang Zhang, 2024). Introduces continual CZSL, where the known primitive vocabulary grows across learning sessions.
- **Not Just Object, But State: Compositional Incremental Learning without Forgetting** (Yanyi Zhang, 2024). In a related incremental protocol, tasks introduce new pair classes while primitives can recur. The authors release Split-Clothing and Split-UT-Zappos.

</details>

[Back to topics](#topics)

<a id="topic-benchmarks"></a>

## Benchmarks, task extensions and surveys

What changes with new primitives, multiple attributes, video or 3D parts?

| Paper | Venue | Code |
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
<summary>Reading notes</summary>

- **MAC: A Benchmark for Multiple Attributes Compositional Zero-Shot Learning** (Shuo Xu, 2026). Introduces a multi-attribute benchmark with several attributes per object and a baseline for higher-order combinations.
- **Partially Supervised Compositional Zero-Shot Learning by Class-Balanced Distribution Alignment** (Aditya Panda, 2026). Handles training images annotated with only the state or only the object by aligning class-balanced distributions.
- **Structure-aware Prompt Adaptation from Seen to Unseen for Open-Vocabulary Compositional Zero-Shot Learning** (Yihang Duan, 2026). Transfers prompt structure to unseen primitives in open-vocabulary attribute–object recognition.
- **Beyond Image Classification: A Video Benchmark and Dual-Branch Hybrid Discrimination Framework for Compositional Zero-Shot Learning** (Dongyao Jiang, 2025). Introduces the C-EgoExo video benchmark and evaluates a dual-branch decoder on image and video composition tasks.
- **Compositional Zero-Shot Learning: A Survey** (Ans Munir, 2025). Organizes methods by how they separate and combine primitives, and reviews changes in problem settings and evaluation. [Project](https://github.com/ans92/Compositional-Zero-Shot-Learning)
- **A Dynamic Learning Method towards Realistic Compositional Zero-Shot Learning** (Xiaoming Hu, 2024). Tests unseen primitives, compositions and visual domains together on a relabeled and augmented MIT-States benchmark.
- **Beyond Seen Primitive Concepts and Attribute-Object Compositional Learning** (Nirat Saini, 2024). Open-vocabulary splits test compositions containing entirely new attributes or objects on MIT-States, C-GQA and VAW-CZSL. [Project](https://ov-czsl.github.io/)
- **Revealing the Proximate Long-Tail Distribution in Compositional Zero-Shot Learning** (Chenyi Jiang, 2024). Studies imbalanced compositional predictions through the apparent long-tail distribution of attribute–object pairs.
- **Learning to Infer Unseen Single-/Multi-Attribute-Object Compositions With Graph Networks** (Hui Chen, 2023). Extends the task to multiple attributes per object and introduces the MAD dataset and hard and soft matching metrics.
- **Reference-Limited Compositional Zero-Shot Learning** (Siteng Huang, 2023). Evaluates recognition with few examples from a small set of seen compositions. MetaCGL learns from reference episodes on two benchmarks. [Project](https://github.com/bighuang624/RL-CZSL)
- **3D Compositional Zero-shot Learning with DeCompositional Consensus** (Muhammad Ferjad Naeem, 2022). Introduces C-PartNet and tests whether part labels transfer to object classes lacking those part annotations during training.
- **Compositional Zero-Shot Learning via Fine-Grained Dense Feature Composition** (Dat Huynh, 2020). Composes dense visual features to synthesize fine-grained unseen classes described by attributes.

</details>

[Back to topics](#topics)
