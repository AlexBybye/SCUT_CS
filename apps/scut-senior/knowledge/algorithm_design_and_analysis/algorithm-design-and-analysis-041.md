---
source_id: algorithm-design-and-analysis-041
course_id: algorithm_design_and_analysis
title: "第六次课板书"
original_file: "学科资料/算法设计与分析/PPT-老师手书版/第六次课板书1.pdf"
document_role: note
year: 
locator_type: page
---

# 第六次课板书

<!-- page: 1 -->



# Dynamic Programming (II)
## Maximum Sub-array（最大子数组）
数组 $A[1..n]$，求区间 $[i,j]$ 使 $\sum_{k=i}^j A[k]$ 最大。BF: $T(n)=\Theta(n^3)$；D&C: $\Theta(n\lg n)$；DP: $\Theta(n)$。
3-Step: ① State representation（状态表示）；② Equation（递推式）；③ Initialization（初始化）。

令 $b_j$ 为以 $j$ 结尾的最大子数组和（原笔记写 arg max $\sum_{k=i}^jA[k]$）。
$b_2$ 的候选：$A[2]$、$A[1]+A[2]$；$b_3$ 的候选：$A[3]$、$A[2]+A[3]$、$A[1]+A[2]+A[3]$。
$$b_j=\begin{cases}A[j]&b_{j-1}\le0\\A[j]+b_{j-1}&b_{j-1}>0.\end{cases}$$
$b=\max\{b_1,\dots,b_n\}$；初始化 $b_1=A[1]$。
~~~text
Max_Subarray(A,n)
    b[]
    b[1] = A[1]
    s = b[1]
    for j <- 2 to n
        if b[j-1] > 0
            b[j] = b[j-1] + A[j]
        else
            b[j] = A[j]
        if b[j] > s
            s = b[j]
    return s
~~~
$T(n)=\Theta(n)$。

## Grid paths（网格路径）
$n\times m$ 的网格，起点 A 在左上角，终点 B 在右下角；只向右、向下，图中 $(i,j)$ 的前驱为 $(i-1,j)$ 与 $(i,j-1)$，首行和首列皆为 1。
状态 $dp(i,j)$，递推 $dp(i,j)=dp(i-1,j)+dp(i,j-1)$，初始化 $dp(1,j)=1,dp(i,1)=1$。
~~~text
DP(i,j)
    if i == 1 || j == 1
        return 1
    else
        return DP(i-1,j) + DP(i,j-1)
DP(n,m)
~~~
原笔记分析：
$$T(n,m)=\begin{cases}c&n=1\text{或 }m=1\\T(n-1,m)+T(n,m-1)+c&\text{otherwise.}\end{cases}$$
递归树根的两个子问题分别为 $T(n-1,m),T(n,m-1)$，下一层为 $T(n-2,m),T(n-1,m-1),T(n-1,m-1),T(n,m-2)$。左端叶为 $T(1,k)$，右端叶为 $T(k',1)$；层开销 $c,2c,2^2c,\ldots$。笔记取 $h_1=\min(n,m),h_2=\max(n,m)$，写下
$$(1+2+\cdots+2^{h_1})c\le T(n,m)\le(1+2+\cdots+2^{h_2})c,\quad T(n,m)=\Theta(2^h).$$
（以上为原笔记分析的照录。）
改用 DP：
~~~text
dp[n][m]
dp[1][...] = 1
dp[...][1] = 1
for i <- 2 to n
    for j <- 2 to m
        dp[i][j] = dp[i-1][j] + dp[i][j-1]
return dp[n][m]
~~~

## Longest Common Subsequence (LCS)
$X=ABCBDAB$，$Y=BDCABA$，长度为 4 的公共子序列：BCBA、BDAB。对候选子序列判定是否属于另一串，可用两个下标 $i,j$ 扫描，耗时 $\Theta(m+n)$；原笔记还标出 $|Y|=m,|X|=n,\Theta(2^m\cdot n)$。
① $c(i,j)$: the length of $\mathrm{LCS}(x_1\ldots x_i,y_1\ldots y_j)$。
②
$$c(i,j)=\begin{cases}c(i-1,j-1)+1&X[i]=Y[j]\\\max\{c(i,j-1),c(i-1,j)\}&X[i]\ne Y[j].\end{cases}$$
③ $c(0,j)=0,c(i,0)=0$。
~~~text
dp[n+1][m+1]
dp[0][...] = 0
dp[...][0] = 0
for i <- 1 to n
    for j <- 1 to m
        if X[i] == Y[j]
            dp[i][j] = dp[i-1][j-1] + 1
        else
            dp[i][j] = max{dp[i][j-1], dp[i-1][j]}
return dp[n][m]
~~~
示例 DP 表（横向 X、纵向 Y，绿色连线示例回溯两个 LCS）：
| Y\X | − | A | B | C | B | D | A | B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| − | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| B | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| D | 0 | 0 | 1 | 1 | 1 | 2 | 2 | 2 |
| C | 0 | 0 | 1 | 2 | 2 | 2 | 2 | 2 |
| A | 0 | 1 | 1 | 2 | 2 | 2 | 3 | 3 |
| B | 0 | 1 | 2 | 2 | 3 | 3 | 3 | 4 |
| A | 0 | 1 | 2 | 2 | 3 | 3 | 4 | 4 |
时间 $T(n,m)=\Theta(nm)$；空间 $\Theta(nm)$，可优化为 $\Theta(\min(m,n))$。

## Matrix Chain Multiplication（矩阵链乘法）
$A_1A_2\cdots A_n$，不同括号化例子：$(A_1(A_2(A_3A_4)))$、$(A_1(A_2A_3)A_4)$、$((A_1A_2)(A_3A_4))$。
$A_{p\times r}B_{r\times q}=C_{p\times q}$，耗费 $p\times r\times q$ 次标量乘法。
例 $A_1:10\times100,A_2:100\times5,A_3:5\times50$：
- $(A_1A_2)A_3$：$10\times100\times5=5000$，再 $10\times5\times50=2500$，合计 7500。
- $A_1(A_2A_3)$：$100\times5\times50=25000$，再 $10\times100\times50=50000$，合计 75000。
一般在 $k=1,\ldots,n-1$ 处分割为 $(A_1\cdots A_k)(A_{k+1}\cdots A_n)$。四个矩阵的分割 $k=1:A_1(A_2A_3A_4)$；$k=2:(A_1A_2)(A_3A_4)$；$k=3:(A_1A_2A_3)A_4$，各子链继续括号化。
括号化方案数：
$$p(n)=\sum_{k=1}^{n-1}p(k)p(n-k)\ (n\ge2),\quad p(1)=1,\quad p(n)=\Omega(4^n/n^{3/2})\quad\text{(Catalan Numbers)}.$$
一维状态 $dp(j)$ 表示前缀 $A_1\cdots A_j$，但还需要后段区间。改用 $dp(i,j)$ 表示矩阵链 $A_iA_{i+1}\cdots A_j$，目标 $dp(1,n)$。


