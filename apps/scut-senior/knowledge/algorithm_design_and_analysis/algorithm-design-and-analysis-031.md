---
source_id: algorithm-design-and-analysis-031
course_id: algorithm_design_and_analysis
title: "第七次课板书"
original_file: "学科资料/算法设计与分析/PPT-老师手书版/第七次课板书.pdf"
document_role: note
year: 
locator_type: page
---

# 第七次课板书

<!-- page: 1 -->



# Dynamic Programming (II)

## Maximum Sub-array

给定数组 $A$，图示选取下标 $i$ 至 $j$ 的子数组。原笔记写为

$$\arg\max\sum_{k=i}^{j}A[k].$$

- BF: $T(n)=\Theta(n^3)$。
- D&C: $T(n)=\Theta(n\lg n)$。
- DP: $T(n)=\Theta(n)$。

**3-Step:**

1. State Representation。
2. Equation。
3. Initialization。

### State Representation

以 $j$ 为终点的连续子数组（图中 $b_{j-1}$ 延伸到 $j-1$，加上位置 $j$ 的 $A[j]$）：

$$b_j=\arg\max\sum_{k=i}^{j}A[k].$$

原笔记的候选式：

- $b_2$：$A[2]$ 或 $A[1]+A[2]$。
- $b_3$：$A[3]$、$A[2]+A[3]$ 或 $A[1]+A[2]+A[3]$。

（上述 arg max 与候选表达式按原手写笔记转录，不改写其记号。）

### Equation

$$
b_j=
\begin{cases}
A[j],&b_{j-1}\leq0,\\
A[j]+b_{j-1},&b_{j-1}>0.
\end{cases}
$$

数组 $b_1,b_2,b_3,\ldots,b_n$ 中取：

$$b=\max\{b_1,b_2,\ldots,b_n\}.$$

### Initialization

$$b_1=A[1].$$

伪代码及时间复杂度 $T(n)=\Theta(n)$：

~~~text
Max_Subarray(A,n)
    b[]
    b[1] = A[1]
    s = b[1]
    for j ← 2 to n
        if b[j-1] > 0
            b[j] = b[j-1] + A[j]
        else
            b[j] = A[j]
        if b[j] > s
            s = b[j]
    return s
~~~

---

## 网格路径计数

图示是 $n\times m$ 网格；左上角为 A，右下角为 B，横向向右、纵向向下。第一行、第一列都标 1。位置 $(i,j)$ 的路径由上方 $(i-1,j)$ 与左侧 $(i,j-1)$ 汇入。

1. 状态：$dp(i,j)$（行下标 $i$ 对应 $n$，列下标 $j$ 对应 $m$）。
2. 状态转移：

$$dp(i,j)=dp(i-1,j)+dp(i,j-1).$$

3. 初始化：

$$dp(1,j)=1,\qquad dp(i,1)=1.$$

递归版：

~~~text
DP(i,j)
    if i == 1 || j == 1
        return 1
    else
        return DP(i-1,j) + DP(i,j-1)
~~~

对于 $DP(n,m)$，原图中的递归时间式：

$$
T(n,m)=
\begin{cases}
c,\\
T(n-1,m)+T(n,m-1)+c.
\end{cases}
$$

递归树：

- 根的代价为 $c$。
- 下一层两项各 $c$，分别对应 $T(n-1,m)$、$T(n,m-1)$。
- 再下一层对应 $T(n-2,m)$、两个 $T(n-1,m-1)$、$T(n,m-2)$；中间子问题重复。
- 边界叶子形如 $T(1,k)$ 或 $T(k',1)$；各层代价标为 $c,2c,2^2c,\ldots$。

$$h_1=\min(n,m),\qquad h_2=\max(n,m).$$

$$(1+2+\cdots+2^{h_1})c\leq T(n,m)\leq(1+2+\cdots+2^{h_2})c.$$

原笔记写 $T(n,m)=\Theta(2^h)$（未单独定义此处 $h$）。

迭代版：

~~~text
dp[n][m]
dp[1][...] = 1
dp[...][1] = 1
for i ← 2 to n
    for j ← 2 to m
        dp[i][j] = dp[i-1][j] + dp[i][j-1]
return dp[n][m]
~~~

---

## Longest Common Subsequence (LCS)

- $X=ABCBDAB$
- $Y=BDCABA$

彩色连线示例给出了长度为 4 的两个公共子序列：BCBA、BDAB。

$LCS(X,Y)$。

原图还用子序列 BBB 与序列 ABCBDAB 画出索引 $i,j$ 的匹配移动，并标注 $\Theta(m+n)$。

$$|Y|=m,\quad |X|=n,\quad \Theta(2^m\cdot n).$$

1. State Representation：

$C(i,j)$: the length of $LCS(x_1\cdots x_i,\ y_1\cdots y_j)$。

2. Equation：

$$
C(i,j)=
\begin{cases}
C(i-1,j-1)+1,&X[i]=Y[j],\\
\max\{C(i,j-1),C(i-1,j)\},&X[i]\ne Y[j].
\end{cases}
$$

3. Initialization：

$$C(0,j)=0,\qquad C(i,0)=0.$$

原笔记伪代码：

~~~text
dp[n+1][m+1]
dp[0][...] = 0
dp[...][0] = 0
for i ← 1 to n
    for j ← 1 to m
        if X[i] == Y[j]
            dp[i][j] = dp[i-1][j-1] + 1
        else
            dp[i][j] = max{dp[i][j-1], dp[i-1][j]}
return dp[n][m]
~~~

$$T(n,m)=\Theta(nm).$$

以 $X=ABCBDAB$ 为列、$Y=BDCABA$ 为行的原图 DP 表（首行、首列为 0）：

| Y \ X | ∅ | A | B | C | B | D | A | B |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ∅ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| B | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 |
| D | 0 | 0 | 1 | 1 | 1 | 2 | 2 | 2 |
| C | 0 | 0 | 1 | 2 | 2 | 2 | 2 | 2 |
| A | 0 | 1 | 1 | 2 | 2 | 2 | 3 | 3 |
| B | 0 | 1 | 2 | 2 | 3 | 3 | 3 | 4 |
| A | 0 | 1 | 2 | 2 | 3 | 3 | 4 | 4 |

绿色箭头表示从表末回溯：两个分支的长度相等处可选择不同路径；示例结果 BCBA 和 BDAB（长度 4）。

$$\Theta(nm).$$

Space: $\Theta(nm)$ 可降至 $\Theta(\min(m,n))$。

---

## Matrix chain multiplication

矩阵链：

$$A_1A_2\cdots A_n.$$

括号化示例：

- $(A_1(A_2(A_3A_4)))$
- $(A_1(A_2A_3))A_4$
- $((A_1A_2)(A_3A_4))$

若 $A$ 为 $p\times r$，$B$ 为 $r\times q$，则 $A\cdot B=C_{p\times q}$，乘法次数为 $p\times r\times q$。

例：

| 矩阵 | 维度 |
|---|---|
| $A_1$ | $10\times100$ |
| $A_2$ | $100\times5$ |
| $A_3$ | $5\times50$ |

计算 $(A_1A_2)A_3$：

- $A_1A_2$：$10\times100\times5=5000$，结果维度 $10\times5$；
- $(A_1A_2)A_3$：$10\times5\times50=2500$；
- 总数 $5000+2500=7500$（高亮）。

计算 $A_1(A_2A_3)$：

- $A_2A_3$：$100\times5\times50=25000$，结果维度 $100\times50$；
- $A_1(A_2A_3)$：$10\times100\times50=50000$；
- 总数 $25000+50000=75000$（高亮）。

### 括号化方案数量

$$
(A_1A_2\cdots A_k)(A_{k+1}\cdots A_n),\quad k=1,\ldots,n-1.
$$

四矩阵示例：$A_1A_2A_3A_4$。

1. $k=1$：$A_1(A_2A_3A_4)$；图中进一步展开 $A_1(A_2(A_3A_4))$。
2. $k=2$：$(A_1A_2)(A_3A_4)$。
3. $k=3$：$(A_1A_2A_3)A_4$；图中进一步展开 $(A_1(A_2A_3))A_4$。

对长度 $k$ 和 $n-k$ 的两段分别括号化：

$$
P(n)=\sum_{k=1}^{n-1}P(k)\cdot P(n-k),\quad n\geq2,
\qquad P(1)=1.
$$

$$P(n)=O\left(\frac{4^n}{n^{3/2}}\right),\quad\text{Catalan Numbers}.$$

### DP

最初尝试 $dp(j)$，处理前缀 $A_1\cdots A_j$。图中将整链分为区间 $(1,j)$、$(j+1,n)$，进一步改为区间状态 $dp(i,j)$，对应 $A_i A_{i+1}\cdots A_j$；最终求 $dp(1,n)$。

拆分为：

$$(A_i\cdots A_k)(A_{k+1}\cdots A_j).$$

其中左段 $dp(i,k)$ 的结果维度为 $p_{i-1}\times p_k$，右段 $dp(k+1,j)$ 的结果维度为 $p_k\times p_j$，合并乘法次数 $p_{i-1}p_kp_j$。

矩阵尺寸：
$A_1:p_0\times p_1$，
$A_2:p_1\times p_2$，
$A_3:p_2\times p_3$，……，
$A_k:p_{k-1}\times p_k$，
$A_{k+1}:p_k\times p_{k+1}$，……，
$A_j:p_{j-1}\times p_j$。

$$
dp(i,j)=\begin{cases}
0,&i=j,\\
\displaystyle\min_{i\le k<j}\{dp(i,k)+dp(k+1,j)+p_{i-1}p_kp_j\},&i<j.
\end{cases}
$$

### 六矩阵例题

| 矩阵 | $A_1$ | $A_2$ | $A_3$ | $A_4$ | $A_5$ | $A_6$ |
|---|---|---|---|---|---|---|
| 维度 | $30\times35$ | $35\times15$ | $15\times5$ | $5\times10$ | $10\times20$ | $20\times25$ |

$dp(i,j)$ 表：

| i \ j | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 15750 | 7875 | 9375 | 11875 | 15125 |
| 2 | | 0 | 2625 | 4375 | 7125 | 10500 |
| 3 | | | 0 | 750 | 2500 | 5375 |
| 4 | | | | 0 | 1000 | 3500 |
| 5 | | | | | 0 | 5000 |
| 6 | | | | | | 0 |

最优拆分位置表（主对角线留空）：

| i \ j | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| 1 | | 1 | 1 | 3 | 3 | 3 |
| 2 | | | 2 | 3 | 3 | 3 |
| 3 | | | | 3 | 3 | 3 |
| 4 | | | | | 4 | 5 |
| 5 | | | | | | 5 |
| 6 | | | | | | |

最优括号式：

$$(A_1(A_2A_3))((A_4A_5)A_6).$$

手写算例：

$$
\begin{aligned}
dp(2,3)
&=\min_{2\le k<3}\{dp(2,2)+dp(3,3)+p_1p_2p_3\}\\
&=35\times15\times5\\
&=2625,\quad k=2.
\end{aligned}
$$

对 $dp(1,3)$，$1\le k<3$。

- $k=1$：

$$
\begin{aligned}
dp(1,1)+dp(2,3)+p_0p_1p_3
&=2625+30\times35\times5\\
&=2625+5250\\
&=7875.
\end{aligned}
$$

高亮 $k=1$，括号式 $A_1(A_2A_3)$。

- $k=2$（原笔记的算式照录）：

$$
\begin{aligned}
dp(1,2)+dp(3,3)+p_0p_2p_3
&=15750+0+35\times15\times5\\
&=15750+2625\\
&=18375.
\end{aligned}
$$

（原手写上式的代入数字与其前面的维度标注不一致，照录不改。）

$dp(1,6)$：$1\le k<6$。

$$
\begin{aligned}
dp(1,2)&=\min_{1\le k<2}\{dp(1,1)+dp(2,2)+p_0p_1p_2\}\\
&=30\times35\times15\\
&=15750,\quad k=1.
\end{aligned}
$$

---

## Optimal Binary Search Tree

- Given sequence $K=\langle k_1,k_2,\ldots,k_n\rangle$ of $n$ distinct keys, sorted $k_1<k_2<\cdots<k_n$.
- Want to build a binary search tree from $K$.
- For $k_i$, have probability $p_i$ that a search is for $k_i$.
- Want BST with minimum expected search cost.
- For $k_i$, cost $=depth_T(k_i)+1$.

$$
\begin{aligned}
E[T]&=\sum_{i=1}^{n}(depth_T(k_i)+1)\cdot p_i\\
&=\sum_{i=1}^{n}depth_T(k_i)\cdot p_i+\sum_{i=1}^{n}p_i\\
&=1+\sum_{i=1}^{n}depth_T(k_i)\cdot p_i.
\end{aligned}
$$

例：

| $k_i$ | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| $p_i$ | 0.25 | 0.2 | 0.05 | 0.2 | 0.3 |

树 $T_1$：

- 根 $k_2$（深度0）。
- 左子 $k_1$（深度1）。
- 右子 $k_4$（深度1），其左右子分别是 $k_3,k_5$（深度2）。

$$
E[T_1]=1+1\times0.25+0\times0.2+2\times0.05+1\times0.2+2\times0.3=2.15.
$$

树 $T_2$：

- 根 $k_2$（深度0）。
- 左子 $k_1$（深度1）。
- 右子 $k_5$（深度1），$k_5$ 的左子为 $k_4$（深度2），$k_4$ 的左子为 $k_3$（深度3）。

$$
E[T_2]=1+1\times0.25+0\times0.2+3\times0.05+2\times0.2+1\times0.3=2.10.
$$

以 $k_r$ 为根，左子树键范围 $k_1,\ldots,k_{r-1}$，右子树键范围 $k_{r+1},\ldots,k_n$：

$$P(n)=\sum_{r=1}^{n}P(r-1)\cdot P(n-r)=\Omega\left(\frac{4^n}{n^{3/2}}\right).$$

### DP 方程

区间 $k_i,\ldots,k_r,\ldots,k_j$，记最小期望搜索代价为 $dp(i,j)$。选根 $k_r$ 后，两侧子树深度各加 1。

$$
\begin{aligned}
dp(i,j)
={}&dp(i,r-1)+dp(r+1,j)\\
&+[p_i+p_{i+1}+\cdots+p_{r-1}]+p_r+[p_{r+1}+\cdots+p_j].
\end{aligned}
$$

$$
dp(i,j)=\min_{i\le r\le j}\left\{dp(i,r-1)+dp(r+1,j)+\sum_{k=i}^{j}p_k\right\}.
$$

初始化及完整式：

$$
dp(i,j)=
\begin{cases}
p_i,&i=j,\\
0,&i>j,\\
\displaystyle\min_{i\le r\le j}\left\{dp(i,r-1)+dp(r+1,j)+\sum_{k=i}^{j}p_k\right\},&i<j.
\end{cases}
$$

手写原图以边界 $1\le i,j\le n$ 标注；空区间的例子也包含 $dp(1,0)$。

沿用前例概率。DP 表原图：

| i \ j | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 0 | 0.25 | 0.65 | 0.8 | 1.25（手写小字略模糊） | 2.10 |
| 2 | | 0 | 0.2 | 0.3 | 0.75 | 1.35 |
| 3 | | | 0 | 0.05 | 0.3 | 0.85 |
| 4 | | | | 0 | 0.2 | 0.7 |
| 5 | | | | | 0 | 0.3 |
| 6 | | | | | | 0 |

根下标表：

| i \ j | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|
| 1 | 1 | 1 | 1 | 2 | 2 |
| 2 | | 2 | 2 | 2 | 4 |
| 3 | | | 3 | 4 | 5 |
| 4 | | | | 4 | 5 |
| 5 | | | | | 5 |

高亮 $dp(1,5)=2.10$，根下标为 2；右侧重构所示最优树：$k_2$ 的左子 $k_1$、右子 $k_5$，$k_5$ 的左子 $k_4$，$k_4$ 的左子 $k_3$。

计算 $dp(1,2)$，$1\le r\le2$：

- $r=1$：

$$
\begin{aligned}
dp(1,0)+dp(2,2)+p_1+p_2
&=0+0.2+0.25+0.2\\
&=0.65.
\end{aligned}
$$

- $r=2$：

$$
\begin{aligned}
dp(1,1)+dp(3,2)+p_1+p_2
&=0.25+0+0.25+0.2\\
&=0.7.
\end{aligned}
$$

故高亮 $r=1,\ dp(1,2)=0.65$。

---

## Summary

1. Overlapping subproblem.
2. Optimal substructure.

Merge Sort 图示：数组分为左右两段，各自有序（均以小于号表示），弧线示意合并。

$$F(n)=F(n-1)+F(n-2).$$

Fibonacci 递归树：根 $F(n)$ 的两子节点为 $F(n-1)$、$F(n-2)$；下一层依次为 $F(n-2)$、$F(n-3)$、$F(n-3)$、$F(n-4)$。高亮重复出现的 $F(n-2)$ 和 $F(n-3)$。

原笔记另有下标 $0$ 至 $20$ 的一维路径示意，其中 3、4、6、8、9、12、16、18 标零并划叉，位置 1、2 分别写为 1、2。弧线示意向前续接：

$$dp(1)=1,\quad dp(2)=2.$$

$$dp(20)=dp(19)+dp(17).$$

$$dp(19)=dp(17)+dp(15).$$

$$dp(n)=dp(n-1)+dp(n-2)+dp(n-3)+dp(n-4).$$

### 数字三角形

原数组（仅左上三角形区域填数）：

| 3 | | | |
|---:|---:|---:|---:|
| 7 | 4 | | |
| 2 | 4 | 6 | |
| 8 | 5 | 9 | 3 |

对应 DP 表：

| 23 | | | |
|---:|---:|---:|---:|
| 20 | 19 | | |
| 10 | 13 | 15 | |
| 8 | 5 | 9 | 3 |

图中高亮路径：$3\to7\to4\to9$；DP 中沿 $9\to13\to20\to23$ 反向汇总。状态 $a(i,j)$，网格大小 $n\times m$。

原图用 max 括号框出的转移：

$$dp(i,j)=\max\{dp(i+1,j)+A[i][j],\ dp(i+1,j+1)+A[i][j]\}.$$

$$T(n,m)=\Theta(nm).$$

末端另标 $2^n$。

> 转录说明：手写图的公式、例表、伪代码、树与箭头关系均按视觉阅读整理，仅保留原图中的计算和记号；少量明显含糊的下标或数字已在相应处注记，并不替讲义改题。


