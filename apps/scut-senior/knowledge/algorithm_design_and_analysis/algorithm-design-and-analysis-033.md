---
source_id: algorithm-design-and-analysis-033
course_id: algorithm_design_and_analysis
title: "第三次课板书"
original_file: "学科资料/算法设计与分析/PPT-老师手书版/第三次课板书2.pdf"
document_role: note
year: 
locator_type: page
---

# 第三次课板书

<!-- page: 1 -->



2025年3月14日 星期五 14:05

$$T(n)=4T(\frac n2)+\Theta(n)=O(n^2),\qquad\Theta(n)=cn.$$

1. $k<n$，$T(k)=O(n^2)$（原笔记如此记）。$0\le T(k)\le c'k^2$；加强假设 $0\le T(k)\le C_1k^2-C_2k\le C_1k^2$。
2. $k=n$：
$$\begin{aligned}T(n)&=4T(n/2)+cn\\&\le4(C_1(n/2)^2-C_2n/2)+cn\\&=C_1n^2-2C_2n+cn\\&=C_1n^2-C_2n-(C_2n-cn)\\&\le C_1n^2-C_2n\le C_1n^2=O(n^2).\end{aligned}$$
其中 $C_2n-cn\ge 0$，$n\ge1,C_2\ge c$。$n_0=1$，$T(n)=O(n^2)$。
$$T(n)=2T(n/2)+cn=O(n\lg n).$$

## Recursion Tree（递归树）

$$T(n)=T(n/3)+T(2n/3)+cn=\Theta(n\lg n).$$

图中递归树：根代价 $cn$；两个子问题为 $T(n/3)$、$T(2n/3)$，子节点代价 $cn/3,2cn/3$。下一层四节点 $cn/9,2cn/9,2cn/9,4cn/9$，再下一层八节点 $cn/27,2cn/27,2cn/27,4cn/27,2cn/27,4cn/27,4cn/27,8cn/27$，每完整层合计 $cn$。叶节点标 $T(1)$；最短、最长高度标 $h_1,h_2$。
$$h_1cn\le T(n)\le h_2cn.$$
$$ (1/3)^{h_1}n=1\implies h_1=\log_3 n;\quad(2/3)^{h_2}n=1\implies h_2=\log_{3/2}n.$$
$$cn\log_3 n\le T(n)\le cn\log_{3/2}n.$$
$$T(n)=O(n\lg n),\quad C_1n\lg n\le T(n)\le C_2n\lg n,\quad T(n)=\Theta(n\lg n).$$

$$T(n)=2T(n/2)+cn.$$
对应递归树：根 $cn$；两个子节点各 $cn/2$；四个下一层节点各 $cn/4$；全层代价 $cn$。高度 $h$，叶节点 $T(1)$。
$$ (1/2)^h n=1\implies h=\lg n.$$
$$T(n)\le cn\lg n=O(n\lg n),\qquad T(n)\ge cn\lg n=\Omega(n\lg n),\qquad T(n)=\Theta(n\lg n).$$

$$T(n)=T(n/4)+T(n/2)+n^2.$$
图示递归树：根 $n^2$；下一层 $(n/4)^2,(n/2)^2$，总计 $5n^2/16$；再下一层 $(n/16)^2,(n/8)^2,(n/8)^2,(n/4)^2$，总计 $25n^2/256$。叶节点 $T(1)$。
$$ (1/4)^{h_1}n=1\implies h_1=\log_4 n,\qquad(1/2)^{h_2}n=1\implies h_2=\log_2 n.$$
$$\begin{aligned}T(n)&=n^2+\frac5{16}n^2+\left(\frac5{16}\right)^2n^2+\cdots\\&\le n^2\left(1+\frac5{16}+\left(\frac5{16}\right)^2+\cdots\right)\\&=n^2\frac1{1-5/16}=\frac{16}{11}n^2=O(n^2).\end{aligned}$$

## The Master Method（主方法）
$$T(n)=aT(n/b)+f(n).$$
Compare $f(n)$ with $n^{\log_ba}$.

Case 1: $f(n)=O(n^{\log_ba-\varepsilon})$ for some constant $\varepsilon>0$.
Solution: $T(n)=\Theta(n^{\log_ba})$.
Ex. $T(n)=4T(n/2)+n$, $a=4,b=2,n^{\log_ba}=n^{\log_2 4}=n^2$, $f(n)=n=O(n^2)$, $T(n)=\Theta(n^2)$.

Case 2: $f(n)=\Omega(n^{\log_ba+\varepsilon})$ for some constant $\varepsilon>0$.
Solution: $T(n)=\Theta(f(n))$.
Ex. $T(n)=2T(n/2)+n^2$, $a=2,b=2,n^{\log_ba}=n^{\log_2 2}=n$, $f(n)=n^2=\Omega(n)$, $T(n)=\Theta(n^2)$.

Case 3: $f(n)=\Theta(n^{\log_ba}\lg^k n)$ for some constant $k\ge0$.
Solution: $T(n)=\Theta(n^{\log_ba}\lg^{k+1}n)$.
Ex. $T(n)=2T(n/2)+n$, $a=2,b=2,n^{\log_ba}=n^{\log_2 2}=n$, $f(n)=n=\Theta(n^{\log_2 2}\lg^0n)$, $k=0$.
$$T(n)=\Theta(n^{\log_ba}\lg^{k+1}n)=\Theta(n\lg^{0+1}n).$$

$$f(x)=g(x)+h(x).$$
$$\lim_{x\to\infty}f(x)=\lim_{x\to\infty}g(x)+\lim_{x\to\infty}h(x).$$
$$\lim_{x\to\infty}\frac{f(x)}{g(x)}=1+\lim_{x\to\infty}\frac{h(x)}{g(x)},\quad \lim_{x\to\infty}\frac{h(x)}{g(x)}\to0.$$
$$f(x)=\Theta(g(x)).$$
$$T(n)=aT(n/b),\quad T(1)=1,C;\qquad T(n)=Cn^{\log_ba}.$$
（原笔记中若干简写/等式按可读内容转录。）


