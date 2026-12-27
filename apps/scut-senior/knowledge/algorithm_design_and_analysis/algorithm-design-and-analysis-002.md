---
source_id: algorithm-design-and-analysis-002
course_id: algorithm_design_and_analysis
title: "23-24（2）算法设计与分析"
original_file: "学科资料/算法设计与分析/往年卷/23-24（2）算法设计与分析(1).docx"
document_role: note
year: 
locator_type: none
---

# 23-24（2）算法设计与分析

23-24 第二学期 算法设计与分析

七道大题：
- 

直接写出 $f(n)=O(g(n))$ 或 $f(n)=\Theta(g(n))$ 或 $f(n)=\Omega(g(n))$。

1. $f(n)=2^n,\quad g(n)=2^{n/2}$
2. $f(n)=c^{\log n},\quad g(n)=n^{\log c}$
3. $f(n)=\log(n!),\quad g(n)=\log(n^n)$
4. $f(n)=\log(n^2),\quad g(n)=1000\log n+5000$
5. $f(n)=\log n,\quad g(n)=\sqrt n$

复杂度分析，五小问  15’
- 归并排序算法（1）描述（2）伪代码（3）时间复杂度分析  15’
- 最长公共子序列（1）递推式（2）过程（3）最优解 15‘
- Kruscal算法求解最小生成树 15’
- 最小生成树和单源最短路径求解 10‘
- 

## 常系数线性同质递归方程

$T(n)=a_1T(n-1)+a_2T(n-2)+\cdots+a_kT(n-k)$（$k$ 阶）。

特征方程：$x^k=a_1x^{k-1}+a_2x^{k-2}+\cdots+a_k$，即 $x^k-a_1x^{k-1}-a_2x^{k-2}-\cdots-a_k=0$。

一阶：$T(n)=aT(n-1)=a^2T(n-2)=\cdots=a^nT(0)$。

二阶特征方程 $x^2-a_1x-a_2=0$，根为 $x_1,x_2$：

$$
T(n)=\begin{cases}c_1 x_1^n+c_2x_2^n,&x_1\ne x_2\\c_1r^n+c_2nr^n,&x_1=x_2=r\end{cases}
$$

用初值 $T(n_0),T(n_0+1)$ 确定待定系数。

求解递推式 10‘
- 矩阵连乘dp算法（1）文字描述或伪代码（2）过程及结果 20‘
