---
source_id: computing-methods-005
course_id: computing_methods
title: Review2026
original_file: "学科资料/计算方法/大纲+试卷/Review2026.pdf"
document_role: note
year: 2026
locator_type: page
---

# Review2026

<!-- page: 1 -->

Review

何军辉
hejh@scut.edu.cn

<!-- page: 2 -->

2
考试题型、范围

o 题型：

1. 填空题 10

2. 计算题 84

3. 证明题 6

o 范围：

n 第1章~第7章

计算机科学与工程学院
School of Computer Science & Engineering

<!-- page: 3 -->

3
基本概念

o 误差的来源

n 模型误差、观测误差、方法误差、舍入误差

o 误差（也称绝对误差）

n 近似值-准确值：𝑒∗= 𝑒∗(𝑥∗) = 𝑒∗= 𝑥∗−𝑥

o 误差限

n 误差的绝对值不超过的正数：𝑒∗= 𝑥∗−𝑥≤𝜖∗= 𝜖𝑥∗

n 四舍五入之后所得到的近似值，误差限是末位的半个单位

o 相对误差

n 𝑒"∗= #∗$#

#
, 𝑒"∗= %∗

#∗

#∗

o 相对误差限：𝜖!∗=

$∗

计算机科学与工程学院
School of Computer Science & Engineering

<!-- page: 4 -->

4
基本概念

o 有效数字

n 若近似值 𝑥∗ 的误差限为该值的某一位的半个单位，且从

该位开始往左数到 𝑥∗ 的第一位非 ０ 数字共有 𝑛位, 则称
近似值 𝑥∗具有 𝑛位有效数字．

o 四舍五入的近似值，它的有效数字位等于从该近似值的末

位开始往左数起到第一位非0数字的位数
n 与误差限的关系

o 𝑥∗= ±0. 𝛼'𝛼( ⋯𝛼)×10* （𝛼' ≠0）

o 若有𝑥∗−𝑥≤'

( ×10*$+，则想𝑥∗ 具有𝑛位有效数字.

o 已知近似值的误差限求有效数字位数
o 已知有效数字位数求近似值的误差限

计算机科学与工程学院
School of Computer Science & Engineering

<!-- page: 5 -->

5
基本概念

o 有效数字

n 与相对误差限的关系

n 若近似数𝑥∗= ±0. 𝛼"𝛼# ⋯𝛼$×10%具有𝑛位有效数字（𝑛

≤𝑚），则其相对误差限为

𝜖"∗= 𝜖∗

𝑥∗≤
1
2𝛼'
×10$ +$'

n 若相对误差限满足关系式

𝜖!∗= 𝜖∗

|𝑥∗| ≤
1
2 𝛼# + 1 ×10$ %$#

则𝑥∗具有𝑛位有效数字

计算机科学与工程学院
School of Computer Science & Engineering

<!-- page: 6 -->

6
基本概念

o 数值计算应注意的5种问题

n 避免两个相近的数相减

o 有效数字位减少；变换计算公式
n 要防止小数被大数“ 吃掉” 而使有效数字位损失

o 指数对齐
n 要注意减少运算的次数

o 误差累积
o 秦九韶算法
n 避免做除数绝对值远远小于被除数绝对值的除法

o 溢出/舍入误差增大
n 要选择数值稳定的计算公式

o 误差可控

计算机科学与工程学院
School of Computer Science & Engineering

<!-- page: 7 -->

7
基本概念

o 插值存在唯一性：方程组有解（系数矩阵行列式不为零）

o 插值节点、被插值函数、插值基函数、插值函数

n
𝑥,, 𝑦, , 𝑥', 𝑦' , ⋯𝑥+, 𝑦+
n
𝑓(𝑥)

n 𝑙- 𝑥=
#$#" ⋯#$##$%
#$##&% ⋯(#$#')

##$#" ⋯##$##$%
#$##&% ⋯(##$#'）

n 𝑝+ 𝑥= 𝑙, 𝑥𝑦, + 𝑙' 𝑥𝑦' + ⋯+ 𝑙+ 𝑥𝑦+
o n阶差商

n 𝑓𝑥,, 𝑥', ⋯, 𝑥+ = 1 #",#%,⋯,#'$% $1(#%,#(,⋯,#')

#"$#'

3
1 ##
5)
* ##
其中𝜔3

n 𝑓𝑥,, 𝑥', ⋯, 𝑥3 = ∑-4,

6 𝑥- = 𝑥- −𝑥, ⋯𝑥- −𝑥-$'
𝑥- −𝑥-7' ⋯(𝑥- −𝑥3)

计算机科学与工程学院
School of Computer Science & Engineering

<!-- page: 8 -->

8
基本概念

o Runge（龙格）现象

n 高次插值多项式并不一定很好近似被插函数

o 红色：𝑓(𝑥)；蓝色：𝑝8 𝑥；绿色：𝑝9(𝑥)

𝑓𝑥=
1
1 + 25𝑥(
−1 ≤𝑥≤1

o 分段插值

n 把插值区间分为若干段，然后在每个分段上使用低次插

值多项式来近似代替𝑓(𝑥)

计算机科学与工程学院
School of Computer Science & Engineering

![image](../_visuals/ca67ca02925da7c43fb2e438d31dcb9a3809d5d7abbcb73c5ff2e7db6b38b6d9.png)

三条插值/逼近曲线在区间[-1,1]的对照。红曲线呈关于0对称的峰形，峰值约1；蓝曲线较平缓，中心峰约0.57，在两端附近略低于0；绿色曲线中心峰约0.86，在接近端点处明显振荡产生约−0.25的负值。三曲线在两端取值接近0.04。



<!-- page: 9 -->

9
基本概念

o 插值比较

n 拉格朗日/牛顿高阶插值：龙格现象

n 分段线性：插值节点函数值连续，但导数不连续

n Hermite插值：插值节点函数值连续，导数也连续，但分

段Hermite插值不够光滑（二阶导数不连续）

n 三次样条插值：

o 插值函数在节点处连续
o 其一阶导数节点处连续
o 其二阶导数节点处连续
o 插值边界条件

计算机科学与工程学院
School of Computer Science & Engineering

<!-- page: 10 -->

10
基本概念

o 最小二乘数据拟合

n 以“偏差的平方和最小”为原则选择近似函数的方法称为最小

二乘法.

( = ∑-4'

+
𝛿-

+
𝑓𝑥- −𝐹𝑥-
(

n 𝑚𝑖𝑛∑-4'

(')

o Newton-Cotes系数𝑐%

; 𝑓𝑥𝑑𝑥≈∫:

; 𝑝+ 𝑥𝑑𝑥= ∑-4,

+ 𝑓(𝑥-)

+
𝑏−𝑎𝑐-

n ∫:

+ 𝑡𝑡−1 ⋯(𝑡−𝑛)

(+) =
−1 +$-

𝑐-

𝑛⋅𝑖! 𝑛−𝑖! I

𝑡−𝑖
𝑑𝑡

,

(+)仅依赖于𝑛和 𝑖，不依赖于被积函数𝑓(𝑥)和积分区间𝑎, 𝑏

n 𝑐-

n 可预先计算Newton-Cotes系数表，系数存在规律

计算机科学与工程学院
School of Computer Science & Engineering

<!-- page: 11 -->

11
基本概念

o 求积公式的代数精度

n 对一般求积公式，如果当𝑓(𝑥)为 任意一个次数不高于𝑛次

的代数多项式时，积分近似公式

)

;

I

𝑓𝑥𝑑𝑥≈K

𝐴3𝑓(𝑥3)

:

34,

精确成立，而当𝑓(𝑥)为𝑛+ 1次代数多项式时不精确成立，则
称该积分近似公式具有𝑛次代数精度

n 梯形求积公式具有1次代数精度.
n Simpson求积公式的代数精度为3.

n Newton-Cotes求积公式至少具有𝑛次代数精度，当𝑛为偶

数时，积分代数精度至少为𝑛+ 1次

计算机科学与工程学院
School of Computer Science & Engineering

<!-- page: 12 -->

12
基本概念

o 向量范数

n 非负数、齐次性、三角不等式

n 1范数、2范数、∞范数、p 范数

o 矩阵范数

n 非负数、齐次性、三角不等式、乘法不等式

n 1范数、∞范数、F 范数、2范数

o 矩阵范数与向量范数是相容

n
𝑨𝑿
≤
𝑨⋅𝑿

o 谱半径

n 𝑨的特征值为𝜆& 𝑖= 1,2, ⋯, 𝑛，谱半径𝜌𝑨= max

𝟏(𝒊(𝒏𝜆&

计算机科学与工程学院
School of Computer Science & Engineering

<!-- page: 13 -->

13
基本概念

o 迭代法收敛阶

设序列𝑥+ 收敛于𝑥∗，令𝜖+ = 𝑥∗−𝑥+，设𝑘→∞时，有

𝜖+,"

𝜖+ % →𝑐(𝑐> 0为常数)

则称序列𝑥+ 是𝑝阶收敛.

o 当𝑝= 1时，称为线性收敛
o 当𝑝= 2时，称为二阶收敛（几何收敛）
o 当1< 𝑝< 2时，称为超线性收敛

计算机科学与工程学院
School of Computer Science & Engineering

<!-- page: 14 -->

14
定理证明或应用

o 插值公式及其误差估计

n 插值公式

o 线性插值及其误差
o 二次插值及其误差
o 𝒏次插值及其误差
1. 根据基函数通过插值节点推导基函数
2. 插值基函数函数值（导数值）加权求和
n 插值误差估计

1. 根据误差余项定义辅助函数
2. Rolle（洛尔）定理

计算机科学与工程学院
School of Computer Science & Engineering

<!-- page: 15 -->

15
定理证明或应用

o 线性拟合正规方程组

1. 偏差平方和

+

𝑦) −𝑎, −𝑎'𝑥)' −𝑎(𝑥)( −⋯−𝑎3𝑥)3 (

𝜑𝑎,, 𝑎', ⋯, 𝑎3 = K

)4'

2. 根据多元函数求极小值方法，对𝜑(𝑎,, 𝑎', ⋯, 𝑎3)分别求关
于𝑎,, 𝑎', ⋯, 𝑎3的偏导数并令其等于0

𝜕𝜑
𝜕𝑎&

= 0 (𝑖= 0,1, ⋯, 𝑘)

3. 解方程组得到𝑎,, 𝑎', ⋯, 𝑎3

计算机科学与工程学院
School of Computer Science & Engineering

<!-- page: 16 -->

16
定理证明或应用

o 求积公式及其误差估计

n 求积公式

o 梯形求积公式（线性插值近似被积函数）
o Simpson求积公式（二次插值近似被积函数）
o Newton-Cotes求积公式（n次插值近似被积函数）
o 复化梯形求积公式（积分区间n等分，每个子区间梯形求积）
o 复化Simpson求积公式（积分区间n=2m等分，每两个子区间

应用Simpson求积公式）
n 误差估计

o 梯形求积公式（插值余项+积分中值定理）
o Simpson求积公式（构造三次插值多项式，再利用插值余项+

积分中值定理）
o 复化求积公式（求积公式区误差+连续函数性质）

计算机科学与工程学院
School of Computer Science & Engineering

<!-- page: 17 -->

17
定理证明或应用

o 方程右端误差对解的影响

o 系数矩阵误差对解的影响

n 条件数𝐶𝑜𝑛𝑑𝑨=
𝑨⋅𝑨-"

o 线性方程组迭代法

n 一般收敛性理论（迭代矩阵的谱半径𝜌𝑴< 1）

.!

n 误差估计：𝑿+ −𝑿∗
≤

"-. 𝑿+-" −𝑿+
≤

.

𝑿"

"-. L

−𝑿/

L

n 强对角占优或者弱对角占优且不可约矩阵收敛性

o Jacobi迭代、Seidel迭代一定收敛
o 若松弛因子𝜔满足0<𝜔≤1，则松弛迭代一定收敛.

计算机科学与工程学院
School of Computer Science & Engineering

<!-- page: 18 -->

18
定理证明或应用

o 线性方程组迭代法

n Jacobi、Seidel和SOR迭代收敛充要条件

o 非线性方程迭代法

n 收敛性条件

o 𝜑6 𝑥
≤𝑞< 1
o 𝜑𝑥−𝜑𝑦
≤𝑞𝑥−𝑦，0 ≤𝑞< 1
n 误差估计

o
𝑥3 −𝑥∗≤<!

'$< 𝑥' −𝑥,

o
𝑥3 −𝑥∗≤
'
'$< 𝑥37' −𝑥3

n 迭代法收敛阶定理

o P阶收敛

计算机科学与工程学院
School of Computer Science & Engineering

<!-- page: 19 -->

19
计算：重要方法

o 数值运算中的误差估计

n 一元泰勒展开取线性项估计误差

n 多元泰勒展开取线性项估计误差

n 误差绝对值à误差限，由误差/误差限计算相对误差/相对误差限

o 代数插值及误差估计

n Lagrange插值

n Newton插值

o 数据拟合

n 单变量线性拟合

n
多变量线性拟合（最小二乘解超定方程组 𝐴#𝑥= 𝐴"𝑏）
n 多项式拟合：非线性线性化拟合

计算机科学与工程学院
School of Computer Science & Engineering

<!-- page: 20 -->

20
计算：重要方法

o 数值求积公式

n 梯形求积公式

n Simpson求积公式

n 复化梯形求积公式

n 复化Simpson求积公式

n 高斯求积公式

n 积分代数精度

o 线性方程组高斯消去法

n 顺序高斯消去法

n 列主元高斯消去法

n 全主元高斯消去法

计算机科学与工程学院
School of Computer Science & Engineering

<!-- page: 21 -->

21
计算：重要方法

o 线性方程组分解法

n 直接LU分解

n 平方根法

n LDL0分解法

o 线性方程组迭代法

n Jacobi迭代

n Seidel迭代

n SOR迭代

计算机科学与工程学院
School of Computer Science & Engineering

<!-- page: 22 -->

22
计算：重要方法

o 非线性方程求根

n 对分法

n 迭代法

o 一般迭代法
o 松弛迭代法
o 埃特金迭代法
n 牛顿法
n 割线法

计算机科学与工程学院
School of Computer Science & Engineering

<!-- page: 23 -->

23
作业

计算机科学与工程学院
School of Computer Science & Engineering



1. (1) 123.45：有效数字位数5；误差限 $0.01\times\frac12=0.005$；相对误差限 $0.005/123.45\approx4.05\times10^{-5}$。

(2) 0.83500：有效数字位数5；误差限 $0.00001\times\frac12=5\times10^{-6}$；相对误差限 $5\times10^{-6}/0.83500\approx5.99\times10^{-6}$。

(3) 0.015：有效数字位数2；误差限 $0.001\times\frac12=0.0005$；相对误差限 $0.0005/0.015\approx3.33\times10^{-2}$。

(4) 10.008：有效数字位数5；误差限 $0.001\times\frac12=0.0005$；相对误差限 $0.0005/10.008\approx5.00\times10^{-5}$。





1. 解：本题均为四舍五入原则所得到的近似值。

(1) 123.45有有效数字5位。误差限 $\varepsilon^*=\frac12\times10^{-2}$；相对误差限 $\varepsilon_r^*=\varepsilon^*/x^*\le\frac1{2\times1}10^{-4}=\frac12\times10^{-4}$。

(2) 0.83500有效数字5位。误差限 $\varepsilon^*=\frac12\times10^{-5}$；相对误差限 $\varepsilon_r^*=\varepsilon^*/x^*\le\frac1{2\times8}10^{-4}=\frac1{16}\times10^{-4}$。

(3) 0.015有效数字2位。误差限 $\varepsilon^*=\frac12\times10^{-3}$；相对误差限 $\varepsilon_r^*=\varepsilon^*/x^*\le\frac1{2\times1}10^{-1}=\frac12\times10^{-1}$。

(4) 10.008有效数字5位。误差限 $\varepsilon^*=\frac12\times10^{-3}$；相对误差限 $\varepsilon_r^*\le\frac1{2\times1}10^{-4}=\frac12\times10^{-4}$。



<!-- page: 24 -->

24
作业

计算机科学与工程学院
School of Computer Science & Engineering



5. 原图结果：

$$
\begin{aligned}
\varepsilon(x^*+y^*)&=5.5\times10^{-4},\quad \varepsilon_r(x^*+y^*)=4.37\times10^{-4}\\
\varepsilon(x^*-y^*)&=5.5\times10^{-4},\quad \varepsilon_r(x^*-y^*)=7.32\times10^{-4}\\
\varepsilon(x^*y^*)&=5.1505\times10^{-4},\quad \varepsilon_r(x^*y^*)=2.03\times10^{-3}\\
\varepsilon(x^*/y^*)&=8.07\times10^{-3},\quad \varepsilon_r(x^*/y^*)=2.03\times10^{-3}
\end{aligned}
$$





$$\varepsilon(x^*)=\frac12\times10^{-4}=0.5\times10^{-4},\quad\varepsilon(y^*)=\frac12\times10^{-3}=0.5\times10^{-3}$$

$$\varepsilon_r(x^*)=\frac{\varepsilon(x^*)}{x^*}=4.976\times10^{-5},\qquad\varepsilon_r(y^*)=\frac{\varepsilon(y^*)}{y^*}=1.976\times10^{-3}$$

$$
\begin{aligned}
\varepsilon(x^*+y^*)&=\varepsilon(x^*)+\varepsilon(y^*)=0.55\times10^{-3}\\
\varepsilon_r(x^*+y^*)&=\frac{\varepsilon_r(x^*)+\varepsilon_r(y^*)}{|x^*+y^*|}=1.61\times10^{-3}\\
\varepsilon(x^*-y^*)&=\varepsilon(x^*)+\varepsilon(y^*)=0.55\times10^{-3}\\
\varepsilon_r(x^*-y^*)&=\frac{\varepsilon_r(x^*)+\varepsilon_r(y^*)}{|x^*-y^*|}=2.7\times10^{-3}\\
\varepsilon(x^*y^*)&=|y^*|\varepsilon(x^*)+|x^*|\varepsilon(y^*)=5.1505\times10^{-4}\\
\varepsilon_r(x^*y^*)&=\varepsilon_r(x^*)+\varepsilon_r(y^*)=2.02575\times10^{-3}\\
\varepsilon(x^*/y^*)&=\frac{\varepsilon(x^*y^*)}{(y^*)^2}=80.465\\
\varepsilon_r(x^*/y^*)&=\varepsilon_r(x^*)+\varepsilon_r(y^*)=2.02575\times10^{-3}
\end{aligned}
$$

（按原图手写结果转写，部分计算值及公式可能有误。）



<!-- page: 25 -->

25
作业

计算机科学与工程学院
School of Computer Science & Engineering



二元泰勒展开：

$$f(x,y)\approx f(x^*,y^*)+f_x(x^*,y^*)(x-x^*)+f_y(x^*,y^*)(y-y^*)$$

$$f(x,y)-f(x^*,y^*)\doteq f_x(x^*,y^*)(x-x^*)+f_y(x^*,y^*)(y-y^*)$$

$$\varepsilon(f(x^*,y^*))\le |f_x(x^*,y^*)|\varepsilon(x^*)+|f_y(x^*,y^*)|\varepsilon(y^*)$$

$$\varepsilon_r(f(x^*,y^*))\le\frac{|f_x(x^*,y^*)|\varepsilon(x^*)}{|f(x^*,y^*)|}+\frac{|f_y(x^*,y^*)|\varepsilon(y^*)}{|f(x^*,y^*)|}$$



<!-- page: 26 -->

26
作业

计算机科学与工程学院
School of Computer Science & Engineering



No.2，$y=a+bx^2$。

| x | 19 | 25 | 31 | 38 | 44 |
|---|---:|---:|---:|---:|---:|
| y | 19 | 32.3 | 49 | 73.3 | 97.8 |

$$\delta^2=\sum_i(a+bx_i^2-y_i)^2$$

$$\frac{\partial\delta^2}{\partial a}=\sum_i2(a+bx_i^2-y_i)=0,\quad \frac{\partial\delta^2}{\partial b}=\sum_i2(a+bx_i^2-y_i)x_i^2=0$$

$$
\Rightarrow
\begin{cases}
(\sum_i1)a+(\sum_i x_i^2)b=\sum_i y_i\\
(\sum_i x_i^2)a+(\sum_i x_i^4)b=\sum_i y_ix_i^2
\end{cases}
\Rightarrow
\begin{cases}
5a+5327b=271.4\\
5327a+7277699b=369321.5
\end{cases}
$$

$$a=0.9726,\qquad b=0.0500$$

Method 2：令 $X=x^2,\ Y=y$，模型化成 $Y=a+bX$。

| X | 361 | 625 | 961 | 1444 | 1936 |
|---|---:|---:|---:|---:|---:|
| Y | 19 | 32.3 | 49 | 73.3 | 97.8 |

$$\delta^2=\sum_i(a+bX_i-Y_i)^2,\quad \begin{cases}(\sum_i1)a+(\sum_i X_i)b=\sum_iY_i\\(\sum_i X_i)a+(\sum_i X_i^2)b=\sum_iX_iY_i\end{cases}$$

仍得到上述方程组及结果。



<!-- page: 27 -->

27
作业

计算机科学与工程学院
School of Computer Science & Engineering



解：令 $x_1=\theta,x_2=\theta^2$，则拟合曲线可写成线性方程 $y=ax_1+bx_2$。

| θ | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| x1=θ | 1 | 2 | 3 | 4 |
| x2=θ² | 1 | 4 | 9 | 16 |
| y | 0.8 | 1.5 | 1.8 | 2 |

最小二乘法的正规方程组：

$$
\begin{cases}
(\sum x_1^2)a+(\sum x_1x_2)b=\sum x_1y\\
(\sum x_1x_2)a+(\sum x_2^2)b=\sum x_2y
\end{cases}
$$

$$\sum x_1=10,\sum x_2=30,\sum x_1^2=30,\sum x_2^2=354,\sum x_1x_2=100,\sum x_1y=17.2,\sum x_2y=55$$

$$\begin{cases}30a+100b=17.2\\100a+354b=55\end{cases}\quad\Rightarrow\quad a\approx0.95,\ b\approx-0.113$$

所求方程 $y=0.95\theta-0.113\theta^2$。



<!-- page: 28 -->

28
作业

计算机科学与工程学院
School of Computer Science & Engineering



No.4，$y=a\theta+b\theta^2$。数据 $\theta_i=1,2,3,4$，$y_i=0.8,1.5,1.8,2$。

$$\delta^2=\sum_i(a\theta_i+b\theta_i^2-y_i)^2$$

$$\frac{\partial\delta^2}{\partial a}=\sum_i2(a\theta_i+b\theta_i^2-y_i)\theta_i=0,\quad\frac{\partial\delta^2}{\partial b}=\sum_i2(a\theta_i+b\theta_i^2-y_i)\theta_i^2=0$$

$$\begin{cases}(\sum\theta_i^2)a+(\sum\theta_i^3)b=\sum \theta_iy_i\\(\sum\theta_i^3)a+(\sum\theta_i^4)b=\sum \theta_i^2y_i\end{cases}\Rightarrow\begin{cases}30a+100b=17.2\\100a+354b=55\end{cases}$$

$$a=0.9497,\quad b=-0.1129$$



<!-- page: 29 -->

29
作业

计算机科学与工程学院
School of Computer Science & Engineering



8. 因为 $p(0)=p'(0)=0$，故 $p(x)=x^2(ax^2+bx+c)$。

$$p'(x)=2x(ax^2+bx+c)+x^2(2ax+b)=4ax^3+3bx^2+2cx$$

又 $p'(1)=1$，故 $4a+3b+2c=1$；$p(1)=1$，故 $a+b+c=1$；$p(2)=1$，故 $4(4a+2b+c)=1$。

联立解得 $a=1/4,b=-3/2,c=9/4$。

$$p(x)=x^2\left(\frac14x^2-\frac32x+\frac94\right)$$





8. 设 $p(x)=ax^4+bx^3+cx^2+dx+e$。

$$p(0)=0=e,\quad p'(x)=4ax^3+3bx^2+2cx+d,\quad p'(0)=d=0$$

所以 $p(x)=ax^4+bx^3+cx^2$。

$$p(1)=a+b+c=1,\quad p'(1)=4a+3b+2c=1,\quad p(2)=16a+8b+4c=1$$

$$a=\frac14,\ b=-\frac32,\ c=\frac94$$

$$p(x)=\frac14x^4-\frac32x^3+\frac94x^2$$



<!-- page: 30 -->

30
作业

计算机科学与工程学院
School of Computer Science & Engineering



No.1

$$\delta^2=(x_1+2x_2-1)^2+(x_1+x_2-0)^2+(x_1-x_2-1)^2$$

$$
\begin{aligned}
\frac{\partial\delta^2}{\partial x_1}&=2(x_1+2x_2-1)+2(x_1+x_2)+2(x_1-x_2-1)=6x_1+4x_2-4=0\\
\frac{\partial\delta^2}{\partial x_2}&=2(x_1+2x_2-1)\times2+2(x_1+x_2)+2(x_1-x_2-1)\times(-1)=4x_1+12x_2-2=0
\end{aligned}
$$

$$\Rightarrow\begin{cases}3x_1+2x_2=2\\2x_1+6x_2=1\end{cases}\Rightarrow\begin{cases}x_1=5/7=0.7143\\x_2=-1/14=-0.0714\end{cases}$$

Method 2：

$$\begin{pmatrix}1&1&1\\2&1&-1\end{pmatrix}\begin{pmatrix}1&2\\1&1\\1&-1\end{pmatrix}\begin{pmatrix}x_1\\x_2\end{pmatrix}=\begin{pmatrix}1&1&1\\2&1&-1\end{pmatrix}\begin{pmatrix}1\\0\\1\end{pmatrix}$$

$$\begin{pmatrix}3&2\\2&6\end{pmatrix}\begin{pmatrix}x_1\\x_2\end{pmatrix}=\begin{pmatrix}2\\1\end{pmatrix}$$

$$\begin{pmatrix}x_1\\x_2\end{pmatrix}=\begin{pmatrix}3&2\\2&6\end{pmatrix}^{-1}\begin{pmatrix}2\\1\end{pmatrix}=\begin{pmatrix}5/7\\-1/14\end{pmatrix}=\begin{pmatrix}0.7143\\-0.0714\end{pmatrix}$$



<!-- page: 31 -->

31
作业

计算机科学与工程学院
School of Computer Science & Engineering



9. 解：由题意得方程组

$$\begin{cases}
A_1+A_2=1\\
A_1x_1+A_2x_2=1/2\\
A_1x_1^2+A_2x_2^2=1/3\\
A_1x_1^3+A_2x_2^3=1/4
\end{cases}$$

区间为[0,1]，两节点关于中点1/2对称。设 $x_1=\frac12-t,\ x_2=\frac12+t,\ A_1=A_2=1/2$。

代入二次项条件：

$$\frac12(\tfrac12-t)^2+\frac12(\tfrac12+t)^2=\frac13\Rightarrow\frac14+t^2=\frac13,\quad t=\frac1{2\sqrt3}$$

于是 $x_1=\frac12-\frac1{2\sqrt3},x_2=\frac12+\frac1{2\sqrt3},A_1=A_2=\frac12$。

二点Gauss求积公式为：

$$\int_0^1f(x)\,dx\approx\frac12f\left(\frac12-\frac1{2\sqrt3}\right)+\frac12f\left(\frac12+\frac1{2\sqrt3}\right)$$





9. $n=2,\rho(x)=1$。

$$\begin{cases}\int_0^1(x-x_1)(x-x_2)\,dx=0\\\int_0^1x(x-x_1)(x-x_2)\,dx=0\end{cases}\Rightarrow\begin{cases}x_1+x_2=1\\x_1x_2=1/6\end{cases}$$

$$x_1=\frac12(1-\frac{\sqrt3}3),\qquad x_2=\frac12(1+\frac{\sqrt3}3)$$

$$A_1=\int_0^1\frac{x-x_2}{x_1-x_2}\,dx=\frac12,\qquad A_2=\int_0^1\frac{x-x_1}{x_2-x_1}\,dx=\frac12$$



<!-- page: 32 -->

32
作业

计算机科学与工程学院
School of Computer Science & Engineering



$$0.00005<2.00027-2<0.0005$$

可知值有4位有效位数。





精确值：

$$\int_0^\pi\sin x\,dx=-\cos x\big|_0^\pi=2=0.2\times10^1,\quad p=1$$

复化梯形求积误差：

$$e=|2-1.9742|=0.0258<\frac12\times10^{-1}$$

所以有2位有效数字。



<!-- page: 33 -->

33
作业

计算机科学与工程学院
School of Computer Science & Engineering



③全主元高斯消去法：

全矩阵绝对值最大元素为7（3×3）。交换第1、3列（对应变量次序调整）：

$$\begin{pmatrix}3&4&7\\2&3&5\\1&3&3\end{pmatrix}\to\begin{pmatrix}7&4&3\\5&3&2\\3&3&1\end{pmatrix}\begin{pmatrix}6\\5\\5\end{pmatrix}$$

主元 $a_{11}=7$，$m_{21}=5/7,m_{31}=3/7$：

$$\begin{pmatrix}7&4&3\\0&1/7&-1/7\\0&9/7&-2/7\end{pmatrix}\begin{pmatrix}6\\5/7\\17/7\end{pmatrix}$$

子矩阵绝对值最大元素为 $9/7$，交换第2、3行：

$$\begin{pmatrix}7&4&3\\0&9/7&-2/7\\0&1/7&-1/7\end{pmatrix}\begin{pmatrix}6\\17/7\\5/7\end{pmatrix}$$

$a_{22}=9/7,m_{32}=1/9$：

$$\begin{pmatrix}7&4&3\\0&9/7&-2/7\\0&0&-1/9\end{pmatrix}\begin{pmatrix}6\\17/7\\4/9\end{pmatrix}$$

此时列次序为 $x_3,x_2,x_1$。





③ 全主元高斯消去法：
全矩阵中主元为7，在第2行第3列。交换第1、2行，再交换第1、3列，得
$$
\begin{bmatrix}7&4&3\\5&3&2\\3&3&1\end{bmatrix}
\begin{bmatrix}x_3\\x_2\\x_1\end{bmatrix}
=\begin{bmatrix}6\\5\\5\end{bmatrix},
\quad
\begin{cases}7x_3+4x_2+3x_1=6\\5x_3+3x_2+2x_1=5\\3x_3+3x_2+x_1=5.\end{cases}
$$
用第1行消去其他行3元系（消去$x_3$的系数），得
$$\begin{cases}7x_3+4x_2+3x_1=6\\\frac17x_2-\frac17x_1=\frac57\\\frac97x_2-\frac27x_1=\frac{17}7\end{cases}$$
即
$$\begin{bmatrix}7&4&3\\0&1/7&-1/7\\0&9/7&-2/7\end{bmatrix}
\begin{bmatrix}x_3\\x_2\\x_1\end{bmatrix}=\begin{bmatrix}6\\5/7\\17/7\end{bmatrix}.$$
第二次主元为9/7，交换第2、3行，得
$$\begin{bmatrix}7&4&3\\0&9/7&-2/7\\0&1/7&-1/7\end{bmatrix}\begin{bmatrix}x_3\\x_2\\x_1\end{bmatrix}=\begin{bmatrix}6\\17/7\\5/7\end{bmatrix}$$
即
$$\begin{cases}7x_3+4x_2+3x_1=6\\\frac97x_2-\frac27x_1=\frac{17}7\\\frac17x_2-\frac17x_1=\frac57.\end{cases}$$
用第2行消去第3行2元系，得
$$\begin{cases}7x_3+4x_2+3x_1=6\\\frac97x_2-\frac27x_1=\frac{17}7\\-\frac19x_1=\frac49.\end{cases}$$
解得$x_1=-4,\ x_2=1,\ x_3=2$，即$X=[-4\quad1\quad2]^T$。



<!-- page: 34 -->

34

计算机科学与工程学院
School of Computer Science & Engineering


