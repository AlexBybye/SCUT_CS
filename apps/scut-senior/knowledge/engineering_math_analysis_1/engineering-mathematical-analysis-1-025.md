---
source_id: engineering-mathematical-analysis-1-025
course_id: engineering_math_analysis_1
title: "2019软件工科数学分析上B卷及答案"
original_file: "学科资料/工科数学分析I/历年试卷/13-19/2019软件工科数学分析上B卷及答案.pdf"
document_role: past_exam_answer
year: 2019
locator_type: page
---
# 2019软件工科数学分析上B卷及答案

<!-- page: 1 -->

诚信应考，考试作弊将带来严重后果！

华南理工大学本科生期末考试

《工科数学分析》2019—2020 学年第一学期期末考试试卷（B）卷

注意事项：1. 开考前请将密封线内各项信息填写清楚；姓名、学号、学院、专业班级、座位号（密封线内不答题）。2. 所有答案请直接答在试卷上；3. 考试形式：闭卷；4. 本试卷共5个大题，满分100分，考试时间120分钟。评分栏分别为一、二、三、四、五、总分；评阅教师请在试卷袋上评阅栏签名。

## 一、填空题（共5小题，每小题3分，共15分）

1. 设 $f(x)=\begin{cases}\dfrac{\sin(x-1)}{x-1},&x<1,\\ e^{ax},&x\ge 1.\end{cases}$ 在 $x=1$ 连续，则 $a=0$。

2. 设 $f(x)$ 对任意 $x$ 都满足等式 $f(1+x)=af(x)$，且 $f'(0)=b$，其中 $a,b$ 为非零常数，则 $f'(1)=ab$。

3. 设 $y=\cos^2 x$，则 $d^{(n)}y=-2^{n-1}\sin\left(2x+\frac{(n-1)\pi}{2}\right)\cdot(dx)^n$；或 $2^{n-1}\cos\left(2x+\frac{n\pi}{2}\right)\cdot(dx)^n$。

4. $\displaystyle\int_{-\pi/2}^{\pi/2}\left[\frac{\sin(2x)}{1+e^{x^2}}+\cos^4x\right]dx=\frac{3\pi}{8}$。

5. 反常积分 $\displaystyle\int_e^{+\infty}\frac{dx}{x\ln^2x}=1$。

## 二、计算下列各题（共3小题，每小题8分，共24分）

1. 求极限 $\displaystyle{\lim_{x\to0}}\frac{\int_0^x tf(x^2-t^2)\,dt}{e^{\sin^4 x}-1}$，其中 $f(x)$ 在 $x=0$ 的邻域内连续，且 $f(0)=0,f'(0)=1$。

解：令 $x^2-t^2=u$，……2分。

则

$$
\lim_{x\to0}\frac{\int_0^x tf(x^2-t^2)\,dt}{e^{\sin^4x}-1}
=\frac12\lim_{x\to0}\frac{\int_0^{x^2} f(u)\,du}{x^4}.
$$

……4分。

<!-- page: 2 -->

$$
=\frac12\lim_{x\to0}\frac{f(x^2)\cdot2x}{4x^3}
$$

……6分。

$$
=\frac14\lim_{x\to0}\frac{f(x^2)-f(0)}{x^2-0}=\frac14 f'(0)=\frac14 .
$$

……8分。

2. 求不定积分 $\displaystyle\int\frac{xe^{2x}dx}{(1+2x)^2}$。

解：

$$
\int\frac{xe^{2x}dx}{(1+2x)^2}=-\frac12\int xe^{2x}\,d\frac1{1+2x}
$$

……3分。

$$
=-\frac12\left[\frac{xe^{2x}}{1+2x}-\int\frac{1+2x}{1+2x}\cdot e^{2x}dx\right]
$$

……6分。

$$
=-\frac{xe^{2x}}{2(1+2x)}+\frac12\int e^{2x}dx
=-\frac{xe^{2x}}{2(1+2x)}+\frac14e^{2x}+C
=\frac{e^{2x}}{4(1+2x)}+C.
$$

……8分。

3. 计算定积分 $\displaystyle\int_0^1\frac{x^3dx}{\sqrt{1+x^2}}$。

解：令 $\sqrt{1+x^2}=t$，……2分。

$$
\int_0^1\frac{x^3dx}{\sqrt{1+x^2}}=\int_1^{\sqrt2}(t^2-1)dt
$$

……6分。

$$
=\left[\frac{t^3}{3}-t\right]_1^{\sqrt2}=\frac{2-\sqrt2}{3}.
$$

……8分。

<!-- page: 3 -->

## 三、解答下列各题（共4小题，每小题8分，共32分）

1. 设 $0<x_1<3,x_{n+1}=\sqrt{x_n(3-x_n)},(n=2,3,\cdots)$，证明 $\{x_n\}$ 收敛，并求其极限。

证明：（1）$\forall n,\ 0<x_{n+1}=\sqrt{x_n(3-x_n)}\le\frac{x_n+(3-x_n)}2=\frac32$。即 $\{x_n\}$ 有上界。……3分。

（2）$\forall n,\ \frac{x_{n+1}}{x_n}=\sqrt{\frac{3-x_n}{x_n}}=\sqrt{\frac3{x_n}-1}\ge 1$。即 $\{x_n\}$ 单调增加。……6分。

结合（1）、（2），利用单调有界收敛性定理知道，$\{x_n\}$ 收敛。

（3）设 $\lim_{n\to\infty}x_n=A$，在等式 $x_{n+1}=\sqrt{x_n(3-x_n)}$ 两边取极限，得到

$$
A=\sqrt{A(3-A)},\quad A=\frac32,\quad A=0\text{（舍去）}.
$$

故 $\lim_{n\to\infty}x_n=\frac32$。……8分。

2. 设曲线方程为 $\begin{cases}x=\cos^3 t,\\y=\sin^3t.\end{cases}$ 求 $\dfrac{d^2y}{dx^2}$。

解：（1）$\frac{dy}{dx}=-\tan t$。……4分。

（2）

$$
\frac{d^2y}{dx^2}=\frac{d\left(\frac{dy}{dx}\right)}{dx}
$$

……6分。

$$
=\frac1{3\cos^4t\sin t}.
$$

……8分。

<!-- page: 4 -->

3. 求函数 $f(x)=e^{-x^2}$ 的单调区间，极值以及上凸、下凸区间和拐点（要求列表）。

解：（1）$f(x)$ 的定义域为 $(-\infty,+\infty)$。（2）$f'(x)=-2xe^{-x^2}$，$f''(x)=4(x^2-\frac12)e^{-x^2}$。

令 $f'(x)=-2xe^{-x^2}=0$，得到 $x_1=0$；令 $f''(x)=4(x^2-\frac12)e^{-x^2}=0$，得到 $x_2=\frac{\sqrt2}{2},x_3=-\frac{\sqrt2}{2}$。……2分。

（3）列表（按原图形趋势文字化）：

| $x$ | $(-\infty,-\frac{\sqrt2}{2})$ | $-\frac{\sqrt2}{2}$ | $(-\frac{\sqrt2}{2},0)$ | $0$ | $(0,\frac{\sqrt2}{2})$ | $\frac{\sqrt2}{2}$ | $(\frac{\sqrt2}{2},+\infty)$ |
|---|---|---|---|---|---|---|---|
| $f'(x)$ | + | + | + | 0 | - | - | - |
| $f''(x)$ | + | 0 | - | - | - | 0 | + |
| $f(x)$ | 上升、下凸 | 拐点 $(-\frac{\sqrt2}{2},e^{-1/2})$ | 上升、上凸 | 极大值 $f(0)=1$ | 下降、上凸 | 拐点 $(\frac{\sqrt2}{2},e^{-1/2})$ | 下降、下凸 |

……6分。

（4）函数的单调增区间是 $(-\infty,0]$，单调减区间是 $[0,+\infty)$；函数的极大值为 $f(0)=1$，无极小值。函数的上凸区间为 $[-\frac{\sqrt2}{2},\frac{\sqrt2}{2}]$，下凸区间为 $(-\infty,-\frac{\sqrt2}{2}], [\frac{\sqrt2}{2},+\infty)$。函数的拐点为 $(-\frac{\sqrt2}{2},e^{-1/2}),(\frac{\sqrt2}{2},e^{-1/2})$。……8分。

4. 求由曲线 $y=(x-2)(x-3)$ 和 $x$ 轴所围成的平面图形的面积，并求此图形绕 $y$ 轴旋转一周而成的立体的体积。

解：（1）面积

$$
A=\int_2^3|(x-2)(x-3)|dx
$$

……3分。

$$
=\int_2^3(5x-x^2-6)dx=\frac16.
$$

……4分。

（2）绕 $y$ 轴旋转一周而成的立体的体积

$$
V_y=2\pi\int_2^3x|(x-2)(x-3)|dx
$$

……7分。

<!-- page: 5 -->

$$
=\frac{5\pi}{6}.
$$

……8分。

（2）另解：

$$
V_y=\pi\int_{-1/4}^{0}\left[\left(\frac52+\sqrt{y+\frac14}\right)^2-\left(\frac52-\sqrt{y+\frac14}\right)^2\right]dy
$$

……7分。

$$
=\frac{5\pi}{6}.
$$

……8分。

## 四、证明题（共2小题，每小题10分，共20分）

1. 证明：当 $x>0$ 时，$e^{-x}<1-x+\frac{x^2}{2}$。

证明：方法一：令 $f(x)=e^{-x}$，则 $f'(x)=-e^{-x},f''(x)=e^{-x},f'''(x)=-e^{-x}$。……4分。

利用 Taylor 公式，

$$
f(x)=f(0)+f'(0)x+\frac{f''(0)}{2!}x^2+\frac{f'''(\xi)}{3!}x^3,\quad 0<\xi<x.
$$

……8分。

$$
e^{-x}=1-x+\frac12x^2-\frac{e^{-\xi}}{3!}x^3<1-x+\frac12x^2,\quad x>0.
$$

所以，当 $x>0$ 时，$e^{-x}<1-x+\frac{x^2}{2}$。……10分。

方法二：（1）设 $f(x)=e^{-x}-1+x-\frac12x^2$，则 $f'(x)=-e^{-x}+1-x,f''(x)=e^{-x}-1$。……4分。

（2）因为 $x>0$ 时 $f''(x)=e^{-x}-1<0$，所以利用严格单调性病人判定法，知道 $f'(x)$ 在 $[0,+\infty)$ 上严格单调减少，从而 $x>0$ 时，$f'(x)<f'(0)=0$。……8分。

（3）同理，由于 $f'(x)<0,x>0$，则 $f(x)$ 在 $[0,+\infty)$ 上严格单调减少，从而 $x>0$ 时，$f(x)<f(0)=0$，即 $e^{-x}<1-x+\frac{x^2}{2}$。……10分。

2. 证明：函数 $f(x)=\cos\frac2x$ 在 $[c,1)(0<c<1)$ 上一致连续，但在 $(0,1)$ 上不一致连续。

证明：（1）由于 $f(x)=\cos\frac2x$ 在 $[c,1)(0<c<1)$ 上连续，利用 Contor 定理，则有 $f(x)=\cos\frac2x$ 在 $[c,1](0<c<1)$ 上一致连续。……5分。

或：

<!-- page: 6 -->

（1）$\forall\varepsilon>0,\forall x_1,x_2\in[c,1)$，

$$
|f(x_1)-f(x_2)|=\left|\cos\frac2{x_1}-\cos\frac2{x_2}\right|
=\left|2\sin\frac{x_1-x_2}{x_1x_2}\sin\frac{x_1+x_2}{x_1x_2}\right|
\le\frac{2|x_1-x_2|}{x_1x_2}\le\frac2{c^2}|x_1-x_2|.
$$

……3分。

令 $\frac2{c^2}|x_1-x_2|<\varepsilon$，解得 $|x_1-x_2|<\frac{c^2}2\varepsilon$，取 $\delta=\frac{c^2}2\varepsilon>0$，则 $\forall x_1,x_2\in[c,1)$，当 $|x_1-x_2|<\delta$ 时，有 $|f(x_1)-f(x_2)|<\varepsilon$。

故，函数 $f(x)=\cos\frac2x$ 在 $[c,1)(0<c<1)$ 上一致连续。……5分。

（2）$\exists\varepsilon_0=\frac12,\exists x_n^1=\frac1{n\pi},x_n^2=\frac1{n\pi+\frac\pi4}\in(0,1)$，且 $|x_n^1-x_n^2|\to0\ (n\to\infty)$，但是 $|f(x_1)-f(x_2)|=1\ge\varepsilon_0$，故，函数 $f(x)=\cos\frac2x$ 在 $(0,1)$ 上不一致连续。……10分。

## 五、应用题（本题9分）

从直径为 $d$ 的圆形树干上切出横截面为矩形的梁，此矩形的中心在圆心，其底等于 $b$，高等于 $h$。若梁的强度与 $bh^2$ 成正比例，问梁的尺寸为何时，其强度最大？

解：（1）由于 $b^2+h^2=d^2$，则问题为求 $f(b)=b\cdot(d^2-b^2)$ 在 $(0,d)$ 上的最大值。……4分。

（2）令 $f'(b)=d^2-3b^2=0$，解得 $b=\frac{\sqrt3}{3}d$（唯一）。……8分。

又根据实际问题，所求的最大强度存在，所以，当梁的底为 $\frac{\sqrt3}{3}d$，高为 $\frac{\sqrt6}{3}d$ 时，梁的强度最大。……9分。

《工科数学分析（一））》试卷第6页共6页。
