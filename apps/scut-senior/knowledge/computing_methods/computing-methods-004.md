---
source_id: computing-methods-004
course_id: computing_methods
title: "计算方法笔记"
original_file: "学科资料/计算方法/笔记-爱来自WJQ/计算方法笔记.pdf"
document_role: note
year: 
locator_type: page
---

# 计算方法笔记

<!-- page: 1 -->



## 第一章 误差

准确值 $x$；近似值 $x^*$；绝对误差（误差）$e^*=x^*-x$；$e^*>0$ 为强近似，$e^*<0$ 为弱近似。

误差限：

$$\varepsilon^*\ge|e^*|\Rightarrow\varepsilon^*\ge|x^*-x|\Rightarrow x^*-\varepsilon^*\le x\le x^*+\varepsilon^*$$

（误差的上下界。）

相对误差 $e_r^*=\frac{e^*}{x}\approx\frac{e^*}{x^*}$；相对误差限 $\varepsilon_r^*=\frac{\varepsilon^*}{x^*}$（因为 $|\varepsilon^*|\ge|e^*|$）。

四舍五入的误差限：$\varepsilon^*$ 为其末位的半个单位。（3.14为 $0.01\times\frac12=0.005$。）

$x^*$ 有 $n$ 位有效数字的相对误差限：

$$\varepsilon_r^*=\frac{\varepsilon^*}{|x^*|}\le\frac1{2a_1}\times10^{-(n-1)}$$

$a_1$ 为第一个非零数字。

误差运算：

$$
\begin{aligned}
e(x^*\pm y^*)&\approx e(x^*)\pm e(y^*)\\
e(x^*y^*)&\approx y^*e(x^*)+x^*e(y^*)\\
e(x^*/y^*)&\approx\frac1{y^*}e(x^*)-\frac{x^*}{(y^*)^2}e(y^*)
\end{aligned}
$$

误差限运算：

$$
\begin{aligned}
\varepsilon(x^*\pm y^*)&\le\varepsilon(x^*)+\varepsilon(y^*)\\
\varepsilon(x^*y^*)&\le|y^*|\varepsilon(x^*)+|x^*|\varepsilon(y^*)\\
\varepsilon(x^*/y^*)&\le\frac{|y^*|\varepsilon(x^*)+|x^*|\varepsilon(y^*)}{(y^*)^2}
\end{aligned}
$$

相对误差：

$$
\begin{aligned}
e_r(x^*+y^*)&\approx\frac{x^*}{x^*+y^*}e_r(x^*)+\frac{y^*}{x^*+y^*}e_r(y^*)\\
e_r(x^*-y^*)&\approx\frac{x^*}{x^*-y^*}e_r(x^*)-\frac{y^*}{x^*-y^*}e_r(y^*)\\
e_r(x^*y^*)&\approx e_r(x^*)+e_r(y^*)\\
e_r(x^*/y^*)&\approx e_r(x^*)-e_r(y^*),\quad y^*\ne0
\end{aligned}
$$

相对误差限（按原图符号转写）：

$$
\begin{aligned}
\varepsilon_r(x^*\pm y^*)&\le\frac{\varepsilon_r(x^*)+\varepsilon_r(y^*)}{|x^*\pm y^*|}\\
\varepsilon_r(x^*y^*)&\le\varepsilon_r(x^*)+\varepsilon_r(y^*)\\
\varepsilon_r(x^*/y^*)&\le\varepsilon_r(x^*)+\varepsilon_r(y^*),\quad y^*\ne0
\end{aligned}
$$

函数的误差限 $\varepsilon(f(x^*))=|f'(x^*)|\varepsilon(x^*)$，相对 $\varepsilon_r(f(x^*))=\left|\frac{f'(x^*)}{f(x^*)}\right|\varepsilon(x^*)$。

## 第二章 插值与数值微分

Lagrange型式插值函数（拉格朗日）：

$$L_n(x)=\sum_{i=0}^n l_i(x)y_i$$

$l_i(x)$ 为基函数，分子是 $x$ 减上除了 $x_i$ 的点，分母是 $x_i$ 减上其余点：

$$l_i(x)=\prod_{k\ne i}\frac{x-x_k}{x_i-x_k}$$

算法：①读入插值节点 $x_i,y_i(i=0,1,\cdots,n)$ 和点 $xx$；② $yy=0$；③对 $i=0,1,\cdots,n$ 做：$t=1$，对 $k=0,1,\cdots,i-1,i+1,\cdots,n$ 做 $t=t\times\frac{xx-x_k}{x_i-x_k}$，再 $yy=yy+t\times y_i$；④输出点 $xx$ 相应的函数近似值 $yy$。

Newton型式插值函数（牛顿）。



<!-- page: 2 -->



一阶差商：

$$f(x_i,x_j)=\frac{f(x_i)-f(x_j)}{x_i-x_j}$$

二阶差商：

$$f(x_i,x_j,x_k)=\frac{f(x_i,x_j)-f(x_j,x_k)}{x_i-x_k}$$

$$N_n(x)=f(x_0)+f(x_0,x_1)(x-x_0)+f(x_0,x_1,x_2)(x-x_0)(x-x_1)+\cdots$$

Newton算法：①读入节点 $x_i,y_i(i=0,\ldots,n)$ 和点 $xx$；② $\omega=1,V_0=y_0,yy=y_0$；③对 $k=1,\ldots,n$：$V_k=y_k$；对 $i=0,\ldots,k-1$ 做 $V_k=(V_i-V_k)/(x_i-x_k)$；$\omega=\omega(xx-x_{k-1})$；$yy=yy+\omega V_k$；④输出插值点 $xx$ 相应的函数近似值 $yy$。

插值余项（误差估计）：

$$R(x)=\frac{f^{(n+1)}(\xi)}{(n+1)!}w_{n+1}(x),\quad w_{n+1}(x)=(x-x_0)(x-x_1)\cdots(x-x_n)$$

分段线性插值：每一段 $x_{i-1}<x\le x_i$（第一段含左端点）：

$$p(x)=\frac{x-x_i}{x_{i-1}-x_i}y_{i-1}+\frac{x-x_{i-1}}{x_i-x_{i-1}}y_i$$

误差限 $|R(x)|\le h^2M/8$；$h=\max|x_{i+1}-x_i|$ 为步长，$M=\max|f''(x)|$。

算法：①读入插值节点 $x_i,y_i(i=0,\ldots,n)$ 和点 $xx$；②对 $i=1,\ldots,n$，如 $xx<x_i$ 则按分段表达式计算 $yy$，输出函数近似值并转到③；③结束。

### Hermite插值（埃尔米特）

三次Hermite数据：节点 $x_0,x_1$，函数值 $y_0,y_1$，导数值 $m_0,m_1$。

| 基函数 | 函数值(x0) | 函数值(x1) | 导数值(x0) | 导数值(x1) |
|---|---:|---:|---:|---:|
| h0 | 1 | 0 | 0 | 0 |
| h1 | 0 | 1 | 0 | 0 |
| H0 | 0 | 0 | 1 | 0 |
| H1 | 0 | 0 | 0 | 1 |

$$
\begin{aligned}
h_0(x)&=\left(1+2\frac{x-x_0}{x_1-x_0}\right)\left(\frac{x-x_1}{x_0-x_1}\right)^2\\
h_1(x)&=\left(1+2\frac{x-x_1}{x_0-x_1}\right)\left(\frac{x-x_0}{x_1-x_0}\right)^2\\
H_0(x)&=(x-x_0)\left(\frac{x-x_1}{x_0-x_1}\right)^2\\
H_1(x)&=(x-x_1)\left(\frac{x-x_0}{x_1-x_0}\right)^2\\
H(x)&=y_0h_0(x)+y_1h_1(x)+m_0H_0(x)+m_1H_1(x)
\end{aligned}
$$

### 三次样条插值

$S(x)$ 满足节点处一阶、二阶导数相等。统一三次样条关于 $m_i$ 的方程组形式：

$$
\begin{cases}
2m_0+\alpha_0m_1=\beta_0\\
(1-\alpha_1)m_0+2m_1+\alpha_1m_2=\beta_1\\
(1-\alpha_2)m_1+2m_2+\alpha_2m_3=\beta_2\\
\cdots\\
(1-\alpha_{n-1})m_{n-2}+2m_n+\alpha_{n-1}m_n=\beta_{n-1}\\
(1-\alpha_n)m_{n-1}+2m_n=\beta_n
\end{cases}
$$

（倒数第二式按原图字样。）

边界条件1：$\alpha_0=0,\beta_0=2m_0,\alpha_n=1,\beta_n=2m_n$。

边界条件2：$\alpha_0=1,\beta_0=3(y_1-y_0)/h_0,\alpha_n=0,\beta_n=3(y_n-y_{n-1})/h_{n-1}$。

### 数值微分

两点公式（等距节点）：给定 $(x_0,y_0),(x_1,y_1)$，构造线性插值函数

$$p_1(x)=\frac{x-x_1}{x_0-x_1}y_0+\frac{x-x_0}{x_1-x_0}y_1\approx f(x)$$

两边求导 $h=x_1-x_0$，$p_1'(x)=(y_1-y_0)/h$，节点处导数估计 $p_1'(x_0)=p_1'(x_1)=(y_1-y_0)/h$。误差：$-hf''(\xi)/2$。

三点公式（等距节点）：给定三点 $(x_0,y_0),(x_1,y_1),(x_2,y_2)$，可构造二次插值函数

$$p_2(x)=\frac{(x-x_1)(x-x_2)}{(x_0-x_1)(x_0-x_2)}y_0+\frac{(x-x_0)(x-x_2)}{(x_1-x_0)(x_1-x_2)}y_1+\frac{(x-x_0)(x-x_1)}{(x_2-x_0)(x_2-x_1)}y_2$$

两边求导，$h=x_1-x_0=x_2-x_1$：

$$p_2'(x_0)=\frac{-3y_0+4y_1-y_2}{2h},\quad p_2'(x_1)=\frac{-y_0+y_2}{2h},\quad p_2'(x_2)=\frac{y_0-4y_1+3y_2}{2h}$$

原图误差标注：$x_0,x_2:\ -f^{(3)}(\xi)h^2/3$；$x_1:\ -f^{(3)}(\xi)h^2/6$。

## 第三章 数据拟合

最小二乘法：$y=a+bx$（本质是对差的平方和求偏导）：

$$
\begin{cases}
na+(\sum_{i=1}^n x_i)b=\sum_{i=1}^n y_i\\
(\sum_{i=1}^n x_i)a+(\sum_{i=1}^n x_i^2)b=\sum_{i=1}^n x_i y_i
\end{cases}
$$

$$\frac{\partial\varphi}{\partial a}=-2\sum_{i=1}^8(y_i-a-bx_i),\qquad \frac{\partial\varphi}{\partial b}=-2\sum_{i=1}^8(y_i-a-bx_i)x_i$$

非线性换元即可（倒数、取ln）。



<!-- page: 3 -->



## 第四章 数值积分

梯形求积公式（具有一次代数精确度）：

$$\int_a^bf(x)\,dx\approx\frac{b-a}{2}[f(a)+f(b)],\quad R=-\frac{(b-a)^3}{12}f''(\eta),\quad\eta\in[a,b]$$

Simpson求积公式（辛普森，代数精度3）：

$$\int_a^bf(x)\,dx\approx\frac{b-a}{6}\left[f(a)+4f\left(\frac{a+b}2\right)+f(b)\right],\quad R=-\frac{(b-a)^5}{2880}f^{(4)}(\eta)$$

Newton-Cotes求积公式：把 $[a,b]$ n等分。

$$\int_a^bf(x)\,dx\approx\sum_{i=0}^n(b-a)C_i^{(n)}f(x_i)$$

（至少有n次代数精度，当n为偶数时有n+1次。）

表4-1：n从1到6的Newton-Cotes系数表。

| n | c0 | c1 | c2 | c3 | c4 | c5 | c6 |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1/2 | 1/2 | | | | | |
| 2 | 1/6 | 4/6 | 1/6 | | | | |
| 3 | 1/8 | 3/8 | 3/8 | 1/8 | | | |
| 4 | 7/90 | 16/45 | 2/15 | 16/45 | 7/90 | | |
| 5 | 19/288 | 25/96 | 25/144 | 25/144 | 25/96 | 19/288 | |
| 6 | 41/840 | 9/35 | 9/280 | 34/105 | 9/280 | 9/35 | 41/840 |

例1 代数精度：确定求积公式中特定参数，使其代数精度尽量高，并指明代数精度：

$$\int_{-h}^h f(x)\,dx\approx A_{-1}f(-h)+A_0f(0)+A_1f(h)$$

令 $f(x)=1,x,x^2$，使等式成立，得到 $A_{-1}=A_1=h/3,A_0=4h/3$。代入得 Simpson 型公式；再验证 $x^3$ 成立、$x^4$ 不成立，故有3次代数精度。

复化梯形求积公式，步长 $h=(b-a)/n$：

$$T_n=\frac h2[f(a)+f(b)+2\sum_{k=0}^{n-1}f(a+kh)]$$

（原图求和下标为0，旁注“首尾1次，中间乘2”。）误差 $R=-(b-a)h^2f''(\eta)/12$。

复化Simpson求积公式：原图步长标 $h=(b-a)/2$。首尾1，奇数点乘4，偶数点乘2。

$$S_n=\frac h3\left[f(a)+f(b)+4\sum_{k=1}^{n/2}f(x_{2k-1})+2\sum_{k=1}^{n/2-1}f(x_{2k})\right]$$

误差 $R=-\frac{b-a}{2880}(2h)^4f^{(4)}(\eta)$。

Romberg求积法（龙贝格）：

$$T_m\left(\frac h{2^k}\right)=\frac{4^mT_{m-1}(h/2^{k+1})-T_{m-1}(h/2^k)}{4^m-1},\quad h=b-a$$

$T_0$ 就用复化梯形公式来算（$n=2^k$）。

表中计算顺序：① $T_n=T_0(h)$；② $T_{2n}=T_0(h/2)$；③ $T_1(h)$；④ $T_{4n}=T_0(h/2^2)$；⑤ $T_1(h/2)$；⑥ $T_2(h)$；⑦ $T_{8n}=T_0(h/2^3)$；⑧ $T_1(h/2^2)$；⑨ $T_2(h/2)$；⑩ $T_3(h)$。按这样做下去，直到 $|T_m(h)-T_{m-1}(h)|<\varepsilon$ 为止，即 $T_m(h)$ 为积分结果。

Gauss求积公式（高斯）：n个点代数精度为2n−1，具体题看作业。



<!-- page: 4 -->



## 第五章 解线性代数方程组的直接解法

顺序高斯消去法：普通解方程组，自上而下构造上三角增广矩阵。

列主元高斯消去法：始终把对角线上绝对值最大的数放上去。

LU分解法：n阶矩阵A的所有顺序主子式不为零，则A有唯一LU分解。

$$A=LU,\quad Ax=b\Rightarrow LUx=b\Rightarrow
\begin{cases}Ly=b&①\\Ux=y&②\end{cases}$$

分两步解①→②。四阶矩阵分解顺序图：

$$
A=\begin{pmatrix}
1&0&0&0\\
①&1&0&0\\
①&③&1&0\\
①&③&⑤&1
\end{pmatrix}
\begin{pmatrix}
a_{11}&a_{12}&a_{13}&a_{14}\\
0&②&②&②\\
0&0&④&④\\
0&0&0&⑥
\end{pmatrix}=LU
$$

红色的直接照抄，其余按①→⑥顺序通过矩阵乘法解，然后代回上面，用计算器解出x。

$LDL^T$ 分解法：A为n阶对称矩阵，且所有顺序主子式不为零，则 $A=LDL^T$。其中 $DL^T$ 相当于U，D为U的对角线上的元素，其余为0，$L^T$ 为L的转置。所以可以先拆为LU，再拆为 $LDL^T$。

对称正定矩阵平方根法：n阶对称正定矩阵A有Cholesky分解 $A=LL^T$。

$$LL^Tx=b\Rightarrow\begin{cases}Ly=b&①\\L^Tx=y&②\end{cases}$$

L为下三角矩阵，各行由 $l_{11};l_{21},l_{22};\ldots;l_{n1},l_{n2},\ldots,l_{nn}$ 组成；$L^T$ 为对应转置上三角矩阵。按列来从左向右、推进计算。

向量范数：

$$\|x\|_1=\sum_{i=1}^n|x_i|,\qquad\|x\|_2=(\sum_{i=1}^n|x_i|^2)^{1/2}$$

$$\|x\|_\infty=\max_{1\le i\le n}|x_i|,\qquad\|x\|_p=(\sum_{i=1}^n|x_i|^p)^{1/p}$$

矩阵的范数：设 $A=(a_{ij})\in\mathbb R^{n\times n}$，

$$
\begin{aligned}
\|A\|_1&=\max_{1\le j\le n}\sum_{i=1}^n|a_{ij}|\quad\text{列模和最大值}\\
\|A\|_\infty&=\max_{1\le i\le n}\sum_{j=1}^n|a_{ij}|\quad\text{行模和最大值}\\
\|A\|_2&=[\lambda_{\max}(A^HA)]^{1/2}\\
\|A\|_F&=(\sum_{i,j=1}^n|a_{ij}|^2)^{1/2}
\end{aligned}
$$

其中 $A^H$ 为A的共轭转置（A为实矩阵时 $A^H=A^T$）。最后一式为Frobenius范数。

矩阵条件数：矩阵A的误差放大倍数称为矩阵A的条件数：

$$\operatorname{Cond}(A)_v=\|A\|_v\|A^{-1}\|_v$$



<!-- page: 5 -->



## 第六章 解线性代数方程的迭代法

示例：

$$
\begin{cases}
10x_1-x_2-2x_3=7.2\\
-x_1+10x_2-2x_3=8.3\\
-x_1-x_2+5x_3=4.2
\end{cases}\quad
A=\begin{pmatrix}10&-1&-2\\-1&10&-2\\-1&-1&5\end{pmatrix}
$$

### Jacobi迭代（雅可比）（简单迭代法）

下次的新数据都用上一次的来迭代。

$$x_1=\tfrac1{10}(7.2+x_2+2x_3),\quad x_2=\tfrac1{10}(8.3+x_1+2x_3),\quad x_3=\tfrac15(4.2+x_1+x_2)$$

给等号左边加上标 $(k+1)$，右边加 $(k)$：

$$
\begin{cases}
x_1^{(k+1)}=0.1(7.2+x_2^{(k)}+2x_3^{(k)})\\
x_2^{(k+1)}=0.1(8.3+x_1^{(k)}+2x_3^{(k)})\\
x_3^{(k+1)}=0.2(4.2+x_1^{(k)}+x_2^{(k)})
\end{cases}
$$

### Seidel迭代法（高斯-赛德尔）

立刻用上新数据：

$$
\begin{cases}
x_1^{(k+1)}=0.1(7.2+x_2^{(k)}+2x_3^{(k)})\\
x_2^{(k+1)}=0.1(8.3+x_1^{(k+1)}+2x_3^{(k)})\\
x_3^{(k+1)}=0.2(4.2+x_1^{(k+1)}+x_2^{(k+1)})
\end{cases}
$$

算第一行时只有老数据；算第二行时立刻利用刚算出的 $x_1^{(k+1)}$；算第三行时 $x_1,x_2$ 全用新的。

### SOR迭代（松弛法）

引入了松弛因子w，$x_{\text{新}}=(1-w)x_{\text{老}}+w x_{\text{Seidel}}$：

$$
\begin{cases}
x_1^{(k+1)}=(1-w)x_1^{(k)}+\tfrac w{10}(7.2+x_2^{(k)}+2x_3^{(k)})\\
x_2^{(k+1)}=(1-w)x_2^{(k)}+\tfrac w{10}(8.3+x_1^{(k+1)}+2x_3^{(k)})\\
x_3^{(k+1)}=(1-w)x_3^{(k)}+\tfrac w5(4.2+x_1^{(k+1)}+x_2^{(k+1)})
\end{cases}
$$

w=1时SOR=Seidel。

### 迭代矩阵 M（BJ、BS）

原图印刷式为 $A=L+D+U$，但其后文字及计算用的L、U是负的非对角元，即下列分解采用 $A=D-L-U$。

D：只要A的对角线元素，其他全为0。L：只要A对角线以下元素，并加上负号。U：只要A对角线以上元素，并加上负号（与第五章LU分解没有任何关系）。

$$D=\begin{pmatrix}10&0&0\\0&10&0\\0&0&5\end{pmatrix},\
L=\begin{pmatrix}0&0&0\\1&0&0\\1&1&0\end{pmatrix},\
U=\begin{pmatrix}0&1&2\\0&0&2\\0&0&0\end{pmatrix}$$

Jacobi迭代矩阵 $B_J=D^{-1}(L+U)$，其中

$$D^{-1}=\operatorname{diag}(1/10,1/10,1/5),\quad L+U=\begin{pmatrix}0&1&2\\1&0&2\\1&1&0\end{pmatrix}$$

Seidel迭代矩阵 $B_S=(D-L)^{-1}U$，

$$D-L=\begin{pmatrix}10&0&0\\-1&10&0\\-1&-1&5\end{pmatrix}$$

$(D-L)^{-1}$ 用计算器算。

### 判断是否收敛（能不能算出来）

- 方法1：强对角占优矩阵，对角线上数的绝对值大于该行其它数绝对值之和。
- 方法2：迭代矩阵M（BJ、BS）的谱半径小于1。谱半径 $\rho(M)$ 为M绝对值最大的特征值的绝对值。
- 方法3：对SOR法收敛条件，必要条件 $0<w<2$；充分条件：矩阵A对称正定，且 $0<w<2$。

谱半径计算技巧：
① 通用 $|\lambda I-M|=0$，I为单位矩阵（主对角为1）。
② 二阶矩阵特征方程 $\lambda^2-\operatorname{tr}(M)\lambda+|M|=0$。
③ 三阶矩阵特征方程 $\lambda^3-\operatorname{tr}(M)\lambda^2+\operatorname{tr}(M^*)\lambda-|M|=0$，其中 $\operatorname{tr}(M)$ 为主对角线元素和，$M^*=|M|M^{-1}$，$\rho(M)$ 为其中绝对值最大的 $\lambda$ 的绝对值。

例：$M=\begin{pmatrix}2&3&4\\a&b&c\\i&j&k\end{pmatrix}$，解

$$\begin{vmatrix}\lambda-2&-3&-4\\-a&\lambda-b&-c\\-i&-j&\lambda-k\end{vmatrix}=0$$

行列式计算：
① 二阶 $\begin{vmatrix}a&b\\c&d\end{vmatrix}=ad-bc$。
② 三阶及以上按行或按列展开，$\det=\sum_{j=1}^n a_{ij}C_{ij}$，其中 $C_{ij}=(-1)^{i+j}M_{ij}$，$M_{ij}$ 为去掉i行j列后的矩阵对应余子式。

$$\begin{vmatrix}2&3&4\\a&b&c\\i&j&k\end{vmatrix}=2(bk-cj)-3(ak-ci)+4(aj-bi)$$



<!-- page: 6 -->


