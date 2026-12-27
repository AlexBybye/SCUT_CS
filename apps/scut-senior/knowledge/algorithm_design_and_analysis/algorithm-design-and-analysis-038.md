---
source_id: algorithm-design-and-analysis-038
course_id: algorithm_design_and_analysis
title: "第五次课板书"
original_file: "学科资料/算法设计与分析/PPT-老师手书版/第五次课板书3.pdf"
document_role: note
year: 
locator_type: page
---

# 第五次课板书

<!-- page: 1 -->



数组 $A$ 按枢轴 $x$ 划分为左侧 $k$ 个 $\le x$ 元素、枢轴 $x$ 及右侧 $n-k-1$ 个 $>x$ 元素。
$$T(n)=T(k)+T(n-k-1)+\Theta(n)=T(k)+T(n-k-1)+cn,$$
$k=0,1,\ldots,n-1$。各可能的递归子项为：
$k=0:T(0)+T(n-1)$；
$k=1:T(1)+T(n-2)$；
$k=2:T(2)+T(n-3)$；
……；
$k=n-1:T(n-1)+T(0)$。
期望：
$$\begin{aligned}E[T(n)]&=\frac1nE\left[\sum_{k=0}^{n-1}(T(k)+T(n-k-1)+cn)\right]\\&=\frac2nE\left[\sum_{k=0}^{n-1}T(k)\right]+E[cn].\end{aligned}$$



<!-- page: 2 -->



$$\frac1n\sum_{k=0}^{n-1}T(k)+\frac1n\sum_{k=0}^{n-1}T(n-k-1)+cn,$$
两个求和分别是 $T(0)+\cdots+T(n-1)$ 和 $T(n-1)+\cdots+T(0)$。
$$E[T(n)]=\frac2n\sum_{k=0}^{n-1}E[T(k)]+cn=\frac2n\sum_{k=2}^{n-1}E[T(k)]+cn\le an\lg n.$$
$T(0),T(1)$ 的常数部分计入 $cn$。目标 $E[T(n)]=O(n\lg n)$。
Proof：要证 $E[T(n)]\le an\lg n$。
1. 假设 $k<n,\ E[T(k)]\le ak\lg k$。
2. $$E[T(n)]=\frac2n\sum_{k=2}^{n-1}E[T(k)]+cn\le\frac2n\sum_{k=2}^{n-1}ak\lg k+cn.$$



<!-- page: 3 -->



Fact（Exercise）：
$$\sum_{k=2}^{n-1}k\lg k\le\frac12n^2\lg n-\frac18n^2.$$
代入：
$$E[T(n)]\le \frac{2a}{n}\left(\frac12n^2\lg n-\frac18n^2\right)+cn=an\lg n-\frac{an}{4}+cn=an\lg n-\underbrace{\left(\frac{an}{4}-cn\right)}_{\text{residual}\ge0}.$$
若 $an/4-cn\ge0$ 即 $a\ge4c$，则 $E[T(n)]\le an\lg n$。
D and Q（分治），Recurrency。$n!$ 的递归时间为 $\Theta(n)$。



<!-- page: 4 -->



递归阶乘（原图函数名写 Ptime）：
~~~text
Ptime(n)
    if n <= 1: return 1
    return n * Ptime(n-1)
~~~
常数开销 $c$，$T(n)=c+T(n-1)=\Theta(n)$，递归树是长度 $n$ 的单链，每层成本 $c$。
Big number Mult.：两个 $n$ 位二进制数 $x,y$，位编号从 1 到 n。



<!-- page: 5 -->



普通二进制竖式乘法的时间复杂度 $\Theta(n^2)$（右上图仅示意逐位竖式部分积，一行清楚可见的操作数为 1101，另一行有涂改）。
原笔记中以下草稿被绿色叉线划去（不是最终算法）：
~~~text
n = 1
s = 0
while (x & 1)
    s += y
    y <- y << 1
    x <- x >> 1
return s
~~~
将两个 $n$ 位数拆为各 $n/2$ 位的两段：$x=[A\mid B]$，$y=[C\mid D]$。



<!-- page: 6 -->



$$xy=(A2^{n/2}+B)(C2^{n/2}+D)=AC2^n+AD2^{n/2}+BC2^{n/2}+BD.$$
$$T(n)=4T(n/2)+cn=\Theta(n^2),\quad a=4,b=2,\ n^{\log_b a}=n^{\log_2 4}=n^2.$$
改写交叉项 $AD+BC=(A-B)(D-C)+AC+BD$：
$$xy=AC2^n+\big[(A-B)(D-C)+AC+BD\big]2^{n/2}+BD.$$
只需三个递归乘法，$$T(n)=3T(n/2)+cn=\Theta(n^{\log_2 3})\approx\Theta(n^{1.59\ldots}).$$


