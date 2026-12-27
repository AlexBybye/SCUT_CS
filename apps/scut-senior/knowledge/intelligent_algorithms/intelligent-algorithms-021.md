---
source_id: intelligent-algorithms-021
course_id: intelligent_algorithms
title: "Pasted image 20250331190918"
original_file: "学科资料/智能算法/智能算法PPT与笔记（开源）/Pasted image 20250331190918.png"
document_role: note
year: 2025
locator_type: none
---

# Pasted image 20250331190918



## Regularization
|$\lambda$|Training|Testing|
|---|---|---|
|0|1.9|102.3|
|1|2.3|68.7|
|10|3.5|25.7|
|100|4.1|11.1|
|1000|5.6|12.8|
|10000|6.3|18.7|
|100000|8.5|26.8|
曲线趋势：$\lambda$ 增大时模型 smoother，训练误差上升，而测试误差先下降后上升。
How smooth? Select $\lambda$ obtaining the best model.
- Training error: larger $\lambda$, considering the training error less.
- We prefer smooth function, but don't be too smooth.


