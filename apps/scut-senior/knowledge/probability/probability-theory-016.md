---
source_id: probability-theory-016
course_id: probability_theory
title: "2019试卷A"
original_file: "学科资料/概率论/往年卷/【包打听分享】2019试卷A14.pptx"
document_role: past_exam
year: 2019
locator_type: slide
---

# 2019试卷A

<!-- slide: 1 -->

## 一、选择题（共6题，每题3分，共18分）

**1.** 设 $X_1,X_2,\ldots,X_n(n\ge2)$ 为来自总体 $N(\mu,1)$ 的简单随机样本，记 $\bar X=\frac1n\sum_{i=1}^nX_i$，则下列结论中不正确的是（　）。

- A. $\sum_{i=1}^n(X_i-\mu)^2$ 服从 $\chi^2$ 分布
- B. $2(X_n-X_1)^2$ 服从 $\chi^2$ 分布
- C. $\sum_{i=1}^n(X_i-\bar X)^2$ 服从 $\chi^2$ 分布
- D. $n(\bar X-\mu)^2$ 服从 $\chi^2$ 分布

原答案：B。

**2.** 设随机变量 $X\sim\operatorname{Pios}(3)$，$Y\sim B(8,\frac13)$，且 $X,Y$ 相互独立，则 $\operatorname{Var}(X-3Y-4)=$（　）。

- A. $-13$
- B. $15$
- C. $19$
- D. $23$

原答案：C。

解：$\because X,Y$ 相互独立，

$$
\therefore\operatorname{Var}(X-3Y-4)
=\operatorname{Var}X+9\operatorname{Var}Y
=3+9\cdot8\cdot\frac13\cdot\frac23=19.
$$

> 原件泊松分布拼作 Pios，保留原题记号。

<!-- slide: 2 -->

**3.** 设一个盒子中有5件产品，其中有3件是正品，2件次品。从盒子中任取两件，则取出的两件产品中至少有一件次品的概率为（　）。

- A. $\frac3{10}$
- B. $\frac5{10}$
- C. $\frac7{10}$
- D. $\frac15$

原答案：C。

解：

$$
P=\frac{C_2^2+C_2^1C_3^1}{C_5^2}=\frac7{10}.
$$

**4.** 随机变量 $X\sim N(0,1)$，对于给定的 $\alpha(0<\alpha<1)$，数 $u_\alpha$ 满足 $P(X>u_\alpha)=\alpha$，若 $P(|X|<c)=\alpha$，则 $c$ 等于（　）。

- A. $u_{\alpha/2}$
- B. $u_{(1-\alpha)/2}$
- C. $u_{1-\alpha}$
- D. $u_{1-\alpha/2}$

原答案：B。

解：

$$
P(X>u_\alpha)=\alpha\Rightarrow P(X\le u_\alpha)=1-\alpha.
$$

设 $c=u_t$，

$$
\begin{aligned}
P(|X|<u_t)
&=P(-u_t<X<u_t)=\Phi(u_t)-\Phi(-u_t)\\
&=2\Phi(u_t)-1=2P(X<u_t)-1\\
&=2(1-t)-1=\alpha
\Rightarrow t=\frac{1-\alpha}{2}.
\end{aligned}
$$

<!-- slide: 3 -->

**5.** 设随机变量 $X$ 与 $Y$ 均服从正态分布 $X\sim N(\mu,4^2)$，$Y\sim N(\mu,5^2)$，而 $p_1=P\{X\le\mu-4\}$，$p_2=P\{Y\ge\mu+5\}$，则（　）。

- A. 对任何实数 $\mu$，都有 $p_1=p_2$。
- B. 对任何实数 $\mu$，都有 $p_1<p_2$。
- C. 只对 $\mu$ 的个别值，才有 $p_1=p_2$。
- D. 对任何实数 $\mu$，都有 $p_1>p_2$。

原答案：A。

解：

$$
P(X\le\mu-4)=P\left(\frac{X-\mu}{4}\le-1\right)
=\Phi(-1)=1-\Phi(1),
$$

$$
P(Y\ge\mu+5)=P\left(\frac{Y-\mu}{5}\ge1\right)=1-\Phi(1).
$$

**6.** 设 $X\sim\operatorname{Pios}(\lambda)$，且 $E[(X-1)(X-2)]=1$，则 $\lambda=$（　）。

- A. $1$
- B. $2$
- C. $3$
- D. $0$

原答案：A。

解：

$$
\begin{aligned}
E[(X-1)(X-2)]&=E[X^2-3X+2]=E[X^2]-3E[X]+2\\
&=\operatorname{Var}[X]+(E[X])^2-3[X]+2\\
&=\lambda^2-2\lambda+2=1\\
&\Rightarrow\lambda^2-2\lambda+1=0\Rightarrow\lambda=1.
\end{aligned}
$$

> 原解第二行印作 $-3[X]$，按上一行应为 $-3E[X]$，保留原式并注明。

<!-- slide: 4 -->

## 二、填空题（共6题，每题3分，共18分）

**1.** 设 $X_1,X_2$ 是来自于总体 $X$ 的样本，$\hat\mu_1=\frac13X_1+\frac23X_2$，$\hat\mu_2=\frac12X_1+\frac12X_2$ 为总体均值 $\mu$ 的无偏估计，则 $\hat\mu_1,\hat\mu_2$ 中较有效的是________。

解：

$$
\operatorname{Var}[\hat\mu_1]
=\tfrac19\operatorname{Var}[X_1]+\tfrac49\operatorname{Var}[X_2]
=\tfrac59\operatorname{Var}[X],
$$

$$
\operatorname{Var}[\hat\mu_2]
=\tfrac14\operatorname{Var}[X_1]+\tfrac14\operatorname{Var}[X_2]
=\tfrac12\operatorname{Var}[X].
$$

$\therefore\operatorname{Var}[\hat\mu_2]\le\operatorname{Var}[\hat\mu_1]$，$\hat\mu_2$ 更有效。

**2.** 设随机变量 $X$ 与 $Y$ 独立且都服从 $[0,3]$ 上的均匀分布，则 $P[\min(X,Y)\ge2]=$________。

解：

$$
P[\min(X,Y)\ge2]=P(X\ge2,Y\ge2)=P(X\ge2)P(Y\ge2)=(P(X\ge2))^2,
$$

$$
P(X\ge2)=\int_2^3\frac13\,dx=\frac13,\qquad
\therefore P[\min(X,Y)\ge2]=\frac19.
$$

<!-- slide: 5 -->

**3.** 设随机变量 $X$ 的分布函数为 $F(x)=0.5\Phi(x)+0.5\Phi(\frac{x-4}2)$，其中 $\Phi(x)$ 为标准正态分布函数，则 $EX=$________。

解：$X$ 的密度函数为

$$
f(x)=F'(x)=0.5\varphi(x)+0.25\varphi\left(\frac{x-4}2\right).
$$

$$
EX=\int_{-\infty}^{+\infty}xf(x)\,dx
=\frac12\int_{-\infty}^{+\infty}x\varphi(x)\,dx+
\frac14\int_{-\infty}^{+\infty}x\varphi\left(\frac{x-4}2\right)\,dx.
$$

令 $\frac{x-4}2=y\Rightarrow x=2y+4$，

$$
EX=\frac12\int_{-\infty}^{+\infty}(2y+4)\varphi(y)\,dy
=\int_{-\infty}^{+\infty}y\varphi(y)\,dy+2\int_{-\infty}^{+\infty}\varphi(y)\,dy=2.
$$

**4.** 设随机变量 $X$ 和 $Y$ 的数学期望分别为 $-2$ 和 $2$，方差分别为1和4，而相关系数为 $-0.5$，则根据契比雪夫不等式 $P\{|X+Y|\ge6\}\le$________。

解：

$$
E(X+Y)=0,\quad\operatorname{Cov}(X,Y)=\sqrt{\operatorname{Var}X\cdot\operatorname{Var}Y}\cdot\rho(X,Y)=-1,
$$

$$
\operatorname{Var}(X+Y)=\operatorname{Var}X+\operatorname{Var}Y+2\operatorname{Cov}(X,Y)=1+4-2=3,
$$

$$
P(|X+Y|\ge6)=P(|(X+Y)-E(X+Y)|\ge6)
\le\frac{\operatorname{Var}(X+Y)}{36}=\frac1{12}.
$$

<!-- slide: 6 -->

**5.** 设随机变量 $\xi\sim B(n,p)$，$E(\xi)=3$，$\operatorname{Var}(\xi)=1.2$，则 $n=$________。

解：

$$
E\xi=np=3,\quad\operatorname{Var}\xi=np(1-p)=3(1-p)=1.2
\Rightarrow p=0.6\Rightarrow n=5.
$$

**6.** 设总体 $X$ 服从正态分布 $N(0,4)$，而 $X_1,X_2,\ldots,X_{15}$ 是来自总体 $X$ 的简单随机样本，则

$$
Y=\frac{X_1^2+X_2^2+\cdots+X_{10}^2}
{2(X_{11}^2+X_{12}^2+\cdots+X_{15}^2)}
$$

服从的分布是________（包括分布参数）。

原解：

$$
X_1^2+\cdots+X_{10}^2\sim\chi^2(10),\quad
X_{11}^2+\cdots+X_{15}^2\sim\chi^2(5),
$$

$$
Y=\frac{(X_1^2+\cdots+X_{10}^2)/10}
{(X_{11}^2+\cdots+X_{15}^2)/5}\sim F(10,5).
$$

> 原解卡方分布的平方和前缺除以方差4。应分别写为 $\sum_{i=1}^{10}X_i^2/4\sim\chi^2(10)$ 和 $\sum_{i=11}^{15}X_i^2/4\sim\chi^2(5)$；两项比值中的4相消，最终 $F(10,5)$ 正确。

<!-- slide: 7 -->

## 三、（10分）

某保险公司把被保险人分为三类：谨慎的、一般的、冒失的，统计资料表明，上述三种人在一年内发生事故的概率依次为0.05、0.15和0.30。如果谨慎的占总的被保人数的20%，一般的占50%，冒失的占30%。

（1）求某被保人在一年内发生事故的概率；

（2）若此人在一年内发生事故，则他是谨慎的客户的概率是多少。

解：

（1）设 $B=\{$被保险人在一年内出了事故$\}$，$A_1=\{$被保险人是谨慎的$\}$，$A_2=\{$被保险人是一般的$\}$，$A_3=\{$被保险人是冒失的$\}$。

已知 $P(A_1)=0.2,\ P(A_2)=0.5,\ P(A_3)=0.3$，

$P(B|A_1)=0.05,\ P(B|A_2)=0.15,\ P(B|A_3)=0.3$，

则由全概率公式知：

$$
P(B)=P(A_1)P(B|A_1)+P(A_2)P(B|A_2)+P(A_3)P(B|A_3)=0.175.
$$

（2）$P(A_1|B)=\frac{P(A_1)P(B|A_1)}{P(B)}=0.0571$。

<!-- slide: 8 -->

## 四、（10分）

设某次概率统计考试考生的成绩 $X\sim N(\mu,\sigma^2)$，从中随机地抽取36位考生的成绩，算得平均成绩为 $\bar x=66.5$ 分，修正标准差为 $S^*=15$ 分。

（1）在置信度为0.95时，求考生成绩数学期望 $\mu$ 的置信区间。

（2）在显著性水平 $\alpha=0.05$ 下，检验是否可以认为这次考试的平均成绩为70分。

给定：

$$
t_{0.975}(35)=2.0301,\quad t_{0.975}(36)=2.0281,\quad
t_{0.95}(35)=1.6896,\quad t_{0.95}(36)=1.6883.
$$

解：

（1）$\mu$ 的置信区间为

$$
\left[\bar X-\frac{S^*}{\sqrt n}t_{1-\frac\alpha2}(n-1),
\ \bar X+\frac{S^*}{\sqrt n}t_{1-\frac\alpha2}(n-1)\right].
$$

已知 $n=36,1-\alpha=0.95\Rightarrow1-\frac\alpha2=0.975$，则

$$
\frac{S^*}{\sqrt{36}}t_{0.975}(35)=\frac{15}{6}\cdot 2.0301=5.07525.
$$

故 $\mu$ 的置信区间为 $[61.42,71.58]$。

（2）$H_0:\mu=70$，构造统计量 $\frac{\bar X-\mu}{S^*/\sqrt n}\sim t(n-1)$，临界值 $t_{1-\alpha/2}(n-1)=t_{0.975}(35)=2.0301$，

$$
\left|\frac{\bar X-\mu}{S^*/\sqrt n}\right|
=\left|\frac{66.5-70}{15/6}\right|=1.4<2.0301,
$$

接受原假设，故可以认为这次考试的平均成绩为70分。

<!-- slide: 9 -->

## 五、（10分）

某单位有400部内线电话，每时刻每部电话打外线的概率为10%，设各电话使用外线与否是相互独立的，估计在任一时刻有30～50部电话同时使用外线的概率。

$$
\Phi(1.67)=0.9525,\ \Phi(1.60)=0.9452,\ 
\Phi(1.52)=0.9357,\ \Phi(1.36)=0.9131.
$$

解：设 $X$ 为任一时刻使用的终端数，则 $X\sim B(400,0.1)$。

$$
\begin{aligned}
P\{30\le X\le50\}
&=P\left\{\frac{30-np}{\sqrt{np(1-p)}}\le
\frac{X-np}{\sqrt{np(1-p)}}\le
\frac{50-np}{\sqrt{np(1-p)}}\right\}\\
&=P\left\{-\frac{10}{6}\le\frac{X-np}{\sqrt{np(1-p)}}\le\frac{10}{6}\right\}\\
&\approx\Phi(1.67)-\Phi(-1.67)=0.9525\times2-1=0.905.
\end{aligned}
$$

令

$$
X_i=\begin{cases}
0,&\text{第 }i\text{ 部电话未使用外线},\\
1,&\text{第 }i\text{ 部电话正使用外线},
\end{cases}
$$

则 $X_i\sim B(1,0.1),i=1,\ldots,400$，所求为 $P(30\le\sum_{i=1}^{400}X_i\le50)$。

原件附中心极限定理：

$$
\lim_{n\to\infty}P\left(\frac{\sum_{k=1}^nX_k-n\mu}{\sigma\sqrt n}\le x\right)
=\Phi(x)=\frac1{\sqrt{2\pi}}\int_{-\infty}^{x}e^{-u^2/2}\,du.
$$

$$
\lim_{n\to\infty}P\left(\frac{1}{\sqrt{np(1-p)}}\left[\sum_{k=1}^nX_k-np\right]\le x\right)=\Phi(x).
$$

$$
\lim_{n\to\infty}P\left(\frac{Y_n-np}{\sqrt{np(1-p)}}\le x\right)=\Phi(x).
$$

<!-- slide: 10 -->

## 六、（10分）

设 $X_1,X_2,\ldots,X_n$ 是取自双参数指数分布总体的一组样本，密度函数为

$$
f(x;\theta,\mu)=\begin{cases}
\dfrac1{\theta}e^{-(x-\mu)/\theta},&x>\mu,\\
0,&\text{其它}.
\end{cases}
$$

其中 $\theta,\mu$ 是未知参数，$x_1,x_2,\ldots,x_n$ 是一组样本值，求 $\theta,\mu$ 的最大似然估计量。

解：似然函数：

$$
L(\mu,\theta)=\frac1{\theta^n}\exp\left\{-\frac1\theta
\left(\sum_{i=1}^nx_i-n\mu\right)\right\},\quad
\mu<\min\{x_1,\ldots,x_n\}.
$$

$$
\ln L=-n\ln\theta-\frac1\theta\left(\sum_{i=1}^nx_i-n\mu\right),\qquad
\frac{\partial\ln L}{\partial\mu}=\frac n\theta>0.
$$

故 $\ln L$ 是 $\mu$ 的递增函数，所以 $\hat\mu=\min\{x_1,\ldots,x_n\}$。

$$
\frac{\partial\ln L}{\partial\theta}=-\frac n\theta+\frac1{\theta^2}
\left(\sum_{i=1}^nx_i-n\mu\right)=0
\Rightarrow\theta=\frac1n\sum_{i=1}^nx_i-\mu.
$$

所以最大似然估计量为 $\hat\mu_L=X_{(1)},\ \hat\theta_L=\bar X-X_{(1)}$。

> 原题支持集为严格 $x>\mu$，原解在边界取最大值；严格按此密度版本，边界处不取到，似然仅在趋近边界时达到上确界。常用把密度支持写作 $x\ge\mu$ 的等价版本时，上述估计量成立。保留原题原解。

<!-- slide: 11 -->

## 七、（12分）

设随机变量 $X$ 和 $Y$ 的联合分布在以点 $(0,1),(1,0),(1,1)$ 为顶点的三角形区域上服从均匀分布，求随机变量 $U=X+Y$ 的方差。

解：记三角形区域为 $G=\{(x,y)\mid0\le x,y\le1,\ x+y\ge1\}$，则 $S_G=1/2$。

$(X,Y)$ 的联合密度函数为

$$
f(x,y)=\begin{cases}
2,&(x,y)\in G,\\
0,&(x,y)\notin G.
\end{cases}
$$

原图文字化：在第一象限单位正方形中，三角形是直线 $x+y=1$ 上方、$x=1$ 左侧、$y=1$ 下方的闭区域，顶点如题；图中竖向红线示意固定x时的积分截面 $1-x\le y\le1$。

以 $f_1(x)$ 表示 $X$ 的概率密度，则当 $x\le0$ 或 $x\ge1$ 时，$f_1(x)=0$；当 $0<x<1$ 时，有

$$
f_1(x)=\int_{-\infty}^{\infty} f(x,y)\,dy=\int_{1-x}^{1}2\,dy=2x.
$$

因此

$$
EX=\int_0^1 2x^2\,dx=\frac23,\qquad EX^2=\int_0^1 2x^3\,dx=\frac12,
$$

同理可得 $EY=\frac23,\ EY^2=\frac12$。

$$
EXY=\iint_G2xy\,dx\,dy=2\int_0^1 x\,dx\int_{1-x}^1 y\,dy=\frac5{12}.
$$

$$
DU=EU^2-(EU)^2=EX^2+EY^2+2EXY-(EX+EY)^2
=1+\frac56-\frac{16}9=\frac1{18}.
$$

原件附等价关系：

$$
\begin{aligned}
DU&=D(X+Y)=DX+DY+2\operatorname{Cov}(X,Y)\\
&=DX+DY+2(EXY-EX\cdot EY)\\
&=EU^2-(EU)^2=EX^2+EY^2+2EXY-(EX+EY)^2.
\end{aligned}
$$

<!-- slide: 12 -->

### 七、另一求法（原件重复题干）

设随机变量 $X$ 和 $Y$ 的联合分布在以点 $(0,1),(1,0),(1,1)$ 为顶点的三角形区域上服从均匀分布，求随机变量 $U=X+Y$ 的方差。

解：记三角形区域为 $G=\{(x,y)\mid0\le x,y\le1,\ x+y\ge1\}$，则 $S_G=1/2$。

$(X,Y)$ 的联合密度函数仍为

$$
f(x,y)=\begin{cases}
2,&(x,y)\in G,\\
0,&(x,y)\notin G.
\end{cases}
$$

设 $U$ 的分布函数为 $F(u)$、密度函数为 $f(u)$，则

$$
F(u)=P(U\le u)=P(X+Y\le u)=\iint_{x+y\le u}f(x,y)\,dx\,dy.
$$

原图文字化：斜线 $x+y=u$ 平行于三角形斜边 $x+y=1$。当 $1<u<2$ 时，黄底积分区域为 $G\cap\{x+y\le u\}$；未计入区域为右上顶角的直角三角形，两直角边长$2-u$。

原解写作“$u\le1$ 或 $u\ge2$ 时，$F(u)=0$”；当 $1<u<2$ 时，

$$
F(u)=2\left(\frac12-\frac12(1-(u-1))^2\right)=-u^2+4u-3.
$$

因此

$$
f(u)=F'(u)=\begin{cases}
-2u+4,&1<u<2,\\
0,&\text{其它}.
\end{cases}
$$

> 原件 $u\ge2$ 时写 $F(u)=0$ 是笔误；分布函数此处应为1。原图其他几何关系已由精确集合、方程及区域描述完整表达。

<!-- slide: 13 -->

解：

$$
EU=\int_{-\infty}^{+\infty}uf(u)\,du
=\int_1^2u(-2u+4)\,du
=\left(-\frac23u^3+2u^2\right)\bigg|_1^2=\frac43.
$$

$$
EU^2=\int_{-\infty}^{+\infty}u^2f(u)\,du
=\int_1^2u^2(-2u+4)\,du
=\left(-\frac12u^4+\frac43u^3\right)\bigg|_1^2=\frac{11}6.
$$

$$
DU=EU^2-(EU)^2=\frac1{18}.
$$

<!-- slide: 14 -->

## 八、（12分）

设随机变量 $X,Y$ 相互独立，且 $X$ 的概率分布为 $P\{X=0\}=P\{X=1\}=\frac12$，$Y$ 的概率密度为

$$
f(y)=\begin{cases}
2y,&0<y<1,\\
0,&\text{其他}.
\end{cases}
$$

（1）求 $P\{Y\le EY\}$；

（2）求 $Z=X+Y$ 的概率密度。

解：

（1）

$$
EY=\int_{-\infty}^{+\infty}yf(y)\,dy=\int_0^1 2y^2\,dy=\frac23,
$$

则

$$
P\{Y\le EY\}=P\left\{Y\le\frac23\right\}
=\int_{-\infty}^{2/3}f(y)\,dy=\int_0^{2/3}2y\,dy=\frac49.
$$

（2）

$$
\begin{aligned}
F_Z(z)&=P\{Z\le z\}=P\{X+Y\le z\}=P\{Y\le z-X\}\\
&=P(X=0)P(Y\le z-X\mid X=0)+P(X=1)P(Y\le z-X\mid X=1)\\
&=\frac12P\{Y\le z\}+\frac12P\{Y\le z-1\}\\
&=\frac12F_Y(z)+\frac12F_Y(z-1),
\end{aligned}
$$

其中 $F_Y(y)$ 为 $Y$ 的分布函数。

$$
\therefore f_Z(z)=\frac12f(z)+\frac12f(z-1)
=\begin{cases}
z-1,&1<z\le2,\\
z,&0\le z\le1,\\
0,&\text{其他}.
\end{cases}
$$
