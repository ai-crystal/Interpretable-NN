# 附录 A 进一步阅读

下面按主题列出这一册涉及的主要论文和公开资料，每一条给一句说明，方便按线索继续读。

## 电路与特征

- Olah 等，《Zoom In: An Introduction to Circuits》，Distill，2020。电路研究的议程文章，提出特征、电路、普适性三个假设。
- Olah 等，《An Overview of Early Vision in InceptionV1》，Distill，2020。用电路方法系统分析一个视觉模型的早期层。
- Cammarata 等，《Curve Detectors》，Distill，2020。曲线检测器的详细分析，是电路研究的经典案例。
- Elhage 等，《A Mathematical Framework for Transformer Circuits》，Transformer Circuits Thread，2021。注意力电路的数学框架，QK/OV 分解的出处。
- Olsson 等，《In-context Learning and Induction Heads》，2022。归纳头的系统研究，包括训练中的相变。

## 叠加与字典学习

- Elhage 等，《Toy Models of Superposition》，2022。叠加态的玩具模型，相图和几何构型的出处。
- Bricken 等，《Towards Monosemanticity》，Transformer Circuits Thread，2023。稀疏自编码器在小模型上的第一次系统应用。
- Cunningham 等，《Sparse Autoencoders Find Highly Interpretable Features in Language Models》，2023。独立提出的稀疏自编码器方法。
- Templeton 等，《Scaling Monosemanticity》，Transformer Circuits Thread，2024。把稀疏自编码器推到生产级模型，金门大桥特征的出处。
- Lieberum 等，《Gemma Scope》，2024。公开发布的大规模稀疏自编码器套件。
- Rajamanoharan 等，《JumpReLU Sparse Autoencoders》，2024。JumpReLU 激活的提出与评估。
- Gao 等，《Scaling and Evaluating Sparse Autoencoders》，2024。TopK 自编码器的大规模训练与评估。

## 跨层与比较

- Dunefsky 等，《Transcoders Find Interpretable LLM Feature Circuits》，2024。转码器用于电路发现。
- Lindsey 等，《Crosscoders for Model Diffing》，2024。交叉编码器用于比较模型差异。
- Ameisen 等，《Circuit Tracing: Revealing Computational Graphs in Language Models》，Transformer Circuits Thread，2025。跨层转码器与归因图的方法文章。
- Lindsey 等，《On the Biology of a Large Language Model》，Transformer Circuits Thread，2025。归因图在一系列行为上的案例研究。

## 因果与电路发现

- Wang 等，《Interpretability in the Wild: A Circuit for Indirect Object Identification in GPT-2》，2022。IOI 任务的经典电路分析。
- Conmy 等，《Towards Automated Circuit Discovery for Mechanistic Interpretability》，2023。ACDC 方法。
- Syed 等，《Attribution Patching Outperforms Automated Circuit Discovery》，2023。EAP 方法。
- Kramár 等，《AtP*: An Efficient and Scalable Method for Localizing LLM Behaviour》，2024。EAP 的改进版本。
- Marks 等，《Sparse Feature Circuits》，2024。在特征层面发现电路。
- Chan 等，《Causal Scrubbing》，2022。因果抽象的严格检验方法。

## 综述与批评

- Mueller 等，《Open Problems in Mechanistic Interpretability》，2025。领域开放问题的系统梳理。
- Bereska 与 Gavves，《Mechanistic Interpretability for AI Safety: A Review》，2024。面向安全应用的综述。
- Makelov 等，《Is This the Subspace You Are Looking For?》，2023。对子空间干预方法的检验。

## 工具

- SAELens：稀疏自编码器的训练、加载与可视化工具。
- TransformerLens：注意力电路研究的常用库，提供钩子和激活修补接口。
- Neuronpedia：特征浏览与自动解释的公开平台。
- Gemma Scope：公开的稀疏自编码器权重与评估结果。
