---
source_id: probability-theory-019
course_id: probability_theory
title: "2021试卷A"
original_file: "学科资料/概率论/往年卷/【包打听分享】2021试卷A20.pptx"
document_role: past_exam
year: 2021
locator_type: slide
---

# 2021试卷A

<!-- slide: 1 -->

- 解：


## 一、选择题（共12题，每题3分，共36分）
1. 设随机变量$X$与$Y$相互独立，且均服从区间$[0,3]$上的均匀分布，则$P\{\max\{X,Y\}\le1\}=$（ ）。
(A) $\frac13$ (B) $\frac19$ (C) $\frac29$ (D) $\frac23$



<!-- slide: 2 -->

- 解：


2. 设$T$服从自由度为$n$的$t$分布，若$P\{|T|>\lambda\}=\alpha$，则$P\{T<-\lambda\}=$（ ）
(A) $\alpha$ (B) $\frac{\alpha}{3}$ (C) $\frac{\alpha}{2}$ (D) $\frac{\alpha}{4}$



<!-- slide: 3 -->



3. 从总体中抽取简单随机样本$X_1,X_2,\cdots,X_n$，易证估计量
$$\hat\mu_1=\frac12X_1+\frac13X_2+\frac16X_3,\quad\hat\mu_2=\frac12X_1+\frac14X_2+\frac14X_3,$$
$$\hat\mu_3=\frac13X_1+\frac13X_2+\frac13X_3,\quad\hat\mu_4=\frac15X_1+\frac25X_2+\frac25X_3$$
均是总体均值$\mu$的无偏估计量，则其中最有效的估计量是（ ）。
(A) $\hat\mu_3$ (B) $\hat\mu_1$ (C) $\hat\mu_2$ (D) $\hat\mu_4$


- 解：

<!-- slide: 4 -->



4. 设随机变量$X$和$Y$的数学期望分别为-2和2，方差分别为1和4，而相关系数为-0.5，则根据切比雪夫不等式$P\{|X+Y|\ge6\}\le$（ ）。
(A) $\frac14$ (B) $\frac1{10}$ (C) $\frac1{12}$ (D) $\frac18$


- 解：
$$P\{|X-EX|\ge\varepsilon\}\le\frac{DX}{\varepsilon^2}$$

<!-- slide: 5 -->



5. 设$A,B,C$是随机事件，$A,C$互不相容，$P(AB)=\frac12,P(C)=\frac13$，则$P(AB\mid\bar C)=$（ ）。
(A) $\frac12$ (B) $\frac25$ (C) $\frac13$ (D) $\frac34$


由条件概率的定义，$P(AB\mid\bar C)=\frac{P(AB\bar C)}{P(\bar C)}$
- 解：
其中$P(\bar C)=1-P(C)=1-\frac13=\frac23$
由于$A,C$互不相容，
故$P(AB\mid\bar C)=\frac34$

<!-- slide: 6 -->



6. 设$X_1,X_2,X_3,X_4$为来自总体$N(1,\sigma^2)(\sigma>0)$的简单随机样本，则统计量$\frac{X_1-X_2}{|X_3+X_4-2|}$的分布（ ）
(A) $N(0,1)$ (B) $t(1)$ (C) $\chi^2(1)$ (D) $F(1,1)$


- 解：
- 且它们相互独立，
$$\frac{\frac{X_1-X_2}{\sqrt2\sigma}}{\sqrt{\left(\frac{X_3+X_4-2}{\sqrt2\sigma}\right)^2}}$$
$=\frac{X_1-X_2}{|X_3+X_4-2|}$
$\sim t(1)$

<!-- slide: 7 -->

- 解：


8. 设 $X_1,X_2,\ldots,X_m$ 为来自二项分布总体 $B(n,p)$ 的简单随机样本，$\bar X$ 和 $S^2$ 分别为样本均值和样本修正方差，记统计量 $T=\bar X-S^2$，则 $E(T)=($　$)$。

(A) $np^2$　(B) $n(1-p)^2$　(C) $np$　(D) $n(1-p)$




7. 设随机变量 $X$ 服从参数为 1 的泊松分布，则 $P\{X=E(X^2)\}=($　$)$。

(A) $\frac1{2e}$　(B) $\frac1{3e}$　(C) $\frac e3$　(D) $\frac e4$


- 解：

<!-- slide: 8 -->

- 解：


9. 设二维离散型随机变量 X、Y 的联合分布律如下，则联合分布函数值 $F(1,3)=($　$)$。

|X＼Y|0|2|4|
|---|---:|---:|---:|
|0|$\frac16$|$\frac19$|$\frac1{18}$|
|1|$\frac13$|0|$\frac13$|

(A) $\frac13$　(B) $\frac5{18}$　(C) $\frac23$　(D) $\frac49$


$F(0,3)=($　$)$

<!-- slide: 9 -->



10. 设 $F_1(x),F_2(x)$ 为两个分布函数，其相应的概率密度 $f_1(x),f_2(x)$ 是连续函数，则必为概率密度的是（　）

(A) $f_1(x)f_2(x)$　(B) $2f_2(x)F_1(x)$　(C) $f_1(x)F_2(x)$　(D) $f_1(x)F_2(x)+f_2(x)F_1(x)$


- 解：
$$\int_{-\infty}^{+\infty}[f_1(x)F_2(x)+f_2(x)F_1(x)]\,\mathrm dx=\int_{-\infty}^{+\infty}\mathrm d[F_1(x)F_2(x)]$$
$$=[F_1(x)F_2(x)]_{-\infty}^{+\infty}=F_1(+\infty)F_2(+\infty)-F_1(-\infty)F_2(-\infty)=1$$


11. 设二维随机变量 $(X,Y)$ 服从正态分布 $N(\mu,\mu,\sigma^2,\sigma^2,0)$，则 $E(XY^2)=($　$)$。

(A) $\mu(\mu^2+\sigma^2)$　(B) $\sigma(\mu^2+\sigma^2)$　(C) $\mu^2+\sigma^2$　(D) $\mu\sigma(\mu^2+\sigma^2)$


- 解：

<!-- slide: 10 -->



12. 设随机变量 $X\sim N(0,1),\ Y\sim N(1,4)$，且相关系数 $\rho_{XY}=1$，则（　）

(A) $P\{Y=-2X-1\}=1$　(B) $P\{Y=2X-1\}=1$

(C) $P\{Y=-2X+1\}=1$　(D) $P\{Y=2X+1\}=1$


- 解：

<!-- slide: 11 -->



二、（10分）甲、乙两人轮流投篮，甲先投。一般来说，甲、乙两人独立投篮的命中率分别为0.7和0.6。但由于心理因素的影响，如果对方在前一次投篮中投中，紧跟在后面投篮的这一方的命中率就会有所下降，甲、乙的命中率分别变为0.4和0.5。求：
(1) 乙在第一次投篮时投中的概率；　(2) 甲在第二次投篮时投中的概率。


- 解：

<!-- slide: 12 -->



三、（10分）有一批建筑房屋用的木柱，其中80%的长度不超过3m，现从这批木柱中随机地取出100根，问其中至少有30根超过3m的概率是多少？

附：$\Phi(1)=0.8413,\ \Phi(1.5)=0.9332,\ \Phi(2)=0.9773,\ \Phi(2.5)=0.9938$


- 解：
设 $X_i=\begin{cases}1&\text{当所取的第}i\text{根木柱超过 }3m\\0&\text{当所取的第}i\text{根木柱不超过 }3m\end{cases}\quad(i=1,2,\cdots,100)$
则 $X_i\sim B(1,0.2)$，记 $X=\sum_{i=1}^{100}X_i$，则 $X\sim B(100,0.2)$。
由棣莫佛-拉普拉斯定理得
$P\{X\ge30\}=1-P\{X<30\}$
$$=1-P\left\{\frac{X-100\times0.2}{\sqrt{100\times0.2\times0.8}}\le\frac{30-100\times0.2}{\sqrt{100\times0.2\times0.8}}\right\}$$
$$\approx1-\Phi\left(\frac{30-20}{10\times0.4}\right)=1-\Phi(2.5)=0.0062$$

<!-- slide: 13 -->



四、（10分）设某机器生产的零件长度（单位：cm）$X\sim N(\mu,\sigma^2)$，今抽取容量为16的样本，测得样本均值 $\bar x=10$，样本修正方差 $s^{*2}=0.16$。
(1) 求 $\mu$ 的置信度为0.95的置信区间；（结果保留四位小数）
(2) 检验假设 $H_0:\sigma^2=0.1$（显著性水平为0.05）。
附：$t_{0.975}(16)=2.1199,\ t_{0.975}(15)=2.1315,\ t_{0.95}(16)=1.7459,\ t_{0.95}(15)=1.7531$

$\chi_{0.975}^2(15)=27.488,\ \chi_{0.975}^2(16)=28.845,\ \chi_{0.025}^2(15)=6.262,\ \chi_{0.025}^2(16)=6.908$


- 解：
$\bar X=10,\quad S^*=0.4,\quad n=16,\quad \alpha=0.05,\quad t_{0.975}(15)=2.1315$
$H_0:\sigma^2=0.1,$
$\chi^2=\frac{(n-1)S^{*2}}{\sigma_0^2}\sim\chi^2(n-1),$
$\chi_{0.975}^2(15)=27.488,\quad\chi_{0.025}^2(15)=6.262,$
$\chi^2=\frac{15\times0.16}{0.1}=24$，

<!-- slide: 14 -->



五、（10分）设随机变量 X 的概率密度为
$$f(x)=\begin{cases}\frac19x^2,&0<x<3,\\0,&其他.\end{cases}$$
令随机变量 $Y=\begin{cases}2,&X\le1,\\X,&1<X<2,\\1,&X\ge2.\end{cases}$
(1) 求 Y 的分布函数；(2) 求概率 $P\{X\le Y\}$。


- 解：
由 Y 的概率分布知，当 $y<1$ 时，$F_Y(y)=0$；
$F_Y(y)=P\{Y\le y\}$，
当 $y\ge2$ 时，$F_Y(y)=1$；
当 $1\le y<2$ 时，
$F_Y(y)=P\{Y\le y\}=P\{Y=1\}+P\{1<Y\le y\}=P\{Y=1\}+P\{1<X\le y\}$
$=P\{X\ge2\}+P\{1<X\le y\}=\int_2^3\frac19x^2\,dx+\int_1^y\frac19x^2\,dx$
$=\frac1{27}(y^3+18)$
综上 $F_Y(y)=\begin{cases}0,&y<1,\\\frac1{27}(y^3+18),&1\le y<2,\\1,&y\ge2.\end{cases}$

<!-- slide: 15 -->



五、（10分）设随机变量 X 的概率密度为
$$f(x)=\begin{cases}\frac19x^2,&0<x<3,\\0,&其他.\end{cases}$$
令随机变量 $Y=\begin{cases}2,&X\le1,\\X,&1<X<2,\\1,&X\ge2.\end{cases}$
(1) 求 Y 的分布函数；(2) 求概率 $P\{X\le Y\}$。


- 解：
$P\{X\le Y\}=P\{Y\ge X\mid X\le1\}P\{X\le1\}+P\{Y\ge X\mid1<X<2\}P\{1<X<2\}+P\{Y\ge X\mid X\ge2\}P\{X\ge2\}$
$=P\{X\le1\}+P\{1<X<2\}=P\{X<2\}=\int_0^2\frac19x^2\,dx=\frac8{27}$

<!-- slide: 16 -->



六、（10分）设总体 X 的概率分布为

|X|0|1|2|3|
|---|---|---|---|---|
|P|$\theta^2$|$2\theta(1-\theta)$|$\theta^2$|$1-2\theta$|

其中 $\theta(0<\theta<\frac12)$ 是未知参数，利用总体 X 的样本值：3，1，3，0，3，1，2，3。求 $\theta$ 的矩估计和最大似然估计。


- 解：
$EX=0\times\theta^2+1\times2\theta(1-\theta)+2\times\theta^2+3\times(1-2\theta)=3-4\theta$
$\bar X=\frac18\times(3+1+3+0+3+1+2+3)=2$

<!-- slide: 17 -->



六、（10分）设总体 X 的概率分布为

|X|0|1|2|3|
|---|---|---|---|---|
|P|$\theta^2$|$2\theta(1-\theta)$|$\theta^2$|$1-2\theta$|

其中 $\theta(0<\theta<\frac12)$ 是未知参数，利用总体 X 的样本值：3，1，3，0，3，1，2，3。求 $\theta$ 的矩估计和最大似然估计。


- 解：
对于给定的样本值，似然函数为 $L(\theta)=4\theta^6(1-\theta)^2(1-2\theta)^4$，
$\ln L(\theta)=\ln4+6\ln\theta+2\ln(1-\theta)+4\ln(1-2\theta)$，
$\frac{d\ln L(\theta)}{d\theta}=\frac6\theta-\frac2{1-\theta}-\frac8{1-2\theta}=\frac{6-28\theta+24\theta^2}{\theta(1-\theta)(1-2\theta)}=0$，
得 $\theta=\frac{7\pm\sqrt{13}}{12}$。
因 $\frac{7+\sqrt{13}}{12}>\frac12$ 不合题意，所以 $\theta$ 的最大似然估计为 $\hat\theta_L=\frac{7-\sqrt{13}}{12}$

<!-- slide: 18 -->



七、（14分）设随机变量 X 与 Y 的概率分布分别为

|X|0|1|
|---|---|---|
|P|1/3|2/3|

|Y|−1|0|1|
|---|---|---|---|
|P|1/3|1/3|1/3|

且 $P\{X^2=Y^2\}=1$。
(1) 求二维随机向量 (X,Y) 的概率分布。
(2) 求 $Z=XY$ 的数学期望 $E(Z)$。
(3) 求 X 与 Y 的相关系数 $\rho_{XY}$。


- 解：

<!-- slide: 19 -->



七、（14分）设随机变量 X 与 Y 的概率分布分别为

|X|0|1|
|---|---|---|
|P|1/3|2/3|

|Y|−1|0|1|
|---|---|---|---|
|P|1/3|1/3|1/3|

且 $P\{X^2=Y^2\}=1$。
(1) 求二维随机向量 (X,Y) 的概率分布。
(2) 求 $Z=XY$ 的数学期望 $E(Z)$。
(3) 求 X 与 Y 的相关系数 $\rho_{XY}$。


- 解：


所以 (X,Y) 的概率分布为

|X \ Y|−1|0|1|
|---|---|---|---|
|0|0|1/3|0|
|1|1/3|0|1/3|



<!-- slide: 20 -->



七、（14分）设随机变量 X 与 Y 的概率分布分别为

|X|0|1|
|---|---|---|
|P|1/3|2/3|

|Y|−1|0|1|
|---|---|---|---|
|P|1/3|1/3|1/3|

且 $P\{X^2=Y^2\}=1$。
(1) 求二维随机向量 (X,Y) 的概率分布。
(2) 求 $Z=XY$ 的数学期望 $E(Z)$。
(3) 求 X 与 Y 的相关系数 $\rho_{XY}$。


- 解：
$E(X)=0\cdot\frac13+1\cdot\frac23=\frac23$
$E(Y)=(-1)\cdot\frac13+0\cdot\frac13+1\cdot\frac13=0$
所以 $\operatorname{Cov}(X,Y)=E(XY)-E(X)E(Y)=0$，
