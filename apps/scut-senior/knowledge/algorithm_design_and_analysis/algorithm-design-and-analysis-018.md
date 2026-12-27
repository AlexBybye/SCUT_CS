---
source_id: algorithm-design-and-analysis-018
course_id: algorithm_design_and_analysis
title: 5-greedy
original_file: "学科资料/算法设计与分析/PPT-英文版/5-greedy-2.pdf"
document_role: note
year: 
locator_type: page
---

# 5-greedy

<!-- page: 1 -->

Design and Analysis of Algorithms

Greedy Algorithms

Si  Wu

School of CSE, SCUT

cswusi@scut.edu.cn

TA: 1684350406@qq.com

<!-- page: 2 -->

Topics

• Dijkstra’s Algorithm
• Minimum Spanning Trees
• Prim’s Algorithm
• Kruskal’s Algorithms

<!-- page: 3 -->

Single-Pair Shortest Path Problem

Problem. Given a digraph 𝐺= 𝑉, 𝐸, edge lengths 𝑙𝑒≥0,
source 𝑠∈𝑉, and destination 𝑡∈𝑉, find a shortest directed path
from 𝑠 to 𝑡.



有向加权图：顶点 0（source s）、1、2、3、4、5、6、7。

| 边 | 权重 |
|---|---:|
| $0\to1$ | 5 |
| $0\to7$ | 8 |
| $0\to4$ | 9 |
| $1\to3$ | 15 |
| $1\to7$ | 4 |
| $1\to2$ | 12 |
| $7\to2$ | 7 |
| $7\to5$ | 6 |
| $4\to7$ | 5 |
| $4\to5$ | 4 |
| $4\to6$ | 20 |
| $5\to2$ | 1 |
| $5\to6$ | 13 |
| $2\to3$ | 3 |
| $2\to6$ | 11 |
| $3\to6$ | 9 |

6 = destination t。粗黑箭头为路径 $0\to4\to5\to2\to6$。

length of path = $9+4+1+11=25$



<!-- page: 4 -->

Single-Source Shortest Path Problem

Problem. Given a digraph 𝐺= 𝑉, 𝐸, edge lengths 𝑙𝑒≥0,
source 𝑠∈𝑉, find a shortest directed path from 𝑠 to every node.



有向加权图：顶点 0（source s）、1、2、3、4、5、6、7。

| 边 | 权重 |
|---|---:|
| $0\to1$ | 5 |
| $0\to7$ | 8 |
| $0\to4$ | 9 |
| $1\to3$ | 15 |
| $1\to7$ | 4 |
| $1\to2$ | 12 |
| $7\to2$ | 7 |
| $7\to5$ | 6 |
| $4\to7$ | 5 |
| $4\to5$ | 4 |
| $4\to6$ | 20 |
| $5\to2$ | 1 |
| $5\to6$ | 13 |
| $2\to3$ | 3 |
| $2\to6$ | 11 |
| $3\to6$ | 9 |

shortest-paths tree（粗黑箭头）：$0\to1,\ 0\to7,\ 0\to4,\ 4\to5,\ 5\to2,\ 2\to3,\ 2\to6$。



<!-- page: 5 -->

Car Navigation

Single-destination shortest paths problem.

图为 Mio 车载 GPS 导航设备的地图和路线指引示例。屏幕显示道路网络与橙色导航路线，车辆位置箭头、前方转向及车道提示，以及停车（P）、餐饮等地点标记。界面可见提示：Left: Bird Ave；250yd；DTG 1.9 mi；55；185 West San Carlos Street (CA-82)。地图标注 Bird Ave、Sunol-Midtown、W Santa Clara St、Almaden Blvd、CA-87、280。

<!-- page: 6 -->

Dijkstra’s Algorithm for Single-
Source Shortest Path Problem

Greedy approach. Maintain a set of explored nodes 𝑆 for which
algorithm has determined 𝑑𝑢= length of a shortest 𝑠→𝑢 path.
• Initialize 𝑆←𝑠, 𝑑𝑠= 0.
• Repeatedly choose unexplored node 𝑣∉𝑆 which minimizes
𝜋𝑣=
min
𝑒= 𝑢,𝑣:𝑢∈𝑆𝑑𝑢+ 𝑙𝑒
add 𝑣 to 𝑆, set 𝑑𝑣= 𝜋𝑣.

The length of a shortest path from 𝒔
to some node 𝒖 in explored part 𝑺,
followed by a single edge 𝒆= 𝒖, 𝒗.



有向图中顶点 $s,u,v$ 有原标号；其余节点以辅助字母记为 $a,b,c,d,e,t$。边：$s\to a,\ s\to b,\ a\to u,\ b\to c,\ b\to d,\ u\to c,\ u\to v,\ c\to v,\ c\to t,\ d\to e,\ e\to t,\ v\to t$。

图中蓝色区域是集合 $S=\{s,a,b,u,c,d\}$，$v,e,t$ 在区域外。标记 $d[u]$ 在 $u$ 上，边 $u\to v$ 标记为 $\ell_e$。



<!-- page: 7 -->

Dijkstra’s Algorithm for Single-
Source Shortest Path Problem
Greedy approach. Maintain a set of explored nodes 𝑆 for which
algorithm has determined 𝑑𝑢= length of a shortest 𝑠→𝑢 path.
• Initialize 𝑆←𝑠, 𝑑𝑠= 0.
• Repeatedly choose unexplored node 𝑣∉𝑆 which minimizes
𝜋𝑣=
min
𝑒= 𝑢,𝑣:𝑢∈𝑆𝑑𝑢+ 𝑙𝑒
add 𝑣 to 𝑆, set 𝑑𝑣= 𝜋𝑣.

The length of a shortest path from 𝒔
to some node 𝒖 in explored part 𝑺,
followed by a single edge 𝒆= 𝒖, 𝒗.

• To recover path, set 𝑝𝑟𝑒𝑑𝑣←𝑒 that achieves min.



有向图中顶点 $s,u,v$ 有原标号；其余节点以辅助字母记为 $a,b,c,d,e,t$。边：$s\to a,\ s\to b,\ a\to u,\ b\to c,\ b\to d,\ u\to c,\ u\to v,\ c\to v,\ c\to t,\ d\to e,\ e\to t,\ v\to t$。

蓝色区域扩展至 $S=\{s,a,b,u,c,d,v\}$；$e,t$ 在区域外。边 $u\to v$ 以粗蓝箭头高亮并标记为 $\ell_e$；$u,v$ 上方分别标记 $d[u],d[v]$。



<!-- page: 8 -->

Dijkstra’s Algorithm: Proof of
Correctness
For each node 𝑢∈𝑆: 𝑑𝑢= length of a shortest 𝑠→𝑢 path.
Pf. By induction on 𝑆
Base case: 𝑆= 1 is easy since 𝑆= {𝑠} and 𝑑𝑠= 0.
Inductive hypothesis: Assume true for 𝑆≥1.
•
Let 𝑣 be next node added to 𝑆, and let (𝑢, 𝑣) be the final edge.
•
A shortest 𝑠→𝑢 path plus (𝑢, 𝑣) is an 𝑠→𝑣 path of length 𝜋𝑣.
•
Consider any other 𝑠→𝑣 path 𝑃. We show that
it is no shorter than 𝜋𝑣.
•
Let 𝑒= (𝑥, 𝑦) be the first edge in 𝑃 that
leaves 𝑆, and let 𝑃′ be the sub-path to 𝑥.
•
The length of 𝑃 is already ≥𝜋𝑣
as soon as it reaches 𝑦:

𝑙𝑃≥𝑙𝑃′ + 𝑙𝑒≥𝑑𝑥+ 𝑙𝑒≥𝜋𝑦≥𝜋𝑣

Dijkstra chose
𝑣instead of 𝑦

Non-negative
lengths

Inductive
hypothesis

Definition of
𝜋𝑦

蓝色阴影区域为集合 $S$，含 $s,x,u$；$y,v$ 在区域外。黑实线表示 $s\rightsquigarrow u\to v$。橙色虚线表示路径 $P$，其从 $s\rightsquigarrow x$ 的前段标为 $P'$，跨出 $S$ 的边 $x\to y$ 标为 $e$，再沿虚线从 $y\rightsquigarrow v$。

<!-- page: 9 -->

Dijkstra’s Algorithm Demo

• Initialize 𝑆←{𝑠} and 𝑑[𝑠] ←0.
• Repeatedly choose unexplored node 𝑣∉𝑆 which minimizes
𝜋𝑣=
min
𝑒= 𝑢,𝑣:𝑢∈𝑆𝑑𝑢+ 𝑙𝑒
Add 𝑣 to 𝑆; set 𝑑[𝑣] ←𝜋𝑣 and 𝑝𝑟𝑒𝑑𝑣← argmin.

The length of a shortest path
from 𝑠to some node u in
explored part 𝑆, followed by
a single edge 𝑒= 𝑢, 𝑣.



六顶点有向图（仅 $s$ 为原图标号；转写时将左下、中上、中下、右上、右下依次记为 $a,b,c,d,e$）。边为 $s\to b$, $s\to a$, $s\to c$, $a\to c$, $c\to b$, $c\to e$, $b\to d$, $e\to b$, $e\to d$。

| 边 | 权重 |
|---|---:|
| $s\to b$ | 16 |
| $s\to a$ | 4 |
| $s\to c$ | 8 |
| $a\to c$ | 3 |
| $c\to b$ | 7 |
| $c\to e$ | 1 |
| $b\to d$ | 2 |
| $e\to b$ | 5 |
| $e\to d$ | 6 |

图中标记 $d[s]\to0$，$S\to s$（仅 $s$ 在蓝色集合中）。



<!-- page: 10 -->

Dijkstra’s Algorithm Demo

• Initialize 𝑆←{𝑠} and 𝑑[𝑠] ←0.
• Repeatedly choose unexplored node 𝑣∉𝑆 which minimizes
𝜋𝑣=
min
𝑒= 𝑢,𝑣:𝑢∈𝑆𝑑𝑢+ 𝑙𝑒
Add 𝑣 to 𝑆; set 𝑑[𝑣] ←𝜋𝑣 and 𝑝𝑟𝑒𝑑𝑣← argmin.

The length of a shortest path
from 𝑠to some node u in
explored part 𝑆, followed by
a single edge 𝑒= 𝑢, 𝑣.



六顶点有向图（仅 $s$ 为原图标号；转写时将左下、中上、中下、右上、右下依次记为 $a,b,c,d,e$）。边为 $s\to b$, $s\to a$, $s\to c$, $a\to c$, $c\to b$, $c\to e$, $b\to d$, $e\to b$, $e\to d$。

标记 $d[s]\to0$，$S\to s$；蓝色集合仅有 $s$。本步图中标注的边权为 $s\to b:16$, $s\to a:4$, $s\to c:8$，其他边权本图未标。

计算候选：$b:0+16=16$；$a:0+4=4$（4 被红圈标出）；$c:0+8=8$。



<!-- page: 11 -->

Dijkstra’s Algorithm Demo

• Initialize 𝑆←{𝑠} and 𝑑[𝑠] ←0.
• Repeatedly choose unexplored node 𝑣∉𝑆 which minimizes
𝜋𝑣=
min
𝑒= 𝑢,𝑣:𝑢∈𝑆𝑑𝑢+ 𝑙𝑒
Add 𝑣 to 𝑆; set 𝑑[𝑣] ←𝜋𝑣 and 𝑝𝑟𝑒𝑑𝑣← argmin.

The length of a shortest path
from 𝑠to some node u in
explored part 𝑆, followed by
a single edge 𝑒= 𝑢, 𝑣.



六顶点有向图（仅 $s$ 为原图标号；转写时将左下、中上、中下、右上、右下依次记为 $a,b,c,d,e$）。边为 $s\to b$, $s\to a$, $s\to c$, $a\to c$, $c\to b$, $c\to e$, $b\to d$, $e\to b$, $e\to d$。

本步左下节点原图标为 $v$（即上文辅助字母 $a$），蓝色集合 $S=\{s,v\}$。蓝色粗箭头 $s\to v$ 标注 $pred[v]$；$s$ 的距离为0，$v$ 的距离为4。

本步图中标注的边权：$s\to b:16$, $s\to c:8$, $v\to c:3$。计算候选：$b:0+16=16$；$c:4+3=7$（7 被红圈标出），$0+8=8$。



<!-- page: 12 -->

Dijkstra’s Algorithm Demo

• Initialize 𝑆←{𝑠} and 𝑑[𝑠] ←0.
• Repeatedly choose unexplored node 𝑣∉𝑆 which minimizes
𝜋𝑣=
min
𝑒= 𝑢,𝑣:𝑢∈𝑆𝑑𝑢+ 𝑙𝑒
Add 𝑣 to 𝑆; set 𝑑[𝑣] ←𝜋𝑣 and 𝑝𝑟𝑒𝑑𝑣← argmin.

The length of a shortest path
from 𝑠to some node u in
explored part 𝑆, followed by
a single edge 𝑒= 𝑢, 𝑣.



六顶点有向图（仅 $s$ 为原图标号；转写时将左下、中上、中下、右上、右下依次记为 $a,b,c,d,e$）。边为 $s\to b$, $s\to a$, $s\to c$, $a\to c$, $c\to b$, $c\to e$, $b\to d$, $e\to b$, $e\to d$。

蓝色集合 $S=\{s,a,c\}$，蓝色粗箭头为 $s\to a\to c$。集合内距离：$d[s]=0,d[a]=4,d[c]=7$。

本步标注的边权：$s\to b:16$, $c\to b:7$, $c\to e:1$；候选距离：$b:0+16=16,\ 7+7=14$；$e:7+1=8$（8 被红圈标出）。



<!-- page: 13 -->

Dijkstra’s Algorithm Demo

• Initialize 𝑆←{𝑠} and 𝑑[𝑠] ←0.
• Repeatedly choose unexplored node 𝑣∉𝑆 which minimizes
𝜋𝑣=
min
𝑒= 𝑢,𝑣:𝑢∈𝑆𝑑𝑢+ 𝑙𝑒
Add 𝑣 to 𝑆; set 𝑑[𝑣] ←𝜋𝑣 and 𝑝𝑟𝑒𝑑𝑣← argmin.

The length of a shortest path
from 𝑠to some node u in
explored part 𝑆, followed by
a single edge 𝑒= 𝑢, 𝑣.



六顶点有向图（仅 $s$ 为原图标号；转写时将左下、中上、中下、右上、右下依次记为 $a,b,c,d,e$）。边为 $s\to b$, $s\to a$, $s\to c$, $a\to c$, $c\to b$, $c\to e$, $b\to d$, $e\to b$, $e\to d$。

蓝色集合 $S=\{s,a,c,e\}$，蓝色粗箭头为 $s\to a\to c\to e$。集合内距离 $d[s]=0,d[a]=4,d[c]=7,d[e]=8$。

本步标注的边权：$s\to b:16$, $c\to b:7$, $e\to b:5$, $e\to d:6$；候选距离：$b:0+16=16,\ 7+7=14,\ 8+5=13$（13 被红圈标出）；$d:8+6=14$。



<!-- page: 14 -->

Dijkstra’s Algorithm Demo

• Initialize 𝑆←{𝑠} and 𝑑[𝑠] ←0.
• Repeatedly choose unexplored node 𝑣∉𝑆 which minimizes
𝜋𝑣=
min
𝑒= 𝑢,𝑣:𝑢∈𝑆𝑑𝑢+ 𝑙𝑒
Add 𝑣 to 𝑆; set 𝑑[𝑣] ←𝜋𝑣 and 𝑝𝑟𝑒𝑑𝑣← argmin.

The length of a shortest path
from 𝑠to some node u in
explored part 𝑆, followed by
a single edge 𝑒= 𝑢, 𝑣.



约定图中六个顶点：上排从左至右 $s,a,b$；下排从左至右 $v,c,d$（未标字母者为便于文字表示而临时命名）。有向边为 $s\to a,s\to v,s\to c,v\to c,c\to a,c\to d,d\to a,a\to b,d\to b$。

蓝色集合 $S=\{s,v,c,d,a\}$，各顶点红色距离为 $s:0,v:4,c:7,d:8,a:13$；$b$ 尚未加入。蓝色已选有向边：$s\to v, v\to c,c\to d,d\to a$。到 $b$ 的两条候选边为 $a\to b$（权重 2）和 $d\to b$（权重 6）。比较 $13+2=15$ 与 $8+6=14$，选择被圈出的较小值 $14$。



<!-- page: 15 -->

Dijkstra’s Algorithm Demo

• Initialize 𝑆←{𝑠} and 𝑑[𝑠] ←0.
• Repeatedly choose unexplored node 𝑣∉𝑆 which minimizes
𝜋𝑣=
min
𝑒= 𝑢,𝑣:𝑢∈𝑆𝑑𝑢+ 𝑙𝑒
Add 𝑣 to 𝑆; set 𝑑[𝑣] ←𝜋𝑣 and 𝑝𝑟𝑒𝑑𝑣← argmin.

The length of a shortest path
from 𝑠to some node u in
explored part 𝑆, followed by
a single edge 𝑒= 𝑢, 𝑣.



约定图中六个顶点：上排从左至右 $s,a,b$；下排从左至右 $v,c,d$（未标字母者为便于文字表示而临时命名）。有向边为 $s\to a,s\to v,s\to c,v\to c,c\to a,c\to d,d\to a,a\to b,d\to b$。

蓝色集合 $S$ 已覆盖六个顶点。最终顶点距离：$s:0,a:13,b:14,v:4,c:7,d:8$。蓝色选中有向边为 $s\to v,v\to c,c\to d,d\to a,d\to b$；其余边均为灰色。



<!-- page: 16 -->

Dijkstra’s Algorithm: Efficient
Implementation

Critical optimization 1. For each unexplored node 𝑣∉𝑆: explicitly
maintain 𝜋[𝑣] instead of computing directly from definition

𝜋𝑣=
min
𝑒= 𝑢,𝑣:𝑢∈𝑆𝑑𝑢+ 𝑙𝑒
• For each 𝑣∉𝑆: 𝜋𝑣can only decrease (because 𝑆only
increases).
• More specifically, suppose 𝑢is added to 𝑆and there is an edge
𝑒= (𝑢, 𝑣) leaving 𝑢. Then, it suffices to update:

𝜋[𝑣] ←min{𝜋𝑣, 𝜋𝑢+ 𝑙𝑒}
Recall: for each 𝑢∈𝑆, 𝜋𝑢= 𝑑𝑢=length of shortest 𝑠→𝑢
path.
Critical optimization 2. Use a min-oriented priority queue (PQ) to
choose an unexplored node that minimizes 𝜋[𝑣].

<!-- page: 17 -->

Dijkstra’s Algorithm: Efficient
Implementation

Implementation.
•
Algorithm stores 𝜋[𝑣] for each node 𝑣.
•
Priority Queue (PQ) stores unexplored nodes, using 𝜋[. ] as priorities.
•
Once 𝑢 is deleted from the PQ, 𝜋𝑢= length of a shortest 𝑠→𝑢 path.

Dijkstra (𝑉, 𝐸, 𝑙, 𝑠)
Create an empty priority queue PQ.
for each 𝑣≠𝑠: 𝜋𝑣←∞, 𝑝𝑟𝑒𝑑𝑣←𝑛𝑢𝑙𝑙; 𝜋𝑠←0.
for each 𝑣∈𝑉: Insert (PQ, 𝑣, 𝜋𝑣).
while Is-Not-Empty (PQ)

𝑢← Del-Min (PQ).
for each edge 𝑒= (𝑢, 𝑣) ∈𝐸leaving u:

if 𝜋𝑣> 𝜋𝑢+ 𝑙𝑒

Decrease-Key (PQ, 𝑣, 𝜋𝑢+ 𝑙𝑒).
             𝜋𝑣←𝜋𝑢+ 𝑙𝑒; 𝑝𝑟𝑒𝑑𝑣←𝑒.

<!-- page: 18 -->

Dijkstra’s Algorithm Demo
(Efficient Implementation)

Initialization.
• For all 𝑣≠𝑠: 𝜋[𝑣] ←∞.
• For all 𝑣≠𝑠: 𝑝𝑟𝑒𝑑[𝑣] ←𝑛𝑢𝑙𝑙.
• S ←∅ and 𝜋[𝑠] ←0.



约定图中六个顶点：上排从左至右 $s,a,b$；下排从左至右 $v,c,d$（未标字母者为便于文字表示而临时命名）。有向边为 $s\to a,s\to v,s\to c,v\to c,c\to a,c\to d,d\to a,a\to b,d\to b$。

图左上初始标注 $\pi[s]\longrightarrow 0$。各有向边权重：

| 边 | 权重 |
|---|---:|
| $s\to a$ | 16 |
| $s\to v$ | 4 |
| $s\to c$ | 8 |
| $v\to c$ | 3 |
| $c\to a$ | 7 |
| $c\to d$ | 1 |
| $d\to a$ | 5 |
| $a\to b$ | 2 |
| $d\to b$ | 6 |



<!-- page: 19 -->

Dijkstra’s Algorithm Demo
(Efficient Implementation)

Basic step. Choose unexplored node 𝑢≠𝑠with minimum 𝜋[𝑢].
• Add 𝑢to 𝑆.
• For each edge e = (𝑢, 𝑣) leaving 𝑢, if 𝜋𝑣> 𝜋𝑢+ 𝑙𝑒then:
- 𝜋[𝑣] ←𝜋𝑢+ 𝑙𝑒.
- 𝑝𝑟𝑒𝑑[𝑣] ←𝑒.



约定图中六个顶点：上排从左至右 $s,a,b$；下排从左至右 $v,c,d$（未标字母者为便于文字表示而临时命名）。有向边为 $s\to a,s\to v,s\to c,v\to c,c\to a,c\to d,d\to a,a\to b,d\to b$。

图左上初始标注 $\pi[s]\longrightarrow 0$。各有向边权重：

| 边 | 权重 |
|---|---:|
| $s\to a$ | 16 |
| $s\to v$ | 4 |
| $s\to c$ | 8 |
| $v\to c$ | 3 |
| $c\to a$ | 7 |
| $c\to d$ | 1 |
| $d\to a$ | 5 |
| $a\to b$ | 2 |
| $d\to b$ | 6 |



<!-- page: 20 -->

Dijkstra’s Algorithm Demo
(Efficient Implementation)

Basic step. Choose unexplored node 𝑢≠𝑠with minimum 𝜋[𝑢].
• Add 𝑢to 𝑆.
• For each edge e = (𝑢, 𝑣) leaving 𝑢, if 𝜋𝑣> 𝜋𝑢+ 𝑙𝑒then:
- 𝜋[𝑣] ←𝜋𝑢+ 𝑙𝑒.
- 𝑝𝑟𝑒𝑑[𝑣] ←𝑒.



约定图中六个顶点：上排从左至右 $s,a,b$；下排从左至右 $v,c,d$（未标字母者为便于文字表示而临时命名）。有向边为 $s\to a,s\to v,s\to c,v\to c,c\to a,c\to d,d\to a,a\to b,d\to b$。

蓝色覆盖所有顶点，红色距离标签依次为 $s:0,a:13,b:14,v:4,c:7,d:8$，其中 $b$ 的 14 被圈出。蓝色边：$s\to v,v\to c,c\to d,d\to a,d\to b$；其余边为灰色。



<!-- page: 21 -->

Cycles and Cuts

Def. A path is a sequence of edges which connects a sequence of
nodes.
Def. A cycle is a path with no repeated nodes or edges other than
the starting and ending nodes.



图为八顶点无向图，顶点编号 1–8。完整边集为 $E=\{(1,2),(2,3),(3,4),(4,5),(5,6),(6,1),(1,7),(6,7),(7,8),(5,8),(4,8),(5,7),(6,3),(5,3)\}$。

红色加亮回路（cycle） $C=\{(1,2),(2,3),(3,4),(4,5),(5,6),(6,1)\}$，即 $1\to2\to3\to4\to5\to6\to1$。



<!-- page: 22 -->

Cycles and Cuts

Def. A cut is a partition of the nodes into two nonempty subset 𝑆
and 𝑉−𝑆.
Def. The cutset determined by a cut is the set of edges that have
one endpoint in each subset of the partition.



图为八顶点无向图，顶点编号 1–8。完整边集为 $E=\{(1,2),(2,3),(3,4),(4,5),(5,6),(6,1),(1,7),(6,7),(7,8),(5,8),(4,8),(5,7),(6,3),(5,3)\}$。

黑色顶点为割 $S=\{4,5,8\}$，另一侧为 $V\setminus S=\{1,2,3,6,7\}$。蓝色为所有跨越该割的边，cutset $D=\{(3,4),(3,5),(5,6),(5,7),(8,7)\}$。



<!-- page: 23 -->

Cycle-Cut Intersection

Proposition. A cycle and a cutset intersect in an even number of
edges.



图为八顶点无向图，顶点编号 1–8。完整边集为 $E=\{(1,2),(2,3),(3,4),(4,5),(5,6),(6,1),(1,7),(6,7),(7,8),(5,8),(4,8),(5,7),(6,3),(5,3)\}$。

黑色顶点 $S=\{4,5,8\}$；蓝色割集（cutset） $D=\{(3,4),(3,5),(5,6),(5,7),(8,7)\}$；红色回路（cycle） $C=\{(1,2),(2,3),(3,4),(4,5),(5,6),(6,1)\}$。

intersection $C\cap D=\{(3,4),(5,6)\}$。



<!-- page: 24 -->

Spanning Tree Definition

Def. Let 𝐻= (𝑉, 𝑇) be a subgraph of an undirected graph 𝐺=
(𝑉, 𝐸). 𝐻 is a spanning tree of 𝐺 if 𝐻 is both acyclic and
connected.



约定顶点 $A$ 为最左端，$B$ 为左上，$C$ 为左中，$D$ 为左下，$E$ 为中央，$F$ 为右中，$G$ 为右上，$H$ 为右下。

原图 graph $G=(V,E)$，其中 $V=\{A,B,C,D,E,F,G,H\}$，$E=\{AB,AC,AD,BG,CD,CE,CG,DE,DH,EF,EG,EH,FG,FH\}$。粗黑边组成 spanning tree $H=(V,T)$，$T=\{AB,AC,CD,CE,EF,FG,FH\}$；其余为细灰边。



<!-- page: 25 -->

Spanning Tree Properties

Proposition. Let 𝐻= (𝑉, 𝑇) be a subgraph of an undirected graph 𝐺=
(𝑉, 𝐸). Then, the following are equivalent:
•
𝐻 is a spanning tree of 𝐺.
•
𝐻is acyclic and connected.
•
𝐻is connected and has 𝑛−1 edges.
•
𝐻is acyclic and has 𝑛−1 edges.
•
𝐻is minimally connected: removal of any edge disconnects it.
•
𝐻is maximally acyclic: addition of any edge creates a cycle.



约定顶点 $A$ 为最左端，$B$ 为左上，$C$ 为左中，$D$ 为左下，$E$ 为中央，$F$ 为右中，$G$ 为右上，$H$ 为右下。

原图 graph $G=(V,E)$，其中 $V=\{A,B,C,D,E,F,G,H\}$，$E=\{AB,AC,AD,BG,CD,CE,CG,DE,DH,EF,EG,EH,FG,FH\}$。粗黑边组成 spanning tree $H=(V,T)$，$T=\{AB,AC,CD,CE,EF,FG,FH\}$；其余为细灰边。



<!-- page: 26 -->

Minimum Spanning Tree (MST)

Def. Given a connected, undirected graph 𝐺= (𝑉, 𝐸) with edge
costs 𝑐𝑒, a minimum spanning tree (𝑉, 𝑇) is a spanning tree of 𝐺
such that the sum of the edge costs in 𝑇 is minimized.



约定顶点 $A$ 为最左端，$B$ 为左上，$C$ 为左中，$D$ 为左下，$E$ 为中央，$F$ 为右中，$G$ 为右上，$H$ 为右下。

| 边 | 权重 | 是否为粗黑选中边 |
|---|---:|---|
| AB | 4 | 是 |
| AC | 6 | 是 |
| AD | 16 | 否 |
| BG | 24 | 否 |
| CD | 8 | 是 |
| CE | 5 | 是 |
| CG | 23 | 否 |
| DE | 10 | 否 |
| DH | 21 | 否 |
| EF | 11 | 是 |
| EG | 18 | 否 |
| EH | 14 | 否 |
| FG | 9 | 是 |
| FH | 7 | 是 |

MST cost = $50=4+6+8+5+11+9+7$。



<!-- page: 27 -->

Prim’s Algorithm

Initialize 𝑆= any node, 𝑇= ∅.
Repeat 𝑛−1 times:
• Add to 𝑇 a min-weight edge with one endpoint in 𝑆.
• Add new node to 𝑆.

Theorem. Prim’s algorithm computes an MST.



约定同一矩形图上排从左至右为 $A,B,C,D$，下排为 $E,F,G,H$（原图未命名）。图中有水平边 $AB,BC,CD,EF,FG,GH$；竖直边 $AE,BF,CG,DH$；斜边 $AF,BG,DG$。

蓝色阴影集合 $S=\{B,C,D,F,G,H\}$，$A,E$ 在集合外。粗蓝色选中边为 $BC,CD,DH,HG,GF$（即沿上排向右、右侧向下、再沿下排向左的路径）；其余边为灰色。



<!-- page: 28 -->

Prim’s Algorithm: Implementation

Implementation almost identical to Dijkstra’s algorithm.

Prim (𝑉, 𝐸, 𝑐)
Create an empty priority queue 𝑃𝑄.
𝑆←∅, 𝑇←∅.
𝑠← any node in 𝑉.
for each 𝑣≠𝑠: 𝜋𝑣←∞, 𝑝𝑟𝑒𝑑𝑣←𝑛𝑢𝑙𝑙; 𝜋[𝑠] ←0.
for each 𝑣∈𝑉: Insert (𝑃𝑄, 𝑣, 𝜋𝑣),
while Is-Not-Empty (𝑃𝑄)

𝝅𝒗= weight of cheapest
known edge between 𝒗and 𝑺.

𝑢← Del-Min (𝑃𝑄).
𝑆←𝑆∪𝑢, 𝑇←𝑇∪{𝑝𝑟𝑒𝑑[𝑢]}.
for each edge 𝑒= (𝑢, 𝑣) ∈𝐸with 𝑣∉𝑆:

if 𝑐𝑒< 𝜋𝑣

Decrease-Key (𝑃𝑄, 𝑣, 𝑐𝑒).
            𝜋𝑣←𝑐𝑒; 𝑝𝑟𝑒𝑑[𝑣] ←𝑒.

<!-- page: 29 -->

Prim’s Algorithm Demo

Initialize S=any node, 𝑇= ∅
Repeat n-1 times:
•
Add to T a min-weight edge with one endpoint in S.
•
Add new node to S.



约定同一矩形图上排从左至右为 $A,B,C,D$，下排为 $E,F,G,H$（原图未命名）。图中有水平边 $AB,BC,CD,EF,FG,GH$；竖直边 $AE,BF,CG,DH$；斜边 $AF,BG,DG$。

| 边 | 权重 | 边 | 权重 |
|---|---:|---|---:|
| $AB$ | 7 | $BC$ | 3 |
| $CD$ | 11 | $EF$ | 4 |
| $FG$ | 13 | $GH$ | 2 |
| $AE$ | 1 | $BF$ | 8 |
| $CG$ | 5 | $DH$ | 9 |
| $AF$ | 6 | $BG$ | 12 |
| $DG$ | 10 | | |



<!-- page: 30 -->

Prim’s Algorithm Demo

Initialize S=any node, 𝑇= ∅
Repeat n-1 times:
•
Add to T a min-weight edge with one endpoint in S.
•
Add new node to S.

<!-- page: 31 -->

Prim’s Algorithm Demo

Initialize S=any node, 𝑇= ∅
Repeat n-1 times:
•
Add to T a min-weight edge with one endpoint in S.
•
Add new node to S.

<!-- page: 32 -->

Prim’s Algorithm Demo

Initialize S=any node, 𝑇= ∅
Repeat n-1 times:
•
Add to T a min-weight edge with one endpoint in S.
•
Add new node to S.



约定同一矩形图上排从左至右为 $A,B,C,D$，下排为 $E,F,G,H$（原图未命名）。图中有水平边 $AB,BC,CD,EF,FG,GH$；竖直边 $AE,BF,CG,DH$；斜边 $AF,BG,DG$。

蓝色阴影集合 $S=\{B,C\}$，当前蓝色已选边 $BC$。

图示跨越集合边界的候选边（括号为权重）：$AB(7),CD(11),BF(8),BG(12),CG(5)$。



<!-- page: 33 -->

Prim’s Algorithm Demo

Initialize S=any node, 𝑇= ∅
Repeat n-1 times:
•
Add to T a min-weight edge with one endpoint in S.
•
Add new node to S.



约定同一矩形图上排从左至右为 $A,B,C,D$，下排为 $E,F,G,H$（原图未命名）。图中有水平边 $AB,BC,CD,EF,FG,GH$；竖直边 $AE,BF,CG,DH$；斜边 $AF,BG,DG$。

蓝色阴影集合 $S=\{B,C\}$，当前蓝色已选边 $BC$。

本图深蓝色加亮下一条待加入的边：$CG$（权重 5），另一端顶点尚不在阴影集合中。



<!-- page: 34 -->

Prim’s Algorithm Demo

Initialize S=any node, 𝑇= ∅
Repeat n-1 times:
•
Add to T a min-weight edge with one endpoint in S.
•
Add new node to S.



约定同一矩形图上排从左至右为 $A,B,C,D$，下排为 $E,F,G,H$（原图未命名）。图中有水平边 $AB,BC,CD,EF,FG,GH$；竖直边 $AE,BF,CG,DH$；斜边 $AF,BG,DG$。

蓝色阴影集合 $S=\{B,C,G\}$，当前蓝色已选边 $BC,CG$。

图示跨越集合边界的候选边（括号为权重）：$AB(7),CD(11),BF(8),DG(10),FG(13),GH(2)$。



<!-- page: 35 -->

Prim’s Algorithm Demo

Initialize S=any node, 𝑇= ∅
Repeat n-1 times:
•
Add to T a min-weight edge with one endpoint in S.
•
Add new node to S.



约定同一矩形图上排从左至右为 $A,B,C,D$，下排为 $E,F,G,H$（原图未命名）。图中有水平边 $AB,BC,CD,EF,FG,GH$；竖直边 $AE,BF,CG,DH$；斜边 $AF,BG,DG$。

蓝色阴影集合 $S=\{B,C,G\}$，当前蓝色已选边 $BC,CG$。

本图深蓝色加亮下一条待加入的边：$GH$（权重 2），另一端顶点尚不在阴影集合中。



<!-- page: 36 -->

Prim’s Algorithm Demo

Initialize S=any node, 𝑇= ∅
Repeat n-1 times:
•
Add to T a min-weight edge with one endpoint in S.
•
Add new node to S.



约定同一矩形图上排从左至右为 $A,B,C,D$，下排为 $E,F,G,H$（原图未命名）。图中有水平边 $AB,BC,CD,EF,FG,GH$；竖直边 $AE,BF,CG,DH$；斜边 $AF,BG,DG$。

蓝色阴影集合 $S=\{B,C,G,H\}$，当前蓝色已选边 $BC,CG,GH$。

图示跨越集合边界的候选边（括号为权重）：$AB(7),CD(11),BF(8),DG(10),FG(13),DH(9)$。



<!-- page: 37 -->

Prim’s Algorithm Demo

Initialize S=any node, 𝑇= ∅
Repeat n-1 times:
•
Add to T a min-weight edge with one endpoint in S.
•
Add new node to S.



约定同一矩形图上排从左至右为 $A,B,C,D$，下排为 $E,F,G,H$（原图未命名）。图中有水平边 $AB,BC,CD,EF,FG,GH$；竖直边 $AE,BF,CG,DH$；斜边 $AF,BG,DG$。

蓝色阴影集合 $S=\{B,C,G,H\}$，当前蓝色已选边 $BC,CG,GH$。

本图深蓝色加亮下一条待加入的边：$AB$（权重 7），另一端顶点尚不在阴影集合中。



<!-- page: 38 -->

Prim’s Algorithm Demo

Initialize S=any node, 𝑇= ∅
Repeat n-1 times:
•
Add to T a min-weight edge with one endpoint in S.
•
Add new node to S.



约定同一矩形图上排从左至右为 $A,B,C,D$，下排为 $E,F,G,H$（原图未命名）。图中有水平边 $AB,BC,CD,EF,FG,GH$；竖直边 $AE,BF,CG,DH$；斜边 $AF,BG,DG$。

蓝色阴影集合 $S=\{A,B,C,G,H\}$，当前蓝色已选边 $AB,BC,CG,GH$。

图示跨越集合边界的候选边（括号为权重）：$AE(1),AF(6),BF(8),CD(11),DG(10),FG(13),DH(9)$。



<!-- page: 39 -->

Prim’s Algorithm Demo

Initialize S=any node, 𝑇= ∅
Repeat n-1 times:
•
Add to T a min-weight edge with one endpoint in S.
•
Add new node to S.



约定同一矩形图上排从左至右为 $A,B,C,D$，下排为 $E,F,G,H$（原图未命名）。图中有水平边 $AB,BC,CD,EF,FG,GH$；竖直边 $AE,BF,CG,DH$；斜边 $AF,BG,DG$。

蓝色阴影集合 $S=\{A,B,C,G,H\}$，当前蓝色已选边 $AB,BC,CG,GH$。

本图深蓝色加亮下一条待加入的边：$AE$（权重 1），另一端顶点尚不在阴影集合中。



<!-- page: 40 -->

Prim’s Algorithm Demo

Initialize S=any node, 𝑇= ∅
Repeat n-1 times:
•
Add to T a min-weight edge with one endpoint in S.
•
Add new node to S.



约定同一矩形图上排从左至右为 $A,B,C,D$，下排为 $E,F,G,H$（原图未命名）。图中有水平边 $AB,BC,CD,EF,FG,GH$；竖直边 $AE,BF,CG,DH$；斜边 $AF,BG,DG$。

蓝色阴影集合 $S=\{A,B,C,E,G,H\}$，当前蓝色已选边 $AE,AB,BC,CG,GH$。

图示跨越集合边界的候选边（括号为权重）：$AF(6),BF(8),EF(4),FG(13),CD(11),DG(10),DH(9)$。



<!-- page: 41 -->

Prim’s Algorithm Demo

Initialize S=any node, 𝑇= ∅
Repeat n-1 times:
•
Add to T a min-weight edge with one endpoint in S.
•
Add new node to S.



约定同一矩形图上排从左至右为 $A,B,C,D$，下排为 $E,F,G,H$（原图未命名）。图中有水平边 $AB,BC,CD,EF,FG,GH$；竖直边 $AE,BF,CG,DH$；斜边 $AF,BG,DG$。

蓝色阴影集合 $S=\{A,B,C,E,G,H\}$，当前蓝色已选边 $AE,AB,BC,CG,GH$。

本图深蓝色加亮下一条待加入的边：$EF$（权重 4），另一端顶点尚不在阴影集合中。



<!-- page: 42 -->

Prim’s Algorithm Demo

Initialize S=any node, 𝑇= ∅
Repeat n-1 times:
•
Add to T a min-weight edge with one endpoint in S.
•
Add new node to S.



约定同一矩形图上排从左至右为 $A,B,C,D$，下排为 $E,F,G,H$（原图未命名）。图中有水平边 $AB,BC,CD,EF,FG,GH$；竖直边 $AE,BF,CG,DH$；斜边 $AF,BG,DG$。

蓝色阴影集合 $S=\{A,B,C,E,F,G,H\}$，当前蓝色已选边 $AE,AB,BC,CG,GH,EF$。

图示跨越集合边界的候选边（括号为权重）：$CD(11),DG(10),DH(9)$。



<!-- page: 43 -->

Prim’s Algorithm Demo

Initialize S=any node, 𝑇= ∅
Repeat n-1 times:
•
Add to T a min-weight edge with one endpoint in S.
•
Add new node to S.



约定同一矩形图上排从左至右为 $A,B,C,D$，下排为 $E,F,G,H$（原图未命名）。图中有水平边 $AB,BC,CD,EF,FG,GH$；竖直边 $AE,BF,CG,DH$；斜边 $AF,BG,DG$。

蓝色阴影集合 $S=\{A,B,C,E,F,G,H\}$，当前蓝色已选边 $AE,AB,BC,CG,GH,EF$。

本图深蓝色加亮下一条待加入的边：$DH$（权重 9），另一端顶点尚不在阴影集合中。



<!-- page: 44 -->

Prim’s Algorithm Demo

Initialize S=any node, 𝑇= ∅
Repeat n-1 times:
•
Add to T a min-weight edge with one endpoint in S.
•
Add new node to S.



约定同一矩形图上排从左至右为 $A,B,C,D$，下排为 $E,F,G,H$（原图未命名）。图中有水平边 $AB,BC,CD,EF,FG,GH$；竖直边 $AE,BF,CG,DH$；斜边 $AF,BG,DG$。

蓝色阴影集合 $S=\{A,B,C,D,E,F,G,H\}$，当前蓝色已选边 $AE,AB,BC,CG,GH,EF,DH$。

所有顶点已纳入生成树，7 条选中边的权重为 $3,5,2,7,1,4,9$，总权重 $31$。



<!-- page: 45 -->

Prim’s Algorithm Demo

Initialize S=any node, 𝑇= ∅
Repeat n-1 times:
•
Add to T a min-weight edge with one endpoint in S.
•
Add new node to S.

<!-- page: 46 -->

Kruskal’s Algorithm

Consider edges in ascending order of weight:
• Add to tree unless it would create a cycle.

Theorem. Kruskal’s algorithm computes an MST.

<!-- page: 47 -->

Kruskal’s Algorithm: Implementation

•
Sort edges by weights.
•
Use union-find data structure to dynamically maintain connected
components.

Kruskal (𝑉, 𝐸, 𝑐)
Sort 𝑚 edges by weight so that 𝑐𝑒1 ≤𝑐𝑒1 ≤⋯≤𝑐𝑒𝑚.
𝑇←∅.
for each 𝑣∈𝑉: Make-Set (𝑣).
for 𝑖= 1 to 𝑚

(𝑢, 𝑣) ←𝑒𝑖.
if Find-Set (𝑢) ≠ Find-Set (𝑣)

are 𝑢and 𝑣in
same component?

𝑇←𝑇∪{𝑒𝑖}.
Union (𝑢, 𝑣).
Return 𝑇.

make 𝑢and 𝑣in
same component

<!-- page: 48 -->

Kruskal’s Algorithm Demo

Consider edges in ascending order of weight:
•
Add to T unless it would create a cycle.

<!-- page: 49 -->

Kruskal’s Algorithm Demo

Consider edges in ascending order of weight:
•
Add to T unless it would create a cycle.

<!-- page: 50 -->

Kruskal’s Algorithm Demo

Consider edges in ascending order of weight:
•
Add to T unless it would create a cycle.

<!-- page: 51 -->

Kruskal’s Algorithm Demo

Consider edges in ascending order of weight:
•
Add to T unless it would create a cycle.

<!-- page: 52 -->

Kruskal’s Algorithm Demo

Consider edges in ascending order of weight:
•
Add to T unless it would create a cycle.

<!-- page: 53 -->

Kruskal’s Algorithm Demo

Consider edges in ascending order of weight:
•
Add to T unless it would create a cycle.

<!-- page: 54 -->

Kruskal’s Algorithm Demo

Consider edges in ascending order of weight:
•
Add to T unless it would create a cycle.

<!-- page: 55 -->

Kruskal’s Algorithm Demo

Consider edges in ascending order of weight:
•
Add to T unless it would create a cycle.

<!-- page: 56 -->

Kruskal’s Algorithm Demo

Consider edges in ascending order of weight:
•
Add to T unless it would create a cycle.

<!-- page: 57 -->

Kruskal’s Algorithm Demo

Consider edges in ascending order of weight:
•
Add to T unless it would create a cycle.

<!-- page: 58 -->

Kruskal’s Algorithm Demo

Consider edges in ascending order of weight:
•
Add to T unless it would create a cycle.

<!-- page: 59 -->

Kruskal’s Algorithm Demo

Consider edges in ascending order of weight:
•
Add to T unless it would create a cycle.

<!-- page: 60 -->

Proof of Kruskal’s Algorithm

Theorem. After running Kruskal’s algorithm on a connected weight
graph 𝐺, its output 𝑇is a minimum weight spanning tree.

<!-- page: 61 -->

Proof of Kruskal’s Algorithm

Theorem. After running Kruskal’s algorithm on a connected weight
graph 𝐺, its output 𝑇is a minimum weight spanning tree.

Proof. First, 𝑇is a spanning tree. This is because:
•
𝑇is a acyclic.
•
𝑇is spanning.
•
𝑇is connected.

Second, 𝑇is a spanning tree of minimum weight. We can prove
this using induction:
Let 𝑇∗be a minimum-weight spanning tree. If 𝑇= 𝑇∗, then 𝑇is a
minimum weight spanning tree. If 𝑇≠𝑇∗, then there exist an
edge 𝑒∈𝑇∗of minimum weight that is not in 𝑇. Further, 𝑇∪{𝑒}
contains a cycle 𝐶such that:
a.
Every edge in 𝐶has weight less than 𝑤𝑒𝑖𝑔ℎ𝑡(𝑒) . (This follows
from how the algorithm constructed 𝑇.)

<!-- page: 62 -->

Proof of Kruskal’s Algorithm

Theorem. After running Kruskal’s algorithm on a connected weight
graph 𝐺, its output 𝑇is a minimum weight spanning tree.

If 𝑇= 𝑇∗, then there exist an edge 𝑒∈𝑇∗of minimum weight that
is not in 𝑇. Further, 𝑇∪{𝑒} contains a cycle 𝐶such that:
a.
Other edges in 𝐶have weights less than 𝑤𝑒𝑖𝑔ℎ𝑡(𝑒) . (This
follows from how the algorithm constructed 𝑇.)
b.
There is some edge 𝑓in 𝐶that is not in 𝑇∗. (Because 𝑇∗does
not contain the cycle 𝐶.) Consider the tree 𝑇2 = 𝑇∪{𝑒}\{𝑓}:
c.
𝑇2 is a spanning tree.
d.
𝑇2 has more edges in common with 𝑇∗than 𝑇did.
e.
And 𝑤𝑒𝑖𝑔ℎ𝑡(𝑇2) ≥𝑤𝑒𝑖𝑔ℎ𝑡(𝑇). (We exchanged an edge for
one that is no more expensive.)

We can redo the same process with 𝑇2 to find a spanning tree 𝑇3
with more edge in common with 𝑇∗.

<!-- page: 63 -->

Proof of Kruskal’s Algorithm

Theorem. After running Kruskal’s algorithm on a connected weight
graph 𝐺, its output 𝑇is a minimum weight spanning tree.

We can redo the same process with 𝑇2 to find a spanning tree 𝑇3
with more edge in common with 𝑇∗. By induction, we can
continue this process until we reach 𝑇∗, from which we see

𝑤𝑒𝑖𝑔ℎ𝑡𝑇≤𝑤𝑒𝑖𝑔ℎ𝑡𝑇2 ≤𝑤𝑒𝑖𝑔ℎ𝑡𝑇3 ≤⋯≤𝑤𝑒𝑖𝑔ℎ𝑡(𝑇∗)

Since 𝑇∗is a minimum weight spanning tree, then these
inequalities must be equalities and we conclude that 𝑇is a
minimum weight spanning tree.
