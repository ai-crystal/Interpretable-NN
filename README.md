# 黑箱之内

> 神经网络可解释性的历史、方法与边界

这套书讲一件事：一个训练好的神经网络，内部到底在做什么。四册书从最早的感知机一路讲到 2026 年的争论，第一册铺开整张地图，后三册各管一个方向，读者可以按顺序读，也可以直接跳到关心的那一本。

书里不假设你会训练大模型，只要知道什么是神经元、什么是梯度、什么是注意力，就能读下去。公式只保留理解思路所必需的那些，每一个都配一句人话解释。引用的论文和公开资料会标出来源，方便顺着线索继续查。

作者：Dr. Dezeming　·　2026

**在线阅读**：[在线阅读站](https://ai-crystal.github.io/Interpretable-NN/)　·　**仓库**：[GitHub 仓库](https://github.com/ai-crystal/Interpretable-NN)

## 分册

| 册 | 书名 | 一句话 | 页数 | 在线阅读 | PDF |
| --- | --- | --- | ---: | --- | --- |
| 01 | [打开黑箱](books/01-seeing-the-black-box/README.md) | 从感知机到单义神经元，把整个领域走一遍 | 90 | [阅读](books/01-seeing-the-black-box/README.md) | <a href="output/seeing-the-black-box.pdf" target="_blank" rel="noopener" data-router-ignore>下载</a> |
| 02 | [特征、电路与叠加](books/02-features-circuits/README.md) | 网络里的特征、特征之间的运算，以及它们为什么纠缠 | 62 | [阅读](books/02-features-circuits/README.md) | <a href="output/features-circuits.pdf" target="_blank" rel="noopener" data-router-ignore>下载</a> |
| 03 | [表征的几何](books/03-geometry-of-representation/README.md) | 从隐藏层的空间结构里读出模型对世界的理解 | 52 | [阅读](books/03-geometry-of-representation/README.md) | <a href="output/geometry-of-representation.pdf" target="_blank" rel="noopener" data-router-ignore>下载</a> |
| 04 | [解释的边界](books/04-limits-of-explanation/README.md) | 解释怎么被检验，又怎么用在审计与安全上 | 54 | [阅读](books/04-limits-of-explanation/README.md) | <a href="output/limits-of-explanation.pdf" target="_blank" rel="noopener" data-router-ignore>下载</a> |

## 怎么读

- **只想弄明白新闻在说什么**：读第一册。第 14 到 18 章正好覆盖叠加态、稀疏自编码器、电路追踪和 2026 年的那场争论。
- **想系统入门这个领域**：第一册按顺序读完，再挑一本专题。第二册讲机制，第三册讲表征，两本合起来是这个领域的主干。
- **做工程、要落地**：第一册前十二章建立直觉，然后直接读第四册，那里讲评测、审计和产品化的坑。
- **只想看历史**：第一册第 1 到 4 章是 1943 到 2015 年的线索，第 13 章之后是 2022 年以后的转向。
- **准备读论文**：第二册和第三册每章末尾都给了继续读的入口，可以先看综述，再顺着引用往回找。

## 许可

本系列文字与插图采用 [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) 许可发布，转载请注明作者与出处。书中引用的论文、数据集与模型归各自作者所有。

---

作者：Dr. Dezeming　·　2026
