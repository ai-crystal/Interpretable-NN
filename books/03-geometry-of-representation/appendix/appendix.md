# 附录 A 进一步阅读

下面按主题列出这一册涉及的主要论文和公开资料，每条一句说明。

## 探针与表征比较

- Alain 与 Bengio，《Understanding Intermediate Layers Using Linear Classifier Probes》，2016。线性探针的早期系统讨论。
- Hewitt 与 Liang，《Designing and Interpreting Probes with Control Tasks》，2019。控制任务与探针选择性。
- Voita 与 Titov，《Information-Theoretic Probing with Minimum Description Length》，2020。用描述长度控制探针容量。
- Elazar 等，《Amnesic Probing》，2021。用遗忘实验区分信息存在与信息使用。
- Kornblith 等，《Similarity of Neural Network Representations Revisited》，2019。CKA 的提出。
- Raghu 等，《SVCCA: Singular Vector Canonical Correlation Analysis》，2017。SVCCA 方法。
- Kriegeskorte 等，《Representational Similarity Analysis》，2008。RSA 在神经科学里的起源。

## 维度与几何

- Ansuini 等，《Intrinsic Dimension of Data Representations in Deep Neural Networks》，2019。驼峰曲线的观察。
- Pope 等，《The Intrinsic Dimension of Images for Detecting Memorization》，2021。本征维度与记忆检测。
- Park 等，《The Linear Representation Hypothesis and the Geometry of Large Language Models》，2023。线性表示假说的系统讨论。
- Park 等，《The Geometry of Categorical and Hierarchical Concepts in Large Language Models》，2024。概念锥与层级几何。

## 概念与编辑

- Ravfogel 等，《Null It Out: Guarding Protected Attributes by Iterative Nullspace Projection》，2020。INLP。
- Belrose 等，《LEACE: Perfect Linear Concept Erasure in Closed Form》，2023。闭式概念擦除。
- Meng 等，《Locating and Editing Factual Associations in GPT》，2022。因果追踪与 ROME。
- Meng 等，《Mass-Editing Memory in a Transformer》，2022。MEMIT。
- Dai 等，《Knowledge Neurons in Pretrained Transformers》，2021。知识神经元的早期尝试。

## 世界模型与结构

- Li 等，《Emergent World Representations: Exploring a Sequence Model Trained on a Synthetic Task》，2022。Othello-GPT。
- Gurnee 与 Tegmark，《Language Models Represent Space and Time》，2023。空间与时间探针。
- Hewitt 与 Manning，《A Structural Probe for Finding Syntax in Word Representations》，2019。结构探针。
- Tenney 等，《BERT Rediscovers the Classical NLP Pipeline》，2019。层与语言处理阶段的对应。
- Wu 等，《Retrieval Heads》，2024。长上下文里的检索机制。

## 多模态与普适性

- Radford 等，《Learning Transferable Visual Models From Natural Language Supervision》，2021。CLIP。
- Goh 等，《Multimodal Neurons in Artificial Neural Networks》，Distill，2021。多模态神经元。
- Huh 等，《The Platonic Representation Hypothesis》，2024。表示收敛假设。
- Lenc 与 Vedaldi，《Understanding Image Representations by Measuring Their Equivariance and Equivalence》，2015。模型拼接的早期工作。
- Bansal 等，《Revisiting Model Stitching to Compare Neural Representations》，2021。模型拼接的现代分析。
- Moschella 等，《Relative Representations Enable Zero-Shot Latent Space Communication》，2022。相对表示。

## 工具

- Transformers Interpret：基于梯度和注意力的可视化工具。
- Captum：PyTorch 的归因方法库。
- NetDissect：网络内部概念的可视化与分析。
- Neuroscope：激活与探针分析工具。
