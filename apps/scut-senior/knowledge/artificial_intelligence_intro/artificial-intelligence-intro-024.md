---
source_id: artificial-intelligence-intro-024
course_id: artificial_intelligence_intro
title: "微信图片_20260709113522_28"
original_file: "学科资料/人工智能导论/押押押/微信图片_20260709113522_28_328.png"
document_role: note
year: 2026
locator_type: none
---

# 微信图片_20260709113522_28



## 13. 生成式方法 VS 判别式方法

| | 生成式方法（Generative） | 判别式方法（Discriminative） |
|---|---|---|
| 建模目标 | 联合概率分布 $P(X,Y)$ | 条件概率 $P(Y\mid X)$ |
| 核心问题 | 数据是如何生成的 | 决策边界在哪里 |
| 能力 | 可以生成新样本 | 只能做分类/预测 |
| 数据需求 | 通常需要更多数据 | 相对较少 |
| 典型方法 | 朴素贝叶斯、HMM、GAN、生成式大模型（GPT） | 逻辑回归、SVM、决策树 |
| 优势 | 可检测异常值，能利用无标签数据 | 通常分类准确率更高 |

课件语境：GPT 系列是生成式方法，“用生成式指令数据集微调模型参数”；贝叶斯是典型生成式模型，学习 $P(X\mid Y)$ 和 $P(Y)$ 再求 $P(Y\mid X)$。

| 生成式模型 | 判别式模型 |
|---|---|
| 朴素贝叶斯（Naive Bayes） | 逻辑回归（Logistic Regression） |
| 隐马尔可夫模型（HMM） | 支持向量机（SVM） |
| 高斯混合模型（GMM） | 决策树 |
| （深度学习）GAN、VAE、扩散模型 | 神经网络（一般判别式用法） |
| 贝叶斯网络 | K近邻（KNN） |
| — | 条件随机场（CRF）* |


