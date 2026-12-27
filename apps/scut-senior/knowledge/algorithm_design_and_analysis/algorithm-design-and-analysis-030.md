---
source_id: algorithm-design-and-analysis-030
course_id: algorithm_design_and_analysis
title: "第一次课板书"
original_file: "学科资料/算法设计与分析/PPT-老师手书版/第一次课板书.pdf"
document_role: note
year: 
locator_type: page
---

# 第一次课板书

<!-- page: 1 -->



2025年2月28日 星期五 15:17

## The problem of Sorting
Input: sequence $\langle a_1,a_2,\ldots,a_n\rangle$ of numbers.

Output: permutation $\langle a'_1,a'_2,\ldots,a'_n\rangle$ such that $a'_1\le a'_2\le\cdots\le a'_n$.

Ex. 8 2 4 9 3 6. Output: 2 3 4 6 8 9.

## Insertion Sort

原图伪代码 Insertion_Sort(A,n)，输入 $A[1,\ldots,n]$：

```text
1. for j ← 2 to n
2.     key ← A[j]
3.     i ← j - 1
4.     while i > 0 and A[i] > key
5.         A[i+1] ← A[i]
6.         i ← i - 1
7.     A[i+1] ← key
```

示例图中的数组变换：
- 8,2,4,9,3,6（$i=1,j=2$，2 为 key）
- 8,8,4,9,3,6（$i$ 减到 0）
- 2,8,4,9,3,6（$i$ 指 8，$j$ 指 4）
- 2,4,8,9,3,6（$i$ 指 8，$j$ 指 9）
- 2,4,8,9,3,6（$i$ 指 9，$j$ 指 3，箭头示意把 3 向左插入）
- 2,3,4,8,9,6（$i$ 指 9，$j$ 指 6，箭头示意把 6 向左插入）
- 2,3,4,6,8,9。

| line | Cost | times |
|---:|---:|---:|
| 1 | $C_1$ | $n$ |
| 2 | $C_2$ | $n-1$ |
| 3 | $C_3$ | $n-1$ |
| 4 | $C_4$ | $\sum_{j=2}^nt_j$ |
| 5 | $C_5$ | $\sum_{j=2}^n(t_j-1)$ |
| 6 | $C_6$ | $\sum_{j=2}^n(t_j-1)$ |
| 7 | $C_7$ | $n-1$ |

$$
T(n)=C_1n+C_2(n-1)+C_3(n-1)+C_4\sum_{j=2}^nt_j+C_5\sum_{j=2}^n(t_j-1)+C_6\sum_{j=2}^n(t_j-1)+C_7(n-1).
$$

Best Case: already sorted. $A[i]\le key$, $t_j=1$.
$$\begin{aligned}T(n)&=C_1n+C_2(n-1)+C_3(n-1)+C_4(n-1)+C_7(n-1)\\&=(C_1+C_2+C_3+C_4+C_7)n-(C_2+C_3+C_4+C_7)\\&=an+b=\Theta(n).\end{aligned}$$

Worse Case: reverse sorted order. $t_j=j$.
$$\begin{aligned}T(n)&=C_1n+C_2(n-1)+C_3(n-1)+C_4\sum_{j=2}^{n}j+C_5\sum_{j=2}^{n}(j-1)\\&\quad+C_6\sum_{j=2}^{n}(j-1)+C_7(n-1).\end{aligned}$$
$$\sum_{j=2}^{n}j=(2+\cdots+n)=\frac{(2+n)(n-1)}2.$$
$$\sum_{j=2}^{n}(j-1)=(1+2+\cdots+n-1)=\frac{(n-1+1)(n-1)}2.$$
原笔记展开式：
$$T(n)=\left(\frac{C_4}2+\frac{C_5}2+\frac{C_6}2\right)n^2+\left(C_1+C_2+C_3+C_7-\frac{C_4}2-\frac{C_5}2-\frac{C_6}2\right)n-(C_2+C_3+C_4+C_7).$$
$$=an^2+bn+c=O(n^2).$$
（上式按原笔记转录。）


