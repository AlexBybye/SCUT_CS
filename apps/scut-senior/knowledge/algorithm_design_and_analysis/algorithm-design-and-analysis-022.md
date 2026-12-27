---
source_id: algorithm-design-and-analysis-022
course_id: algorithm_design_and_analysis
title: 7-dynamic
original_file: "学科资料/算法设计与分析/PPT-英文版/7-dynamic-2.pdf"
document_role: note
year: 
locator_type: page
---

# 7-dynamic

<!-- page: 1 -->

Design and Analysis of Algorithms

Dynamic Programming

Si  Wu

School of CSE, SCUT

cswusi@scut.edu.cn

TA: 1684350406@qq.com

1

<!-- page: 2 -->

Topics

• RNA Secondary Structure
• Bellman-Ford Algorithm
• Sequence Alignment

2

<!-- page: 3 -->

RNA Secondary Structure

RNA. String 𝐵= 𝑏1𝑏2 … 𝑏𝑛over alphabet {A, C, G, U}.

Secondary structure. RNA is single-stranded so it tends to loop
back and form base pairs with itself. This structure is essential for
understanding behavior of molecule.

3

![image](../_visuals/7aa28131eac16e3f8435b9d1de6a618c9a0e587f20eb63f568c224ced081589a.png)

RNA secondary structure for GUCGAUUGAGCGAAUGUAACAACGUGGCUACGGCGAGA

图中指出 base（碱基）及 base pair（碱基对）。



<!-- page: 4 -->

RNA Secondary Structure

Secondary structure. A set of pairs 𝑆= {(𝑏𝑖, 𝑏𝑗)} that satisfy:
• Each pair in 𝑆is a Watson-Crick complement: A-U, U-A, C-G, or
G-C.
• The ends of each pair are separated by at least 4 intervening
bases. If (𝑏𝑖, 𝑏𝑗) ∈𝑆, then 𝑖< 𝑗−4.
• If (𝑏𝑖, 𝑏𝑗) and (𝑏𝑘, 𝑏𝑙) are two pairs in 𝑆, then we cannot have
𝑖< 𝑘< 𝑗< 𝑙.

Free energy. Usual hypothesis is that an RNA molecule will form
the secondary structure with the minimum total free energy.
(approximate by the number of base pairs)

Goal. Given an RNA molecule 𝐵= 𝑏1𝑏2 … 𝑏𝑛, find a secondary
structure 𝑆that maximizes the number of base pairs.
4

<!-- page: 5 -->

RNA Secondary Structure

Examples.

5



base pair in secondary structure（RNA 二级结构中的碱基对，以序列的 1-based 位置表示配对）

| 图 | 序列（从左到右） | 图示配对 | 说明 |
|---|---|---|---|
| 左 | A U G U G G C C A U | (1,10), (2,9), (3,8) | OK；三条黑色嵌套弧 |
| 中 | A U G G G G C A U | (1,9), (2,8), (3,7) | sharp turn (≤4 intervening bases)；最内层 (3,7) 为红弧 |
| 右 | A G U U G G C C A U | (1,10), (2,8), (3,9) | crossing；(2,8)、(3,9) 为红色交叉弧 |

上方的折线/虚线图表示相同的碱基序列与配对。



<!-- page: 6 -->

RNA Secondary Structure:
Sub-problems
First attempt. 𝑂𝑃𝑇𝑗= maximum number of base pairs in a
secondary of the substring 𝑏1𝑏2 … 𝑏𝑗.

Goal. 𝑂𝑃𝑇𝑛

Choice. Match bases 𝑏𝑡and 𝑏𝑛.

6

<!-- page: 7 -->

RNA Secondary Structure:
Sub-problems
First attempt. 𝑂𝑃𝑇𝑗= maximum number of base pairs in a
secondary of the substring 𝑏1𝑏2 … 𝑏𝑗.

Goal. 𝑂𝑃𝑇𝑛

Choice. Match bases 𝑏𝑡and 𝑏𝑛.

Difficulty. Results in two sub-problems.
• Find secondary structure in 𝑏1𝑏2 … 𝑏𝑡−1. (𝑂𝑃𝑇𝑡−1 )
• Find secondary structure in 𝑏𝑡+1𝑏2 … 𝑏𝑛−1.  (need more sub-
problems)
7

<!-- page: 8 -->

Dynamic Programming Over Intervals

Notation. 𝑂𝑃𝑇𝑖, 𝑗= maximum number of base pairs in a
secondary of the substring 𝑏𝑖𝑏𝑖+1 … 𝑏𝑗.

Case 1. If 𝑖≥𝑗−4.
• 𝑂𝑃𝑇𝑖, 𝑗= 0 by no-sharp turns condition.

Case 2. Bases 𝑏𝑗is not involved in a pair.
• 𝑂𝑃𝑇𝑖, 𝑗= 𝑂𝑃𝑇(𝑖, 𝑗−1).

Case 3. Bases 𝑏𝑗pairs with 𝑏𝑡for some 𝑖≤𝑡< 𝑗−4.
• Non-crossing constraint decouples resulting sub-problems.
• 𝑂𝑃𝑇𝑖, 𝑗= 1 + max
𝑡{𝑂𝑃𝑇𝑖, 𝑡−1 + 𝑂𝑃𝑇(𝑡+ 1, 𝑗−1)} .

(take max over 𝑡such that 𝑖≤𝑡< 𝑗−4 , 𝑏𝑡and 𝑏𝑗are Watson-
Crick complements)

8

<!-- page: 9 -->

Bottom-Up Dynamic Programming
Over Intervals

Q. In which order to solve the sub-problems?
A. Do shortest intervals first.

RNA-Secondary-Structure (𝑛, 𝑏1, 𝑏2, … , 𝑏𝑛)
--------------------------------------------------------
For 𝑘= 5 To 𝑛−1

For 𝑖= 1 To 𝑛−𝑘

𝑗←𝑖+ 𝑘.
For each 𝑏𝑡(𝑖≤𝑡< 𝑗−4) paired with 𝑏𝑗

𝑇= 1 + 𝑀𝑖, 𝑡−1 + 𝑀𝑡+ 1, 𝑗−1 .
𝑀[𝑖, 𝑗] ←max{𝑀𝑖, 𝑗−1 , 𝑇}.
Return 𝑀[1, 𝑛].

9

<!-- page: 10 -->

RNA Secondary Structure: An Example

RNA sequence. A  C  C G  G U  A  G  U

1    2    3    4    5    6    7   8     9

RNA-Secondary-Structure (𝑛, 𝑏1, 𝑏2, … , 𝑏𝑛)
--------------------------------------------------------
For 𝑘= 5 To 𝑛−1

For 𝑖= 1 To 𝑛−𝑘

𝑗←𝑖+ 𝑘.
For each 𝑏𝑡(𝑖≤𝑡< 𝑗−4) paired with 𝑏𝑗

𝑇= 1 + 𝑀𝑖, 𝑡−1 + 𝑀𝑡+ 1, 𝑗−1 .
𝑀[𝑖, 𝑗] ←max{𝑀𝑖, 𝑗−1 , 𝑇}.
Return 𝑀[1, 𝑛].

10



Initial values

| $i\backslash j$ | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|
| 4 | 0 | 0 | 0 | — |
| 3 | 0 | 0 | — | — |
| 2 | 0 | — | — | — |
| 1 | — | — | — | — |

“—”表示原图空白。



<!-- page: 11 -->

1    2    3    4    5    6    7   8     9
𝑖≤𝑡< 𝑗−4
RNA Secondary Structure: An Example

RNA sequence. A  C  C G  G U  A  G  U

11



“—”表示原图空白。

**Initial values**

| $i\backslash j$ | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|
| 4 | 0 | 0 | 0 | — |
| 3 | 0 | 0 | — | — |
| 2 | 0 | — | — | — |
| 1 | — | — | — | — |

**Filling in the values for $k=5$**

| $i\backslash j$ | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|
| 4 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 1 | — |
| 2 | 0 | 0 | — | — |
| 1 | 1 | — | — | — |

**Filling in the values for $k=6$**

| $i\backslash j$ | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|
| 4 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 1 | 1 |
| 2 | 0 | 0 | 1 | — |
| 1 | 1 | 1 | — | — |

**Filling in the values for $k=7$**

| $i\backslash j$ | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|
| 4 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 1 | 1 |
| 2 | 0 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | — |

**Filling in the values for $k=8$**

| $i\backslash j$ | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|
| 4 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 1 | 1 |
| 2 | 0 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 2 |



<!-- page: 12 -->

Shortest Paths

Shortest-path problem. Given a digraph 𝐺= (𝑉, 𝐸), with arbitrary
edge weights or cost 𝑐𝑣𝑤, find cheapest path from node 𝑠to node
𝑡.

12



有向加权图：source s = 0，destination t = 6。

| 边 | 权重 |
|---|---:|
| $0\to1$ | 5 |
| $0\to7$ | 8 |
| $0\to4$ | 9 |
| $1\to3$ | -3 |
| $1\to7$ | 4 |
| $1\to2$ | 12 |
| $7\to2$ | 7 |
| $7\to5$ | -1 |
| $4\to7$ | 5 |
| $4\to5$ | -3 |
| $4\to6$ | 10 |
| $5\to2$ | 1 |
| $5\to6$ | 13 |
| $2\to3$ | -5 |
| $2\to6$ | 11 |
| $3\to6$ | 9 |

粗黑箭头为路径 $0\to4\to5\to2\to6$。

cost of path = $9-3+1+11=18$



<!-- page: 13 -->

Shortest Paths: Failed Attempts

Dijkstra. May not produce shortest paths when edge weights are
negatives.

Reweighting. Adding a constant to every edge weight does not
necessarily make Dijkstra’s algorithm produce shortest paths.

13

<!-- page: 14 -->

Negative Cycles

Def. A negative cycle is a directed cycle such that sum of its edge
weight is negative.

14



六个未标名顶点按图中位置记作 $a,b,c$（上排从左至右），$d,e,f$（下排从左至右）。粗黑箭头及权重：$a\to b:5,\ b\to f:-3,\ f\to e:-4,\ e\to d:4,\ d\to a:-3$。淡灰箭头无权重标注：$b\to d,\ e\to b,\ c\to b,\ c\to f$。

a negative cycle $W$: $c(W)=\sum_{e\in W}c_e<0$。



<!-- page: 15 -->

Shortest Paths and Negative Cycles

Lemma 1. If some path from 𝑣to 𝑡contains a negative cycle, then
there does not exist a cheapest path from 𝑣to 𝑡.

15

<!-- page: 16 -->

Shortest Paths and Negative Cycles

Lemma 1. If some path from 𝑣to 𝑡contains a negative cycle, then
there does not exist a cheapest path from 𝑣to 𝑡.

Pf.
If there exists such a cycle 𝑊, then can build a 𝑣→𝑡path of
arbitrarily negative weight by detouring around cycle as many
times as desired.

16

<!-- page: 17 -->

Shortest Paths and Negative Cycles

Lemma 2. If G has no negative cycles, then there exists a cheapest
path from 𝑣to 𝑡that is simple (i.e. does not repeat nodes), and
hence has at most ≤𝑛−1 edges.

Pf.
• Consider a cheapest 𝑣→𝑡path 𝑃that uses the fewest edges.
• If 𝑃contains a cycle 𝑊, can remove portion of 𝑃corresponding
to 𝑊without increasing the cost.

17

<!-- page: 18 -->

Shortest Paths and Negative-Cycles
Problems
Single-destination shortest-paths problem. Given a digraph G =
(𝑉, 𝐸) with edge weights 𝑐𝑣𝑤, and no negative cycles and a
distinguished note 𝑡, find cheapest 𝑣→𝑡path for each node 𝑣.

Negative-cycle problem. Given a digraph G = (𝑉, 𝐸) with edge
weights 𝑐𝑣𝑤, find a negative cycle (if one exists).

18



图左 **shortest-paths tree**：六个节点按位置记为 $a,b,c$（上排），$d,e,t$（下排；仅 $t$ 为原图标号）。粗黑箭头及权重：$a\to b:1,\ d\to a:4,\ e\to b:2,\ b\to t:-3,\ c\to t:5$；淡灰箭头（权重未标）：$c\to b,\ b\to d,\ e\to d,\ t\to e$。

图右 **negative cycle**：六个未标名顶点按图中位置记作 $a,b,c$（上排从左至右），$d,e,f$（下排从左至右）。粗黑箭头及权重：$a\to b:5,\ b\to f:-3,\ f\to e:-4,\ e\to d:4,\ d\to a:-3$。淡灰箭头无权重标注：$b\to d,\ e\to b,\ c\to b,\ c\to f$。



<!-- page: 19 -->

Shortest Paths: Dynamic Programming

Def. 𝑂𝑃𝑇𝑖, 𝑣= cost of shortest 𝑣→𝑡path that uses ≤𝑖edges.

• Case 1: Cheapest 𝑣→𝑡path uses ≤𝑖−1 edges.
‒ 𝑂𝑃𝑇𝑖, 𝑣= 𝑂𝑃𝑇(𝑖−1, 𝑣).

• Case 2: Cheapest 𝑣→𝑡path uses exactly 𝑖edges.
‒ If (𝑣, 𝑤) is the first edge, then 𝑂𝑃𝑇uses (𝑣, 𝑤), and then

selects best 𝑤→𝑡path using ≤𝑖−1 edges.

∞
𝑖𝑓𝑖= 0
min 𝑂𝑃𝑇𝑖−1, 𝑣, min

𝑂𝑃𝑇𝑖, 𝑣= ቐ

𝑣,𝑤∈𝐸𝑂𝑃𝑇𝑖−1, 𝑤+ 𝑐𝑣𝑤
𝑜𝑡ℎ𝑒𝑟𝑤𝑖𝑠𝑒

Observation. If no negative cycles, 𝑂𝑃𝑇𝑛−1, 𝑣= cost of
cheapest 𝑣→𝑡path.

19

<!-- page: 20 -->

Shortest Paths: Implementation

Shortest-Paths (𝑉, 𝐸, 𝑐, 𝑡)
-------------------------------------------------------------------
For each node 𝑣∈𝑉

𝑀[0, 𝑣] ←∞.

𝑀[0, 𝑡] ←0.
For 𝑖= 0 To 𝑛−1

For each node 𝑣∈𝑉

𝑀𝑖, 𝑣←𝑀[𝑖−1, 𝑣].
For each edge (𝑣, 𝑤) ∈𝐸

𝑀𝑖, 𝑣←min{𝑀𝑖, 𝑣, 𝑀𝑖−1, 𝑤+ 𝑐𝑣𝑤}.

20

<!-- page: 21 -->

Shortest Paths: An Example

Ex. Considering the following directed graph, find a
shortest path from each node to 𝑡.

Shortest-Paths (𝑉, 𝐸, 𝑐, 𝑡)
------------------------------------------
For each node 𝑣∈𝑉

𝑀[0, 𝑣] ←∞.
𝑀[0, 𝑡] ←0.
For 𝑖= 0 To 𝑛−1

For each node 𝑣∈𝑉

𝑀𝑖, 𝑣←𝑀[𝑖−1, 𝑣].
For each edge (𝑣, 𝑤) ∈𝐸

𝑀𝑖, 𝑣←min{𝑀𝑖, 𝑣, 𝑀𝑖−1, 𝑤+ 𝑐𝑣𝑤}.
21



顶点：$a,b,c,d,e,t$。

| 有向边 | 权重 |
|---|---:|
| $a\to b$ | -4 |
| $a\to t$ | -3 |
| $d\to a$ | 6 |
| $b\to d$ | -1 |
| $b\to e$ | -2 |
| $c\to b$ | 8 |
| $e\to c$ | -3 |
| $d\to t$ | 4 |
| $e\to t$ | 2 |
| $c\to t$ | 3 |



<!-- page: 22 -->

Shortest Paths: An Example

Ex. Considering the following directed graph, find a
shortest path from each node to 𝑡.

Each row corresponds to the shortest path
from a node to 𝑡, as we allow the path to
use an increasing number of edges
22



顶点：$a,b,c,d,e,t$。

| 有向边 | 权重 |
|---|---:|
| $a\to b$ | -4 |
| $a\to t$ | -3 |
| $d\to a$ | 6 |
| $b\to d$ | -1 |
| $b\to e$ | -2 |
| $c\to b$ | 8 |
| $e\to c$ | -3 |
| $d\to t$ | 4 |
| $e\to t$ | 2 |
| $c\to t$ | 3 |





| 顶点/迭代 | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| $t$ | 0 | 0 | 0 | 0 | 0 | 0 |
| $a$ | $\infty$ | −3 | −3 | −4 | −6 | −6 |
| $b$ | $\infty$ | $\infty$ | 0 | −2 | −2 | −2 |
| $c$ | $\infty$ | 3 | 3 | 3 | 3 | 3 |
| $d$ | $\infty$ | 4 | 3 | 3 | 2 | 0 |
| $e$ | $\infty$ | 2 | 0 | 0 | 0 | 0 |



<!-- page: 23 -->

Detecting Negative Cycles

Negative cycle detection problem: Given a digraph
𝐺(𝑉, 𝐸), with edge lengths ℓ𝑣𝑤, find a negative cycle (if
one exists).

23



按图中位置临时命名：上排从左到右 $A,B,C$，下排从左到右 $D,E,F$。

| 有向边 | 权重 | 颜色 |
|---|---:|---|
| $A\to B$ | 5 | 粗黑 |
| $C\to B$ | 6 | 灰 |
| $B\to D$ | 2 | 灰 |
| $B\to E$ | 4 | 灰 |
| $B\to F$ | −3 | 粗黑 |
| $C\to F$ | −3 | 灰 |
| $F\to E$ | −4 | 粗黑 |
| $E\to D$ | 4 | 粗黑 |
| $D\to A$ | −3 | 粗黑 |

粗黑回路 $A\to B\to F\to E\to D\to A$，总权重 $5-3-4+4-3=-1$。



<!-- page: 24 -->

Detecting Negative Cycles: Application

Currency conversion: Given 𝑛currencies and exchange
rates between pairs of currencies, is there an arbitrage
opportunity?
Remark. Fastest algorithm very valuable!

24

![image](../_visuals/557f12d44bfde0835d1827420c868ce634da5b0425f9abee83065b400cab2223.jpg)

五种货币顶点分布：上方 EUR，左方 USD，右方 GBP，左下 CAD，右下 CHF。各顶点之间用双向汇率边相连。黑色高亮的兑换回路为 USD $\xrightarrow{0.741}$ EUR $\xrightarrow{1.366}$ CAD $\xrightarrow{0.995}$ USD。图左上算式：$$0.741\times1.366\times0.995=1.00714497.$$ 其余浅灰汇率边保留原图，以免误配方向。



<!-- page: 25 -->

Detecting Negative Cycles

Lemma 1. If 𝑂𝑃𝑇𝑛, 𝑣= 𝑂𝑃𝑇(𝑛−1, 𝑣) for every node
𝑣, then no negative cycles.
Pf. The 𝑂𝑃𝑇𝑛, 𝑣values have converged ⟹shortest
𝑣→𝑡path exists.

Lemma 2. If 𝑂𝑃𝑇𝑛, 𝑣< 𝑂𝑃𝑇(𝑛−1, 𝑣) for some node
𝑣, then (any) shortest 𝑣→𝑡path of length ≤𝑛contains
a cycle 𝑊. Moreover 𝑊is a negative cycle.

25

<!-- page: 26 -->

Detecting Negative Cycles

Lemma 2. If 𝑂𝑃𝑇𝑛, 𝑣< 𝑂𝑃𝑇(𝑛−1, 𝑣) for some node
𝑣, then (any) shortest 𝑣→𝑡path of length ≤𝑛contains
a cycle 𝑊. Moreover 𝑊is a negative cycle.

Pf. [by contradiction]
•
Since 𝑂𝑃𝑇𝑛, 𝑣< 𝑂𝑃𝑇(𝑛−1, 𝑣), we know that
shortest 𝑣→𝑡path 𝑃has exactly 𝑛edges.
•
The path 𝑃must contain a repeated note 𝑥.
•
Let 𝑊be any cycle in 𝑃.
•
Deleting 𝑊yields a 𝑣→𝑡path with < 𝑛edges ⟹𝑊
is a negative cycle.

26

<!-- page: 27 -->

String Similarity

Q. How similar are two strings?

Ex. ocurrance & occurrence.

27



```text
ocurrance-
occurrence
6 mismatches, 1 gap

oc-urrance
occurrence
1 mismatch, 1 gap

oc-urr-ance
occurre-nce
0 mismatches, 3 gaps
```



<!-- page: 28 -->

Edit Distance

Edit distance.
•
Gap penalty 𝛿; mismatch penalty 𝛼𝑝𝑔.
•
Cost = sum of gap and mismatch penalties.

Applications. Speech recognition, computational
biology,…
28

<!-- page: 29 -->

Sequence Alignment

Goal. Given two strings 𝑥1𝑥2 … 𝑥𝑚and 𝑦1𝑦2 … 𝑦𝑛find a min-cost
alignment.

Def. An alignment 𝑀is a set of ordered pairs 𝑥𝑖−𝑦𝑗such that
each item occurs in at most one pair and no crossings (𝑥𝑖−𝑦𝑗and
𝑥ℎ−𝑦𝑘cross if 𝑖< ℎ, but 𝑗> 𝑘).

29



An alignment of CTACCG and TACATG:

| 上列索引 | $x_1$ | $x_2$ | $x_3$ | $x_4$ | $x_5$ | — | $x_6$ |
|---|---|---|---|---|---|---|---|
| 上序列 | C | T | A | C | C | − | G |
| 下序列 | − | T | A | C | A | T | G |
| 下列索引 | — | $y_1$ | $y_2$ | $y_3$ | $y_4$ | $y_5$ | $y_6$ |

$$M=\{x_2-y_1,x_3-y_2,x_4-y_3,x_5-y_4,x_6-y_6\}.$$



<!-- page: 30 -->

Sequence Alignment

Goal. Given two strings 𝑥1𝑥2 … 𝑥𝑚and 𝑦1𝑦2 … 𝑦𝑛find a min-cost
alignment.

Def. An alignment 𝑀is a set of ordered pairs 𝑥𝑖−𝑦𝑗such that
each item occurs in at most one pair and no crossings (𝑥𝑖−𝑦𝑗and
𝑥ℎ−𝑦𝑘cross if 𝑖< ℎ, but 𝑗> 𝑘).

Def. The cost of an alignment 𝑀is:

𝑐𝑜𝑠𝑡𝑀=
෍

𝛼𝑥𝑖𝑦𝑗+
෍

𝛿+
෍

𝛿

(𝑥𝑖,𝑦𝑗)∈𝑀

𝑖:𝑥𝑖𝑢𝑛𝑚𝑎𝑡𝑐ℎ𝑒𝑑

𝑗:𝑦𝑗𝑢𝑛𝑚𝑎𝑡𝑐ℎ𝑒𝑑

mismatch                                    gap

30

<!-- page: 31 -->

Sequence Alignment: Problem Structure

Def. 𝑂𝑃𝑇𝑖, 𝑗= min cost of aligning prefix strings 𝑥1𝑥2 … 𝑥𝑖and
𝑦1𝑦2 … 𝑦𝑗.
Goal. 𝑂𝑃𝑇𝑚, 𝑛.

Case 1. 𝑂𝑃𝑇𝑖, 𝑗includes 𝑥𝑖−𝑦𝑗.
Pay mismatch for 𝑥𝑖−𝑦𝑗+ min cost of aligning  𝑥1𝑥2 … 𝑥𝑖−1 and
𝑦1𝑦2 … 𝑦𝑗−1.

Case 2a. 𝑂𝑃𝑇𝑖, 𝑗leaves 𝑥𝑖unmatched.
Pay gap for 𝑥𝑖+ min cost of aligning 𝑥1𝑥2 … 𝑥𝑖−1 and 𝑦1𝑦2 … 𝑦𝑗.

31

<!-- page: 32 -->

Sequence Alignment: Problem Structure

Def. 𝑂𝑃𝑇𝑖, 𝑗= min cost of aligning prefix strings 𝑥1𝑥2 … 𝑥𝑖and
𝑦1𝑦2 … 𝑦𝑗.
Goal. 𝑂𝑃𝑇𝑚, 𝑛.

Case 2b. 𝑂𝑃𝑇𝑖, 𝑗leaves 𝑦𝑗unmatched.
Pay gap for 𝑦𝑗+ min cost of aligning 𝑥1𝑥2 … 𝑥𝑖and 𝑦1𝑦2 … 𝑦𝑗−1.

𝑗𝛿
𝑖𝑓𝑖= 0

𝛼𝑥𝑖𝑦𝑗+ 𝑂𝑃𝑇𝑖−1, 𝑗−1

𝑂𝑃𝑇𝑖, 𝑗=

𝑚𝑖𝑛൞

𝛿+ 𝑂𝑃𝑇𝑖−1, 𝑗
𝑜𝑡ℎ𝑒𝑟𝑤𝑖𝑠𝑒
𝛿+ 𝑂𝑃𝑇𝑖, 𝑗−1
𝑖𝛿
𝑖𝑓𝑗= 0

32

<!-- page: 33 -->

Sequence Alignment: Bottom-Up
Algorithm
Sequence-Alignment (𝑚, 𝑛, 𝑥1, … , 𝑥𝑚, 𝑦1, … , 𝑦𝑛, 𝛿, 𝛼)
---------------------------------------------------------------------
For 𝑖= 0 To 𝑚

𝑀[𝑖, 0] ←𝑖𝛿.
For 𝑗= 0 To 𝑛

𝑀0, 𝑗←𝑗𝛿.

For 𝑖= 1 To 𝑚

For 𝑗= 1 To 𝑛

𝑀𝑖, 𝑗←min{𝛼𝑥𝑖, 𝑦𝑗+ 𝑀𝑖−1, 𝑗−1 ,
                               𝛿+ 𝑀𝑖−1, 𝑗, 𝛿+ 𝑀𝑖, 𝑗−1 }.
Return 𝑀[𝑚, 𝑛].

33

<!-- page: 34 -->

Sequence Alignment: An Example

Ex. Align the words mean and name. Assume that 𝛿= 2;
matching a vowel with a different vowel, or a consonant
with a different consonant, costs 1; while matching a
vowel, or a consonant with each other costs 3.

Sequence-Alignment (𝑚, 𝑛, 𝑥1, … , 𝑥𝑚, 𝑦1, … , 𝑦𝑛, 𝛿, 𝛼)
---------------------------------------------------------------------
For 𝑖= 0 To 𝑚

n

𝑀[𝑖, 0] ←𝑖𝛿.
For 𝑗= 0 To 𝑛

a

𝑀0, 𝑗←𝑗𝛿.
For 𝑖= 1 To 𝑚

e

m

For 𝑗= 1 To 𝑛

-

𝑀𝑖, 𝑗←min{𝛼𝑥𝑖, 𝑦𝑗+ 𝑀𝑖−1, 𝑗−1 ,
                               𝛿+ 𝑀𝑖−1, 𝑗, 𝛿+ 𝑀𝑖, 𝑗−1 }.
Return 𝑀[𝑚, 𝑛].

-
n
a
m
e

34

<!-- page: 35 -->

Sequence Alignment: An Example

Ex. Align the words mean and name. Assume that 𝛿= 2;
matching a vowel with a different vowel, or a consonant
with a different consonant, costs 1; while matching a
vowel, or a consonant with each other costs 3.

𝑀𝑖, 𝑗←min{𝛼𝑥𝑖, 𝑦𝑗+ 𝑀𝑖−1, 𝑗−1 ,
                      𝛿+ 𝑀𝑖−1, 𝑗, 𝛿+ 𝑀𝑖, 𝑗−1 }

By following arrows
backward from node (4,4),
we can trace back to
construct the alignment.

35



横向列从左至右 $-,n,a,m,e$，纵向行从下至上 $-,m,e,a,n$（图中上至下如下表）。

| 行/列 | − | n | a | m | e |
|---|---:|---:|---:|---:|---:|
| n | 8 | 6 | 5 | 4 | 6 |
| a | 6 | 5 | 3 | 5 | 5 |
| e | 4 | 3 | 2 | 4 | 4 |
| m | 2 | 1 | 3 | 4 | 6 |
| − | 0 | 2 | 4 | 6 | 8 |

箭头以（行，列）表示起点及终点：
- 底行 $(-,-)\to(-,n)\to(-,a)\to(-,m)\to(-,e)$；左列 $(-,-)\to(m,-)\to(e,-)\to(a,-)\to(n,-)$。
- 向上箭头：$(m,n)\to(e,n)\to(a,n)$，$(a,a)\to(n,a)$。
- 向右箭头：$(m,n)\to(m,a)$，$(m,m)\to(m,e)$，$(e,a)\to(e,m)$，$(n,m)\to(n,e)$。
- 斜向右上箭头：$(-,-)\to(m,n)$，$(-,a)\to(m,m)$，$(m,n)\to(e,a)$，$(m,m)\to(e,e)$，$(e,n)\to(a,a)$，$(e,a)\to(a,m)$，$(e,m)\to(a,e)$，$(a,-)\to(n,n)$，$(a,a)\to(n,m)$。



<!-- page: 36 -->

Dynamic Programming Summary

Outline.
• Define a collection of subproblems (typically, only a polynomial
number of subproblems).
• Solution to original problem can be computed from
subproblems.
• Natural ordering of subproblems from “smallest” to “largest”
that enables determining a solution to a subproblem from
solutions to smaller subproblems.

Techniques.
• Binary choice: weighted interval scheduling.
• Multiway choice: segmented least squares.
• Adding a new variable: knapsack problem.
• Intervals: RNA secondary structure.

36
