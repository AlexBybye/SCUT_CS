---
source_id: algorithm-design-and-analysis-043
course_id: algorithm_design_and_analysis
title: "第四次课板书"
original_file: "学科资料/算法设计与分析/PPT-老师手书版/第四次课板书2.pdf"
document_role: note
year: 
locator_type: page
---

# 第四次课板书

<!-- page: 1 -->



# Quick Sort
2025年3月21日 星期五 15:25
数组划分为 $k$ 个 $\le x$ 元素、枢轴 $x$（位置 $m$）、$n-k-1$ 个 $\ge x$ 元素。
~~~text
Quick_Sort(A,p,q)
    x <- A[p]
    m <- Partition(A,p,q,x)
    Quick_Sort(A,p,m-1)
    Quick_Sort(A,m+1,q)

Partition(A,p,q,x)
    i <- p
    for j <- p+1 to q
        if A[j] <= x
            i <- i+1
            swap(A[i], A[j])
    swap(A[p], A[i])
    return i
~~~
取枢轴成本 $c$，Partition $\Theta(n)$，两个递归 $T(k)$、$T(n-k-1)$。
划分例（枢轴为 6，指针 $i$ 记录小元素边界，$j$ 向右扫描）：
- [6,10,13,5,8,3,2,11]
- [6,5,13,10,8,3,2,11]（交换 10 与 5）
- [6,5,3,10,8,13,2,11]（交换 13 与 3）
- [6,5,3,2,8,13,10,11]（交换 10 与 2）
- [2,5,3,6,8,13,10,11]（最后交换枢轴 6 与 2，左侧 $\le6$，右侧 $\ge6$）。
Quick_sort(A,1,n)，
$$T(n)=T(k)+T(n-k-1)+cn.$$

## Increase order
枢轴在首部，右侧 $n-1$ 个元素，$k=0$。
$$T(n)=T(0)+T(n-1)+cn=T(n-1)+cn=c(n+(n-1)+\cdots+1)=\frac{n(n+1)}2c=\Theta(n^2).$$
递归树只有单链，每层成本 $cn,c(n-1),c(n-2),\ldots,c$。

### Decrease order
枢轴在末部，左侧 $n-1$ 个元素。
$$T(n)=T(n-1)+T(0)+cn=T(n-1)+cn=\Theta(n^2).$$

### Best case
$k=n/2$。
$$T(n)=T(k)+T(n-k-1)+cn=T(n/2)+T(n/2-1)+cn\le2T(n/2)+cn=O(n\lg n).$$

### 不均衡划分
$k=n/10$，
$$T(n)=T(n/10)+T(9n/10-1)+cn\le T(n/10)+T(9n/10)+cn.$$
递归树根开销 $cn$，下一层 $cn/10,9cn/10$；再下一层 $cn/100,9cn/100,9cn/100,81cn/100$；每完整层合计 $cn$。
最短路径 $(1/10)^{h_1}n=1\Rightarrow h_1=\log_{10}n$；
最长路径 $(9/10)^{h_2}n=1\Rightarrow h_2=\log_{10/9}n$。
$$cn\log_{10}n=cn h_1\le T(n)\le cn h_2=cn\log_{10/9}n,\quad T(n)=\Theta(n\lg n).$$
Lucky / unlucky 交替发生：
$$L(n)=2U(n/2)+cn\quad\text{(lucky)},\qquad U(n)=L(n-1)+cn\quad\text{(unlucky)}.$$
代入：
$$L(n)=2\big[L(n/2-1)+cn/2\big]+cn=2L(n/2-1)+cn+cn=2L(n/2-1)+c'n=\Theta(n\lg n).$$
Lucky!


