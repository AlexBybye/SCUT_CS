---
source_id: algorithm-design-and-analysis-032
course_id: algorithm_design_and_analysis
title: "第三次课板书"
original_file: "学科资料/算法设计与分析/PPT-老师手书版/第三次课板书1.pdf"
document_role: note
year: 
locator_type: page
---

# 第三次课板书

<!-- page: 1 -->



## Divide and Conquer（分治法）

1. Divide the problem into subproblems.
2. Conquer the subproblems by solving them recursively.
3. Combines subproblem solutions.

Ex. Merge Sort.
图示：把 $A$ 分成两个已排序（<）子数组，再合并成一个已排序数组，规模 $n$。
$$T(n)=2T(\frac n2)+cn.$$
Ex. 两个有序数组 1,3,5,7 和 2,4,6,8；使用指针 $i,j$ 依次选较小元素，合并为 1,2,3,4,5,6,7,8。
$$T(n)=2T(\frac n2)+cn;\quad a=2,b=2,n^{\log_b a}=n^{\log_2 2}=n.$$
原笔记记：$f(n)=cn=\Theta(n\lg^{0+1}n)=\Theta(n\lg n)$。（此处依原笔记，通常结论 $\Theta(n\lg n)$ 指整体 $T(n)$。）

## Binary Search

```text
binary_search(A,p,q,k)
    if p > q
        return -1
    m = ⌊(p+q)/2⌋
    if A[m] == k
        return m
    else if A[m] > k
        return binary_search(A,p,m-1,k)
    else
        return binary_search(A,m+1,q,k)
```

调用 binary_search(A,1,n,k)。非递归部分标为 $c$，两个递归分支均标为 $T(n/2-1)$。
$$E[T(n)]=c+\frac12T(\frac n2-1)+\frac12T(\frac n2-1)=T(\frac n2-1)+c\le T(\frac n2)+c.$$
$$T(n)=T(\frac n2)+c,\quad a=1,\ b=2,\ n^{\log_ba}=n^{\log_2 1}=n^0=1.$$
$$f(n)=c=\Theta(n^0\lg^0 n),\quad T(n)=\Theta(n^0\lg^{0+1}n)=\Theta(\lg n).$$

## $a^n$

直接循环：for (i=0; i<n; ++i)，$T(n)=\Theta(n)$。
$$a^n=\begin{cases}a^{(n-1)/2}\cdot a^{(n-1)/2}\cdot a,&n\text{ is odd}\\a^{n/2}\cdot a^{n/2},&n\text{ is even}.\end{cases}$$

```text
pow(a,n)
    if n == 1
        return a
    if n % 2 == 1
        A = pow(a,(n-1)/2)
        return A·A·a
    else
        A = pow(a,n/2)
        return A·A
```

基本情况 $C_1$，两个递归分支代价为 $T(n/2)$，乘法分别标为 $C_2,C_3$。
$$T(n)=T(\frac n2)+C,\quad a=1,b=2,\quad T(n)=\Theta(\lg n).$$


