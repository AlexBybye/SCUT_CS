---
source_id: machine-learning-017
course_id: machine_learning
title: "微信图片_20260607131101_21"
original_file: "学科资料/机器学习/往年卷与高频习题（来自Piston tiger）/往年卷/微信图片_20260607131101_21_214.jpg"
document_role: note
year: 2026
locator_type: none
---

# 微信图片_20260607131101_21



13. 假设我们的数据集 $D=\{(x_1,y_1),(x_2,y_2),\ldots,(x_m,y_m)\}$，其中任意的样本 $x_i$ 为一个 $n$ 维的向量，样本标签 $y_i\in\{C_1,C_2,\ldots,C_k\}$ 有 $k$ 个类别。我们定义 $N_j(j=1,2,\ldots,k)$ 为第 $j$ 类样本的个数，$X_j$ 为第 $j$ 类样本的集合，$u_j$ 为第 $j$ 类样本的均值向量，$\Sigma_j$ 第 $j$ 类样本的协方差矩阵。
对于二分类的线性判别分析（LDA），只需要将数据投影到一条直线 $\omega$ 上即可，请利用均值向量和协方差矩阵给出二分类 LDA 的优化目标函数，以及求解思路。
将二类 LDA 推广到多类 LDA，则此时投影到的低维空间是一个超平面。假设投影到的低维空间的维度为 $d$，则对应的基向量组成的矩阵为 $W\in\mathbb R^{n\times d}$，请推理出多类 LDA 的优化目标函数。


