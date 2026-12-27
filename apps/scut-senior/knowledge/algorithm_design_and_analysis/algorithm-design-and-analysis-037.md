---
source_id: algorithm-design-and-analysis-037
course_id: algorithm_design_and_analysis
title: "第五次课板书"
original_file: "学科资料/算法设计与分析/PPT-老师手书版/第五次课板书2.pdf"
document_role: note
year: 
locator_type: page
---

# 第五次课板书

<!-- page: 1 -->



## Order statistics（顺序统计量）
2025年3月28日 星期五 15:13
数组 $A[1..n]$，求 $n$ 个元素中的第 $i$ 小者（i-th smallest）；Rank(i)。

### Select(A,n,i)
1. Divide the $n$ elements into groups of 5. Find the median of each 5-element group. 成本 $c\lfloor n/5\rfloor=\Theta(n)$。
2. Recursively Select the median $x$ of the $\lfloor n/5\rfloor$ group medians to be the pivot，成本 $T(n/5)$。
3. Partition around the pivot $x$. Let $k=\mathrm{rank}(x)$。成本 $\Theta(n)$。
4. If $i=k$, return $x$; else if $i<k$, recursively Select the $i$-th smallest element in the lower part; otherwise recursively Select the $(i-k)$-th smallest element in the upper part。两分支成本分别标为 $T(3n/4)$，实际只走其中一个。
图示：每列为一个五元素组，中央的中位数着黄色；这些中位数中取红色中心 $x$。在 $x$ 左侧的若干组中，中位数及其较小的两个元素都不超过 $x$（左橙圈 $\le x$）；右侧组的中位数及其较大的两个元素不小于 $x$（右橙圈 $\ge x$）。例示 $k=\mathrm{rank}(x),\ i<k$。
$$\begin{aligned}
T(n)&=\Theta(n)+T(n/5)+T(3n/4)\\
&=T(n/5)+T(3n/4)+cn\\
&\le \frac15an+\frac34an+cn=\frac{19}{20}an+cn\\
&=an-\left(\frac a{20}-c\right)n\le an.
\end{aligned}$$
其中 $n/5<n,\ 3n/4<n$；使 $a/20-c\ge0$，取 $a\ge20c$，所以 $T(n)\le an=O(n)$。


