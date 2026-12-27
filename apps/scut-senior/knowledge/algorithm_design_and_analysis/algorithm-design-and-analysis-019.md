---
source_id: algorithm-design-and-analysis-019
course_id: algorithm_design_and_analysis
title: 6-linear
original_file: "学科资料/算法设计与分析/PPT-英文版/6-linear.pdf"
document_role: note
year: 
locator_type: page
---

# 6-linear

<!-- page: 1 -->

Design and Analysis of Algorithms

Linear Programming

Si  Wu

School of CSE, SCUT

cswusi@scut.edu.cn

TA: 1684350406@qq.com

1

<!-- page: 2 -->

Topics

• An Example
• Standard Form
• Geometry
• Linear Algebra
• Simplex Algorithm

2

<!-- page: 3 -->

Linear Programming

Linear programming. Optimize a linear function subject to linear
inequalities.

𝑛
𝑐𝑗𝑥𝑗
𝑠. 𝑡. σ𝑗=1

max σ𝑗=1

𝑛
𝑎𝑖𝑗𝑥𝑗≥𝑏𝑖
1 ≤𝑖≤𝑚
𝑥𝑗≥0
1 ≤𝑗≤𝑛

Ranked among most important scientific advances of 20th century.

3

<!-- page: 4 -->

Linear Programming

Linear programming. Optimize a linear function subject to linear
inequalities.

Generalizes: AX=B, 2-person zero-sum games, shortest path, max
flow, assignment problem, …

4

<!-- page: 5 -->

Brewery Problem

Small brewery produces ale and beer.
• Production limited by scarce resources: corn, hops, barley malt.
• Recipes for ale and beer require different proportions of
resources.

How can brewer maximize profit?
• Devote all resources to ale: 34 barrels of ale -> $442
• Devote all resources to beer: 32 barrels of beer -> $736
• 7.5 barrels of ale, 29.5 barrels of beer -> $ 776
• 12 barrels of ale, 28 barrels of beer -> $800

5



| Beverage | Corn (pounds) | Hops (ounces) | Malt (pounds) | Profit ($) |
|---|---:|---:|---:|---:|
| Ale (barrel) | 5 | 4 | 35 | 13 |
| Beer (barrel) | 15 | 4 | 20 | 23 |
| constraint | 480 | 160 | 1190 | |



<!-- page: 6 -->

Brewery Problem

6



CORN：480 POUNDS；HOPS：160 OUNCES；BARLEY MALT：1,190 POUNDS。

三类原料均有箭头指向 ALE 和 BEER 两种产品，表示两种均使用这些原料。每桶用量和利润：

| 产品 | CORN（pounds） | HOPS（ounces） | MALT（pounds） | Profit |
|---|---:|---:|---:|---:|
| ALE | 5 | 4 | 35 | $13 |
| BEER | 15 | 4 | 20 | $23 |

两种产品分别通过利润箭头指向 MOST PROFITABLE PRODUCT MIX（利润最大的产品组合）。





$$
\begin{aligned}
\max\ &13A+23B &&\text{Profit}\\
\text{s.t.}\quad&5A+15B\leq480 &&\text{Corn}\\
&4A+4B\leq160 &&\text{Hops}\\
&35A+20B\leq1190 &&\text{Malt}\\
&A,B\geq0
\end{aligned}
$$
$A$ 表示 Ale，$B$ 表示 Beer。objective function（目标函数）：$13A+23B$；constraint（约束）：如 $4A+4B\leq160$；decision variable（决策变量）：如 $B$。



<!-- page: 7 -->

Standard Form

“Standard form” of a linear program.
•
Input: real numbers 𝑎𝑖𝑗, 𝑐𝑗, 𝑏𝑖.
•
Output: real numbers 𝑥𝑗.
•
𝑛= # decision variables, 𝑚= # constraints.
•
Maximize linear objective function subject to linear equalities.

𝑛
𝑐𝑗𝑥𝑗
𝑠. 𝑡. σ𝑗=1

max σ𝑗=1

𝑛
𝑎𝑖𝑗𝑥𝑗= 𝑏𝑖
1 ≤𝑖≤𝑚
𝑥𝑗≥0
1 ≤𝑗≤𝑛

7

<!-- page: 8 -->

Brewery Problem: Converting to
Standard Form
Original input.

Standard form？
• Add slack variable for each inequality.
• Now a 5-dimensional problem.

8



$$
\begin{aligned}
\max\ &13A+23B\\
\text{s.t.}\quad&5A+15B+S_C=480\\
&4A+4B+S_H=160\\
&35A+20B+S_M=1190\\
&A,B,S_C,S_H,S_M\geq0
\end{aligned}
$$



<!-- page: 9 -->

Basic and Non-basic Variables

Basic variables are selected arbitrarily with the restriction that
there will be as many basic variables as the equations. The
remaining variables are non-basic variables.

+
+
=

x
x
s

2
32

1
2
1

+
+
=

3
4
84

x
x
s

1
2
2

This system has two equations, we can select any two of the four
variables as basic variables. The remaining two variables are then
non-basic variables. A solution found by setting the two non-basic
variables equal to 0 and solving for the two basic variables is a
basic solution. If a basic solution has no negative values, it is a basic
feasible solution.

9

<!-- page: 10 -->

Equivalent Forms

Easy to convert variants to standard form.

max 𝑐𝑇𝑥
𝑠. 𝑡. 𝐴𝑥= 𝑏

𝑥≥0

• Less than to equality.
𝑥+ 2𝑦−3𝑧≤17
• Greater than to equality.
𝑥+ 2𝑦−3𝑧≥17
• Min to max.
min 𝑥+ 2𝑦−3𝑧
• Unrestricted to nonnegative.
𝑥 unrestricted

10

<!-- page: 11 -->

Equivalent Forms

Easy to convert variants to standard form.

max 𝑐𝑇𝑥
𝑠. 𝑡. 𝐴𝑥= 𝑏

𝑥≥0

• Less than to equality.
𝑥+ 2𝑦−3𝑧≤17 →𝑥+ 2𝑦−3𝑧+ 𝑠= 17, 𝑠≥0
• Greater than to equality.
𝑥+ 2𝑦−3𝑧≥17 →𝑥+ 2𝑦−3𝑧−𝑠= 17, 𝑠≥0
• Min to max.
min 𝑥+ 2𝑦−3𝑧→max −𝑥−2𝑦+ 3𝑧
• Unrestricted to nonnegative.
𝑥 unrestricted →𝑥= 𝑥+ −𝑥−, 𝑥+ ≥0, 𝑥−≥0

11

<!-- page: 12 -->

Brewery Problem: Feasible Region

12



横轴为 Ale（$A$），纵轴为 Beer（$B$）。三条资源约束线分别为：
- Hops：$4A+4B\leq160$；
- Malt：$35A+20B\leq1190$；
- Corn：$5A+15B\leq480$。

灰色区域为第一象限内满足三条约束的可行域。其边界顶点依序为 $(0,0)$、$(0,32)$、$(12,28)$、$(26,14)$、$(34,0)$，回到 $(0,0)$。绿色直线表示相应约束的等式边界；蓝点标记这些顶点。



<!-- page: 13 -->

Brewery Problem: Geometry

Brewery problem observation. Regardless of objective function
coefficients, an optimal solution occurs at a vertex.

13

横轴 Ale，纵轴 Beer。灰色多边形的蓝色顶点沿边界依序为 (0,0)、(0,32)、(12,28)、(26,14)、(34,0)，回到 (0,0)。图中 vertex（顶点）箭头指向 (26,14)。

<!-- page: 14 -->

Brewery Problem: Objective Function

14



在 Ale（横轴 $A$）与 Beer（纵轴 $B$）坐标系中，灰色可行域的顶点是 $(0,0),(0,32),(12,28),(26,14),(34,0)$。

三条平行绿色虚线（等利润线）：
- $13A+23B=\$442$：经过 $(34,0)$；
- $13A+23B=\$800$：经过 $(12,28)$；
- $13A+23B=\$1600$：在可行域之外。

箭头 Profit 指向右上方，表示利润值增加的方向。



<!-- page: 15 -->

Convexity

Convex set. If two points 𝑥 and 𝑦 are in the set, then so is 𝜆𝑥+

1 −𝜆𝑦 for 0 ≤𝜆≤1.

Vertex. A point 𝑥 in the set that can’t be written as a strict convex
combination of two distinct points in the set.

Observation. LP feasible region is a convex set.

15

左图 **convex（凸）**：一个灰色凸五边形，蓝点为 vertex（顶点），内部两个黑点 x、y 的连线完全位于多边形内部。右图 **not convex（非凸）**：上部凹入的灰色多边形，两个内部黑点的连线有一部分越出多边形，经过凹入区域。

<!-- page: 16 -->

Vertex

Intuition. A vertex in 𝑅𝑚is uniquely specified by 𝑚linearly
independent equations.

16



两条约束线：$4A+4B\leq160$ 和 $35A+20B\leq1190$。两条绿色等式直线相交于灰色可行域的顶点 $(26,14)$，交点由下列方程组确定：
$$
\begin{cases}
4A+4B=160\\
35A+20B=1190
\end{cases}
$$



<!-- page: 17 -->

Vertex

Theorem. If there exists an optimal solution to (P), then there
exists one that is a vertex.

max 𝑐𝑇𝑥
𝑠. 𝑡. 𝐴𝑥= 𝑏

𝑥≥0
Intuition. If the optimum is not a vertex, move in a non-
decreasing direction until you reach a boundary.

17

<!-- page: 18 -->

Vertex

Theorem. If there exists an optimal solution to (P), then there
exists one that is a vertex.

Pf.
Since there exists an optimal solution, there exists an optimal
solution 𝑥with a minimal number of non-zero components.

Suppose 𝑥is not a vertex, so that

𝑥= 𝜆𝑢+ 1 −𝜆𝑣，
for some 𝑢≠𝑣, 𝜆∈(0,1).

18

<!-- page: 19 -->

Vertex

Theorem. If there exists an optimal solution to (P), then there
exists one that is a vertex.

Since 𝑥is optimal, 𝑐𝑇𝑢≤𝑐𝑇𝑥and 𝑐𝑇𝑣≤𝑐𝑇𝑥.
But also 𝑐𝑇𝑥= 𝜆𝑐𝑇𝑢+ (1 −𝜆)𝑐𝑇𝑣so in fact 𝑐𝑇𝑢= 𝑐𝑇𝑣= 𝑐𝑇𝑥.
Now consider the line defined by

𝑥(𝜖) = 𝑥+ 𝜖𝑢−𝑣
Then
• 𝐴𝑥= 𝐴𝑢= 𝐴𝑣= 𝑏so 𝐴𝑥𝜖= 𝑏for all 𝜖,
• 𝑐𝑇𝑥𝜖= 𝑐𝑇𝑥for all 𝜖,
• If 𝑥𝑖= 0 then 𝑢𝑖= 𝑣𝑖= 0, which implies 𝑥𝜖𝑖= 0 for all 𝜖,
• If 𝑥𝑖> 0 then 𝑥0 𝑖> 0, and 𝑥𝜖𝑖is continuous in 𝜖.

19

<!-- page: 20 -->

Vertex

Theorem. If there exists an optimal solution to (P), then there
exists one that is a vertex.

So we can increase 𝜖from zero, in a positive or a negative
direction as appropriate, until at least one extra component of
𝑥(𝜖) becomes zero.

This gives an optimal solution 𝑥(𝜖) with fewer non-zero
components than 𝑥.

So 𝑥must be a vertex.

20

<!-- page: 21 -->

Basic Feasible Solution: Example

Basic feasible solutions.

21



$$
\begin{aligned}
\max\ &13A+23B\\
\text{s.t.}\quad&5A+15B+S_C=480\\
&4A+4B+S_H=160\\
&35A+20B+S_M=1190\\
&A,B,S_C,S_H,S_M\geq0
\end{aligned}
$$

横轴 Ale，纵轴 Beer，灰色多边形可行域。图中标注的基（Basis）与解：

| 坐标 $(A,B)$ | 基变量集合 | 可行性 |
|---|---|---|
| $(0,0)$ | $\{S_H,S_M,S_C\}$ | 可行 |
| $(0,32)$ | $\{B,S_H,S_M\}$ | 可行 |
| $(12,28)$ | $\{A,B,S_M\}$ | 可行 |
| $(26,14)$ | $\{A,B,S_C\}$ | 可行 |
| $(34,0)$ | $\{A,S_H,S_C\}$ | 可行 |
| $(19.41,25.53)$ | $\{A,B,S_H\}$ | Infeasible（不可行，在灰色区域外） |



<!-- page: 22 -->

Simplex Algorithm: Intuition

Simplex algorithm. Move from BFS (Basic Feasible Solution) to
adjacent BFS, without decreasing objective function (replace one
basic variable with another).

Greedy property. BFS optimal iff no adjacent BFS is better.

22

![image](../_visuals/0fe8356432e63ea47210067b21a1cfda13eba956b979662b2f85f42a625ce9ef.png)

图示多面体边界由多个多边形面及其棱构成，若干顶点以蓝色圆点标出。红色 edge（棱）箭头沿下部两个相邻蓝色顶点之间的棱由下指向上。



<!-- page: 23 -->

Simplex Algorithm: Initialization

23



$$
\begin{aligned}
&\max Z\text{ subject to}\\
&13A+23B-Z=0\\
&5A+15B+S_C=480\\
&4A+4B+S_H=160\\
&35A+20B+S_M=1190\\
&A,B,S_C,S_H,S_M\geq0
\end{aligned}
$$
Basis $=\{S_C,S_H,S_M\}$：$A=B=0$，$Z=0$，$S_C=480$，$S_H=160$，$S_M=1190$。



<!-- page: 24 -->

Simplex Algorithm: Pivot 1

24



$$
\begin{aligned}
&\max Z\text{ subject to}\\
&13A+23B-Z=0\\
&5A+15B+S_C=480\\
&4A+4B+S_H=160\\
&35A+20B+S_M=1190\\
&A,B,S_C,S_H,S_M\geq0
\end{aligned}
$$
Basis $=\{S_C,S_H,S_M\}$：$A=B=0$，$Z=0$，$S_C=480$，$S_H=160$，$S_M=1190$。

图中突出显示第一条资源约束中的 $15B$。

Substitute:
$$B=\frac1{15}(480-5A-S_C).$$

代入后：

$$
\begin{aligned}
&\max Z\text{ subject to}\\
&\frac{16}{3}A-\frac{23}{15}S_C-Z=-736\\
&\frac13 A+B+\frac1{15}S_C=32\\
&\frac83 A-\frac4{15}S_C+S_H=32\\
&\frac{85}{3}A-\frac43 S_C+S_M=550\\
&A,B,S_C,S_H,S_M\geq0
\end{aligned}
$$
Basis $=\{B,S_H,S_M\}$：$A=S_C=0$，$Z=736$，$B=32$，$S_H=32$，$S_M=550$。



<!-- page: 25 -->

Simplex Algorithm: Pivot 1

Q. Why pivot on column 2 (or 1)?
A. Each unit increase in B increases objective value by $23.

Q. Why pivot on row 2.
A. Preserves feasibility by ensuring RHS (Right Hand Side) ≥0.
(min ratio rule: min{480/15, 160/4, 1190/20})

25



$$
\begin{aligned}
&\max Z\text{ subject to}\\
&13A+23B-Z=0\\
&5A+15B+S_C=480\\
&4A+4B+S_H=160\\
&35A+20B+S_M=1190\\
&A,B,S_C,S_H,S_M\geq0
\end{aligned}
$$
Basis $=\{S_C,S_H,S_M\}$：$A=B=0$，$Z=0$，$S_C=480$，$S_H=160$，$S_M=1190$。

图中突出显示第一条资源约束的 $15B$。



<!-- page: 26 -->

Simplex Algorithm: Pivot 2

26



$$
\begin{aligned}
&\max Z\text{ subject to}\\
&\frac{16}{3}A-\frac{23}{15}S_C-Z=-736\\
&\frac13 A+B+\frac1{15}S_C=32\\
&\frac83 A-\frac4{15}S_C+S_H=32\\
&\frac{85}{3}A-\frac43 S_C+S_M=550\\
&A,B,S_C,S_H,S_M\geq0
\end{aligned}
$$
Basis $=\{B,S_H,S_M\}$：$A=S_C=0$，$Z=736$，$B=32$，$S_H=32$，$S_M=550$。

图中突出显示含 $S_H$ 约束式中的 $\frac{8}{3}A$。

Substitute:
$$
A=\frac38\left(32+\frac4{15}S_C-S_H\right).
$$

代入后：

$$
\begin{aligned}
&\max Z\text{ subject to}\\
&-S_C-2S_H-Z=-800\\
&B+\frac1{10}S_C+\frac18 S_H=28\\
&A-\frac1{10}S_C+\frac38 S_H=12\\
&-\frac{25}{6}S_C-\frac{85}{8}S_H+S_M=110\\
&A,B,S_C,S_H,S_M\geq0
\end{aligned}
$$
Basis $=\{A,B,S_M\}$：$S_C=S_H=0$，$Z=800$，$B=28$，$A=12$，$S_M=110$。



<!-- page: 27 -->

Simplex Algorithm: Optimality

Q. When to stop pivoting?
A. When all coefficients in top row are non-positive.

Q. Why is the resulting solution optimal?
A. Any feasible solution satisfies systems of equations in tableau.
• In particular: 𝑍= 800 −𝑆𝐶−2𝑆𝐻, 𝑆𝐶≥0, 𝑆𝐻≥0.
• Thus, optimal objective value 𝑍∗≤800.
• Current BFS has value 800 -> optimal.

27



$$
\begin{aligned}
&\max Z\text{ subject to}\\
&-S_C-2S_H-Z=-800\\
&B+\frac1{10}S_C+\frac18 S_H=28\\
&A-\frac1{10}S_C+\frac38 S_H=12\\
&-\frac{25}{6}S_C-\frac{85}{8}S_H+S_M=110\\
&A,B,S_C,S_H,S_M\geq0
\end{aligned}
$$
Basis $=\{A,B,S_M\}$：$S_C=S_H=0$，$Z=800$，$B=28$，$A=12$，$S_M=110$。



<!-- page: 28 -->

Variant Tableau

The constraints are a linear system including 𝑚equations
and 𝑛variables. 𝑚of the variables can be evaluated in terms
of the other 𝑛−𝑚variables

𝑥1 = 𝑏1 −𝑎1,𝑚+1𝑥𝑚+1 −⋯−𝑎1,𝑛𝑥𝑛
𝑥2 = 𝑏2 −𝑎2,𝑚+1𝑥𝑚+1 −⋯−𝑎2,𝑛𝑥𝑛

……
𝑥𝑚= 𝑏𝑚−𝑎𝑚,𝑚+1𝑥𝑚+1 −⋯−𝑎𝑚,𝑛𝑥𝑛
Objective function 𝑧= σ𝑗=1

𝑛
𝑐𝑗𝑥𝑗
= σ𝑖=1

𝑚𝑐𝑖𝑎𝑖𝑗)𝑥𝑗.
Let 𝑧0 = σ𝑖=1

𝑚𝑐𝑖𝑏𝑖+ σ𝑗=𝑚+1

𝑛
(𝑐𝑗−σ𝑖=1

𝑚𝑐𝑖𝑏𝑖, 𝜎𝑗= 𝑐𝑗−σ𝑖=1

𝑚𝑐𝑖𝑎𝑖𝑗, and we have

𝑛

𝑧= 𝑧0 +
෍

𝜎𝑗𝑥𝑗

𝑗=𝑚+1

indicator
28

<!-- page: 29 -->

Variant Tableau

29



一般形式的单纯形表：

| $c_j$（目标系数） |  | $c_1$ | $c_2$ | $\cdots$ | $c_m$ | $c_{m+1}$ | $\cdots$ | $c_n$ |  |  |
|---|---|---:|---:|---:|---:|---|---|---|---|---|
| $C_B$ | $X_B$ | $x_1$ | $x_2$ | $\cdots$ | $x_m$ | $x_{m+1}$ | $\cdots$ | $x_n$ | $b$ | $\theta$ |
| $c_1$ | $x_1$ | 1 | 0 | $\cdots$ | 0 | $a'_{1,m+1}$ | $\cdots$ | $a'_{1n}$ | $b'_1$ | |
| $c_2$ | $x_2$ | 0 | 1 | $\cdots$ | 0 | $a'_{2,m+1}$ | $\cdots$ | $a'_{2n}$ | $b'_2$ | |
| $\vdots$ | $\vdots$ | $\cdots$ | | | | $\cdots$ | | | $\vdots$ | |
| $c_m$ | $x_m$ | 0 | 0 | $\cdots$ | 1 | $a'_{m,m+1}$ | $\cdots$ | $a'_{mn}$ | $b'_m$ | |
| | $\sigma_j$ | 0 | 0 | $\cdots$ | 0 | $\displaystyle c_{m+1}-\sum_{i=1}^m c_i a'_{i,m+1}$ | | | | |



<!-- page: 30 -->

Variant Tableau

To solve a linear programming problem, use the following steps:

1.
Convert each inequality in the set of constraints to an equation by adding
slack variables.
2.
Create the initial simplex tableau.
3.
Select the pivot column (The column with the “most positive value” element in
the last row).
4.
Select the pivot row (The row with the smallest non-negative result when the
last element in the row is divided by the corresponding in the pivot column).
5.
Use elementary row operations calculate new values for the pivot row so that
the pivot is 1.
6.
Use elementary row operations to make all numbers in the pivot column
equal to 0 except for the pivot.
7.
If all entries in the bottom row are non-positive, this the final tableau. If not,
go back to Step 3.

30

<!-- page: 31 -->

Variant Tableau: An Example

31



原问题：
$$
\begin{aligned}
\max\ z&=2x_1+3x_2\\
\text{s.t.}&\quad
\begin{cases}
2x_1+x_2\leq4\\
x_1+2x_2\leq5\\
x_1,x_2\geq0
\end{cases}
\end{aligned}
$$

转换后：
$$
\begin{aligned}
\max\ z&=2x_1+3x_2\\
\text{s.t.}&\quad
\begin{cases}
2x_1+x_2+x_3=4\\
x_1+2x_2+x_4=5\\
x_1,x_2,x_3,x_4\geq0
\end{cases}
\end{aligned}
$$



<!-- page: 32 -->

Variant Tableau: An Example

Pivot column. The column of the tableau representing the variable
to be entered into the solution mix.

Pivot row. The row of the tableau representing the variable to be
replaced in the solution mix.

Basic variable. Variables in the solution mix.

Initial tableau
Pivot column

Min ratio

rule

Pivot row

32



画初始单纯形表：

目标函数系数行：$c_j=(2,3,0,0)$。

| $C_B$ | $X_B$ | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $b$ | $\theta$ |
|---:|---|---:|---:|---:|---:|---:|---:|
| 0 | $x_3$ | 2 | 1 | 1 | 0 | 4 | 4/1 |
| 0 | $x_4$ | 1 | 2 | 0 | 1 | 5 | 5/2 |
|  | $\sigma_j$ | 2 | **3** | 0 | 0 |  |  |

标记的进基列为 $x_2$ 列，出基行为 $x_4$ 行；主元为两者交叉处的 2（图中用红框标示）。

极小正比准则：$5/2<4/1$，所以 $x_4$ 出基；$x_2$ 为进基变量。



<!-- page: 33 -->

Variant Tableau: An Example

•
Since the entry 3 is the most positive entry in the last row of the
tableau, the second column in the tableau is the pivot column.
•
Divide each positive number of the pivot column into the
corresponding entry in the column of constants. The ratio 5/2 is less
then the ratio 4/1, so row 2 is the pivot row.
33



目标函数系数行：$c_j=(2,3,0,0)$。

| $C_B$ | $X_B$ | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $b$ | $\theta$ |
|---:|---|---:|---:|---:|---:|---:|---:|
| 0 | $x_3$ | 2 | 1 | 1 | 0 | 4 | 4/1 |
| 0 | $x_4$ | 1 | 2 | 0 | 1 | 5 | 5/2 |
|  | $\sigma_j$ | 2 | **3** | 0 | 0 |  |  |

标记的进基列为 $x_2$ 列，出基行为 $x_4$ 行；主元为两者交叉处的 2（图中用红框标示）。



<!-- page: 34 -->

Variant Tableau: An Example

•
Since the entry 1/2 is the most positive entry in the last row of the
tableau, the first column in the tableau is the pivot column.
•
Divide each positive number of the pivot column into the
corresponding entry in the column of constants. The ratio 3/2 is less
then the ratio 5/2, so row 1 is the pivot row.
34



目标函数系数行：$c_j=(2,3,0,0)$。

| $C_B$ | $X_B$ | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $b$ | $\theta$ |
|---:|---|---:|---:|---:|---:|---:|---:|
| 0 | $x_3$ | 3/2 | 0 | 1 | -1/2 | 3/2 | 1 |
| 3 | $x_2$ | 1/2 | 1 | 0 | 1/2 | 5/2 | 5 |
| | $\sigma_j$ | **1/2** | 0 | 0 | -3/2 | | |

红框标记 $x_1$ 进基列、$x_3$ 出基行，交叉处主元为 $3/2$；蓝色标出检验数 $\sigma_1=1/2$。



<!-- page: 35 -->

Variant Tableau: An Example

•
The last row of the tableau contains no positive numbers, so an
optimal solution has been reached.

35



目标函数系数行：$c_j=(2,3,0,0)$。

| $C_B$ | $X_B$ | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $b$ | $\theta$ |
|---:|---|---:|---:|---:|---:|---:|---|
| 2 | $x_1$ | 1 | 0 | 2/3 | -1/3 | 1 | |
| 3 | $x_2$ | 0 | 1 | -1/3 | 2/3 | 2 | |
| | $\sigma_j$ | 0 | 0 | -1/3 | -4/3 | | |



<!-- page: 36 -->

Matrix Form

36



**Initial simplex tableau**

$$
\begin{aligned}
c_B^T x_B+c_N^T x_N&=Z\\
A_B x_B+A_N x_N&=b\\
x_B,\ x_N&\geq0
\end{aligned}
$$

**Simplex tableau corresponding to basis $B$.**

$$
\begin{aligned}
(c_N^T-c_B^T A_B^{-1}A_N)x_N
&=Z-c_B^T A_B^{-1}b\\
I x_B+A_B^{-1}A_N x_N&=A_B^{-1}b\\
x_B,\ x_N&\geq0
\end{aligned}
$$

第一式的操作注释：subtract $c_B^T A_B^{-1}$ times constraints。第二式的操作注释：multiply by $A_B^{-1}$。

- basic feasible solution（基本可行解）：$x_B=A_B^{-1}b\geq0,\quad x_N=0$。
- optimal basis（最优基）：$c_N^T-c_B^T A_B^{-1}A_N\leq0$。



<!-- page: 37 -->

Matrix Form

Standard form:

max 𝑍= 𝐶𝑇𝑋

𝑠. 𝑡. 𝐴𝑋= 𝑏

𝑋≥0

Let 𝐴= [𝐴𝐵, 𝐴𝑁], 𝑋= 𝑋𝐵

𝑋𝑁, 𝐶= 𝐶𝐵

𝐶𝑁, we have

𝐴𝐵𝑋𝐵+ 𝐴𝑁𝑋𝑁= 𝑏
→𝑋𝐵= 𝐴𝐵

−1𝐴𝑁𝑋𝑁
For the basis 𝐵,

−1𝑏−𝐴𝐵

𝑇
𝑋𝐵
𝑋𝑁= 𝐶𝐵

𝑇𝑋𝑁
= 𝐶𝐵

𝑇, 𝐶𝑁

𝑇𝑋𝐵+ 𝐶𝑁

𝑍= 𝐶𝑇𝑋= 𝐶𝐵

𝑇𝑋𝑁
= 𝐶𝐵

𝑇(𝐴𝐵

−1𝑏−𝐴𝐵

−1𝐴𝑁𝑋𝑁) + 𝐶𝑁

𝑇𝐴𝐵

−1𝑏+ (𝐶𝑁

𝑇−𝐶𝐵

𝑇𝐴𝐵

−1𝐴𝑁)𝑋𝑁

37

<!-- page: 38 -->

Matrix Form: Variant Tableau

𝑻
𝑪𝑵

𝑻

𝑪𝑩

𝑻
𝑿𝑵

𝑻

𝑿𝑩

−𝟏𝑨𝑵
𝑨𝑩

−𝟏𝒃

𝑪𝑩𝑿𝑩
𝑰
𝑨𝑩

𝑻−𝑪𝑩

𝑻𝑨𝑩

−𝟏𝑨𝑵

Indicator
0
𝑪𝑵

38
