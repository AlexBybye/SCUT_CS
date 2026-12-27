---
source_id: algorithm-design-and-analysis-036
course_id: algorithm_design_and_analysis
title: "第五次课板书"
original_file: "学科资料/算法设计与分析/PPT-老师手书版/第五次课板书1.pdf"
document_role: note
year: 
locator_type: page
---

# 第五次课板书

<!-- page: 1 -->



## Dynamic Programming（动态规划）
2025年3月28日 星期五 16:15
$$F(n)=F(n-1)+F(n-2).$$
递归树根 $F(n)$，子节点 $F(n-1),F(n-2)$；再下一层从左至右 $F(n-2),F(n-3),F(n-3),F(n-4)$。蓝圈强调重复的 $F(n-2)$、$F(n-3)$ 子问题；右上两相邻单元示意复用已计算状态。
~~~text
F[n]
F[0] = 0; F[1] = 1
for (i=2; i<=n; ++i)
    F[i] = F[i-1] + F[i-2]
return F[n]
~~~
$T(n)=\Theta(n)$。


