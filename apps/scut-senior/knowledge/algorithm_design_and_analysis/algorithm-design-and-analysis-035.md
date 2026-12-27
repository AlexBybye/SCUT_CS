---
source_id: algorithm-design-and-analysis-035
course_id: algorithm_design_and_analysis
title: "第二次上课板书"
original_file: "学科资料/算法设计与分析/PPT-老师手书版/第二次上课板书-2.pdf"
document_role: note
year: 
locator_type: page
---

# 第二次上课板书

<!-- page: 1 -->



## Recurrence（递归）
2025年3月7日 星期五 15:23
$$T(n)=\begin{cases}1&n=1\\T(n-1)+1&n>1\end{cases},\quad
F(n)=\begin{cases}1&n=0,1\\F(n-1)+F(n-2)&\text{otherwise}\end{cases}.$$
$$T(n)=\begin{cases}1&n=1\\2T(n/2)+n&n>1\end{cases},\quad
T(n)=\begin{cases}0&n=2\\T(\sqrt n)+1&n>2.\end{cases}$$

### Merge-Sort
将长度为 $n$ 的数组 $A$ 平分成各 $n/2$ 的两段，各自排序后合并成有序的 $A'$。
~~~text
Merge_Sort(A,p,q):
    if (p >= q) return
    m = floor((p+q)/2)
    Merge_Sort(A,p,m)
    Merge_Sort(A,m+1,q)
    Merge(A,p,m,q)
Merge_Sort(A,1,n)
~~~
判断和分割 $O(1)$，两个递归 $T(n/2)$，Merge $\Theta(n)$（$cn$）。
$$T(n)=2T(n/2)+cn+O(1)=2T(n/2)+cn.$$

### Substitution Method（递推法）
1. Guess the solution.
2. Use induction to prove it.

例1：$T(1)=1,\ T(n)=2T(n/2)+n\ (n>1)$（旁注 $T(n)=\Theta(n\lg n)$）。
Guess: $T(n)=O(n^3)$，寻找 $c,n_0$ 使 $0\le T(n)\le cn^3$ 对 $n\ge n_0$ 成立。
- $k=1$：$T(1)=1\le c\cdot1^3$。
- 假设 $k<n$ 时 $T(k)\le ck^3$，因 $n/2<n$，
$$T(n)=2T(n/2)+n\le2c(n/2)^3+n=\frac{cn^3}{4}+n=cn^3-\left(\frac{3c}{4}n^3-n\right)\le cn^3.$$
余项需非负；取 $n_0=1,\ c\ge4/3$ 即可。

例2：$T(1)=1,\ T(n)=4T(n/2)+100n\ (n>1)$（旁注 $O(n^2)$）。
Guess: $T(n)=O(n^3)$，$0\le T(n)\le cn^3$。
- $k=1$：$T(1)=1\le c$；归纳假设 $k<n,\ T(k)\le ck^3$。
- $k=n$：
$$T(n)=4T(n/2)+100n\le4c(n/2)^3+100n=\frac c2n^3+100n=cn^3-\underbrace{\left(\frac c2n^3-100n\right)}_{\text{Remainder}\ge0}\le cn^3.$$
取 $n_0=1,\ c\ge200$。

例3：$T(1)=1,\ T(n)=9T(n/3)+n\ (n>1)$。
Guess: $T(n)=O(n^2)$，先试 $0\le T(n)\le cn^2$。归纳假设 $k<n,\ T(k)\le ck^2$，则
$$T(n)=9T(n/3)+n\le9c(n/3)^2+n=cn^2+n>cn^2.$$
原假设不能直接完成归纳（图中划掉）。
强化假设 $T(n)\le c_1n^2-c_2n\le c_1n^2$，$c_1,c_2>0$：
$$\begin{aligned}T(n)&=9T(n/3)+n\\&\le9[c_1(n/3)^2-c_2(n/3)]+n\\&=c_1n^2-3c_2n+n\\&=c_1n^2-c_2n-(2c_2n-n)\\&\le c_1n^2-c_2n\le c_1n^2.\end{aligned}$$
令 $2c_2n-n\ge0$，取 $n_0=1,c_2\ge1/2$。于是 $T(n)=O(n^2)$。


