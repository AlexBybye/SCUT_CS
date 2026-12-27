---
source_id: algorithm-design-and-analysis-034
course_id: algorithm_design_and_analysis
title: "第二次上课板书"
original_file: "学科资料/算法设计与分析/PPT-老师手书版/第二次上课板书-1.pdf"
document_role: note
year: 
locator_type: page
---

# 第二次上课板书

<!-- page: 1 -->



## Growth of function
$O,\Omega,\Theta,o,\omega$。

### $O$-notation
$O(g(n))=\{f(n):$ there exist positive constants $c$ and $n_0$ such that $0\le f(n)\le cg(n)$ for all $n\ge n_0\}$.

$g(n)$ is an asymptotic upper bound for $f(n)$（渐近性）。
图中横轴为 $n$，从 $n_0$ 开始，紫色曲线 $cg(n)$ 始终位于红色曲线 $f(n)$ 上方（或相交于临界点），之前允许相互交叉。

Ex. $2n^2\in O(n^3)$, $c=1,n_0=2$。



<!-- page: 2 -->



$$2n^2\le1\cdot n^3,\quad n\ge2,\quad 2n^2=O(n^3).$$
$$2n^2=O(n^2),\quad c,n_0.$$
$$0\le2n^2\le cn^2,\quad c=3,n_0=1.$$
$$n^2=O(n^2),\quad n^2+n=O(n^2).$$
$$0\le n^2+n\le cn^2,\quad c=2,n_0=2.$$
$$0\le n^2+n\le 2n^2,\ \text{if }n\ge2.$$
$$n^2+10000n=O(n^2),\quad 1000n^2+1000n=O(n^2).$$
$$n=O(n^2),\quad n/10000=O(n^2).$$
$$\frac{n^2}{\lg\lg n}=O(n^2),\quad n^{1.999999}=O(n^2).$$
$c,n_0$。



<!-- page: 3 -->



### $\Omega$-notation
$\Omega(g(n))=\{f(n):$ there exist positive constants $c$ and $n_0$, such that $0\le cg(n)\le f(n)$ for all $n\ge n_0\}$.

$g(n)$ is an asymptotic lower bound for $f(n)$。
图中横轴 $n$，从 $n_0$ 开始，红色 $f(n)$ 位于绿色 $cg(n)$ 上方（或临界处相交）；之前两曲线反复交叉。
Ex. $\sqrt n=\Omega(\lg n)$, $c=1,n_0=16$。



<!-- page: 4 -->



$$ n^2=\Omega(n^2),\quad c=0.5,\ n_0=1.$$
$$0\le0.5n^2\le n^2\quad\text{for }n\ge1.$$
$$ n^2+n=\Omega(n^2),\quad n^2-10n=\Omega(n^2).$$
$$ n^2+10000n=\Omega(n^2),\quad n^2-1000n=\Omega(n^2).$$
$$n^3=\Omega(n^2),\quad n^{2.00001}=\Omega(n^2).$$
$$ n^2\lg\lg n=\Omega(n^2),\quad 2^{2n}=\Omega(n^2).$$

### $\Theta$-notation
$\Theta(g(n))=\{f(n):$ there exist positive constants $c_1,c_2$ and $n_0$ such that $0\le c_1g(n)\le f(n)\le c_2g(n)$ for all $n\ge n_0\}$。



<!-- page: 5 -->



图中横轴为 $n$，紫色 $c_2g(n)$、红色 $f(n)$ 与绿色 $c_1g(n)$，从一定 $n$ 开始 $f(n)$ 夹在两界之间。

$g(n)$ is an asymptotic tight bound for $f(n)$.

Theorem:
$$f(n)=\Theta(g(n))\quad\text{if and only if}$$
原图下一行写为“$f(n)=O(n)$, and $f(n)=\Omega(n$”（最后部分靠右截断，原笔记可能简写）。

$$O(1)=O(n)$$
step1: $n=1,\ O(1)=O(1)$。
step2: Suppose $k<n,\ O(1)=O(k)$。
$$O(n)=O(n-1)+O(1).$$



<!-- page: 6 -->



（承接上一页）
$$=O(1)+O(1)=O(1).$$
$$O(n)=O(1).$$
（以上为源笔记的归纳例子。）

### $o$-notation
$o(g(n))=\{f(n):$ for all constants $c>0$, there exist a constant $n_0>0$ such that $0<f(n)<cg(n)$ for all $n\ge n_0\}$.
$$\lim_{n\to\infty}\frac{f(n)}{g(n)}=0.$$
Ex. $n^{1.99999}=o(n^2)$，$\displaystyle\lim_{n\to\infty}\frac{n^{1.99999}}{n^2}=0$。
$$\frac{n^2}{\lg n}=o(n^2),\quad\frac{n^2}{10000}\ne o(n^2).$$



<!-- page: 7 -->



## $\omega$-notation
$$\omega(g(n))=\{f(n):\forall c>0,\exists n_0>0,\ 0<cg(n)<f(n)\text{ for all }n\ge n_0\}.$$
$$\lim_{n\to\infty}\frac{f(n)}{g(n)}=\infty.$$
例：$n^{2.00001}=\omega(n^2)$，$\lim_{n\to\infty}n^{2.00001}/n^2=\infty$；$n^2\lg\lg n=\omega(n^2)$；$n^2\ne\omega(n^2)$。
Relation properties（关系性质）：
Transitivity: $f(n)=\Theta(g(n))$ and $g(n)=\Theta(h(n))\Rightarrow f(n)=\Theta(h(n))$。Same for $O,\Omega,o,\omega$。



<!-- page: 8 -->



Reflexivity: $f(n)=\Theta(f(n))$；same for $O,\Omega$。
Symmetry: $f(n)=\Theta(g(n))$ if and only if $g(n)=\Theta(f(n))$。
Transpose symmetry（转置对称性），iff = if and only if：
$$f(n)=O(g(n))\iff g(n)=\Omega(f(n)),\qquad f(n)=o(g(n))\iff g(n)=\omega(f(n)).$$


