---
source_id: computing-methods-003
course_id: computing_methods
title: "笔记"
original_file: "学科资料/计算方法/笔记-爱来自WJQ/笔记.docx"
document_role: note
year: 
locator_type: none
---

# 笔记

数值分析

一、误差

（绝对）误差、误差限、相对误差、相对误差限。

有效数字

上面四者的四则运算公式。

四舍五入求近似值的条件下如何将误差限和有效数字相互转换？

二、代数插值与数值微分

1.  线性插值和二次插值

**（1）线性插值**

给定p(x0) = y0, p(x1) = y1，构造一个y  = f(x)，x次数<=1次，来拟合(x0,y0)和(x1,y1)。

虽然挺好算的，但是可以注意一下Lagrange形式。



直线方程的两点公式：
$$p_1(x)=\frac{x-x_1}{x_0-x_1}y_0+\frac{x-x_0}{x_1-x_0}y_1=l_0(x)y_0+l_1(x)y_1$$
- $p_1(x)$称为Lagrange型线性插值函数
- $p_1(x)$是两个线性函数$l_0(x)$和$l_1(x)$的线性组合，$l_i(x)$被称为一次插值基函数



一阶差商与Newton形式（点斜式）



**定义：**若记
$$f(x_i,x_j)=\frac{f(x_i)-f(x_j)}{x_i-x_j}$$
则称 $f(x_i,x_j)$ 为函数$f(x)$在节点$x_i$和$x_j$处的一阶差商，$x_i$和$x_j$互异。
一阶差商对称性：
$$f(x_i,x_j)=\frac{f(x_i)-f(x_j)}{x_i-x_j}=\frac{f(x_j)-f(x_i)}{x_j-x_i}=f(x_j,x_i)$$





直线方程的点斜式：
$$\begin{aligned}p_1(x)&=y_0+\frac{y_1-y_0}{x_1-x_0}(x-x_0)\\
&=f(x_0)+\frac{f(x_1)-f(x_0)}{x_1-x_0}(x-x_0)\\
&=f(x_0)+f(x_0,x_1)(x-x_0)\end{aligned}$$
称为Newton型线性插值公式，对应的$p_1(x)$称为Newton型线性插值函数。



线性插值误差



**定理：**设$p_1(x)$是经过$(x_0,y_0)$和$(x_1,y_1)$两点的线性插值函数，$[a,b]$是包含$[x_0,x_1]$的任一区间，并设$f(x)\in C^1[a,b]$，$f''(x)$在$[a,b]$上存在，则对任意给定的$x\in[a,b]$，总存在一点$\xi\in(a,b)$，使得
$$R(x)=f(x)-p_1(x)=\frac{f''(\xi)}{2!}(x-x_0)(x-x_1)$$
其中$\xi$依赖于$x$。



罗尔定理（Rolle’s Theorem）：若f(x)在[a,b]连续且f(a) = f(b)，那么在(a,b)肯定至少存在一点使得f’(x) = 0.

平均值定理（Mean Value Theorem）：若f(x)在[a,b]连续且连接a点和b点的直线p(x)（线性插值得到的直线）斜率为k，那么f(x)（实际的曲线）在(a,b)中至少存在一点c，使得f’(c) = k。

例题：



1. 给定$f(x)=\ln x$的数值表：
|x|0.4|0.5|0.6|0.7|
|---|---|---|---|---|
|Ln x|−0.916291|−0.693147|−0.510826|−0.356675|
用线性插值与二次插值计算ln0.54的近似值并估计误差限。





解：仍可使用n=1及n=2的Lagrange插值或Newton插值，并应用误差估计【5.8】。线性插值时，用0.5及0.6两点，用Newton插值：
$$\ln0.54\approx-0.693147+\frac{-0.510826+0.693147}{0.6-0.5}(0.54-0.5)=-0.620219$$
误差限：
$$|R_1(x)|\le\frac12M_2|(x-0.5)(x-0.6)|$$
因$f(x)=\ln x,\ f''(x)=-\frac1{x^2},\ M_2=\max_{0.5\le x\le0.6}|\frac1{x^2}|=4$，故
$$|R_1(\bar x)|\le\frac12\times4\times0.04\times0.06=0.0048$$
二次插值时，用0.5、0.6、0.7三点，作二次Newton插值
$$\begin{aligned}\ln0.54&\approx-0.620219+f[0.5,0.6,0.7](0.54-0.5)(0.54-0.6)\\&=-0.620219+(-1.40850)\times0.04\times(-0.06)=-0.616839\end{aligned}$$
误差限
$$|R_2(x)|\le\frac1{3!}M_3|(x-0.5)(x-0.6)(x-0.7)|$$
$$f'''(x)=\frac2{x^3},\quad M_3=\max_{0.5\le x\le0.7}|\frac2{x^3}|=16$$
故
$$|R_2(\bar x)|\le\frac16\times16\times0.04\times0.06\times0.16\le0.001024$$



**（2）二次插值**

就是用二次函数拟合f(x)。

这样会列出三元二次方程组，以及它的系数行列式：



$$\begin{cases}p_2(x_0)=a_0+a_1x_0+a_2x_0^2=y_0\\
p_2(x_1)=a_0+a_1x_1+a_2x_1^2=y_1\\
p_2(x_2)=a_0+a_1x_2+a_2x_2^2=y_2\end{cases}$$

$$\begin{vmatrix}1&x_0&x_0^2\\1&x_1&x_1^2\\1&x_2&x_2^2\end{vmatrix}=(x_1-x_0)(x_2-x_0)(x_2-x_1)$$

最终得到的：Lagrange形式

$$p_2(x)=l_0(x)y_0+l_1(x)y_1+l_2(x)y_2$$



| |$x_0$|$x_1$|$x_2$|
|---|---|---|---|
|$l_0(x)$|1|0|0|
|$l_1(x)$|0|1|0|
|$l_2(x)$|0|0|1|





$$\begin{aligned}p_2(x)&=\frac{(x-x_1)(x-x_2)}{(x_0-x_1)(x_0-x_2)}y_0+\frac{(x-x_0)(x-x_2)}{(x_1-x_0)(x_1-x_2)}y_1\\
&+\frac{(x-x_0)(x-x_1)}{(x_2-x_0)(x_2-x_1)}y_2\end{aligned}$$



二阶差商与Newton形式



二次插值函数的Newton形式
**定义：**若记
$$f(x_i,x_j,x_k)=\frac{f(x_i,x_j)-f(x_j,x_k)}{x_i-x_k}$$
则称$f(x_i,x_j,x_k)$为函数$f(x)$在节点$x_i,x_j,x_k$处的二阶差商，其中$x_i,x_j,x_k$互异。
**二阶差商对称性：**在求二阶差商时，无论$x_i,x_j,x_k$如何排列，它们的值是一样的。
$$p_2(x)=f(x_0)+f(x_0,x_1)(x-x_0)+f(x_0,x_1,x_2)(x-x_0)(x-x_1)$$
称为Newton型二次插值函数。



误差：$$\frac{f'''(\xi)}{3!}(x-x_0)(x-x_1)(x-x_2)$$

2.  更一般的情况—n次插值



系数行列式为Vandermonde范德蒙行列式：
$$\begin{vmatrix}
1&x_0&x_0^2&\cdots&x_0^n\\
1&x_1&x_1^2&\cdots&x_1^n\\
\vdots&\vdots&\vdots&&\vdots\\
1&x_n&x_n^2&\cdots&x_n^n
\end{vmatrix}=\prod_{0\le j<i\le n}(x_i-x_j)$$





满足插值条件的Lagrange型n次插值函数：
$$p_n(x)=\sum_{i=0}^n l_i(x)y_i,\quad p_n(x)=\sum_{i=0}^n\frac{\omega(x)}{(x-x_i)\omega'(x_i)}y_i$$
其中
$$\omega(x)=(x-x_0)(x-x_1)\cdots(x-x_n)$$
$$\omega'(x_i)=(x_i-x_0)\cdots(x_i-x_{i-1})(x_i-x_{i+1})\cdots(x_i-x_n)$$





Lagrange型n次插值算法
① 读入插值节点$x_i,y_i\ (i=0,1,\cdots,n)$和点xx
② $yy=0$
③ 对$i=0,1,\cdots,n$做如下工作：
- $t=1$
- 对$k=0,1,\cdots,i-1,i+1,\cdots,n$做 $t=t\times\frac{xx-x_k}{x_i-x_k}$
- $yy=yy+t\times y_i$
④ 输出点xx相应的函数近似值yy



3.分段线性插值

**（1）Runge现象**：高次插值多项式不一定能更好地近似被插函数。

**（2）分段线性插值思想：**

将区间分段，然后每个分段低次差值，一般每个分段的方程都<=一次

假设f(xi) = yi，将定义域分为[x0,x1] , (x1,x2)  ,  …  , (xn-1,xn]，对每个区间做一次线性插值，得到分段目标函数p(x)：



其中$p(x)$称为分段线性插值函数。
$$p(x)=\begin{cases}
\frac{x-x_1}{x_0-x_1}y_0+\frac{x-x_0}{x_1-x_0}y_1&(x_0\le x\le x_1)\\
\frac{x-x_2}{x_1-x_2}y_1+\frac{x-x_1}{x_2-x_1}y_2&(x_1<x\le x_2)\\
\vdots&\\
\frac{x-x_n}{x_{n-1}-x_n}y_{n-1}+\frac{x-x_{n-1}}{x_n-x_{n-1}}y_n&(x_{n-1}<x\le x_n)
\end{cases}$$



**（3）分段线性插值误差：**



**定理：**设给定$y=f(x)$函数表，令$a=x_0,b=x_n,f(x)\in C^1[a,b]$，$f''(x)$在$[a,b]$上存在，$p(x)$是$f(x)$的分段线性插值函数，则有
$$|R(x)|=|f(x)-p(x)|\le\frac{h^2}{8}M$$
其中
$$h=\max_{0\le i\le n-1}|x_{i+1}-x_i|;\quad M=\max_{a\le x\le b}|f''(x)|$$



4.  Hermite插值

由于分段线性插值导数不连续，因此除了插值函数在插值节点上的值与被插值函数𝑓(𝑥)

在插值节点上的值相等，我们还希望这些点上的**导数值相等**。

**（1）三次Hermite插值**



**定义：**根据给定的$f(x)$的函数表，构造函数$H(x)$满足条件：
|$x$|$x_0$|$x_1$|
|---|---|---|
|$y=f(x)$|$y_0$|$y_1$|
|$y'=f'(x)$|$m_0$|$m_1$|





$$h_0(x)=\left(1+2\frac{x-x_0}{x_1-x_0}\right)\left(\frac{x-x_1}{x_0-x_1}\right)^2$$
$$h_1(x)=\left(1+2\frac{x-x_1}{x_0-x_1}\right)\left(\frac{x-x_0}{x_1-x_0}\right)^2$$
$$H_0(x)=(x-x_0)\left(\frac{x-x_1}{x_0-x_1}\right)^2$$
$$H_1(x)=(x-x_1)\left(\frac{x-x_0}{x_1-x_0}\right)^2$$
$$H(x)=y_0h_0(x)+y_1h_1(x)+m_0H_0(x)+m_1H_1(x)$$



**（2）Hermite插值误差**



**定理：**设 $H(x)$ 是 $f(x)$ 的三次Hermite插值函数，$[a,b]$ 是包含 $x_0,x_1$ 的任一区间，并设 $f(x)\in C^3[a,b]$，$f^{(4)}(x)$ 在 $[a,b]$ 上存在，则对任意给定的 $x\in[a,b]$，总存在一点 $\xi\in(a,b)$，使得

$$R(x)=f(x)-H(x)=\frac{f^{(4)}(\xi)}{4!}(x-x_0)^2(x-x_1)^2$$

其中 $\xi$ 依赖于 $x$。



5. 分段三次Hermite插值

就是每个区间都做一个三次Hermite插值。

6. 三次样条插值

后续补上

7. 数值微分

有些函数能用表达式表示，能直接求导得到解。

有些函数用表格表示，采用数值微分进行近似的导数求解。

**剩下的全写个人纸质笔记上了，有想要的联系21-计科-小红**
