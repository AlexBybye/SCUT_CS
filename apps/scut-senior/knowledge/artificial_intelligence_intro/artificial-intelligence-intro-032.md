---
source_id: artificial-intelligence-intro-032
course_id: artificial_intelligence_intro
title: "微信图片_20260709115315_36"
original_file: "学科资料/人工智能导论/押押押/微信图片_20260709115315_36_328.png"
document_role: note
year: 2026
locator_type: none
---

# 微信图片_20260709115315_36



（表续）
|变体|每步用多少数据|特点|
|---|---|---|
|随机梯度下降（SGD）|1个样本|快但不稳定|
|小批量梯度下降|若干样本（batch）|折中，实际最常用|

意义：解决了多层网络参数优化的难题，是深度[原图遮挡]基石——没有 BP，就没有今天的 GPT。
**例题二：Max 门（取最大值，如 ReLU / MaxPooling 中常见）**
题目：下图所示的取最大值操作，A 处的输入为 3，B 处的输入为 7，C 处的输出为 7。如果 C 处的梯度为 2，则 A 处和 B 处的梯度分别是（）
图：A=3，B=7 → max → C=7。
A. 1,1　 B. 2,2　 C. 0,2　 D. 2,0
解析：
Max 门：$C=\max(A,B)$
因为 $B=7>A=3$，所以 C 的输出完全由 B 决定，与 A 无关。
$$\frac{\partial C}{\partial A}=0$$（因为 A 不是最大值，对输出没有贡献）
$$\frac{\partial C}{\partial B}=1$$（因为 B 就是最大值本身）
链式法则：
$$\frac{\partial L}{\partial A}=2\times0=0$$
$$\frac{\partial L}{\partial B}=2\times1=2$$
答案：C. 0,2


