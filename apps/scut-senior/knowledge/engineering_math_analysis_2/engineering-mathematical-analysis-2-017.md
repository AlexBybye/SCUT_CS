---
source_id: engineering-mathematical-analysis-2-017
course_id: engineering_math_analysis_2
title: "2013级软件 工科数学分析下A附解答"
original_file: "学科资料/工科数学分析II/往年卷/2013级软件 工科数学分析下A附解答.doc"
document_role: past_exam_answer
year: 2013
locator_type: none
---

# 2013级软件 工科数学分析下A附解答

**诚信应考，考试作弊将带来严重后果！**

**华南理工大学本科生期末考试**

**《工科数学分析》2013—2014学年第二学期期末考试试卷（A）卷**

**注意事项：1.** **开考前请将密封线内各项信息填写清楚；**

**2.** **所有答案请直接答在试卷上(或答题纸上)；**

**3．考试形式：闭卷；**

**4.** **本试卷共** **5个  大题，满分100分，**	**考试时间120分钟**。

| **题 号** | **一** | **二** | **三** | **四** | **五** | **总分** |
|---|---|---|---|---|---|---|
| **得 分** |  |  |  |  |  |  |

**一、单项选择题**（每小题3分，共15分）

<!-- question: engineering-mathematical-analysis-2-017-Q1 -->

1．若$Y_1,Y_2$是非齐次线性方程$y''+ay'+by=f(x)$的两个特解，则下面结论中正确的是（  D）

| A | $y_1+y_2$是非齐次线性方程的解 | B | $y_1-y_2$是非齐次线性方程的解 |
|---|---|---|---|
| C | $y_1+y_2$是$y''+ay'+by=0$的解 | D | $y_1-y_2$是$y''+ay'+by=0$的解 |

2．设$z=f(x,y)$可微，且$f(x,x^2)=\frac{1}{2},f_x(x,y)|_{y=x^2}=\frac{1}{x}$，则$f_y(x,y)|_{y=x^2}=$（  D ）

| A | $-\frac{1}{x^{2}}$ | B | $\frac{1}{x^{2}}$ | C | $\frac{1}{2x^{2}}$ | D | $-\frac{1}{2x^{2}}$ |
|---|---|---|---|---|---|---|---|

3．设$C:x^{2}+y^{2}=a^{2},$取逆时针方向，则$\oint_C\frac{(x+y)dx-(x-y)dy}{x^2+y^2}=$（  A      ）

| A | $-2\pi$ | B | $2\pi$ | C | $0$ | D | $-\pi$ |
|---|---|---|---|---|---|---|---|

4．幂级数$\sum_{n=1}^\infty(-1)^{n-1}\frac{(x-1)^n}{n}$的收敛域是  （  B   ）

| A | $(0,2)$ | B | $(0,2]$ | C | $[0,2)$ | D | $0,2$ |
|---|---|---|---|---|---|---|---|

5.  设$f(x)=x^{2}\quad (0\leq x<1)$，而$S(x)=\sum_{n=1}^{\infty}b_n\sin n\pi x(-\infty<x<+\infty)$，其中$b_n=2\int_{0}^{1}f(x)\sin n\pi xdx(n=1,2,\cdots)$，则$S\left(-\frac{1}{2}\right)\equiv$（    C    ）

| A | $\frac{1}{2}$ | B | $\frac{1}{4}$ | C | $\frac{1}{4}$ | D | $\frac{1}{2}$ |
|---|---|---|---|---|---|---|---|

<!-- question: engineering-mathematical-analysis-2-017-Q2 -->

二、**填空题**（每小题3分，共15分）
  - 微分方程$y^{(4)}-y=0$的通解为  :$y=C_1e^{-x}+C_2e^x+C_3\cos x+C_4\sin x$；
  - 函数$z=2x^2+y^2\text{在点}(11)$处沿该点梯度方向的方向导数为$2\sqrt{5}$；
  - 交换积分的顺序，则$\int_{1}^{e}dx\int_{0}^{\ln x}f(x,y)dy=$$\int_0^1dy\int_{e^y}^{e}f(x,y)dx$；
  - 设$\sum:x^2+y^2+z^2=a^2,$，则$\iint_{\Sigma}(x+y+z)^2dS=$$4\pi a^{4}$；
  - 设幂级数$\sum_{n=1}^{\infty}a_nx^n$的收敛半径为$3$，则幂级数$\sum_{n=1}^{\infty}na_n(x-1)^{n+1}$的收敛区间为$(-2,4)$．

<!-- question: engineering-mathematical-analysis-2-017-Q3 -->

三、**计算题**（每小题10分，共50分）

1.    设函数$f(u)$具有二阶连续导数，而$z=f(e^xsiny)$满足方程$\frac{\partial^2z}{\partial x^2}+\frac{\partial^2z}{\partial y^2}=e^{2x}z$，求$f(u)$。

解：    $\frac{\partial z}{\partial x}=e^x\sin y\cdot f',\frac{\partial z}{\partial y}=e^x\cos yf'\cdots \cdots 2\text{分}$

又由$z=f(e^xsiny)$满足方程$\frac{\partial^2z}{\partial x^2}+\frac{\partial^2z}{\partial y^2}=e^{2x}z$，得到

$$
f''(u)-f(u)=0\cdots \cdots 7\text{分}
$$

解得    $f(u)=C_1e^u+C_2e^{-u}\cdots \cdots 10\text{分}$

2.  计算三重积分$I=\iiint_{\Omega}(x+z)dV,$，其中$\Omega$是由曲面$z=\sqrt{x^{2}+y^{2}}$与曲面$z=\sqrt{1-x^2-y^2}$所围成的区域。

解：  根据对称性，$\iiint_{\Omega}xdV=0$                单独2分

利用柱面坐标

$$
I=\iiint_{\Omega}(x+z)dV=\iiint_{\Omega}zdV\cdots\cdots 2\text{分}=\int_{0}^{2\pi}d\theta \int_{0}^{\frac{\sqrt{2}}{2}}rdr\int_{r}^{\sqrt{1-r^2}}zdz\cdots\cdots 8\text{分}=\frac{\pi}{8}\cdots\cdots 10\text{分}
$$

或，利用球面坐标，

$$
I=\iiint_{\Omega}(x+z)dV=\iiint_{\Omega}zdV\cdots\cdots 2\text{分}=\int_{0}^{2\pi}d\theta \int_{0}^{\frac{\pi}{4}}d\varphi \int_{0}^{1}r\sin\varphi \cdot r^2\sin\varphi dr\cdots\cdots 8\text{分}=\frac{\pi}{8}\cdots\cdots 10\text{分}
$$

3.    设$f(x)\text{在}(-\infty,+\infty)$内有连续导数，$L$是从点$A\left(\begin{array}{cc}3&2\\3&3\end{array}\right)$到点$B(12)$的直线段，计算曲线积分$I=\int_L\frac{1+y^2f(xy)}{y}dx+\frac{x}{y^2}[y^2f(xy)-1]dy$。

解：

$$
P=\frac{1+y^{2}f(xy)}{y},Q=\frac{x}{y^{2}}[y^{2}f(xy)-1],\frac{\partial Q}{\partial x}=f(xy)+xyf'(xy)-\frac{1}{y^{2}}=\frac{\partial P}{\partial y}
$$

法一：$\text{选}L:x=\frac{2}{y},y:\frac{2}{3}\mapsto 2,$          6分

则

$$
I=\int_{\frac{2}{3}}^{2}\left[\frac{1+y^{2}f(2)}{y}\cdot\left(-\frac{2}{y^{2}}\right)\right]dy+\left(\frac{2}{y}f(2)-\frac{2}{y^{3}}\right)dy\cdots8\text{分}
$$

法二：记$C\left(1,\frac{2}{3}\right)$则

$$
I=\int_{AC}\frac{1+y^{2}f(xy)}{y}dx+\frac{x}{y^{2}}\left[y^{2}f(xy)-1\right]dy+\int_{CB}\frac{1+y^{2}f(xy)}{y}dx+\frac{x}{y^{2}}\left[y^{2}f(xy)-1\right]dy\cdots6\text{分}
$$

4.    设$\Sigma$是锥面$z=\sqrt{x^{2}+y^{2}}$被平面$Z=0$及$z=1$所截部分的下侧，计算第二类曲面积分$I=\iint_{\Sigma}xdydz+ydzdx+(z^2-2z)dxdy$

解：  法一：$\text{补}\Sigma_1:z=1,x^2+y^2\leq 1,\text{取上侧},\text{记}\Sigma\text{与}\Sigma_1\text{围成区域为}\Omega,$          单独  2分

$$\begin{aligned}I&=\iint_{\Sigma+\Sigma_1}x\,dy\,dz+y\,dz\,dx+(z^2-2z)\,dx\,dy-\iint_{\Sigma_1}x\,dy\,dz+y\,dz\,dx+(z^2-2z)\,dx\,dy\quad(2分)\\&=\iiint_\Omega2z\,dv-\iint_{\Sigma_1}-dx\,dy\quad(5分)\\&=\int_0^1 2z\,dz\iint_{x^2+y^2\le z^2}dx\,dy+\iint_{x^2+y^2\le1}dx\,dy\quad(9分)\\&=\frac\pi2+\pi=\frac{3\pi}{2}\quad(10分).\end{aligned}$$

法二：$\text{补}\Sigma_{1}:z=1,x^{2}+y^{2}\leq1,\text{取上侧},\text{记}\Sigma\text{与}\Sigma_{1}\text{围成区域为}\Omega,$          单独  2分



$$\begin{aligned}I&=\iint_{\Sigma+\Sigma_1}x\,dy\,dz+y\,dz\,dx+(z^2-2z)\,dx\,dy-\iint_{\Sigma_1}x\,dy\,dz+y\,dz\,dx+(z^2-2z)\,dx\,dy\quad(2分)\\&=\iiint_\Omega2z\,dv-\iint_{\Sigma_1}-dx\,dy\quad(5分)\\&=\int_0^{2\pi}d\theta\int_0^{\pi/4}d\varphi\int_0^{1/\cos\varphi}r\cos\varphi\cdot r^2\sin\varphi\,dr+\iint_{x^2+y^2\le1}dx\,dy\quad(9分)\\&=\frac\pi2+\pi=\frac{3\pi}{2}\quad(10分).\end{aligned}$$
注：原图球坐标积分内项写作$r\cos\varphi$，若从$2z$变换则应有系数2。



法三：  $\text{补}\Sigma_{1}:z=1,x^{2}+y^{2}\leq1,\text{取上侧},\text{记}\Sigma\text{与}\Sigma_{1}\text{围成区域为}\Omega,$      2分

利用Gauss公式得到

$$\begin{aligned}\iint_{\Sigma+\Sigma_1}x\,dy\,dz+y\,dz\,dx+(z^2-2z)\,dx\,dy&=\iiint_\Omega2z\,dv\quad(5分)\\&=\int_0^1 2z\,dz\iint_{x^2+y^2\le z^2}dx\,dy\quad(7分)\\&=\frac\pi2\quad(8分).\end{aligned}$$

又

$$
\iint_{\Sigma_1}xdydz+ydzdx+(z^2-2z)dxdy=-\iint_{\Sigma_1}dxdy=-\iint_{x^2+y^2\leq 1}dxdy=-\pi \cdots \text{单独}2\text{分}
$$

所以

$$
I=\iint_{\Sigma+\Sigma_1}xdydz+ydzdx+(z^2-2z)dxdy-\iint_{\Sigma_1}xdydz+ydzdx+(z^2-2z)dxdy=\frac{3\pi}{2}\cdots 10\text{分}
$$

<!-- question: engineering-mathematical-analysis-2-017-Q4 -->

5.    求幂级数$\sum_{n=1}^{\infty}\frac{2n+1}{n!}x^{2n}$的和函数。

解：

（1）因为$\displaystyle\lim_{n\to\infty}\frac{2n+3}{(n+1)!}\cdot\frac{n!}{2n+1}=0$，所以收敛半径$R=+\infty$，即和函数的收敛域为$(-\infty,+\infty)$。（3分）

$$
(2)\text{设}s(x)=\sum_{n=1}^{\infty}\frac{2n+1}{n!}x^{2n},\text{利用}e^x=\sum_{n=0}^{\infty}\frac{x^n}{n!},\cdots \text{单独}2\text{分}
$$

则，法一：

$$
s(x)=\sum_{n=1}^{\infty}\frac{2}{(n-1)!}x^{2n}+\sum_{n=1}^{\infty}\frac{1}{n!}x^{2n}=2x^2e^{x^2}+e^{x^2}-1=(2x^2+1)e^{x^2}-1,x\in(-\infty,+\infty).
$$

法二：



由$s(x)=\displaystyle\sum_{n=1}^\infty\frac{2n+1}{n!}x^{2n}$，则
$$\int_0^x s(x)\,dx=\sum_{n=1}^\infty\frac{x^{2n+1}}{n!}\quad(6分)$$
$$=x\sum_{n=1}^\infty\frac{x^{2n}}{n!}=x(e^{x^2}-1)\quad(8分).$$
两边求导，得到$s(x)=(2x^2+1)e^{x^2}-1$。（10分）



<!-- question: engineering-mathematical-analysis-2-017-Q5 -->

四、**证明题**（本题10分）

6.      证明级数$\displaystyle\sum_{n=1}^\infty\frac{(-1)^n(1-e^{-nx})}{n^2+x^2}$ 在 $[0,+\infty)$上一致收敛。

证明： 因为

$$
\left|\frac{(-1)^n\left(1-e^{-nx}\right)}{n^2+x^2}\right|\leq\frac{1}{n^2},\forall x\in[0,+\infty),\cdots 6\text{分}
$$

级数$\displaystyle\sum_{n=1}^\infty\frac{(-1)^n(1-e^{-nx})}{n^2+x^2}$ 在 $[0,+\infty)$上一致收敛。      10分

<!-- question: engineering-mathematical-analysis-2-017-Q6 -->

五、**应用题**（本题10分）

7.      在第一象限内作椭球面$\frac{x^2}{a^2}+\frac{y^2}{b^2}+\frac{z^2}{c^2}=1$的切平面，使切平面与三个坐标面所围成的四面体的体积最小，求切点的坐标。

解：设$\left ( {{x}_{0},{y}_{0},{z}_{0}}\right )$为椭球面上在第一象限的一点，过此点的切平面方程为

$$
\frac {2{x}_{0}} {{a}^{2}}\left ( {x-{x}_{0}}\right )+\frac {2{y}_{0}} {{b}^{2}}\left ( {y-{y}_{0}}\right )+\frac {2{z}_{0}} {{c}^{2}}\left ( {z-{z}_{0}}\right )=0
$$

化成截距式方程

$$
\frac {x} {\frac {{a}^{2}} {{x}_{0}}}+\frac {y} {\frac {{b}^{2}} {{y}_{0}}}+\frac {z} {\frac {{c}^{2}} {{z}_{0}}}=\frac {{x}_{0}^{2}} {{a}^{2}}+\frac {{y}_{0}^{2}} {{b}^{2}}+\frac {{z}_{0}^{2}} {{c}^{2}}=1
$$

此切平面与坐标面围成四面体的体积为$V=\frac {1} {6}\frac {{\left ( {abc}\right )}^{2}} {{x}_{0}{y}_{0}{z}_{0}}$    3分

要求$V=\frac {1} {6}\frac {{\left ( {abc}\right )}^{2}} {xyz}$满足条件$\frac {{x}^{2}} {{a}^{2}}+\frac {{y}^{2}} {{b}^{2}}+\frac {{z}^{2}} {{c}^{2}}=1\left ( {x>0,y>0,z>0}\right )$的最小值，只需求$f\left ( {x,y,z}\right )=xyz$满足条件$\frac {{x}^{2}} {{a}^{2}}+\frac {{y}^{2}} {{b}^{2}}+\frac {{z}^{2}} {{c}^{2}}=1\left ( {x>0,y>0,z>0}\right )$的最大值。

由拉格朗日乘数法，只需求以下函数的驻点

$F\left ( {x,y,z,\lambda }\right )=xyz+\lambda \left ( {\frac {{x}^{2}} {{a}^{2}}+\frac {{y}^{2}} {{b}^{2}}+\frac {{z}^{2}} {{c}^{2}}-1}\right )$        6分

$\begin {gathered} \left \{ {{F}_{x}=yz+\lambda \frac {2x} {{a}^{2}}=0\left ( {1}\right )\middle | }\right \left \{ {{F}_{y}=xz+\lambda \frac {2y} {{b}^{2}}=0\left ( {2}\right )\middle | }\right \left \{ {{F}_{z}=xy+\lambda \frac {2z} {{c}^{2}}=0\left ( {3}\right )\middle | }\right \end {gathered}$         8分

$\left ( {1}\right )\times x+\left ( {2}\right )\times y+\left ( {3}\right )\times z$得$3xyz+2\lambda =0$

由此得${x}^{2}=\frac {{a}^{2}} {3},{y}^{2}=\frac {{b}^{2}} {3},{z}^{2}=\frac {{c}^{2}} {3}$，所以$x=\frac {\sqrt {3}} {3}a,y=\frac {\sqrt {3}} {3}b,z=\frac {\sqrt {3}} {3}c$  9分

由驻点唯一，又根据实际意义最小体积存在，所以切点坐标为$\left(\frac{\sqrt{3}}{3}a,\frac{\sqrt{3}}{3}b,\frac{\sqrt{3}}{3}c\right)$。        10分
