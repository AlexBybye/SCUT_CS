---
source_id: algorithm-design-and-analysis-025
course_id: algorithm_design_and_analysis
title: 9-networkFlow
original_file: "学科资料/算法设计与分析/PPT-英文版/9-networkFlow-1.pdf"
document_role: note
year: 
locator_type: page
---

# 9-networkFlow

<!-- page: 1 -->

Design and Analysis of Algorithms

Network Flow

Si  Wu

School of CSE, SCUT

cswusi@scut.edu.cn

TA: 1684350406@qq.com

1

<!-- page: 2 -->

Topics

• Max-Flow and Min-Cut Problems
• Ford-Fulkerson Algorithm
• Max-Flow Min-Cut Theorem
• Capacity-Scaling Algorithm
• Shortest Augmenting Paths
• Blocking-Flow Algorithm

2

<!-- page: 3 -->

Flow Network

A flow network is a tuple 𝐺= (𝑉, 𝐸, 𝑠, 𝑡, 𝑐).
• Digraph (𝑉, 𝐸) with source 𝑠∈𝑉and sink 𝑡∈𝑉.
• Non-negative capacity 𝑐(𝑒) for each 𝑒∈𝐸.

Intuition. Material flowing through a transportation network;
material originates at source and is sent to sink.

3



设图中从左至右为源点 $s$、左中列上/中/下顶点 $A,B,C$、右中列上/中/下顶点 $D,E,F$、汇点 $t$（未标名顶点临时命名）。

箭头上数字为 capacity（容量）。

| 有向边 | 容量 |
|---|---:|
| s→A | 10 |
| s→B | 5 |
| s→C | 15 |
| A→D | 9 |
| A→B | 4 |
| A→E | 15 |
| B→E | 8 |
| B→C | 4 |
| C→F | 16 |
| D→E | 15 |
| D→t | 10 |
| E→F | 15 |
| E→t | 10 |
| F→B | 6 |
| F→t | 10 |



<!-- page: 4 -->

Minimum-Cut Problem

Def. An 𝑠𝑡-cut (cut) is a partition (𝐴, 𝐵) of the vertices with 𝑠∈𝐴
and 𝑡∈𝐵.
Def. Its capacity is the sum of the capacities of the edges from A
to B.

𝑐𝑎𝑝𝐴, 𝐵=
෍

𝑐(𝑒)

𝑒𝑜𝑢𝑡𝑜𝑓𝐴

4



设图中从左至右为源点 $s$、左中列上/中/下顶点 $A,B,C$、右中列上/中/下顶点 $D,E,F$、汇点 $t$（未标名顶点临时命名）。

全部有向边：$s\to A,s\to B,s\to C,A\to D,A\to B,A\to E,B\to E,B\to C,C\to F,D\to E,D\to t,E\to F,E\to t,F\to B,F\to t$。源侧集合仅 $\{s\}$。粗黑跨割边为 $s\to A$（10）、$s\to B$（5）、$s\to C$（15）。

capacity = $10+5+15=30$（圈出 30）。



<!-- page: 5 -->

Minimum-Cut Problem

Def. An 𝑠𝑡-cut (cut) is a partition (𝐴, 𝐵) of the vertices with 𝑠∈𝐴
and 𝑡∈𝐵.
Def. Its capacity is the sum of the capacities of the edges from A
to B.

𝑐𝑎𝑝𝐴, 𝐵=
෍

𝑐(𝑒)

𝑒𝑜𝑢𝑡𝑜𝑓𝐴

5



设图中从左至右为源点 $s$、左中列上/中/下顶点 $A,B,C$、右中列上/中/下顶点 $D,E,F$、汇点 $t$（未标名顶点临时命名）。

全部有向边：$s\to A,s\to B,s\to C,A\to D,A\to B,A\to E,B\to E,B\to C,C\to F,D\to E,D\to t,E\to F,E\to t,F\to B,F\to t$。

源侧割集合 $\{s,B,C\}$，其余为另一侧。粗黑跨割正向边 $s\to A$（10）、$B\to E$（8）、$C\to F$（16）。图中红字：don't include edges from B to A（此处 A、B 指割的两侧集合；不计反向跨割边，例如 $F\to B$）。

capacity = $10+8+16=34$。



<!-- page: 6 -->

Minimum-Cut Problem

Def. An 𝑠𝑡-cut (cut) is a partition (𝐴, 𝐵) of the vertices with 𝑠∈𝐴
and 𝑡∈𝐵.
Def. Its capacity is the sum of the capacities of the edges from A
to B.

𝑐𝑎𝑝𝐴, 𝐵=
෍

𝑐(𝑒)

𝑒𝑜𝑢𝑡𝑜𝑓𝐴

Min-cut problem.
Find a cut of
minimum capacity.

6



设图中从左至右为源点 $s$、左中列上/中/下顶点 $A,B,C$、右中列上/中/下顶点 $D,E,F$、汇点 $t$（未标名顶点临时命名）。

全部有向边：$s\to A,s\to B,s\to C,A\to D,A\to B,A\to E,B\to E,B\to C,C\to F,D\to E,D\to t,E\to F,E\to t,F\to B,F\to t$。

源侧割集合 $\{s,B,C,F\}$；粗黑正向跨割边 $s\to A$（10）、$B\to E$（8）、$F\to t$（10）。

capacity = $10+8+10=28$。



<!-- page: 7 -->

Minimum-Cut Problem

What is the capacity of the given st-cut?

𝑐𝑎𝑝𝐴, 𝐵= 45 (20 + 25)

7



另一个有向网络，上排从左到右 $s,A,B,C$，下排 $D,E,F,t$（未标名顶点临时命名）。暗灰色顶点为 $s,D,E,F$，其余为浅色。边上数字表示 capacity。

| 边 | 容量 |
|---|---:|
| $s\to A$ | 20 |
| $A\to B$ | 8 |
| $B\to C$ | 10 |
| $s\to D$ | 6 |
| $A\to E$ | 8 |
| $B\to F$ | 9 |
| $C\to t$ | 8 |
| $D\to E$ | 1 |
| $E\to F$ | 16 |
| $F\to t$ | 25 |
| $s\to E$ | 12 |
| $A\to F$ | 11 |
| $C\to F$ | 6 |



<!-- page: 8 -->

Maximum-Flow Problem

Def. An 𝑠𝑡-flow (flow) 𝑓is a function that satisfies:
• For each 𝑒∈𝐸: 0 ≤𝑓(𝑒) ≤𝑐(𝑒) [capacity]
• For each 𝑣∈𝑉−𝑠, 𝑡: σ𝑒𝑖𝑛𝑡𝑜𝑣𝑓𝑒= σ𝑒𝑜𝑢𝑡𝑜𝑓𝑣𝑓(𝑒) [flow
conservation]

8



设图中从左至右为源点 $s$、左中列上/中/下顶点 $A,B,C$、右中列上/中/下顶点 $D,E,F$、汇点 $t$（未标名顶点临时命名）。 右中顶点 $E$ 在原图标为 $v$。边标记为 flow / capacity。

| 边 | flow / capacity |
|---|---|
| s→A | 10 / 10 |
| s→B | 5 / 5 |
| s→C | 10 / 15 |
| A→D | 5 / 9 |
| A→B | 0 / 4 |
| A→E | 5 / 15 |
| B→E | 5 / 8 |
| B→C | 0 / 4 |
| C→F | 10 / 16 |
| D→E | 0 / 15 |
| D→t | 5 / 10 |
| E→F | 0 / 15 |
| E→t | 10 / 10 |
| F→B | 0 / 6 |
| F→t | 10 / 10 |

粗蓝边标出与 $v=E$ 相连的流入与流出：inflow at v = $5+5+0=10$；outflow at v = $10+0=10$。



<!-- page: 9 -->

Maximum-Flow Problem

Def. An 𝑠𝑡-flow (flow) 𝑓is a function that satisfies:
• For each 𝑒∈𝐸: 0 ≤𝑓(𝑒) ≤𝑐(𝑒) [capacity]
• For each 𝑣∈𝑉−𝑠, 𝑡: σ𝑒𝑖𝑛𝑡𝑜𝑣𝑓𝑒= σ𝑒𝑜𝑢𝑡𝑜𝑓𝑣𝑓(𝑒) [flow
conservation]
Def. The value of a flow 𝑓is: 𝑣𝑎𝑙𝑓= σ𝑒𝑜𝑢𝑡𝑜𝑓𝑠𝑓𝑒−σ𝑒𝑖𝑛𝑡𝑜𝑠𝑓(𝑒)

9



设图中从左至右为源点 $s$、左中列上/中/下顶点 $A,B,C$、右中列上/中/下顶点 $D,E,F$、汇点 $t$（未标名顶点临时命名）。

| 边 | flow / capacity |
|---|---|
| s→A | 10 / 10 |
| s→B | 5 / 5 |
| s→C | 10 / 15 |
| A→D | 5 / 9 |
| A→B | 0 / 4 |
| A→E | 5 / 15 |
| B→E | 5 / 8 |
| B→C | 0 / 4 |
| C→F | 10 / 16 |
| D→E | 0 / 15 |
| D→t | 5 / 10 |
| E→F | 0 / 15 |
| E→t | 10 / 10 |
| F→B | 0 / 6 |
| F→t | 10 / 10 |

粗蓝色边是源点的三条出边，value = $5+10+10=25$（圈出 25）。



<!-- page: 10 -->

Maximum-Flow Problem

Def. An 𝑠𝑡-flow (flow) 𝑓is a function that satisfies:
• For each 𝑒∈𝐸: 0 ≤𝑓(𝑒) ≤𝑐(𝑒) [capacity]
• For each 𝑣∈𝑉−𝑠, 𝑡: σ𝑒𝑖𝑛𝑡𝑜𝑣𝑓𝑒= σ𝑒𝑜𝑢𝑡𝑜𝑓𝑣𝑓(𝑒) [flow
conservation]
Def. The value of a flow 𝑓is: 𝑣𝑎𝑙𝑓= σ𝑒𝑜𝑢𝑡𝑜𝑓𝑠𝑓𝑒−σ𝑒𝑖𝑛𝑡𝑜𝑠𝑓(𝑒)
Max-flow problem. Find a flow of maximum value？

10



设图中从左至右为源点 $s$、左中列上/中/下顶点 $A,B,C$、右中列上/中/下顶点 $D,E,F$、汇点 $t$（未标名顶点临时命名）。

| 边 | flow / capacity |
|---|---|
| s→A | 10 / 10 |
| s→B | 5 / 5 |
| s→C | 13 / 15 |
| A→D | 8 / 9 |
| A→B | 0 / 4 |
| A→E | 2 / 15 |
| B→E | 8 / 8 |
| B→C | 0 / 4 |
| C→F | 13 / 16 |
| D→E | 0 / 15 |
| D→t | 8 / 10 |
| E→F | 0 / 15 |
| E→t | 10 / 10 |
| F→B | 3 / 6 |
| F→t | 10 / 10 |

粗蓝色边是源点的三条出边，value = $10+5+13=28$（圈出 28）。



<!-- page: 11 -->

Towards a Max-Flow Algorithm

Greedy algorithm.
• Start with 𝑓𝑒= 0 for each edge 𝑒∈𝐸.
• Find an 𝑠→𝑡path P where each edge has 𝑓𝑒≤𝑐(𝑒).
• Augment flow along path P.
• Repeat until get stuck.

11



flow network $G$ and flow $f$。设源点 $s$ 位于左下，左列上/下为 $A,B$，右列上/下为 $C,D$，汇点 $t$ 位于右下（未标名顶点临时命名）。边标为 flow / capacity。

| 边 | flow / capacity |
|---|---|
| s→A | 0 / 10 |
| s→B | 0 / 10 |
| A→B | 0 / 2 |
| A→C | 0 / 4 |
| A→D | 0 / 8 |
| B→D | 0 / 9 |
| D→C | 0 / 6 |
| C→t | 0 / 10 |
| D→t | 0 / 10 |

value of flow = 0。



<!-- page: 12 -->

Towards a Max-Flow Algorithm

Greedy algorithm.
• Start with 𝑓𝑒= 0 for each edge 𝑒∈𝐸.
• Find an 𝑠→𝑡path P where each edge has 𝑓𝑒≤𝑐(𝑒).
• Augment flow along path P.
• Repeat until get stuck.

12



flow network $G$ and flow $f$。设源点 $s$ 位于左下，左列上/下为 $A,B$，右列上/下为 $C,D$，汇点 $t$ 位于右下（未标名顶点临时命名）。边标为 flow / capacity。

粗黑增广路径 $s\to A\to D\to t$，三条边的流量从 0 改为 8（图中红字）。更新后：

| 边 | flow / capacity |
|---|---|
| s→A | 8 / 10 |
| s→B | 0 / 10 |
| A→B | 0 / 2 |
| A→C | 0 / 4 |
| A→D | 8 / 8 |
| B→D | 0 / 9 |
| D→C | 0 / 6 |
| C→t | 0 / 10 |
| D→t | 8 / 10 |

流值 $0+8=8$。



<!-- page: 13 -->

Towards a Max-Flow Algorithm

Greedy algorithm.
• Start with 𝑓𝑒= 0 for each edge 𝑒∈𝐸.
• Find an 𝑠→𝑡path P where each edge has 𝑓𝑒≤𝑐(𝑒).
• Augment flow along path P.
• Repeat until get stuck.

13



flow network $G$ and flow $f$。设源点 $s$ 位于左下，左列上/下为 $A,B$，右列上/下为 $C,D$，汇点 $t$ 位于右下（未标名顶点临时命名）。边标为 flow / capacity。

粗黑增广路径 $s\to A\to B\to D\to t$，增加 2。沿路径流量依次由 8→10、0→2、0→2、8→10。

| 边 | flow / capacity |
|---|---|
| s→A | 10 / 10 |
| s→B | 0 / 10 |
| A→B | 2 / 2 |
| A→C | 0 / 4 |
| A→D | 8 / 8 |
| B→D | 2 / 9 |
| D→C | 0 / 6 |
| C→t | 0 / 10 |
| D→t | 10 / 10 |

流值 $8+2=10$。



<!-- page: 14 -->

Towards a Max-Flow Algorithm

Greedy algorithm.
• Start with 𝑓𝑒= 0 for each edge 𝑒∈𝐸.
• Find an 𝑠→𝑡path P where each edge has 𝑓𝑒≤𝑐(𝑒).
• Augment flow along path P.
• Repeat until get stuck.

14



flow network $G$ and flow $f$。设源点 $s$ 位于左下，左列上/下为 $A,B$，右列上/下为 $C,D$，汇点 $t$ 位于右下（未标名顶点临时命名）。边标为 flow / capacity。

粗黑增广路径 $s\to B\to D\to C\to t$，增加 6。沿路径流量依次由 0→6、2→8、0→6、0→6。

| 边 | flow / capacity |
|---|---|
| s→A | 10 / 10 |
| s→B | 6 / 10 |
| A→B | 2 / 2 |
| A→C | 0 / 4 |
| A→D | 8 / 8 |
| B→D | 8 / 9 |
| D→C | 6 / 6 |
| C→t | 6 / 10 |
| D→t | 10 / 10 |

流值 $10+6=16$。



<!-- page: 15 -->

Towards a Max-Flow Algorithm

Greedy algorithm.
• Start with 𝑓𝑒= 0 for each edge 𝑒∈𝐸.
• Find an 𝑠→𝑡path P where each edge has 𝑓𝑒≤𝑐(𝑒).
• Augment flow along path P.
• Repeat until get stuck.

15



flow network $G$ and flow $f$。设源点 $s$ 位于左下，左列上/下为 $A,B$，右列上/下为 $C,D$，汇点 $t$ 位于右下（未标名顶点临时命名）。边标为 flow / capacity。

| 边 | flow / capacity |
|---|---|
| s→A | 10 / 10 |
| s→B | 6 / 10 |
| A→B | 2 / 2 |
| A→C | 0 / 4 |
| A→D | 8 / 8 |
| B→D | 8 / 9 |
| D→C | 6 / 6 |
| C→t | 6 / 10 |
| D→t | 10 / 10 |

ending flow value = 16。



<!-- page: 16 -->

Towards a Max-Flow Algorithm

Greedy algorithm.
• Start with 𝑓𝑒= 0 for each edge 𝑒∈𝐸.
• Find an 𝑠→𝑡path P where each edge has 𝑓𝑒≤𝑐(𝑒).
• Augment flow along path P.
• Repeat until get stuck.

Why does the
greedy algorithm fail?

16



flow network $G$ and flow $f$。设源点 $s$ 位于左下，左列上/下为 $A,B$，右列上/下为 $C,D$，汇点 $t$ 位于右下（未标名顶点临时命名）。边标为 flow / capacity。

| 边 | flow / capacity |
|---|---|
| s→A | 10 / 10 |
| s→B | 9 / 10 |
| A→B | 0 / 2 |
| A→C | 3 / 4 |
| A→D | 7 / 8 |
| B→D | 9 / 9 |
| D→C | 6 / 6 |
| C→t | 9 / 10 |
| D→t | 10 / 10 |

图上标注：but max-flow value = 19。



<!-- page: 17 -->

Why the Greedy Algorithm Fails

Q. Why does the greedy algorithm fail?
A. Once greedy algorithm increases flow on an edge, it never
decrease it.

Ex.
• The max flow is unique; flow on edge (𝑣, 𝑤) is zero.
• Greedy algorithm could choose 𝑠→𝑣→𝑤→𝑡for first
augmenting path.

Need some mechanism to “undo” bad decision.
17

<!-- page: 18 -->

Residual Network

Original edge. 𝑒= (𝑢, 𝑣) ∈𝐸.
• Flow 𝑓(𝑒).
• Capacity 𝑐(𝑒).

Reverse edge. 𝑒𝑟𝑒𝑣𝑒𝑟𝑠𝑒= (𝑣, 𝑢).
• “Undo” flow sent.

Residual capacity.

𝑐𝑓𝑒= ቊ𝑐𝑒−𝑓𝑒
𝑖𝑓𝑒∈𝐸
𝑓𝑒
𝑖𝑓𝑒𝑟𝑒𝑣𝑒𝑟𝑠𝑒∈𝐸

Edges with positive
residual capacity

Residual network. 𝐺𝑓= (𝑉, 𝐸𝑓, 𝑠, 𝑡, 𝑐𝑓).
• 𝐸𝑓= 𝑒: 𝑓𝑒< 𝑐𝑒
∪{𝑒𝑟𝑒𝑣𝑒𝑟𝑠𝑒: 𝑓𝑒> 0}.

18



**original flow network $G$**：$u\to v$ 的标记为 $6/17$（flow = 6，capacity = 17）。

**residual network $G_f$**：正向边 $u\to v$ 的 residual capacity = $17-6=11$；reverse edge（反向边）$v\to u$ 的 residual capacity = $6$。



<!-- page: 19 -->

Flow and Residual Network

Let 𝑓be a flow on 𝐺= (𝑉, 𝐸):

The residual network 𝐺𝑓(𝑉, 𝐸𝑓):

19



有向网络顶点 $s,u,v,x,y,t$。边旁标注为 flow:capacity。

| 边 | 标注 |
|---|---|
| $s\to u$ | 1:3 |
| $s\to x$ | 2:2 |
| $x\to u$ | 1:3 |
| $u\to v$ | 2:2 |
| $v\to x$ | 1:1 |
| $x\to y$ | 2:3 |
| $y\to v$ | 1:3 |
| $v\to t$ | 2:3 |
| $y\to t$ | 1:2 |



<!-- page: 20 -->

Flow and Residual Network

Let 𝑓be a flow on 𝐺= (𝑉, 𝐸):

The residual network 𝐺𝑓(𝑉, 𝐸𝑓):

20



有向网络顶点 $s,u,v,x,y,t$。边旁标注为 flow:capacity。

| 边 | 标注 |
|---|---|
| $s\to u$ | 1:3 |
| $s\to x$ | 2:2 |
| $x\to u$ | 1:3 |
| $u\to v$ | 2:2 |
| $v\to x$ | 1:1 |
| $x\to y$ | 2:3 |
| $y\to v$ | 1:3 |
| $v\to t$ | 2:3 |
| $y\to t$ | 1:2 |





残量网络顶点 $s,u,v,x,y,t$；每条箭头的标注为残余容量。

| 有向边 | 残余容量 |
|---|---:|
| $s\to u$ | 2 |
| $u\to s$ | 1 |
| $x\to s$ | 2 |
| $x\to u$ | 2 |
| $u\to x$ | 1 |
| $v\to u$ | 2 |
| $x\to v$ | 1 |
| $x\to y$ | 1 |
| $y\to x$ | 2 |
| $y\to v$ | 2 |
| $v\to y$ | 1 |
| $v\to t$ | 1 |
| $t\to v$ | 2 |
| $y\to t$ | 1 |
| $t\to y$ | 1 |



<!-- page: 21 -->

Augmenting Path

Def. An augmenting path is a simple 𝑠→𝑡path in the residual
network 𝐺𝑓.

Def. The bottleneck capacity of an augmenting path 𝑃is the
minimum residual capacity of any edge in 𝑃.

Key property. Let 𝑓be a flow and let 𝑃be an augmenting path
in 𝐺𝑓. Then, after call Augment, the resulting 𝑓′ is a flow and
𝑣𝑎𝑙𝑓′ = 𝑣𝑎𝑙𝑓+ 𝑏𝑜𝑡𝑡𝑙𝑒𝑛𝑒𝑐𝑘(𝐺𝑓, 𝑃).

21

<!-- page: 22 -->

Augmenting Path

Key property. Let 𝑓be a flow and let 𝑃be an augmenting path
in 𝐺𝑓. Then, after call Augment, the resulting 𝑓′ is a flow and
𝑣𝑎𝑙𝑓′ = 𝑣𝑎𝑙𝑓+ 𝑏𝑜𝑡𝑡𝑙𝑒𝑛𝑒𝑐𝑘(𝐺𝑓, 𝑃).

Augment (𝑓, 𝑐, 𝑃)
--------------------------------------------------------
𝑏←bottleneck capacity of path 𝑃.
For each edge 𝑒∈𝑃

If (𝑒∈𝐸)

𝑓𝑒←𝑓𝑒+ 𝑏.
Else

𝑓𝑒𝑟𝑒𝑣𝑒𝑟𝑠𝑒←𝑓𝑒𝑟𝑒𝑣𝑒𝑟𝑠𝑒−𝑏.
Return 𝑓.

22

<!-- page: 23 -->

Augmenting Path

Which is the augmenting path of highest bottleneck capacity?
A. A →F →G →H
B. A →F →B →G →H
C. A →F →B →G →C →D →H

23



Residual capacity（残余容量）图：source（源点）为 $A$，target（目标／汇点）为 $H$。边与残余容量如下：

| 有向边 | 残余容量 |
|---|---:|
| $B\to A$ | 9 |
| $E\to A$ | 5 |
| $A\to F$ | 7 |
| $F\to E$ | 5 |
| $F\to B$ | 8 |
| $C\to B$ | 8 |
| $B\to G$ | 7 |
| $F\to G$ | 2 |
| $G\to F$ | 5 |
| $G\to C$ | 4 |
| $C\to G$ | 5 |
| $C\to D$ | 6 |
| $D\to C$ | 5 |
| $D\to G$ | 6 |
| $G\to H$ | 3 |
| $D\to H$ | 8 |
| $H\to D$ | 5 |



<!-- page: 24 -->

Augmenting Path

Which is the augmenting path of highest bottleneck capacity?
A. A →F →G →H (2)
B. A →F →B →G →H (3)
C. A →F →B →G →C →D →H (4)

24



Residual capacity（残余容量）图：source（源点）为 $A$，target（目标／汇点）为 $H$。边与残余容量如下：

| 有向边 | 残余容量 |
|---|---:|
| $B\to A$ | 9 |
| $E\to A$ | 5 |
| $A\to F$ | 7 |
| $F\to E$ | 5 |
| $F\to B$ | 8 |
| $C\to B$ | 8 |
| $B\to G$ | 7 |
| $F\to G$ | 2 |
| $G\to F$ | 5 |
| $G\to C$ | 4 |
| $C\to G$ | 5 |
| $C\to D$ | 6 |
| $D\to C$ | 5 |
| $D\to G$ | 6 |
| $G\to H$ | 3 |
| $D\to H$ | 8 |
| $H\to D$ | 5 |



<!-- page: 25 -->

Ford-Fulkerson Algorithm

Ford-Fulkerson augmenting path algorithm.
• Start with 𝑓𝑒= 0 for each edge 𝑒∈𝐸.
• Find an 𝑠→𝑡path 𝑃in the residual network 𝐺𝑓.
• Augment flow along path 𝑃.
• Repeat until you get stuck.

Ford-Fulkerson (𝐺)
--------------------------------------------------------------
For each edge 𝑒∈𝐸: 𝑓[𝑒] ←0.
𝐺𝑓←residual network of 𝐺with respect to 𝑓.
While (there exists an 𝑠→𝑡augmenting path 𝑃in 𝐺𝑓

𝑓←Augment(𝑓, 𝑐, 𝑃).

Update 𝐺𝑓.
Return 𝑓.

25

<!-- page: 26 -->

Relationship Between Flows and Cuts

Flow value lemma. Let 𝑓be any flow and let (𝐴, 𝐵) be
any cut. Then, the value of the flow 𝑓equals the net
flow across the cut (𝐴, 𝐵).

𝑣𝑎𝑙𝑓=
෍

𝑓(𝑒) −
෍

𝑓(𝑒)

𝑒𝑜𝑢𝑡𝑜𝑓𝐴

𝑒𝑖𝑛𝑡𝑜𝐴

26



原图未给中间节点名称，此处按位置记为左侧从上到下 $L_1,L_2,L_3$，右侧从上到下 $R_1,R_2,R_3$；$s$ 为左侧源点，$t$ 为右侧汇点。边标签依次为 flow/capacity（流量/容量）：

| 有向边 | 流量/容量 |
|---|---:|
| $s\to L_1$ | 10/10 |
| $s\to L_2$ | 5/5 |
| $s\to L_3$ | 10/15 |
| $L_1\to L_2$ | 0/4 |
| $L_2\to L_3$ | 0/4 |
| $L_1\to R_1$ | 5/9 |
| $L_1\to R_2$ | 5/15 |
| $L_2\to R_2$ | 5/8 |
| $L_3\to R_3$ | 10/16 |
| $R_3\to L_2$ | 0/6 |
| $R_1\to R_2$ | 0/15 |
| $R_2\to R_3$ | 0/15 |
| $R_1\to t$ | 5/10 |
| $R_2\to t$ | 10/10 |
| $R_3\to t$ | 10/10 |

黑色顶点为 $A=\{s,L_1,L_2,L_3,R_1,R_2,R_3\}$，白色为 $B=\{t\}$；黑色粗边 $R_1\to t,R_2\to t,R_3\to t$。net flow across cut（通过割的净流量）= $5+10+10=25$；value of flow = 25。



<!-- page: 27 -->

Relationship Between Flows and Cuts

Flow value lemma. Let 𝑓be any flow and let (𝐴, 𝐵) be
any cut. Then, the value of the flow 𝑓equals the net
flow across the cut (𝐴, 𝐵).

𝑣𝑎𝑙𝑓=
෍

𝑓(𝑒) −
෍

𝑓(𝑒)

𝑒𝑜𝑢𝑡𝑜𝑓𝐴

𝑒𝑖𝑛𝑡𝑜𝐴

27



原图未给中间节点名称，此处按位置记为左侧从上到下 $L_1,L_2,L_3$，右侧从上到下 $R_1,R_2,R_3$；$s$ 为左侧源点，$t$ 为右侧汇点。边标签依次为 flow/capacity（流量/容量）：

| 有向边 | 流量/容量 |
|---|---:|
| $s\to L_1$ | 10/10 |
| $s\to L_2$ | 5/5 |
| $s\to L_3$ | 10/15 |
| $L_1\to L_2$ | 0/4 |
| $L_2\to L_3$ | 0/4 |
| $L_1\to R_1$ | 5/9 |
| $L_1\to R_2$ | 5/15 |
| $L_2\to R_2$ | 5/8 |
| $L_3\to R_3$ | 10/16 |
| $R_3\to L_2$ | 0/6 |
| $R_1\to R_2$ | 0/15 |
| $R_2\to R_3$ | 0/15 |
| $R_1\to t$ | 5/10 |
| $R_2\to t$ | 10/10 |
| $R_3\to t$ | 10/10 |

黑色顶点为 $A=\{s\}$，其余白色顶点为 $B=\{L_1,L_2,L_3,R_1,R_2,R_3,t\}$。黑色粗边为 $s\to L_1, s\to L_2,s\to L_3$。net flow across cut = $10+5+10=25$；value of flow = 25。



<!-- page: 28 -->

Relationship Between Flows and Cuts

Flow value lemma. Let 𝑓be any flow and let (𝐴, 𝐵) be
any cut. Then, the value of the flow 𝑓equals the net
flow across the cut (𝐴, 𝐵).

𝑣𝑎𝑙𝑓=
෍

𝑓(𝑒) −
෍

𝑓(𝑒)

𝑒𝑜𝑢𝑡𝑜𝑓𝐴

𝑒𝑖𝑛𝑡𝑜𝐴

28



原图未给中间节点名称，此处按位置记为左侧从上到下 $L_1,L_2,L_3$，右侧从上到下 $R_1,R_2,R_3$；$s$ 为左侧源点，$t$ 为右侧汇点。边标签依次为 flow/capacity（流量/容量）：

| 有向边 | 流量/容量 |
|---|---:|
| $s\to L_1$ | 10/10 |
| $s\to L_2$ | 5/5 |
| $s\to L_3$ | 10/15 |
| $L_1\to L_2$ | 0/4 |
| $L_2\to L_3$ | 0/4 |
| $L_1\to R_1$ | 5/9 |
| $L_1\to R_2$ | 5/15 |
| $L_2\to R_2$ | 5/8 |
| $L_3\to R_3$ | 10/16 |
| $R_3\to L_2$ | 0/6 |
| $R_1\to R_2$ | 0/15 |
| $R_2\to R_3$ | 0/15 |
| $R_1\to t$ | 5/10 |
| $R_2\to t$ | 10/10 |
| $R_3\to t$ | 10/10 |

黑色顶点集合 $A=\{s,L_2,R_1,R_2\}$，白色集合 $B=\{L_1,L_3,R_3,t\}$。

- 黑色粗边（从 $A$ 到 $B$）：$s\to L_1,s\to L_3,R_1\to t,R_2\to t,L_2\to L_3,R_2\to R_3$。
- 蓝色粗边（edges from B to A）：$L_1\to R_1,L_1\to R_2,L_1\to L_2,R_3\to L_2$。

$$
\text{net flow across cut}=(10+10+5+10+0+0)-(5+5+0+0)=25.
$$
value of flow = 25。



<!-- page: 29 -->

Relationship Between Flows and Cuts

What is the net flow across the given st-cut?

𝑣𝑎𝑙𝑓= 26 (20 + 22 −8 −4 −4)

29



图中未标号的节点按位置临时记为：上排 $s,u_1,u_2,u_3$，下排 $v_0,v_1,v_2,t$，均从左向右。原图边标注以 8/8 为例，分子是 flow，分母是 capacity。全部边如下：

| 有向边 | 流量/容量 |
|---|---:|
| $s\to u_1$ | 20/20 |
| $s\to v_0$ | 1/6 |
| $s\to v_1$ | 5/12 |
| $u_1\to u_2$ | 8/8 |
| $u_1\to v_1$ | 8/8 |
| $u_1\to v_2$ | 4/11 |
| $u_2\to u_3$ | 4/10 |
| $u_2\to v_2$ | 4/9 |
| $u_3\to v_2$ | 0/6 |
| $u_3\to t$ | 4/8 |
| $v_0\to v_1$ | 1/1 |
| $v_1\to v_2$ | 14/16 |
| $v_2\to t$ | 22/25 |

深色节点为 $s,v_0,v_1,v_2$，浅色节点为 $u_1,u_2,u_3,t$。



<!-- page: 30 -->

Relationship Between Flows and Cuts

Flow value lemma. Let 𝑓be any flow and let (𝐴, 𝐵) be
any cut. Then, the value of the flow 𝑓equals the net
flow across the cut (𝐴, 𝐵).

𝑣𝑎𝑙𝑓=
෍

𝑓(𝑒) −
෍

𝑓(𝑒)

𝑒𝑜𝑢𝑡𝑜𝑓𝐴

𝑒𝑖𝑛𝑡𝑜𝐴

Pf.      𝑣𝑎𝑙𝑓= σ𝑒𝑜𝑢𝑡𝑜𝑓𝑠𝑓(𝑒) −σ𝑒𝑖𝑛𝑡𝑜𝑠𝑓(𝑒)

= σ𝑣∈𝐴(σ𝑒𝑜𝑢𝑡𝑜𝑓𝑣𝑓(𝑒) −σ𝑒𝑖𝑛𝑡𝑜𝑣𝑓(𝑒))

= σ𝑒𝑜𝑢𝑡𝑜𝑓𝐴𝑓(𝑒) −σ𝑒𝑖𝑛𝑡𝑜𝐴𝑓(𝑒)
By flow conservation, all
terms except for s are 0

30

<!-- page: 31 -->

Relationship Between Flows and Cuts

Weak duality. Let 𝑓be any flow and (𝐴, 𝐵) be any cut.
Then, 𝑣𝑎𝑙(𝑓) ≤𝑐𝑎𝑝(𝐴, 𝐵).
Pf.        𝑣𝑎𝑙𝑓= σ𝑒𝑜𝑢𝑡𝑜𝑓𝐴𝑓(𝑒) −σ𝑒𝑖𝑛𝑡𝑜𝐴𝑓(𝑒)

≤σ𝑒𝑜𝑢𝑡𝑜𝑓𝐴𝑓(𝑒)
≤σ𝑒𝑜𝑢𝑡𝑜𝑓𝐴𝑐(𝑒)
= 𝑐𝑎𝑝(𝐴, 𝐵)

31



原图中间节点按位置临时记为 $L_1,L_2,L_3$（左列从上至下）、$R_1,R_2,R_3$（右列从上至下）。

| 有向边 | 流量/容量 |
|---|---:|
| $s\to L_1$ | 10/10 |
| $s\to L_2$ | 5/5 |
| $s\to L_3$ | 12/15 |
| $L_1\to L_2$ | 0/4 |
| $L_2\to L_3$ | 0/4 |
| $L_1\to R_1$ | 8/9 |
| $L_1\to R_2$ | 2/15 |
| $L_2\to R_2$ | 7/8 |
| $L_3\to R_3$ | 12/16 |
| $R_3\to L_2$ | 2/6 |
| $R_1\to R_2$ | 0/15 |
| $R_2\to R_3$ | 0/15 |
| $R_1\to t$ | 8/10 |
| $R_2\to t$ | 9/10 |
| $R_3\to t$ | 10/10 |

右图以蓝色区域和黑色节点标记割的源侧 $A=\{s\}$，其余节点在另一侧。黑色粗边 $s\to L_1,s\to L_2,s\to L_3$ 的容量分别为 10、5、15。

$$
\text{value of flow}=27\ \leq\ \text{capacity of cut}=30.
$$



<!-- page: 32 -->

Certificate of Optimality

Corollary. Let 𝑓be a flow and let (𝐴, 𝐵) be any cut. If 𝑣𝑎𝑙𝑓=
𝑐𝑎𝑝(𝐴, 𝐵), then 𝑓is a max flow and (𝐴, 𝐵) is a min cut.

Pf.
• For any flow 𝑓′: 𝑣𝑎𝑙𝑓′ ≤𝑐𝑎𝑝𝐴, 𝐵= 𝑣𝑎𝑙(𝑓).
• For any cut 𝐴′, 𝐵′ : 𝑐𝑎𝑝𝐴′, 𝐵′ ≥𝑣𝑎𝑙𝑓= 𝑐𝑎𝑝𝐴, 𝐵.

32



原图中间节点按位置临时记为 $L_1,L_2,L_3$（左列从上至下）、$R_1,R_2,R_3$（右列从上至下）。

| 有向边 | 流量/容量 |
|---|---:|
| $s\to L_1$ | 10/10 |
| $s\to L_2$ | 5/5 |
| $s\to L_3$ | 13/15 |
| $L_1\to L_2$ | 0/4 |
| $L_2\to L_3$ | 0/4 |
| $L_1\to R_1$ | 8/9 |
| $L_1\to R_2$ | 2/15 |
| $L_2\to R_2$ | 8/8 |
| $L_3\to R_3$ | 13/16 |
| $R_3\to L_2$ | 3/6 |
| $R_1\to R_2$ | 0/15 |
| $R_2\to R_3$ | 0/15 |
| $R_1\to t$ | 8/10 |
| $R_2\to t$ | 10/10 |
| $R_3\to t$ | 10/10 |

右图蓝色区域 $A=\{s,L_2,L_3,R_3\}$，其余为另一侧。黑色粗边是 $s\to L_1$（容量10）、$L_2\to R_2$（容量8）、$R_3\to t$（容量10）。

$$
\text{value of flow}=28=\text{capacity of cut}=28.
$$



<!-- page: 33 -->

Computing a Minimum Cut from a
Maximum Flow

Theorem. Given any max flow 𝑓, can compute a min cut (𝐴, 𝐵) in
𝑂(𝑚) time.

33

<!-- page: 34 -->

Computing a Minimum Cut from a
Maximum Flow

Theorem. Given any max flow 𝑓, can compute a min cut (𝐴, 𝐵).
Pf. Let 𝐴= set of nodes reachable from 𝑠in residual network 𝐺𝑓.

Capacity of 𝑨, 𝑩= value of flow 𝒇

34



中间节点按原图位置临时记为左列 $L_1,L_2,L_3$、右列 $R_1,R_2,R_3$（自上而下）。源点 $s$、汇点 $t$。全部有向边及图中数值如下：

| 有向边 | 数值 |
|---|---:|
| $L_1\to s$ | 10 |
| $L_2\to s$ | 5 |
| $s\to L_3$ | 2 |
| $L_3\to s$ | 13 |
| $L_1\to L_2$ | 4 |
| $L_2\to L_3$ | 3 |
| $L_3\to L_2$ | 1 |
| $L_1\to R_1$ | 1 |
| $R_1\to L_1$ | 8 |
| $L_1\to R_2$ | 13 |
| $R_2\to L_1$ | 2 |
| $R_2\to L_2$ | 8 |
| $L_2\to R_3$ | 6 |
| $R_3\to L_3$ | 16 |
| $R_1\to R_2$ | 15 |
| $R_2\to R_3$ | 15 |
| $R_1\to t$ | 2 |
| $t\to R_1$ | 8 |
| $t\to R_2$ | 10 |
| $t\to R_3$ | 10 |

蓝色区域为 $A=\{s,L_2,L_3,R_3\}$，黑色粗边为 $s\to L_3$（2）、$L_3\to L_2$（1）、$L_2\to R_3$（6）。



<!-- page: 35 -->

Max-Flow Min-Cut Theorem

Augmenting path theorem. A flow 𝑓is a max flow iff no
augmenting paths.
Max-flow min-cut theorem. Value of a max flow = capacity of a
min cut.

Pf. The following three conditions are equivalent for any flow 𝑓:
I.
There exists a cut 𝐴, 𝐵such that 𝑐𝑎𝑝𝐴, 𝐵= 𝑣𝑎𝑙(𝑓).
II.
𝑓is a max flow.
III. There is no augmenting path with respect to 𝑓.

[I ⟹II]
• Suppose that 𝐴, 𝐵is a cut such that 𝑐𝑎𝑝𝐴, 𝐵= 𝑣𝑎𝑙(𝑓).
• Then, for any flow𝑓′: 𝑣𝑎𝑙𝑓′ ≤𝑐𝑎𝑝𝐴, 𝐵= 𝑣𝑎𝑙(𝑓).
• Thus, 𝑓is a max flow.

35

<!-- page: 36 -->

Max-Flow Min-Cut Theorem

Augmenting path theorem. A flow 𝑓is a max flow iff no
augmenting paths.
Max-flow min-cut theorem. Value of a max flow = capacity of a
min cut.

Pf. The following three conditions are equivalent for any flow 𝑓:
I.
There exists a cut 𝐴, 𝐵such that 𝑐𝑎𝑝𝐴, 𝐵= 𝑣𝑎𝑙(𝑓).
II.
𝑓is a max flow.
III. There is no augmenting path with respect to 𝑓.

[II ⟹III]   We prove contrapositive: ~III ⟹~II.
• Suppose that there is an augmenting path with respect to 𝑓.
• Can improve flow 𝑓by sending flow along this path.
• Thus, 𝑓is not a max flow.

36

<!-- page: 37 -->

Max-Flow Min-Cut Theorem

[III ⟹I]
• Let 𝑓be a flow with no augmenting paths.
• Let 𝐴be set of nodes reachable from 𝑠in residual network 𝐺𝑓.
• By definition of cut 𝐴: 𝑠∈𝐴.
• By definition of flow 𝑓: 𝑡∉𝐴.

𝑣𝑎𝑙𝑓=
෍

𝑓(𝑒) −
෍

𝑓(𝑒)

𝑒𝑜𝑢𝑡𝑜𝑓𝐴

𝑒𝑖𝑛𝑡𝑜𝐴

= σ𝑒𝑜𝑢𝑡𝑜𝑓𝐴𝑐(𝑒)

= 𝑐𝑎𝑝(𝐴, 𝐵)

37



**original flow network $G$**

图分为源点 $s$ 所在的区域 $A$（蓝色）和汇点 $t$ 所在的区域 $B$（灰色）。在 $A$ 内部除 $s$ 外的四个未标号节点记为 $u$（左中）、$v$（上）、$w$（中）、$x$（下）；在 $B$ 中除 $t$ 外三个节点为 $y$（上）、$z$（中）、$q$（下）。图示边：
- $A$ 内：$s\to u,s\to w,u\to v,u\to w,w\to x$。
- $B$ 内：$y\to z,q\to z,z\to t$。
- 跨割：$y\to v,w\to y,z\to w,x\to q$。

图中箭头标注的条件：
- edge $e=(v,w)$ with $v\in B,\ w\in A$ must have $f(e)=0$。
- edge $e=(v,w)$ with $v\in A,\ w\in B$ must have $f(e)=c(e)$。



<!-- page: 38 -->

Bad Case for Ford-Fulkerson

If max capacity is 𝐶, then algorithm can take ≥𝐶iterations.

38



图中四个顶点：$v$（左上）、$t$（右上）、$s$（左下）、$w$（右下）。有向边及容量：

- $s\to v$：$C$；$v\to t$：$C$；
- $s\to w$：$C$；$w\to t$：$C$；
- $v\to w$：1。

图示交替增广路径：
- $s\to v\to w\to t$
- $s\to w\to v\to t$
- $s\to v\to w\to t$
- $s\to w\to v\to t$
- $\ldots$
- $s\to v\to w\to t$
- $s\to w\to v\to t$

each augmenting path sends only 1 unit of flow（每条增广路径仅发送1单位流量），# augmenting paths $=2C$。



<!-- page: 39 -->

Choosing Good Augmenting Paths

Use care when selecting augmenting paths.
•
Some choices lead to exponential algorithms.
•
Clever choices lead to polynomial algorithms.

Pathology. If capacities are irrational, algorithm does not
guarantee to terminate (or converge to correct answer)!

Goal. Choose augmenting paths so that:
•
Can find augmenting paths efficiently.
•
Few iterations.

Choose augmenting paths with:
• Max bottleneck capacity (“fattest”).
• Sufficiency large bottleneck capacity.
• Fewest edges.

39

<!-- page: 40 -->

Capacity-Scaling Algorithm

Intuition. Choose augmenting path with highest bottleneck capacity:
it increases flow by max possible amount in given iteration.
•
Don’t worry about finding exact highest bottleneck path.
•
Maintain scaling parameter Δ.
•
Let 𝐺𝑓(Δ) be the part of the residual network consisting of only
those arcs with capacity ≥Δ.

40



原图内的两个中间节点未命名，以下记为 $u$（左）、$v$（右）。

| 有向边 | $G_f$ | $G_f(\Delta),\ \Delta=100$ |
|---|---:|---:|
| $s\to u$ | 110 | 110 |
| $s\to v$ | 102 | 102 |
| $u\to t$ | 122 | 122 |
| $v\to t$ | 170 | 170 |
| $u\to v$ | 1 | 无此边 |

图示右侧阈值图 $G_f(\Delta)$ 与左侧相比，删除容量为 1 的横向边。



<!-- page: 41 -->

Capacity-Scaling Algorithm

Capacity-Scaling (𝐺)
---------------------------------------------------------------------------
For each edge 𝑒∈𝐸: 𝑓[𝑒] ←0.
Δ ←largest power of 2 ≤𝐶.

While (Δ ≥1)

𝐺𝑓(Δ) ←Δ -residual network of G with respect to flow 𝑓.

While (there exists an 𝑠→𝑡path P in 𝐺𝑓(Δ)

𝑓←Augment(𝑓, 𝑐, 𝑃).
Update 𝐺𝑓(Δ).
Δ ←Δ/2.

Return 𝑓.

41

<!-- page: 42 -->

Capacity-Scaling Algorithm: Proof of
Correctness
Assumption: All edge capacities are integers between 1
and 𝐶.

Integrality invariant. All flows and residual capacities are
integral.

Theorem. If capacity-scaling algorithm terminates, then f
is a max flow.
Pf.
•
By integrality invariant, when Δ = 1 ⟹𝐺𝑓Δ = 𝐺𝑓.
•
Upon termination of Δ = 1 phase, there are no
augmenting paths.

42

<!-- page: 43 -->

Shortest Augmenting Path

Q. Which augmenting path?
A. The one with the fewest edges (can find via Breadth-First-
Search).

Shortest-Augmenting-Path (𝐺)
---------------------------------------------------------------------------
For each edge 𝑒∈𝐸: 𝑓[𝑒] ←0.

𝐺𝑓←residual network of G with respect to flow 𝑓.

While (there exists an 𝑠→𝑡path in 𝐺𝑓)

𝑃←Breadth-First-Search (𝐺𝑓).
𝑓←Augment (𝑓, 𝑐, 𝑃)
Update 𝐺𝑓.
Return 𝑓.

43

<!-- page: 44 -->

Shortest Augmenting Path: Analysis

Def. Given a digraph 𝐺= (𝑉, 𝐸) with source 𝑠, its level graph is
defined by:
• 𝑙𝑣= number of edges in shortest path from 𝑠to 𝑣.
• 𝐿𝐺= (𝑉, 𝐸𝐺) is the subgraph of 𝐺that contains only those
edge (𝑣, 𝑤) ∈𝐸with 𝑙𝑤= 𝑙𝑣+ 1.

44



原图无中间节点标签，这里按位置记为 $u_1,v_1$（第1层上、下）、$u_2,v_2$（第2层上、下）。源点 $s$ 在第0层，汇点 $t$ 在第3层。

graph $G$ 包含：
$s\to u_1,s\to v_1,u_1\to v_1,u_1\to u_2,u_1\to v_2,u_2\to v_1,v_1\to v_2,u_2\to v_2,u_2\to t,v_2\to t$。

层图（level graph $L_G$）所示边：$s\to u_1,s\to v_1,u_1\to u_2,u_1\to v_2,v_1\to v_2,u_2\to t,v_2\to t$。



<!-- page: 45 -->

Shortest Augmenting Path: Analysis

Def. Given a digraph 𝐺= (𝑉, 𝐸) with source 𝑠, its level graph is
defined by:
• 𝑙𝑣= number of edges in shortest path from 𝑠to 𝑣.
• 𝐿𝐺= (𝑉, 𝐸𝐺) is the subgraph of 𝐺that contains only those
edge (𝑣, 𝑤) ∈𝐸with 𝑙𝑤= 𝑙𝑣+ 1.

Key property. 𝑃is a shortest path 𝑠→𝑣path in 𝐺iff 𝑃is an 𝑠→𝑣
path in 𝐿𝐺.

45



原图无中间节点标签，这里按位置记为 $u_1,v_1$（第1层上、下）、$u_2,v_2$（第2层上、下）。源点 $s$ 在第0层，汇点 $t$ 在第3层。

层图（level graph $L_G$）所示边：$s\to u_1,s\to v_1,u_1\to u_2,u_1\to v_2,v_1\to v_2,u_2\to t,v_2\to t$。



<!-- page: 46 -->

Shortest Augmenting Path: Analysis

Lemma 1. The length of a shortest augmenting path never decreases.
•
Let 𝑓and 𝑓′ be flow before and after a shortest-path augmentation.
•
Let 𝐿and 𝐿′ be level graphs of 𝑮𝒇and 𝑮𝒇′.
•
Only back edges added to 𝐺𝑓′.
(any path with a back edge is longer than previous length)

46



原图无中间节点标签，这里按位置记为 $u_1,v_1$（第1层上、下）、$u_2,v_2$（第2层上、下）。源点 $s$ 在第0层，汇点 $t$ 在第3层。

- level graph $L$：实线边 $s\to u_1,s\to v_1,u_1\to u_2,u_1\to v_2,v_1\to v_2,u_2\to t,v_2\to t$；虚线边 $u_1\to v_1,u_2\to v_1,u_2\to v_2$。黑色粗线标出路径 $s\to v_1\to v_2\to t$。
- level graph $L'$：浅灰色实线 $s\to u_1,s\to v_1,u_1\to u_2,u_1\to v_2,u_2\to t,v_2\to t$；虚线边 $u_1\to v_1,u_2\to v_1,u_2\to v_2,v_1\to s,v_2\to v_1,t\to v_2$。



<!-- page: 47 -->

Blocking-Flow Algorithm

Two types of augmentations.
• Normal: length of shortest path does not change.
• Special: length of shortest path strictly increases.

Phase of normal augmentations.
• Explicitly maintain level graph 𝐿𝐺.
• Start at 𝑠, advance along an edge in 𝐿𝐺until reach 𝑡or get
stuck.
• If reach 𝑡, augment and update 𝐿𝐺.
• If get stuck, delete node from 𝐿𝐺and go to previous node.

47

<!-- page: 48 -->

Blocking-Flow Algorithm

Two types of augmentations.
• Normal: length of shortest path does not change.
• Special: length of shortest path strictly increases.

Phase of normal augmentations.
• Explicitly maintain level graph 𝐿𝐺.
• Start at 𝑠, advance along an edge in 𝐿𝐺until reach 𝑡or get
stuck.
• If reach 𝑡, augment and update 𝐿𝐺.
• If get stuck, delete node from 𝐿𝐺and go to previous node.

48



原图无中间节点标签，这里按位置记为 $u_1,v_1$（第1层上、下）、$u_2,v_2$（第2层上、下）。源点 $s$ 在第0层，汇点 $t$ 在第3层。

层图（level graph $L_G$）所示有向边：$s\to u_1,s\to v_1,u_1\to v_2,v_1\to u_2,v_1\to v_2,u_2\to t,v_2\to t$。

**advance**：黑色粗边路径 $s\to v_1\to v_2\to t$，该路径上四个节点标红，其余节点、边标灰。



<!-- page: 49 -->

Blocking-Flow Algorithm

Two types of augmentations.
• Normal: length of shortest path does not change.
• Special: length of shortest path strictly increases.

Phase of normal augmentations.
• Explicitly maintain level graph 𝐿𝐺.
• Start at 𝑠, advance along an edge in 𝐿𝐺until reach 𝑡or get
stuck.
• If reach 𝑡, augment and update 𝐿𝐺.
• If get stuck, delete node from 𝐿𝐺and go to previous node.

49



原图无中间节点标签，这里按位置记为 $u_1,v_1$（第1层上、下）、$u_2,v_2$（第2层上、下）。源点 $s$ 在第0层，汇点 $t$ 在第3层。

层图（level graph $L_G$）所示有向边：$s\to u_1,s\to v_1,u_1\to v_2,v_1\to u_2,v_1\to v_2,u_2\to t,v_2\to t$。

**augment**：黑色粗边为 $s\to v_1\to v_2\to t$，所有节点为灰色。



<!-- page: 50 -->

Blocking-Flow Algorithm

Two types of augmentations.
• Normal: length of shortest path does not change.
• Special: length of shortest path strictly increases.

Phase of normal augmentations.
• Explicitly maintain level graph 𝐿𝐺.
• Start at 𝑠, advance along an edge in 𝐿𝐺until reach 𝑡or get
stuck.
• If reach 𝑡, augment and update 𝐿𝐺.
• If get stuck, delete node from 𝐿𝐺and go to previous node.

50



原图无中间节点标签，这里按位置记为 $u_1,v_1$（第1层上、下）、$u_2,v_2$（第2层上、下）。源点 $s$ 在第0层，汇点 $t$ 在第3层。

层图（level graph $L_G$）所示有向边：$s\to u_1,s\to v_1,u_1\to v_2,v_1\to u_2,v_1\to v_2,u_2\to t$（$v_2\to t$ 已不显示）。

**advance**：黑色粗边路径 $s\to v_1\to v_2$，$s,v_1,v_2$ 标红，汇点 $t$ 及其余节点为灰色。



<!-- page: 51 -->

Blocking-Flow Algorithm

Two types of augmentations.
• Normal: length of shortest path does not change.
• Special: length of shortest path strictly increases.

Phase of normal augmentations.
• Explicitly maintain level graph 𝐿𝐺.
• Start at 𝑠, advance along an edge in 𝐿𝐺until reach 𝑡or get
stuck.
• If reach 𝑡, augment and update 𝐿𝐺.
• If get stuck, delete node from 𝐿𝐺and go to previous node.

51



原图无中间节点标签，这里按位置记为 $u_1,v_1$（第1层上、下）、$u_2,v_2$（第2层上、下）。源点 $s$ 在第0层，汇点 $t$ 在第3层。

层图（level graph $L_G$）所示有向边：$s\to u_1,s\to v_1,u_1\to v_2,v_1\to u_2,v_1\to v_2,u_2\to t$（$v_2\to t$ 已不显示）。

**retreat**：粗线仍为 $s\to v_1\to v_2$；$v_1,v_2$ 红色，$s$ 和其余节点为灰色。



<!-- page: 52 -->

Blocking-Flow Algorithm

Two types of augmentations.
• Normal: length of shortest path does not change.
• Special: length of shortest path strictly increases.

Phase of normal augmentations.
• Explicitly maintain level graph 𝐿𝐺.
• Start at 𝑠, advance along an edge in 𝐿𝐺until reach 𝑡or get
stuck.
• If reach 𝑡, augment and update 𝐿𝐺.
• If get stuck, delete node from 𝐿𝐺and go to previous node.

52



原图无中间节点标签，这里按位置记为 $u_1,v_1$（第1层上、下）、$u_2,v_2$（第2层上、下）。源点 $s$ 在第0层，汇点 $t$ 在第3层。

**advance**：图中第2层下节点 $v_2$ 不再显示。剩余有向边为 $s\to u_1,s\to v_1,v_1\to u_2,u_2\to t$。黑色粗线路径 $s\to v_1\to u_2\to t$；红色节点 $v_1,u_2,t$，其余为灰色。



<!-- page: 53 -->

Blocking-Flow Algorithm

Two types of augmentations.
• Normal: length of shortest path does not change.
• Special: length of shortest path strictly increases.

Phase of normal augmentations.
• Explicitly maintain level graph 𝐿𝐺.
• Start at 𝑠, advance along an edge in 𝐿𝐺until reach 𝑡or get
stuck.
• If reach 𝑡, augment and update 𝐿𝐺.
• If get stuck, delete node from 𝐿𝐺and go to previous node.

53

<!-- page: 54 -->

Blocking-Flow Algorithm

Two types of augmentations.
• Normal: length of shortest path does not change.
• Special: length of shortest path strictly increases.

Phase of normal augmentations.
• Explicitly maintain level graph 𝐿𝐺.
• Start at 𝑠, advance along an edge in 𝐿𝐺until reach 𝑡or get
stuck.
• If reach 𝑡, augment and update 𝐿𝐺.
• If get stuck, delete node from 𝐿𝐺and go to previous node.

54

<!-- page: 55 -->

Blocking-Flow Algorithm

Two types of augmentations.
• Normal: length of shortest path does not change.
• Special: length of shortest path strictly increases.

Phase of normal augmentations.
• Explicitly maintain level graph 𝐿𝐺.
• Start at 𝑠, advance along an edge in 𝐿𝐺until reach 𝑡or get
stuck.
• If reach 𝑡, augment and update 𝐿𝐺.
• If get stuck, delete node from 𝐿𝐺and go to previous node.

55

<!-- page: 56 -->

Blocking-Flow Algorithm

Two types of augmentations.
• Normal: length of shortest path does not change.
• Special: length of shortest path strictly increases.

Phase of normal augmentations.
• Explicitly maintain level graph 𝐿𝐺.
• Start at 𝑠, advance along an edge in 𝐿𝐺until reach 𝑡or get
stuck.
• If reach 𝑡, augment and update 𝐿𝐺.
• If get stuck, delete node from 𝐿𝐺and go to previous node.

56

<!-- page: 57 -->

Dinitz’ Algorithm

Initialize (𝐺, 𝑓)
----------------------------------
𝐿𝐺←level-graph of 𝐺𝑓.
𝑃←∅.
Goto Advance (𝑠).

Advance (𝑣)
-----------------------------------------
If 𝑣= 𝑡

Augment (𝑃).
Remove saturated edge from 𝐿𝐺.
𝑃←∅.
Goto Advance (𝑠)

Retreat (𝑣)
------------------------------------------------
If 𝑣= 𝑠

If there exists edge (𝑣, 𝑤) ∈𝐿𝐺

Stop.
Else

Add edge (𝑣, 𝑤) to 𝑃.
Goto Advance (𝑤).
Else

Delete 𝑣(and all incident edges) from 𝐿𝐺.
Remove last edge (𝑢, 𝑣) from 𝑃.
Goto Advance (𝑢)

Goto Retreat (𝑣).

57
