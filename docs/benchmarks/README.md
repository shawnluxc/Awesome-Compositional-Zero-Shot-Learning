# Datasets and evaluation

[Home](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning) · [English](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/benchmarks) · [中文](https://github.com/shawnluxc/Awesome-Compositional-Zero-Shot-Learning/tree/master/docs/zh/benchmarks)

## Which candidate pairs does the model see?

**Closed world.** Test-time candidates come from a benchmark-defined list of seen and held-out pairs. The test images can belong to either group.

**Open world.** The starting candidate set is the Cartesian product of training attributes and objects. It includes implausible pairs. Report any feasibility filter and how its threshold was selected.

**Open vocabulary.** A test image can contain a new primitive itself. Report whether the attribute, the object or both were held out. [CompCos](https://github.com/ExplainableML/czsl) · [OV-CZSL](https://github.com/ov-czsl/ov-czsl)

## Reading S, U, HM and AUC

Calibration changes the balance between seen and unseen predictions. S and U are accuracies on seen and unseen pairs. HM combines S and U at a common operating point. Best HM maximizes that value as the bias changes. AUC summarizes the seen–unseen trade-off across the sweep. The separate best S and best U may occur at different biases.

Below are AUC values for the **DFSP (t2i)** variant as reported in Tables 1 and 2 of the same CVPR 2023 paper. Both tables use the authors’ evaluation setup.

| Candidate set | MIT-States | UT-Zappos | C-GQA |
| :--- | ---: | ---: | ---: |
| [Closed world · Table 1](https://openaccess.thecvf.com/content/CVPR2023/papers/Lu_Decomposed_Soft_Prompt_Guided_Fusion_Enhancing_for_Compositional_Zero-Shot_Learning_CVPR_2023_paper.pdf#page=7) | 20.6 | 36.0 | 10.5 |
| [Open world · Table 2](https://openaccess.thecvf.com/content/CVPR2023/papers/Lu_Decomposed_Soft_Prompt_Guided_Fusion_Enhancing_for_Compositional_Zero-Shot_Learning_CVPR_2023_paper.pdf#page=8) | 6.8 | 30.3 | 2.40 |

For comparisons across papers, also match the image encoder, data split, adaptation budget and whether unlabeled test images can update the model. For C-GQA, check the dataset revision. [C-GQA revision](https://github.com/ExplainableML/czsl/issues/3)

## Dataset and split sources

| Dataset or split | Recognition task | Sources |
| :--- | :--- | :--- |
| MIT-States | Object states in natural images. The raw collection and the CZSL split have different label inventories. | [Paper](https://openaccess.thecvf.com/content_cvpr_2015/html/Isola_Discovering_States_and_2015_CVPR_paper.html) · [Data / splits](https://web.mit.edu/phillipi/Public/states_and_transformations/index.html) |
| UT-Zappos50K | Shoe materials and categories. Use the composition split distributed by the baseline. | [Paper](https://openaccess.thecvf.com/content_cvpr_2014/html/Yu_Fine-Grained_Visual_Comparisons_2014_CVPR_paper.html) · [Data / splits](https://vision.cs.utexas.edu/projects/finegrained/utzap50k/) |
| C-GQA | Attributes paired with objects cropped from scenes. The maintainers revised the benchmark after the first release. | [Paper](https://openaccess.thecvf.com/content/CVPR2021/html/Naeem_Learning_Graph_Embeddings_for_Compositional_Zero-Shot_Learning_CVPR_2021_paper.html) · [Data / splits](https://github.com/ExplainableML/czsl) |
| AO-CLEVr | Controlled combinations of color and shape in synthetic scenes. | [Paper](https://proceedings.neurips.cc/paper/2020/hash/1010cedf85f6a7e24b087e63235dc12e-Abstract.html) · [Data / splits](https://github.com/NVlabs/causal_comp) |
| VAW-CZSL | Attribute–object composition splits derived from Visual Attributes in the Wild. | [Paper](https://arxiv.org/abs/2205.08536) · [Data / splits](https://github.com/nirat1606/OADis) |
| Compositional PartNet | Tests object–part composition in 3D point clouds. | [Paper](https://arxiv.org/abs/2111.14673) · [Data / splits](https://github.com/ferjad/3DCZSL) |
| OV-CZSL splits | Some test pairs contain attributes or objects absent from training. The authors release splits for MIT-States, C-GQA and VAW-CZSL. | [Paper](https://openaccess.thecvf.com/content/CVPR2024/html/Saini_Beyond_Seen_Primitive_Concepts_and_Attribute-Object_Compositional_Learning_CVPR_2024_paper.html) · [Data / splits](https://github.com/ov-czsl/ov-czsl) |
| C-Fashion | Fashion compositions introduced alongside WARM-CAT. | [Paper](https://doi.org/10.1007/s11263-026-03108-3) · [Data / splits](https://huggingface.co/datasets/BJTUYXD/C-Fashion) |
| MIT-States\* | The WARM-CAT authors released this cleaned MIT-States benchmark. Record the variant when reporting results. | [Paper](https://doi.org/10.1007/s11263-026-03108-3) · [Data / splits](https://huggingface.co/datasets/BJTUYXD/MIT-States_star) |
| MAC | Tests combinations of multiple attributes with an object. The release includes training and evaluation code. | [Paper](https://doi.org/10.1109/TMM.2026.3668471) · [Data / splits](https://github.com/xs1317/MAC) |
