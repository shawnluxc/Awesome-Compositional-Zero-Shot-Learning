# Awesome Compositional Zero-Shot Learning

> 📅 **Weekly updates** · [Recent changes](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/commits/master/)<br>
> Every Monday, an AI agent checks new papers, publication venues and author implementations against primary sources.

<a id="contents"></a>

[中文](README.zh-CN.md) · [Paper catalog](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs#topics) · [Papers with code](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/code#code) · [Datasets and evaluation](#datasets)

If a model has seen a *young tiger* and an *old cat*, can it recognize a *young cat* or an *old tiger*? In compositional zero-shot learning (CZSL), attributes and objects can be familiar even when their pairing is new.

![Training examples show a young tiger and an old cat. At inference, the model must recognize a young cat and an old tiger.](images/czsl.png)

**Where to start.** Read [Attributes as Operators](https://arxiv.org/abs/1803.09851) for an early formulation. Run [CSP](https://github.com/BatsResearch/csp) for a CLIP soft-prompt baseline or [DFSP](https://github.com/shawnluxc/DFSP) for image–text fusion. For an open-world baseline with many implausible candidate pairs, start with [CompCos](https://github.com/ExplainableML/czsl).

## Papers

<!-- catalog:start -->

**101 papers across 7 topics** · [52 papers with code](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/code#code) · Updated 2026-11-30

| Topic | Papers | With code | Reading question |
| :--- | ---: | ---: | :--- |
| [Learning attributes and objects](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs#topic-primitives) | 25 | 12 | How can the same attribute vary with the object it describes? |
| [Graphs, operators and compositional structure](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs#topic-graphs) | 13 | 8 | What rule combines two familiar primitives into a new pair? |
| [Prompts and vision–language alignment](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs#topic-prompts) | 20 | 12 | Where do CLIP prompts or adapters carry information about each primitive? |
| [Prototypes, retrieval and synthesis](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs#topic-prototypes) | 14 | 6 | How can a model construct a visual reference for a pair it has never seen? |
| [Open-world recognition and feasibility](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs#topic-open-world) | 10 | 5 | Which of the many possible pairs are plausible candidates for the image? |
| [Test-time and incremental adaptation](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs#topic-adaptation) | 7 | 2 | What can change as test images or new compositions arrive? |
| [Benchmarks, task extensions and surveys](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs#topic-benchmarks) | 12 | 7 | What changes with new primitives, multiple attributes, video or 3D parts? |

**By year**　<a id="2027"></a>[2027](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2027) · <a id="2026"></a>[2026](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2026) · <a id="2025"></a>[2025](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2025) · <a id="2024"></a>[2024](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2024) · <a id="2023"></a>[2023](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2023) · <a id="2022"></a>[2022](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2022) · <a id="2021"></a>[2021](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2021) · <a id="2020"></a>[2020](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2020) · <a id="2019"></a>[2019](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2019) · <a id="2018"></a>[2018](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2018) · <a id="2017"></a>[2017](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2017)

## Recent reading picks

| Paper | Venue | What to look for |
| :--- | :--- | :--- |
| **[Shift by Analogy](https://arxiv.org/abs/2611.30342)** · [Code](https://github.com/ashmentlzw/Shift-by-Analogy) | arXiv 2026 | Transfers an attribute change between seen image–text residuals to build a visual proxy for an unseen pair. |
| **[WARM-CAT](https://arxiv.org/abs/2602.23114)** | [IJCV 2026](https://link.springer.com/article/10.1007/s11263-026-03108-3) | Initializes a test-time memory with seen examples and inferred unseen prototypes. The authors also release C-Fashion and a cleaned MIT-States split. |
| **[FlowComposer](https://arxiv.org/abs/2603.16641)** | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/He_FlowComposer_Composable_Flows_for_Compositional_Zero-Shot_Learning_CVPR_2026_paper.html) | Learns attribute and object velocity fields in embedding space and combines them to predict a composition. |
| **[PMNQP](https://doi.org/10.1109/TIP.2026.3748354)** · [Code](https://github.com/YtJin-git/PMNQP) | IEEE TIP 2026 | Combines several descriptions for each primitive with visual memory of its different appearances. |

<!-- catalog:end -->

## Datasets

| To study… | Start with | What changes |
| :--- | :--- | :--- |
| Standard attribute–object recognition | [MIT-States](https://web.mit.edu/phillipi/Public/states_and_transformations/index.html), [UT-Zappos](https://vision.cs.utexas.edu/projects/finegrained/utzap50k/), [C-GQA](https://github.com/ExplainableML/czsl) | States of everyday objects, shoe materials and types, or compositions cropped from scenes. |
| Controlled or richer annotations | [AO-CLEVr](https://github.com/NVlabs/causal_comp), [VAW-CZSL](https://github.com/nirat1606/OADis), [Compositional PartNet](https://github.com/ferjad/3DCZSL) | Synthetic color–shape pairs, attributes in natural images, or 3D object–part pairs. |
| New primitives or revised data | [OV-CZSL splits](https://github.com/ov-czsl/ov-czsl), [C-Fashion](https://huggingface.co/datasets/BJTUYXD/C-Fashion), [MIT-States*](https://huggingface.co/datasets/BJTUYXD/MIT-States_star) | Held-out primitives, a fashion benchmark, or a cleaned version of MIT-States. |

**Comparing results?** In the DFSP paper, the same t2i variant scores 10.5 AUC on C-GQA with closed-world candidates and 2.40 with open-world candidates. Check the candidate set, split, calibration and access to test images before comparing two rows. [Benchmark guide and original tables](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/benchmarks)

[Suggest a paper or correct a link](CONTRIBUTING.md) · [Catalog data](data/papers.json)
