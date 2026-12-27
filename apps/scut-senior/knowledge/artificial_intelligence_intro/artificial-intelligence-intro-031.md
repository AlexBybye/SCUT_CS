---
source_id: artificial-intelligence-intro-031
course_id: artificial_intelligence_intro
title: "微信图片_20260709115256_35"
original_file: "学科资料/人工智能导论/押押押/微信图片_20260709115256_35_328.png"
document_role: note
year: 2026
locator_type: none
---

# 微信图片_20260709115256_35



## 29. 前馈神经网络损失函数计算
两类损失函数（复习文档第79页）：

|损失函数|公式|适用场景|
|---|---|---|
|MSE（均方误差）|$(1/N)\sum(y_i-\hat y_i)^2$|回归任务|
|交叉熵损失|$-\sum y_i\cdot\log(\hat y_i)$|分类任务|

交叉熵细节：
- $y_i$ 是真实标签的 one-hot 编码，$\hat y_i$ 是预测概率
- 衡量两个概率分布的差异
- 交叉熵 + Softmax 联合梯度有简化形式：$dz=\hat y-y$（预测减真实，极简洁）

计算流程（以分类为例）：
1. 前向传播得到最后一层输出 z
2. 经过 Softmax: $\hat y_i=e^{z_i}/\sum e^{z_j}$，得到归一化概率
3. 计算交叉熵：$L=-\sum y_i\cdot\log(\hat y_i)$
4. 这个 L 就是损失值，反向传播从此出发

### 30. 反向传播算法的推导与应用
历史：1974 Werbos 博士论文提出 → 1986 Rumelhart & Hinton 完善推广。
核心：用链式求导法则，从输出层向输入层逐层计算损失对各参数的梯度。
三层网络梯度流（复习文档第81页）：
输出层：$dz^{(L)}=a^{(L)}-y$（预测值-真实值，起点）
隐藏层：$dz^{(l)}=(W^{(l+1)})^T\cdot dz^{(l+1)}\odot f'(z^{(l)})$（误差反向传播）
权重梯度：$\partial L/\partial W^{(l)}=dz^{(l)}\cdot(a^{(l-1)})^T$
偏置梯度：$\partial L/\partial b^{(l)}=dz^{(l)}$
更新规则：$W\leftarrow W-\eta\cdot\partial L/\partial W,\ b\leftarrow b-\eta\cdot\partial L/\partial b$

三种梯度下降变体：
|变体|每步用多少数据|特点|
|---|---|---|
|批量梯度下降|全数据集|最准确但最慢|


