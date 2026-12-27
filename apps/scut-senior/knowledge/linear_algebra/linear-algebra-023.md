---
source_id: linear-algebra-023
course_id: linear_algebra
title: "2022-2023年度线代解几期末卷A答案"
original_file: "学科资料/线性代数/往年卷/2022-2023年度线代解几期末卷A答案.pptx"
document_role: past_exam_answer
year: 2022
locator_type: slide
---

# 2022-2023年度线代解几期末卷A答案

2022-2023-1 学期《线性代数与解析几何》试卷（A 卷）

<!-- slide: 1 -->

## 一、选择题（共 11 题，每题 3 分，共 33 分）

| 题号 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 原答案 | C | B | B | C | C | D | C | C | A | D | D |

> 原题第 3 题重复标出两个 B；本答案仍按原件记录为 B。第 11 题原题中 $tx_2$ 疑漏平方上标，本答案 D 与按二次型 $tx_2^2$ 理解相符。

## 二、（8 分）

解：

$$
\begin{aligned}
D_n
&=\begin{vmatrix}
1&2&3&\cdots&n\\
2&2&3&\cdots&n\\
3&3&3&\cdots&n\\
\vdots&\vdots&\vdots&\ddots&\vdots\\
n&n&n&\cdots&n
\end{vmatrix}\\
&=\begin{vmatrix}
1&2&3&\cdots&n-1&n\\
1&0&0&\cdots&0&0\\
2&1&0&\cdots&0&0\\
\vdots&\vdots&\vdots&\ddots&\vdots&\vdots\\
n-2&n-3&n-4&\cdots&0&0\\
n-1&n-2&n-3&\cdots&1&0
\end{vmatrix}
=(-1)^{n+1}n.
\end{aligned}
$$

## 三、（8 分）

解：

$$
\begin{aligned}
(\alpha_1\ \alpha_2\ \alpha_3\ \beta_1\ \beta_2\ \beta_3)
&=\begin{pmatrix}
1&2&3&3&5&1\\
2&3&7&1&2&1\\
1&3&1&4&1&-6
\end{pmatrix}\\
&\longrightarrow\begin{pmatrix}
1&0&0&-27&-71&-41\\
0&1&0&9&20&9\\
0&0&1&4&12&8
\end{pmatrix}.
\end{aligned}
$$

故所求过渡矩阵为

$$
\begin{pmatrix}
-27&-71&-41\\
9&20&9\\
4&12&8
\end{pmatrix}.
$$

> 原件增广矩阵化简结果有字符错位，按紧接其后的完整过渡矩阵恢复列位置。

## 四、（15 分）

解：

$$
\begin{vmatrix}
1&2&a\\
1&3&2a-1\\
1&a+3&a
\end{vmatrix}
=-(a+1)(a-1).
$$

当 $a\ne\pm1$ 时，方程组有唯一解。

当 $a=1$ 时，

$$
\begin{pmatrix}
1&2&1&1\\
1&3&1&1\\
1&4&1&1
\end{pmatrix}
\longrightarrow
\begin{pmatrix}
1&0&1&1\\
0&1&0&0\\
0&0&0&0
\end{pmatrix},
$$

有无穷多解。

解为

$$
\begin{cases}
x_1=1-x_3,\\
x_2=0,
\end{cases}
$$

$x_3$ 为自由未知量，故方程组有一特解 $\alpha=(1,0,0)'$，其导出组的一个基础解系为 $\beta=(-1,0,1)'$，通解为 $\alpha+k\beta$，其中 $k$ 为任意常数。

当 $a=-1$ 时，

$$
\begin{pmatrix}
1&2&-1&1\\
1&3&-3&1\\
1&2&-1&-3
\end{pmatrix}
\longrightarrow
\begin{pmatrix}
1&2&-1&1\\
0&1&-2&0\\
0&0&0&1
\end{pmatrix},
$$

无解。

## 五、（15 分）

解：

（1）平面 $\pi_1$ 法向量为 $\vec n_1=(1,1,1)$，平面 $\pi_2$ 法向量为 $\vec n_2=(0,1,-1)$，则直线 $l$ 的方向向量 $\vec s=\vec n_1\times\vec n_2=(-2,1,1)$，从而直线 $l$ 的方程为

$$
\frac{x-3}{-2}=\frac{y-1}{1}=\frac{z-2}{1}.
$$

（2）$\overrightarrow{AB}=(-2,1,-1)$，$\vec s\times\overrightarrow{AB}=(-2,-4,0)$，

$$
d(B,l)=\frac{|\vec s\times\overrightarrow{AB}|}{|\vec s|}
=\frac{2\sqrt5}{\sqrt6}=\frac{\sqrt{30}}{3}.
$$

（3）平面 $\pi:x-y+z+3=0$ 的法向量 $\vec n=(1,-1,1)$，

$$
\sin\theta=\frac{|\vec s\cdot\vec n|}{|\vec s|\,|\vec n|}
=\frac{2}{\sqrt6\sqrt3}=\frac{\sqrt2}{3},
$$

故

$$
\theta=\arcsin\frac{\sqrt2}{3}.
$$

> 原件第（1）小题末项分母 1 被移到下一行；第（2）小题根号、分数排版重叠；第（3）小题点积上下方数个装饰字形显示为方框。上述按可见向量、分式和原件清楚的最终结果统一为标准数学记法，方框字形不作为独立文字收入。

<!-- slide: 2 -->

## 六、（15 分）

解：

（1）记二次型 $f(x_1,x_2,x_3)=X'AX$，则其矩阵

$$
A=\begin{pmatrix}
2&2&-2\\
2&5&-4\\
-2&-4&5
\end{pmatrix}.
$$

$$
|\lambda E-A|=
\begin{vmatrix}
\lambda-2&-2&2\\
-2&\lambda-5&4\\
2&4&\lambda-5
\end{vmatrix}
=(\lambda-1)^2(\lambda-10).
$$

故 $A$ 的特征值为 $\lambda_1=1$（二重），$\lambda_2=10$。

> 原件特征行列式右下角显示为 $\lambda\ 5$（减号缺字）；根据同一原件明示的矩阵 $A$ 与 $\lambda E-A$，上式补注为 $\lambda-5$，并非另行修改原答案结论。

当 $\lambda=1$ 时，

$$
E-A=\begin{pmatrix}
-1&-2&2\\
-2&-4&4\\
2&4&-4
\end{pmatrix}
\longrightarrow
\begin{pmatrix}
1&2&-2\\
0&0&0\\
0&0&0
\end{pmatrix}.
$$

故 $x_1=-2x_2+2x_3$，其中 $x_2,x_3$ 为自由未知量，从而 $(E-A)X=0$ 有一个基础解系：

$$
\alpha_1=(-2,1,0)',\qquad
\alpha_2=(2,0,1)'.
$$

对 $\alpha_1,\alpha_2$ 作施密特正交化得：

$$
\beta_1=\alpha_1,\qquad
\beta_2=\alpha_2-\frac{(\alpha_2,\beta_1)}{(\beta_1,\beta_1)}\beta_1
=\left(\frac25,\frac45,1\right)'.
$$

对 $\beta_1,\beta_2$ 作单位化得：

$$
\gamma_1=\left(-\frac25\sqrt5,\frac15\sqrt5,0\right)',\qquad
\gamma_2=\left(\frac{2}{15}\sqrt5,\frac{4}{15}\sqrt5,\frac13\sqrt5\right)'.
$$

> 原件 $\beta_2$ 前两项分母字形、$\gamma_2$ 第三项分数显示方框。$\gamma_2$ 第三项可由本页下方完整矩阵对应位置恢复，$\beta_2$ 分母 5 则由同一原件上式所示内积确定。此处标明可核算的补注，不声称方框本身可读。

当 $\lambda=10$ 时，

$$
10E-A=\begin{pmatrix}
8&-2&2\\
-2&5&4\\
2&4&5
\end{pmatrix}
\longrightarrow
\begin{pmatrix}
2&0&1\\
-2&1&0\\
0&0&0
\end{pmatrix}.
$$

故

$$
\begin{cases}
x_2=2x_1,\\
x_3=-2x_1,
\end{cases}
$$

其中 $x_1$ 为自由未知量，从而 $(10E-A)X=0$ 有一个基础解系：

$$
\alpha_3=(1,2,-2)'.
$$

对 $\alpha_3$ 作单位化得

$$
\gamma_3=\left(\frac13,\frac23,-\frac23\right)'.
$$

令

$$
P=(\gamma_1,\gamma_2,\gamma_3)=
\begin{pmatrix}
-\frac25\sqrt5&\frac{2}{15}\sqrt5&\frac13\\
\frac15\sqrt5&\frac{4}{15}\sqrt5&\frac23\\
0&\frac13\sqrt5&-\frac23
\end{pmatrix}.
$$

则 $P$ 为正交矩阵，令 $X=PY$，可得二次型的标准形：

$$
f(X)=y_1^2+y_2^2+10y_3^2.
$$

> 原件矩阵右下角分数显示方框，按同页上一行完整可辨的 $\gamma_3$ 恢复。

（2）$r(f)=3$，正惯性指数为 3，负惯性指数为 0。

## 七、（6 分）

证明：设 $A$ 是任一 $m\times n$ 矩阵，$r(A)=r$，则存在 $m$ 阶可逆矩阵 $P$ 和 $n$ 阶可逆矩阵 $Q$，使得

$$
A=P\begin{pmatrix}
E_r&0\\
0&0
\end{pmatrix}Q,
$$

则

$$
A=\sum_{i=1}^r PE_{ii}Q,
$$

其中 $E_{ii}$ 为 $(i,i)$ 元素为 1，其余元素为 0 的 $m\times n$ 矩阵。

令 $A_i=PE_{ii}Q$，则

$$
r(A_i)=r(PE_{ii}Q)=r(E_{ii})=1,
\qquad A=\sum_{i=1}^r A_i.
$$
