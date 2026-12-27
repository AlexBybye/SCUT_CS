---
source_id: algorithm-design-and-analysis-042
course_id: algorithm_design_and_analysis
title: "第四次课板书"
original_file: "学科资料/算法设计与分析/PPT-老师手书版/第四次课板书1.pdf"
document_role: note
year: 
locator_type: page
---

# 第四次课板书

<!-- page: 1 -->



2025年3月21日 星期五 14:03

## Fibonacci
$F(n)=F(n-1)+F(n-2)$，$T(n)=T(n-1)+T(n-2)+c$。递归树每非叶节点开销 $c$，根两子问题 $T(n-1),T(n-2)$，下一层 $T(n-2),T(n-3),T(n-3),T(n-4)$；层开销 $c,2c,4c,8c,\dots$。最深约 $n$、最浅约 $n/2$。
$$c(1+2+\cdots+2^{n/2})\le T(n)\le c(1+2+\cdots+2^{n-1}),\quad \Omega(2^{n/2})\le T(n)=O(2^n).$$
矩阵快速幂：
$$\begin{pmatrix} F_{n+1}&F_n\\F_n&F_{n-1}\end{pmatrix}=\begin{pmatrix}1&1\\1&0\end{pmatrix}^{n},\quad T(n)=\Theta(\lg n).$$
$n=1$ 时 $\begin{pmatrix}F_2&F_1\\F_1&F_0\end{pmatrix}=\begin{pmatrix}1&1\\1&0\end{pmatrix}$。
归纳 $k<n$，令 $A=\begin{pmatrix}1&1\\1&0\end{pmatrix}$，
$$A^n=A^{n-1}A=\begin{pmatrix}F_n&F_{n-1}\\F_{n-1}&F_{n-2}\end{pmatrix}\begin{pmatrix}1&1\\1&0\end{pmatrix}=\begin{pmatrix}F_n+F_{n-1}&F_n\\F_{n-1}+F_{n-2}&F_{n-1}\end{pmatrix}=\begin{pmatrix}F_{n+1}&F_n\\F_n&F_{n-1}\end{pmatrix}.$$

## Maximal Subarray
例：$[-4,5,3,-2,10,8,-7,12,-6,3]$；图中示例区间端点 $i$ 指向 5，$j$ 指向 -7。
目标 $\arg\max\sum_{k=i}^j A[k],1\le i,j\le n$。
Brute Force: $\Theta(n^3)$。
Divide and conquer：以中点分割，候选 $C$（完全在左部）、$D$（完全在右部）、$E$（跨中点）。
~~~text
Max_Subarray(A,p,q)
    m = floor((p+q)/2)
    C = Max_Subarray(A,p,m)
    D = Max_Subarray(A,m+1,q)
    E = Across_max(A,p,m,q)
    return max(C,D,E)

Across_max(A,p,m,q)
    left = -infinity; t = 0
    for i <- m downto p
        t += A[i]
        if t > left: left <- t
    right = -infinity; t = 0
    for j <- m+1 to q
        t += A[j]
        if t > right: right <- t
    return left + right
~~~
图中跨中点时从 $m$ 向左累加并从 $m+1$ 向右累加。分割 $c$，两个递归 $T(n/2)$，Across_max 为 $\Theta(n)$：
$$T(n)=c+T(n/2)+T(n/2)+\Theta(n)=2T(n/2)+c'n=\Theta(n\lg n).$$

## Matrix Multiplication
Input: $A=[a_{ij}]_{n\times n}$、$B=[b_{ij}]_{n\times n}$。Output $C=(c_{ij})_{n\times n}=AB$。
$$c_{ij}=\sum_{k=1}^na_{ik}b_{kj}.$$
~~~text
for i <- 1 to n
    for j <- 1 to n
        c_ij = 0
        for k <- 1 to n
            c_ij <- c_ij + a_ik * b_kj
~~~
$T(n)=\Theta(n^3)$。
按四块拆分：
$$\begin{pmatrix}r&s\\t&u\end{pmatrix}=\begin{pmatrix}a&b\\c&d\end{pmatrix}\begin{pmatrix}e&f\\g&h\end{pmatrix},\quad r=ae+bg,\ s=af+bh,\ t=ce+dg,\ u=cf+dh.$$
$a,b,c,d,e,f,g,h$ 均为 $n/2\times n/2$ 矩阵；8 次乘法、4 次矩阵加法（加法 $\Theta(n^2)$）。
$$T(n)=8T(n/2)+cn^2,\quad a=8,b=2,n^{\log_b a}=n^3,\quad n^2=O(n^{3-\epsilon}),\quad T(n)=\Theta(n^3).$$

### Strassen
同样分块，改为 7 个乘积：
$$\begin{aligned}P_1&=a(f-h),&P_2&=(a+b)h\\P_3&=(c+d)e,&P_4&=d(g-e)\\P_5&=(a+d)(e+h),&P_6&=(b-d)(g+h)\\P_7&=(a-c)(e+f).\end{aligned}$$
$$r=P_5+P_4-P_2+P_6,\quad s=P_1+P_2,\quad t=P_3+P_4,\quad u=P_5+P_1-P_3-P_7.$$
$$T(n)=7T(n/2)+\Theta(n^2)=\Theta(n^{\log_2 7})\approx\Theta(n^{2.81\ldots}).$$
末尾旁注：$n>32$。


