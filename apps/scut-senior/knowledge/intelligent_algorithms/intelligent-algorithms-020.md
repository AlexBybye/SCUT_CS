---
source_id: intelligent-algorithms-020
course_id: intelligent_algorithms
title: "Pasted image 20250331190819"
original_file: "学科资料/智能算法/智能算法PPT与笔记（开源）/Pasted image 20250331190819.png"
document_role: note
year: 2025
locator_type: none
---

# Pasted image 20250331190819



## Back to step 2: Regularization
$$y=b+\sum_iw_ix_i$$
$$L=\sum_n\left(\hat y^n-(b+\sum_i w_ix_i)\right)^2+\lambda\sum_i(w_i)^2.$$
The functions with smaller $w_i$ are better.
- Why smooth functions are preferred?
$y=b+\sum_iw_ix_i$；输入 $x_i$ 增加 $\Delta x_i$，输出增加 $w_i\Delta x_i$。
- If some noises corrupt input $x_i$ when testing.
A smoother function has less influence.


