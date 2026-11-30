# 组合零样本学习 · Awesome CZSL

> 📅 **每周更新** · [查看最近改动](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/commits/master/)<br>
> 每周一，AI agent 从论文原文、正式发表页面和作者仓库核实新论文、录用情况和公开代码。

[English](README.md) · [完整论文目录](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/zh#topics) · [有作者代码的论文](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/code#code) · [数据与评测](#数据集)

训练时见过年幼的老虎和年老的猫，测试时能认出年幼的猫和年老的老虎吗？组合零样本学习（CZSL）考察模型能否把熟悉的属性和物体组合起来，识别训练时没见过的配对。

![左边训练样本是年幼的老虎和年老的猫，右边测试样本是年幼的猫和年老的老虎。](images/czsl.png)

**第一次读这个方向？** 可以从 [Attributes as Operators](https://arxiv.org/abs/1803.09851) 理解早期的问题定义。想跑 CLIP 软提示基线，选 [CSP](https://github.com/BatsResearch/csp)。想比较图文融合，选 [DFSP](https://github.com/shawnluxc/DFSP)。想研究候选组合中混入大量不合理配对时会怎样，从 [CompCos](https://github.com/ExplainableML/czsl) 开始。

## 论文分类

<!-- catalog:start -->

**101 篇论文，7 个方向** · [52 篇有作者实现](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/code#code) · 更新于 2026-11-30

| 研究方向 | 论文数 | 有代码 | 阅读问题 |
| :--- | ---: | ---: | :--- |
| [属性与物体表征](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/zh#topic-primitives) | 25 | 12 | 同一个属性遇到不同物体时，表征该怎样变化？ |
| [图、算子与组合结构](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/zh#topic-graphs) | 13 | 8 | 怎样把两个熟悉的基元组合成一个新概念？ |
| [提示学习与图文对齐](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/zh#topic-prompts) | 20 | 12 | 提示词与适配器怎样保留属性、物体各自的信息？ |
| [原型、检索与合成](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/zh#topic-prototypes) | 14 | 6 | 没见过某个配对，怎样为它构造视觉参照？ |
| [开放世界与可行性](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/zh#topic-open-world) | 10 | 5 | 从所有可能配对中怎样筛出合理候选？ |
| [测试时适配与增量学习](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/zh#topic-adaptation) | 7 | 2 | 看到测试样本或新的组合时，模型可以更新什么？ |
| [数据集、任务拓展与综述](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/zh#topic-benchmarks) | 12 | 7 | 换成未知基元、多属性、视频或三维部件后，任务有何变化？ |

**按年份**　<a id="2027"></a>[2027](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2027) · <a id="2026"></a>[2026](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2026) · <a id="2025"></a>[2025](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2025) · <a id="2024"></a>[2024](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2024) · <a id="2023"></a>[2023](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2023) · <a id="2022"></a>[2022](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2022) · <a id="2021"></a>[2021](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2021) · <a id="2020"></a>[2020](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2020) · <a id="2019"></a>[2019](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2019) · <a id="2018"></a>[2018](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2018) · <a id="2017"></a>[2017](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/years#year-2017)

## 近期选读

| 论文 | 发表渠道 | 看点 |
| :--- | :--- | :--- |
| **[Shift by Analogy](https://arxiv.org/abs/2611.30342)** · [代码](https://github.com/ashmentlzw/Shift-by-Analogy) | arXiv 2026 | 从已见图文特征的残差中提取属性变化，将其迁移到目标物体，为未见组合构造视觉原型。 |
| **[WARM-CAT](https://arxiv.org/abs/2602.23114)** | [IJCV 2026](https://link.springer.com/article/10.1007/s11263-026-03108-3) | 用已见样本和推断出的未见组合原型初始化测试记忆队列，并发布 C-Fashion 和重新整理的 MIT-States*。 |
| **[FlowComposer](https://arxiv.org/abs/2603.16641)** | [CVPR 2026](https://openaccess.thecvf.com/content/CVPR2026/html/He_FlowComposer_Composable_Flows_for_Compositional_Zero-Shot_Learning_CVPR_2026_paper.html) | 在嵌入空间学习属性与物体各自的速度场，再将它们组合用于识别。 |
| **[PMNQP](https://doi.org/10.1109/TIP.2026.3748354)** · [代码](https://github.com/YtJin-git/PMNQP) | IEEE TIP 2026 | 将每个基元的多种文本描述与记录外观差异的视觉记忆结合起来。 |

<!-- catalog:end -->

## 数据集

| 想研究什么 | 从这里开始 | 主要区别 |
| :--- | :--- | :--- |
| 常用的属性–物体识别 | [MIT-States](https://web.mit.edu/phillipi/Public/states_and_transformations/index.html)、[UT-Zappos](https://vision.cs.utexas.edu/projects/finegrained/utzap50k/)、[C-GQA](https://github.com/ExplainableML/czsl) | 分别覆盖日常物体的状态、鞋的材质与类别，以及从场景图像裁出的物体组合。 |
| 可控场景或更丰富的标注 | [AO-CLEVr](https://github.com/NVlabs/causal_comp)、[VAW-CZSL](https://github.com/nirat1606/OADis)、[Compositional PartNet](https://github.com/ferjad/3DCZSL) | 分别研究合成图像的颜色与形状、自然图像中的属性，以及三维物体与部件的配对。 |
| 新基元或新版数据 | [OV-CZSL 划分](https://github.com/ov-czsl/ov-czsl)、[C-Fashion](https://huggingface.co/datasets/BJTUYXD/C-Fashion)、[MIT-States*](https://huggingface.co/datasets/BJTUYXD/MIT-States_star) | 分别用于测试未见属性或物体、服饰组合识别，以及清洗后的 MIT-States。 |

**怎么比结果？** DFSP 原文中，同一个 t2i 版本在 C-GQA 上的闭世界 AUC 为 10.5，开放世界为 2.40。比较两行结果前，先对齐候选集合、数据划分、校准方式，以及模型能否用测试图像更新。[评测说明与论文原表](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/zh/benchmarks)

[推荐论文或纠正链接](CONTRIBUTING.md) · [结构化目录](data/papers.json)
