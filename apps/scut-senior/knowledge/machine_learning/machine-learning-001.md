---
source_id: machine-learning-001
course_id: machine_learning
title: "微信图片_20260607143233"
original_file: "学科资料/机器学习/往年卷与高频习题（来自Piston tiger）/微信图片_20260607143233.jpg"
document_role: note
year: 2026
locator_type: none
---

# 微信图片_20260607143233



4. 考虑一个二分类问题，训练集包含两个样本点 $x_1=(1,2),y_1=+1,x_2=(3,1),y_2=-1$。
(1) 计算线性核函数 $K(x_i,x_j)=x_i^Tx_j$ 的核矩阵；
(2) 使用线性核的 SVM 对偶优化问题：
$$\max_\alpha\sum_{i=1}^2\alpha_i-\frac12\sum_{i=1}^2\sum_{j=1}^2\alpha_i\alpha_jy_iy_jK(x_i,x_j)$$
约束条件：$\alpha_i\ge0,\sum_{i=1}^2\alpha_iy_i=0$。
求解拉格朗日乘子 $\alpha_1,\alpha_2$。


