---
source_id: algorithm-design-and-analysis-026
course_id: algorithm_design_and_analysis
title: 9-networkFlow
original_file: "学科资料/算法设计与分析/PPT-英文版/9-networkFlow-2.pdf"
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

• Image Segmentation
• Bipartite Matching
• Disjoint Paths

2

<!-- page: 3 -->

Image Segmentation

Image segmentation.
• Central problem in image processing.
• Divide image into coherent regions.

Ex. Three people standing in front of complex background scene.
Identify each person as a coherent object.

Semantic segmentation

3

![必要图示](../_visuals/24db6b4fb689113cef2d722ecc426f70b630167b0ef9675d1bd895e2db1e4e61.png)

liver and hepatic vascularization segmentation（肝脏与肝血管分割）。图像为人体腹部解剖三维影像，红色突出显示肝部血管网络，其余结构灰色。



![image](../_visuals/50a14351a8435124f35f714c31136a51ca96db7b73d18ed145e6fdfb36753e3f.jpg)

街景图像语义分割的可视化示例：道路、行人、车辆、绿化、交通标志等区域分别以不同颜色覆盖；图中行人红色、车辆蓝色、植被绿色、部分道路/路缘为紫色或品红、标志黄色。



<!-- page: 4 -->

Image Segmentation

Foreground/background segmentation.
• Label each pixel in picture as belonging to foreground or
background.
• 𝑉= set of pixels, 𝐸= pairs of neighboring pixels.
• 𝑎𝑖≥0 is likelihood pixel 𝑖in foreground.
• 𝑏𝑖≥0 is likelihood pixel 𝑖in background.
• 𝑝𝑖𝑗≥0 is separation penalty for labeling one of 𝑖and 𝑗as
foreground, and the other as background.

4

<!-- page: 5 -->

Image Segmentation

Foreground/background segmentation.
• Label each pixel in picture as belonging to foreground or
background.
• 𝑉= set of pixels, 𝐸= pairs of neighboring pixels.
• 𝑎𝑖≥0 is likelihood pixel 𝑖in foreground.
• 𝑏𝑖≥0 is likelihood pixel 𝑖in background.
• 𝑝𝑖𝑗≥0 is separation penalty for labeling one of 𝑖and 𝑗as
foreground, and the other as background.
Goals.
• Accuracy: if 𝑎𝑖> 𝑏𝑖in isolation, prefer to label 𝑖in foreground.
• Smoothness: if many neighbors of 𝑖are labeled foreground, we
should be inclined to label 𝑖as foreground.
• Find partition (𝐴, 𝐵) that maximizes:
σ𝑖∈𝐴𝑎𝑖+ σ𝑗∈𝐵𝑏𝑗−σ 𝑖,𝑗∈𝐸, 𝐴∩𝑖,𝑗=1 𝑝𝑖𝑗

5

<!-- page: 6 -->

Image Segmentation

Formulate as min-cut problem.
• Maximization
• No source or sink.
• Undirected graph.

Turn into minimization problem.
• Maximizing σ𝑖∈𝐴𝑎𝑖+ σ𝑗∈𝐵𝑏𝑗−σ 𝑖,𝑗∈𝐸, 𝐴∩𝑖,𝑗=1 𝑝𝑖𝑗

• Is equivalent to minimizing

σ𝑖∈𝑉𝑎𝑖+ σ𝑗∈𝑉𝑏𝑗−σ𝑖∈𝐴𝑎𝑖−σ𝑗∈𝐵𝑏𝑗+ σ 𝑖,𝑗∈𝐸, 𝐴∩𝑖,𝑗=1 𝑝𝑖𝑗

• Or alternatively σ𝑗∈𝐵𝑎𝑗+ σ𝑖∈𝐴𝑏𝑖+ σ 𝑖,𝑗∈𝐸, 𝐴∩𝑖,𝑗=1 𝑝𝑖𝑗

6

<!-- page: 7 -->

Image Segmentation

Formulate as min-cut problem 𝐺′ = (𝑉′, 𝐸′).
• Include node for each pixel.
• Use two antiparallel edges instead of
undirected edge.
• Add source 𝑠to correspond to foreground.
• Add sink 𝑡to correspond to background.

7

图 $G'$：由 3 行 4 列节点组成的规则网格，横向或纵向相邻的两个节点之间都有双向边。记节点位置为 $(r,c)$，$i=(2,2)$，$j=(2,3)$。图中 $i,j$ 之间的双向边标注 $p_{ij}$。独立源点 $s$ 连向 $j$，该边标注 $a_j$；$i$ 连向独立汇点 $t$，该边标注 $b_i$。

<!-- page: 8 -->

Image Segmentation

Consider min cut (𝐴, 𝐵) in 𝐺′.
• 𝐴= foreground.

𝑐𝑎𝑝𝐴, 𝐵= ෍

𝑎𝑗+ ෍

𝑏𝑖+
෍

𝑝𝑖𝑗

𝑗∈𝐵

𝑖∈𝐴

𝑖,𝑗∈𝐸,𝑖∈𝐴,𝑗∈𝐵

• The quantity we want to minimize.

8



图 $G'$：由 3 行 4 列节点组成的规则网格，横向或纵向相邻的两个节点之间都有双向边。记节点位置为 $(r,c)$，$i=(2,2)$，$j=(2,3)$。图中 $i,j$ 之间的双向边标注 $p_{ij}$。独立源点 $s$ 连向 $j$，该边标注 $a_j$；$i$ 连向独立汇点 $t$，该边标注 $b_i$。

浅蓝色阴影及字母 $A$ 表示包含 $s$ 及网格前两列全部六个节点的区域 $A$；后两列六个网格节点和汇点 $t$ 在区域外。网格前两列到后两列的双向边、$s\to j$ 和 $i\to t$ 边均跨出该区域或反向进入该区域。



<!-- page: 9 -->

Image Segmentation

9

![image](../_visuals/7f533d442511aa0273820c34c4bbe88cb4a2144fdff4c74dfc37f61be8f96d12.jpg)

图像分割对照示例。从左至右：建筑与花园原始照片、该照片的彩色分割结果、埃菲尔铁塔原始照片、该照片的彩色分割结果。



<!-- page: 10 -->

Bipartite Matching

Def. A graph 𝐺is bipartite if the nodes can be partitioned into two
subsets 𝐿and 𝑅such that every edge connects a node in 𝐿to one
in 𝑅.

Bipartite matching. Given a bipartite graph 𝐺= (𝐿∪𝑅, 𝐸), find a
max-cardinality matching.

10



二分图 $L=\{1,2,3,4,5\}$，$R=\{1',2',3',4',5'\}$。所有边：$1-1',1-2',2-2',3-1',3-3',3-4',4-2',4-5',5-2',5-5'$。

matching: $1-2',3-1',4-5'$（3 条蓝色粗线）。



<!-- page: 11 -->

Bipartite Matching

Def. A graph 𝐺is bipartite if the nodes can be partitioned into two
subsets 𝐿and 𝑅such that every edge connects a node in 𝐿to one in 𝑅.

Bipartite matching. Given a bipartite graph 𝐺= (𝐿∪𝑅, 𝐸), find a max-
cardinality matching.

The Ford-Fulkerson algorithm can be implemented to solve the bipartite
matching problem.

11



二分图 $L=\{1,2,3,4,5\}$，$R=\{1',2',3',4',5'\}$。所有边：$1-1',1-2',2-2',3-1',3-3',3-4',4-2',4-5',5-2',5-5'$。

matching: $1-1',2-2',3-4',4-5'$（4 条粗蓝线）。



<!-- page: 12 -->

Bipartite Matching: Max-Flow
Formulation
• Create digraph 𝐺′ = (𝐿∪𝑅∪𝑠, 𝑡, 𝐸′).
• Direct all edges from 𝐿to 𝑅, and assign infinite (or unit)
capacity.
• Add source 𝑠, and unit-capacity edges from 𝑠to each node in 𝐿.
• Add sink 𝑡, and unit-capacity edges from each node in 𝑅to 𝑡.

12

流网络 $G'$：增设源 $s$、汇 $t$，从 $s$ 向 $1,2,3,4,5$ 各连有向边，容量 1 类；从 $1',2',3',4',5'$ 向 $t$ 各连有向边，容量同为 1 类。$L\to R$ 的有向边为 $1\to1',1\to2',2\to2',3\to1',3\to3',3\to4',4\to2',4\to5',5\to2',5\to5'$，图上这类边标注 $\infty$（以 $1\to1'$ 为示例）。

<!-- page: 13 -->

Max-Flow Formulation: Proof of
Correctness
Theorem. Max cardinality of a matching in 𝐺= value of max flow in  𝐺′.
Pf. ≤
• Given a max matching 𝑀of cardinality 𝑘.
• Consider flow 𝑓that sends 1 unit along each of 𝑘paths.
• 𝑓is a flow, and has value 𝑘.

13



左图 $G$：二分图 $L=\{1,2,3,4,5\}$，$R=\{1',2',3',4',5'\}$。所有边：$1-1',1-2',2-2',3-1',3-3',3-4',4-2',4-5',5-2',5-5'$。

matching: $1-1',2-2',3-4',4-5'$（4 条粗蓝线）。

右图：流网络 $G'$：增设源 $s$、汇 $t$，从 $s$ 向 $1,2,3,4,5$ 各连有向边，容量 1 类；从 $1',2',3',4',5'$ 向 $t$ 各连有向边，容量同为 1 类。$L\to R$ 的有向边为 $1\to1',1\to2',2\to2',3\to1',3\to3',3\to4',4\to2',4\to5',5\to2',5\to5'$，图上这类边标注 $\infty$（以 $1\to1'$ 为示例）。

粗蓝箭头为 4 条路径：$s\to1\to1'\to t$, $s\to2\to2'\to t$, $s\to3\to4'\to t$, $s\to4\to5'\to t$；其它边为灰色。



<!-- page: 14 -->

Max-Flow Formulation: Proof of
Correctness
Theorem. Max cardinality of a matching in 𝐺= value of max flow in  𝐺′.
Pf. ≥
•
Let 𝑓be a max flow in 𝐺′ of value 𝑘.
•
Integrality theorem ⟹𝑘is integral and can assume 𝑓is 0-1.
•
Consider 𝑀= set of edges from 𝐿to 𝑅with 𝑓𝑒= 1.
-
Each node in 𝐿and 𝑅participates in at most one edge in 𝑀
-
𝑀= 𝑘: consider cut (𝐿∪𝑠, 𝑅∪{𝑡}).

14



左图：流网络 $G'$：增设源 $s$、汇 $t$，从 $s$ 向 $1,2,3,4,5$ 各连有向边，容量 1 类；从 $1',2',3',4',5'$ 向 $t$ 各连有向边，容量同为 1 类。$L\to R$ 的有向边为 $1\to1',1\to2',2\to2',3\to1',3\to3',3\to4',4\to2',4\to5',5\to2',5\to5'$，图上这类边标注 $\infty$（以 $1\to1'$ 为示例）。

粗蓝箭头为 4 条路径：$s\to1\to1'\to t$, $s\to2\to2'\to t$, $s\to3\to4'\to t$, $s\to4\to5'\to t$。

右图 $G$：二分图 $L=\{1,2,3,4,5\}$，$R=\{1',2',3',4',5'\}$。所有边：$1-1',1-2',2-2',3-1',3-3',3-4',4-2',4-5',5-2',5-5'$。

matching: $1-1',2-2',3-4',4-5'$（4 条粗蓝线）。



<!-- page: 15 -->

Bipartite Matching

Bipartite matching. Can solve via reduction to maximum flow.

Flow. During Ford-Fulkerson, all residual capacities and flows are
0-1; flow corresponds to edges in a matching 𝑀.

Residual graph 𝐺𝑀simplifies to:
• If (𝑥, 𝑦) ∉𝑀, then (𝑥, 𝑦) is in 𝐺𝑀.
• If (𝑥, 𝑦) ∈𝑀, then (𝑦, 𝑥) is in 𝐺𝑀.

Augmenting path simplifies to:
• Edge from 𝑠to an unmatched node 𝑥∈𝑋,
• Alternating sequence of unmatched and matched edges,
• Edge from unmatched node 𝑦∈𝑌to 𝑡.

15

<!-- page: 16 -->

Alternating Path

Def. An alternating path 𝑃with respect to a matching 𝑀is an
alternating sequence of unmatched and matched edges, starting
from an unmatched node 𝑥∈𝑋and going to an unmatched node
𝑦∈𝑌.

Key property. Can use 𝑃to increase by one the cardinality of the
matching.

16



图中左列四个顶点自顶向下以辅助记号 $a,b,c,x$ 表示，右列自顶向下记 $d,y,e,f$（仅 $x,y$ 是原图标号）。全部边：$a-d,a-y,b-y,b-e,b-f,c-e,c-f,x-f$。

- matching M：$a-d,b-e,c-f$（粗蓝实线）。
- alternating path P：$x-f-c-e-b-y$。其中 $x-f,c-e,b-y$ 为蓝色虚线，$f-c,e-b$ 为蓝色实线；$a-d$ 是未参与交替路的浅蓝线。
- matching M'：$a-d,b-y,c-e,x-f$（粗蓝实线），其他边为灰色。



<!-- page: 17 -->

Edge-Disjoint Paths

Def. Two paths are edge-disjoint if they have no edge in common.

Disjoint path problem. Given a digraph 𝐺= (𝑉, 𝐸) and two nodes
𝑠and 𝑡, find the max number of edge-disjoint 𝑠→𝑡paths.

17

digraph $G$：$V=\{s,2,3,4,5,6,7,t\}$；有向边 $s\to2,s\to3,s\to4,2\to3,3\to4,3\to7,4\to7,6\to2,5\to3,6\to5,7\to6,5\to t,6\to t,7\to t$。

<!-- page: 18 -->

Edge-Disjoint Paths

Def. Two paths are edge-disjoint if they have no edge in common.

Disjoint path problem. Given a digraph 𝐺= (𝑉, 𝐸) and two nodes
𝑠and 𝑡, find the max number of edge-disjoint 𝑠→𝑡paths.

18



digraph $G$：$V=\{s,2,3,4,5,6,7,t\}$；有向边 $s\to2,s\to3,s\to4,2\to3,3\to4,3\to7,4\to7,6\to2,5\to3,6\to5,7\to6,5\to t,6\to t,7\to t$。

2 edge-disjoint paths：黑色 $s\to2\to3\to7\to t$；红色 $s\to3\to4\to7\to6\to t$。



<!-- page: 19 -->

Edge-Disjoint Paths

Max-flow formulation. Assign unit capacity to every edge.

Theorem. Max number of edge-disjoint 𝑠→𝑡paths equals value of max flow.
Pf. ≤
•
Suppose there are 𝑘edge-disjoint 𝑠→𝑡paths 𝑃1, … , 𝑃𝑘.
•
Set 𝑓𝑒= 1 if 𝑒participates in some path 𝑃𝑗, else set 𝑓𝑒= 0.
•
Since paths are edge-disjoint, 𝑓is a flow of value 𝑘.

19

图中仅源、汇标为 $s,t$；为转写，左侧中间三顶点自上而下记为 2、3、4，右侧三顶点自上而下记为 5、6、7。所有有向边容量均为1：$s\to2,s\to3,s\to4,2\to3,3\to4,3\to7,4\to7,6\to2,5\to3,6\to5,7\to6,5\to t,6\to t,7\to t$。

<!-- page: 20 -->

Edge-Disjoint Paths

Max-flow formulation. Assign unit capacity to every edge.

Theorem. Max number of edge-disjoint 𝑠→𝑡paths equals value of max flow.
Pf. ≥
•
Suppose max flow value is 𝑘.
•
Integrality theorem ⟹there exists 0-1 flow 𝑓of value 𝑘.
•
Consider edge (𝑠, 𝑢) with 𝑓𝑠, 𝑢= 1.
- By flow conservation, there exists an edge (𝑢, 𝑣) with 𝑓𝑢, 𝑣= 1
- Continue until reach 𝑡, always choosing a new edge
•
Produces 𝑘edge-disjoint paths.

20

图中仅源、汇标为 $s,t$；为转写，左侧中间三顶点自上而下记为 2、3、4，右侧三顶点自上而下记为 5、6、7。所有有向边容量均为1：$s\to2,s\to3,s\to4,2\to3,3\to4,3\to7,4\to7,6\to2,5\to3,6\to5,7\to6,5\to t,6\to t,7\to t$。

<!-- page: 21 -->

Network Connectivity

Def. A set of edges 𝐹⊆𝐸disconnects 𝑡from 𝑠if every 𝑠→𝑡path
uses at least one edge in 𝐹.

Network connectivity. Given a digraph 𝐺= (𝑉, 𝐸) and two nodes
𝑠and 𝑡, find min number of edges whose removal disconnects 𝑡
from 𝑠.

21



digraph $G$：$V=\{s,2,3,4,5,6,7,t\}$；有向边 $s\to2,s\to3,s\to4,2\to3,3\to4,3\to7,4\to7,6\to2,5\to3,6\to5,7\to6,5\to t,6\to t,7\to t$。

蓝色虚线箭头为 $3\to7$、$4\to7$；其它边为黑色实线。



<!-- page: 22 -->

Menger’s Theorem

Theorem. The max number of edge-disjoint 𝑠→𝑡paths equals the min
number of edges whose removal disconnects 𝑡from 𝑠.

Pr. ≤
• Suppose the removal of 𝐹⊆𝐸disconnects 𝑡from 𝑠, and 𝐹= 𝑘.
• Every 𝑠→𝑡path uses at least one edge in 𝐹.
• Hence, the number of edge-disjoint paths is ≤𝑘.

22



digraph $G$：$V=\{s,2,3,4,5,6,7,t\}$；有向边 $s\to2,s\to3,s\to4,2\to3,3\to4,3\to7,4\to7,6\to2,5\to3,6\to5,7\to6,5\to t,6\to t,7\to t$。

左图：2 edge-disjoint paths：黑色 $s\to2\to3\to7\to t$；红色 $s\to3\to4\to7\to6\to t$。

右图：$3\to7$、$4\to7$ 为蓝色虚线箭头，其余边为灰色。



<!-- page: 23 -->

Menger’s Theorem

Theorem. The max number of edge-disjoint 𝑠→𝑡paths equals the min
number of edges whose removal disconnects 𝑡from 𝑠.

Pr. ≥
• Suppose max number of edge-disjoint paths is 𝑘.
• Then value of max flow = 𝑘.
• Max-flow min-cut theorem ⟹there exists a cut (𝐴, 𝐵) of capacity 𝑘.
• Let 𝐹be set of edges going from 𝐴to 𝐵.
•
𝐹= 𝑘and disconnects 𝑡from 𝑠.

23



digraph $G$：$V=\{s,2,3,4,5,6,7,t\}$；有向边 $s\to2,s\to3,s\to4,2\to3,3\to4,3\to7,4\to7,6\to2,5\to3,6\to5,7\to6,5\to t,6\to t,7\to t$。

左图：2 edge-disjoint paths：黑色 $s\to2\to3\to7\to t$；红色 $s\to3\to4\to7\to6\to t$。。蓝色区域 $A=\{s,2,3,4\}$，这四个顶点填蓝色。

右图：$3\to7$、$4\to7$ 为蓝色虚线箭头，其余边为灰色。


