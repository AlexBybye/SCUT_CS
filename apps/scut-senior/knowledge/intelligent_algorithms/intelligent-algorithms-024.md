---
source_id: intelligent-algorithms-024
course_id: intelligent_algorithms
title: "梯度优化策略GD"
original_file: "学科资料/智能算法/智能算法PPT与笔记（开源）/梯度优化策略GD.md"
document_role: note
year: 
locator_type: heading
---

# 梯度优化策略GD

1. **批量梯度下降（Batch Gradient Descent）**：使用整个训练数据集计算梯度。
    
2. **随机梯度下降（Stochastic Gradient Descent）**：每次迭代使用单个或少量样本来计算梯度。
    
3. **小批量梯度下降（Mini-batch Gradient Descent）**：使用部分训练数据集来计算梯度。
## 小心过拟合！万事留一线！我们可以搞一个Lambert去测试拟合好坏


[原始笔记所嵌 Pasted image 20250331190243.png 缺失。已检查原笔记同目录、项目内对应文件及本地Git全部历史，均未发现该文件；无法确认其具体内容，不以相邻正则化讲义推测补写。]



Back to step 2: Regularization

$$y=b+\sum_i w_ix_i$$
$$L=\sum_n\left(\hat y^n-\left(b+\sum_iw_ix_i\right)\right)^2+\lambda\sum_i(w_i)^2$$
The functions with smaller $w_i$ are better.

- Why smooth functions are preferred? 若输入 $x_i$ 增加 $\Delta x_i$，输出 $y$ 增加 $w_i\Delta x_i$。
- If some noises corrupt input $x_i$ when testing. A smoother function has less influence.




Regularization

| $\lambda$ | Training | Testing |
|---:|---:|---:|
|0|1.9|102.3|
|1|2.3|68.7|
|10|3.5|25.7|
|100|4.1|11.1|
|1000|5.6|12.8|
|10000|6.3|18.7|
|100000|8.5|26.8|

图示 $\lambda$ 增大时函数 smoother，训练误差逐步增加，测试误差先降后升。How smooth? Select $\lambda$ obtaining the best model. Training error: larger $\lambda$, considering the training error less. We prefer smooth function, but don't be too smooth.


