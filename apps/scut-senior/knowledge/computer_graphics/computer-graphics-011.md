---
source_id: computer-graphics-011
course_id: computer_graphics
title: "9 Geometric representations"
original_file: "学科资料/计算机图形学/9 Geometric representations 2.pdf"
document_role: note
year: 
locator_type: page
---

# 9 Geometric representations

<!-- page: 1 -->

计算机图形学与虚拟现实

冼楚华
Email: chhxian@scut.edu.cn
华南理工大学计算机科学与工程学院

<!-- page: 2 -->

课程信息

授课老师姓名：冼楚华

Email: chhxian@scut.edu.cn

个人主页：https://chuhuaxian.github.io/

QQ：89071086 （比较少用，非急事请不要私聊

）

办公室：B3-202-2

课程QQ群（见二维码）

课程 QQ 群：2025计算机图形学@SCUT；群号：134660465。

<!-- page: 3 -->

3D 模型

3

<!-- page: 4 -->

Agenda

Meshes (网格表示)

Subdivision curves and

surfaces (细分曲面)

L-System (L系统)

Particle system(粒子系统)

Parametric curves and

surfaces (参数曲线曲面)

4

参数曲线与曲面示例：红色光滑环面位于浅红色线框控制结构内，呈圆形外轮廓和圆滑的中心孔。

参数曲面示例：控制框架内的红色环面向外扩张，整体轮廓近似圆角方形，中心孔轮廓也发生变形。

参数曲面示例：相同范围的线框控制结构内部呈现整体变小的红色环面，仍具有连续光滑的曲面及中心孔。

复杂曲面示例：双人物雕像的曲面由多个不同颜色的相连表面区域表示，整体呈现人物衣褶、肢体和底座形状。

同一双人物雕像的粗三角形网格示意：紫色表面由较少且面积较大的三角面构成，轮廓有较明显的棱角，下部人物间保留开孔。

同一双人物雕像采用进一步细化的三角形网格表示：三角面数量增加，头部和躯干的轮廓与细节比粗网格更清晰，下部开孔仍保留。

![image](../_visuals/e1c186440e02483dcf25e43795df01c74d5b361da06dec48c132f68b5132708a.jpg)

网格表示（Meshes）：紫色双人雕塑及底座的三角形网格，曲面由大量相邻小三角面片近似。



<!-- page: 5 -->

Agenda

Parametric curves and surfaces

(参数曲线曲面）

Simple parametric curves and surfaces

Parametric curves in CAGD

Parametric surfaces in CAGD

5

参数曲线与曲面应用示例：直升机的流线形机身及外部曲面设计。

参数曲线与曲面应用示例：公路的平滑弯曲路线及车道曲线。

<!-- page: 6 -->

Agenda

Parametric representation of curves and

surfaces

What is a parametric representation

Bezier curves and surfaces

B-spline curves and surfaces

6

参数曲线表示示例：五个蓝色方形控制点由紫色直线依次相连构成闭合控制多边形；绿色闭合平滑曲线位于其内部，在右侧控制点处相接。

<!-- page: 7 -->

直线段

Line segment: P0(x0, y0, z0)→P1(x1, y1, z1)

Parametric representation (参数表示)

( )
(
)
0
1
1
t
t
t
=
−
+
R
P
P
0
1
t
≤≤

Coordinate components (分量表示)

( )
(
)
( )
(
)
( )
(
)

=
−
+


=
−
+


=
−
+


x t
t x
tx
y t
t y
ty
z t
t z
tz

1
1
1

0
1

0
1
t
≤≤

0
1

0
1

0
1
t
≤≤

Parametric domain(参数域)[0,1]：

7

<!-- page: 8 -->

几何意义(Geometric meaning)

Mapping from domain

to line segment (映射)

Endpoints correspond.

（端点对应）

0
(0) =
R
P
1
(1) =
R
P

8



直线段参数表示的几何意义：三维坐标系 $Oxyz$ 中，线段两端为 $P_0$ 和 $P_1$，中间点为 $R(t)$。参数域为一维区间 $t\in[0,1]$，对应关系：
- $0\mapsto P_0=R(0)$
- $t\mapsto R(t)=(1-t)P_0+tP_1$
- $1\mapsto P_1=R(1)$



<!-- page: 9 -->

一般参数曲线

一般形式

( )
( )
( )
( )
(
)
,
, z
t
x t
y t
t
=
R

Mapping: t 
R(t)(参数域
曲线上点)

参数域有限区间(a finite interval ) parametric

curve segment (参数曲线段)

x(t), y(t), z(t)是分段有理多项式(piecewise rational

polynomials )

9

<!-- page: 10 -->

Bilinear quadrilateral patches
(双线性四边形曲面片)

Parametric expression(表达式)

(
)
(
) (
)
(
)
0
1
3
2
,
1
1
1
u v
v
u
u
v
u
u
=
−
−
+
+
−
+








R
P
P
P
P

(u,v)∈[0,1]×[0,1]

Four points P0、P1、P2  and P3

p3

four corners of the surface:

p0

p2

p1

R(0,0)、R(1,0)、R(1,0) and R(0,1)

10

![image](../_visuals/58277e292fb4b84024c0dd24921bd99d7ed0c6d4f379fa5eda12ac124139e634.png)

双线性插值几何示意（原图附有 b. 标记）：底部参数平面为 $U$（row）与 $V$（col），垂直方向为 value；四角函数值标为 $f(x_0,y_0)$、$f(x_0,y_1)$、$f(x_1,y_0)$、$f(x_1,y_1)$。两处边缘插值分别标记 $Z1$、$Z2$，内部插值标记 $Z$。



<!-- page: 11 -->

Geometric meaning(几何意义)

Bilinear quadrilateral patch(双线性四边形曲面片)

11



双线性四边形曲面片（Bilinear quadrilateral patch）：在三维坐标系 $Oxyz$ 中，参数域四角及内部点的对应关系为：
| 参数域 | 曲面片 |
|---|---|
| $(0,0)$ | $P_0$ |
| $(1,0)$ | $P_1$ |
| $(1,1)$ | $P_2$ |
| $(0,1)$ | $P_3$ |
| $(u,v)$ | $R(u,v)$ |
其中 $u,v\in[0,1]$，$u$ 向右、$v$ 向上。$R(u,v)=(1-u)(1-v)P_0+u(1-v)P_1+uvP_2+(1-u)vP_3$。



<!-- page: 12 -->

What are parametric surfaces：
general surfaces (参数曲面一般形式)

General form (参数曲面的

一般形式)

(
)
(
)
(
)
(
)
(
)
,
,
,
,
,
,
u v
x u v
y u v
z u v
=
R

One-to-one mapping: (u,

v)
R(u,v) (一一映射)

有限的参数域(A finite

parametric domain, e.g. a
rectangle)

多项式或有理多项式[(rational)

polynomials]

12

一般参数曲面渲染示例：绿色光滑有限曲面片，四周具有弯曲边界，连续的曲面产生连续光照变化及高光。

<!-- page: 13 -->

参数表示的优点

参数表示是显式的

易于计算曲面上点的几何属性

易于网格化

13

![image](../_visuals/25de95487f5eb1998eb43f22973a9c983158944845967a26189c10618ab3987d.png)

参数表示易于网格化：红色兔子三角面片模型（第一例），头部、躯干和耳部由可辨认的平面三角面片组成。



![image](../_visuals/96905c29d554752e3563c16ae65bee53040494d4e37764c244b454674feb791c.png)

参数表示易于网格化：红色兔子三角面片模型（第二例），其脸部、前腿和躯干的面片排列及轮廓与第一例不同。



参数曲面示例：具有弯曲边界及明显弯折变化的绿色光滑曲面，连续高光反映局部几何变化。

<!-- page: 14 -->

参数表示的优点

易于计算：法向、曲率、测地线、曲率线等

)
(a
)
(b
)
(c
)
(d

Pseudo-color visualization of mean curvature

(平均曲率伪彩绘制)

14

![image](../_visuals/c5203210efd051fc08c24b0645f3b34a2a62f9b08af39f93d2cddd54899df744.png)

Pseudo-color visualization of mean curvature（平均曲率伪彩绘制），例 (a)：窄长曲面图，顶端近红黄色，向下经过青绿过渡为深蓝色尖端。



![image](../_visuals/6afadc6f20ae1bc79373207b336a683bfa3aca223180181ec47fb13922637c0d.png)

平均曲率伪彩绘制，例 (b)：多侧红色区域朝内侧汇聚，形成深蓝色谷状尖端；以彩色网格展示全曲面变化。



![image](../_visuals/0c073220b29bac63b92aaf33d7de3d89f480e140b42fccb288a992d1d6dbe202.png)

平均曲率伪彩绘制，例 (c)：中央隆起呈橙红色，周围有深蓝色环状凹部，外侧角点上翘并呈黄绿色。



![image](../_visuals/f8340beb9a44be299fd69ada6c2d2bc9f3eb29219b75d1d8f54d70c1e6b9ab1d.png)

平均曲率伪彩绘制，例 (d)：波浪状曲面网格，有黄橙色隆起峰及青蓝色下凹谷，呈现不同局部几何特征。



<!-- page: 15 -->

参数表示的优点

易于控制曲面形状

Bézier、B-样条、NURBS (Non-Uniform Rational B-

Spline, 非均匀有理B-样条)曲线/曲面

Mesh shape editing needs to solve large scale optimization

15

![image](../_visuals/1305154e1a09d6b5a6e487345f0d8b5784eaa40633a4db732e9032e28e00f36b.jpg)

网格形状编辑（Mesh shape editing）：(a) 原始绿色恐龙模型；(b) 外部紫色控制网格包围模型；(c) 编辑控制网格后恐龙尾部明显抬起弯曲；(d) 进一步的控制网格变形结果，颈部及头部弯曲。



<!-- page: 16 -->

Applications

Fonts
Path planning
Shape design

16

Applications – Path planning（路径规划）：工业机器人机械臂。

![image](../_visuals/133bc4fe02ff5849423f3eb9bff4a28b5f4394238632a114a8c1fc4f62d29662.png)

Applications – Fonts（字形）：图 b 为汉字“好”的轮廓曲线与沿轮廓分布的采样点，在二维坐标系中绘制；横坐标可见 0、200、400、600，纵坐标为 0、100、200、300、400、500。



Applications – Shape design / Path planning（形状设计／路径规划）：S 形平滑弯曲道路与中央双黄线。

<!-- page: 17 -->

Bézier曲线

Bézier曲线
给定四个点

Bézier曲线上得点由控制定点混合得到。

17

![image](../_visuals/258983b4ce3e337956ceba1ecd8d001acf0d38360fc6e1c871572d8879480e41.png)

Bézier曲线：给定四个控制顶点 $R_0,R_1,R_2,R_3$，依次用直线相连形成控制多边形。粗黑色平滑曲线从 $R_0$ 出发，先向 $R_1$ 方向弯曲，再向 $R_2$ 方向弯曲，最后到达 $R_3$，不穿过中间控制点。



<!-- page: 18 -->

目标：曲线要光滑；形状控制要直观

18

<!-- page: 19 -->

Bézier曲线

Pierre Bézier (1910-

1999)  in Renault

19



Bézier 曲线与汽车外形设计：蓝白相间小型概念车的流线形车身设计效果。

Bézier 曲线与汽车外形设计：银色雪铁龙汽车的车身外形（可见车牌标识 CITROËN）。



<!-- page: 20 -->

N次Bézier曲线定义

控制多边形：R0R1 … R𝑛(R𝑘= (𝑥𝑘, 𝑦𝑘, 𝑧𝑘))

Bézier曲线公式

𝑛

R 𝑡= 𝑥𝑡, 𝑦𝑡, 𝑧𝑡
= ෍

R𝑘𝐵𝑘,𝑛𝑡, 0 ≤𝑡≤1

𝑘=0

𝐵𝑘,𝑛𝑡= 𝑛

𝑘(1 −𝑡)𝑛−𝑘𝑡𝑘为Bernstein基/混合函数,满足:

𝑛
𝐵𝑘,𝑛(𝑡) = (1 −𝑡+ 𝑡)𝑛= 1

σ𝑘=0

R2

Rn−1

Rn

R1

R0

20

<!-- page: 21 -->

Bézier曲线性质

插值端点(Interpolating two endpoints)

𝐑(0) = 𝐑0 𝐑(1) = 𝐑n

三次Bézier曲线
切向量计算(Tangent vectors)

𝐑′(0) = n(𝐑1 −𝐑0)

𝐑′(1) = n(𝐑n −𝐑n −1)

)
对称性(Symmetry)

σ𝑖𝑹𝑛−i𝐵𝑖, 𝑛(𝑡) = σ𝑖𝑹𝑖𝐵𝑖, 𝑛(𝑡)
(曲线关于控制多边形顶点的枚举方向无关）

21

三次 Bézier 曲线示意：控制多边形按 $R_0\to R_1\to R_2\to R_3$ 相连。$R_0$ 和 $R_3$ 是曲线端点；$R_1$ 位于左上方、$R_2$ 位于右下方。粗黑曲线从 $R_0$ 向 $R_1$ 的方向上升后下降，最后向 $R_3$ 上升；两端分别与首、末控制边同向。

<!-- page: 22 -->

三次Bezier曲线(Cubic Bezier Curve)

基函数的几何形状

表示

R 𝑡= (1 −𝑡)3R0 +

3𝑡(1 −𝑡)2R1 +
3𝑡2(1 −𝑡) R2 +
𝑡3R3

基函数取值如右图

22

**Bezier Blending Functions**：横轴 x（参数 $t$）标 −0.1 至 1，纵轴 y 标 −0.2 至 1。蓝色曲线由 $1$ 单调降至 $0$，绿色曲线先增后降、在 $t=1/3$ 附近达到约 $0.44$，红色曲线先增后降、在 $t=2/3$ 附近达到约 $0.44$，黄色曲线由 $0$ 单调增至 $1$。对应本节三次 Bézier 基函数分别是 $(1-t)^3,\ 3t(1-t)^2,\ 3t^2(1-t),\ t^3$。

<!-- page: 23 -->

Bézier曲线的矩阵表示(Bézier Matrix)

三次Bezier曲线为例

R 𝑡= (1 −𝑡)3R0 + 3𝑡(1 −𝑡)2R1 + 3𝑡2(1 −𝑡)R2 + 𝑡3R3

R0
R1
R2
R3

−1
3
−3
1
3
−6
3
0
−3

R 𝑡= 𝑡3
𝑡2
𝑡1
1

1
3
0
0
0
0
0

n次Bézier曲线的矩阵表示

𝑄𝑡= 𝐭𝑇𝑀𝐵𝐑

𝐭= (𝑡𝑛
⋯
𝑡
1); 𝑀𝐵:  Bézier matrix;  R = R0, R1, … , R𝑛𝑇

<!-- page: 24 -->

Bézier曲线性质(设计性质)

凸性(Convexity)：Bézier curve is

enveloped by the convex hull of
its control polygon

Bézier曲线的凸包性
几何不变性或仿射不变性

(Geometric invariant or affine
invariant )

P1
P2

3

P3
∑

=

0
3,
1
)
(

i
t
B

=

i

P0

24

控制顶点 $R_0,R_1,R_2,R_3$ 依次连接形成折线；$R_1$ 在上方，$R_2$ 在下方；三次 Bézier 曲线从 $R_0$ 出发先上升，再下降，最终上升到 $R_3$。曲线端点的切线沿控制多边形首末边。

<!-- page: 25 -->

Some examples (例子)

25

![image](../_visuals/4b95b195210fcb56753ff1cfaf290b349df9b97d065e591ef981b263c2a07a5a.jpg)

(a) 三控制点 P0–P2；(b) 四控制点 P0–P3，上方中间两点；(c) 四控制点呈折线；(d) 四控制点另一形态；(e) 五控制点 P0–P4，呈波浪状曲线。



<!-- page: 26 -->

Bézier曲线细分性质

SubdivideBezierCurve(t0, R)
{

for(i=0; i≤n; i++)

(0)=Ri;
for(s=1; s ≤n; s++)
for(i=0; i ≤n-s; i++)

Ri

Ri(s)=(1- t0) Ri

(s-1);
return R(t0);
}
Illustration of Cubic
Bézier curve subdivision

(s-1)+ t0Ri+1

Subdivision algorithm of Bézier curve
of degree 𝑛(Bézier曲线细分算法)

Reference：http://en.wikipedia.org/wiki/B%C3%A9zier_curve

26

Bézier 曲线细分示意：原控制顶点为 $R_0,R_1,R_2,R_3$。第一层在相邻控制边上分别得到 $R_0^{(1)},R_1^{(1)},R_2^{(1)}$；第二层在第一层相邻点之间得到 $R_0^{(2)},R_1^{(2)}$；第三层在第二层两点之间得到 $R_0^{(3)}$，该点位于原曲线上。左、右两个细分曲线的控制点分别为 $(R_0,R_0^{(1)},R_0^{(2)},R_0^{(3)})$ 与 $(R_0^{(3)},R_1^{(2)},R_2^{(1)},R_3)$。

<!-- page: 27 -->

Bézier曲线的细分性质

一段分为两段(The curve is split into two):


=
≤≤


=
≤≤


n

∑

( )

( )
( )

s
left

R
R

t
B
t
t

0
1

，

s n
s

0
,
0

=

n

∑

( )

(
)
( )

−

n s
right

R
R

t
B
t
t

,0
1

s
s n
s

,
0

=

控制多边形越来越逼近曲线本身(The control

polygon approximates the curve with the
increasing of subdivision depth)

可用于绘制多边形(used to render the curve)

27

Bézier 曲线细分示意：原控制顶点为 $R_0,R_1,R_2,R_3$。第一层在相邻控制边上分别得到 $R_0^{(1)},R_1^{(1)},R_2^{(1)}$；第二层在第一层相邻点之间得到 $R_0^{(2)},R_1^{(2)}$；第三层在第二层两点之间得到 $R_0^{(3)}$，该点位于原曲线上。左、右两个细分曲线的控制点分别为 $(R_0,R_0^{(1)},R_0^{(2)},R_0^{(3)})$ 与 $(R_0^{(3)},R_1^{(2)},R_2^{(1)},R_3)$。

<!-- page: 28 -->

Bézier曲线缺点

全局性：Moving a control point

changes the whole shape

复杂形状需拼接(stitch multiple Bezier

curves)

位置连续(Position continuity)：𝐶0(或𝐺0)

光滑(Smoothness): 𝑛次导数𝐶𝑛(或几何𝐺𝑛)

28

<!-- page: 29 -->

Agenda

参数曲线和曲面

参数表示的数学原理

参数曲线

Bézier曲线

B-spline (B样条曲线)

NURBS曲线

参数曲面

29

<!-- page: 30 -->

历史

A Duck (weight)
Ducks trace out curve

30

A Duck (weight)：手持黑色鸭形配重块，底部带绿色毡垫，伸出弯曲金属钩。

Ducks trace out curve：在纸面上用多个鸭形配重块及金属钩定位柔性长条，使长条形成平滑曲线。

<!-- page: 31 -->

B-spline: example(样条曲线实列)

R2

R1

R7

R3

R0

R4

R6

R5

B-spline of degree 3(order 4) (三次(四阶)B样条曲线)

31

<!-- page: 32 -->

核心思想是定义分段连续多项式函数

1

1

i+2

i
i+1

i
i+1

32

<!-- page: 33 -->

B样条曲线定义（B: basis）

节点向量(knot vector)

u={u0, u1, …, ui, …, un+k+1 }
𝑛+ 1个控制顶点, k次(order k+1) B样条

n

=
=∑
R
R

( )
( )
,
0

i
i k
i
u
N
u

𝑢𝑘−1 ≤𝑢≤𝑢𝑛+1

分段多项式
𝑘次或𝑘+ 1阶B样条

33

<!-- page: 34 -->

B-splines基的递归定义

Ri: 控制顶点，{Ri}i=0,1,…,n: 控制多边形

Ni, k(u) 是B样条的基(basis)：


≤
<

= 


u
u
u
N

1

当

+

i
i
i

1
,0

0

其它




−
−

=
+

−
−



u
u
u
u
N
u
N
u
N
u
u
u
u
u

( )
( )
( )

+ +
−
+
−
+
+ +
+

i
i k
i k
i k
i
k
i k
i
i k
i

1
,
,
1
1,
1
1
1

0
0
0

=



规定

34

![image](../_visuals/0cdf716f581304a41ef280d9729332e8c5779e3889f5674b31c1e6c285ee8a11.jpg)

蓝色样条曲线，灰色空心控制点及控制折线，红色标记为曲线上的点。



<!-- page: 35 -->

递归关系

𝑘= 1
𝑘= 2
𝑘= 3
𝑘= 4

35



B 样条基函数递推图：
- $k=1$：$N_{0,1},N_{1,1},N_{2,1},N_{3,1},N_{4,1},\ldots$
- $k=2$：$N_{0,2},N_{1,2},N_{2,2},N_{3,2},\ldots$
- $k=3$：$N_{0,3},N_{1,3},N_{2,3},\ldots$
- $k=4$：$N_{0,4},N_{1,4},\ldots$
- $k=5$：$N_{0,5},\ldots$

图中每个 $N_{i,k}$ 和 $N_{i+1,k}$ 均连接至下一列的 $N_{i,k+1}$；各列继续向下延伸。



<!-- page: 36 -->

B样条基是规范化的(normalization)

规范化

u
N0,3
N1,3
N2,3

N3,3

所有基的和为1

n=3  (4个控制顶点)

k=3  三次(四阶)曲线

u=[0 0 0 1 2 2 2 2]

在u = 0.6 处，基函数的和为：

N0,3+N1,3+N2,3+N3,3 =0.16+0.66+0.18+0.0= 1.0

36

横轴为 $t$（0 至 2），纵轴为函数值（0 至 1）。四条基函数曲线标为 $N_{1,3}$、$N_{2,3}$、$N_{3,3}$、$N_{4,3}$。$N_{1,3}$ 从 $(0,1)$ 降到 $(1,0)$；$N_{4,3}$ 从 $(1,0)$ 升到 $(2,1)$；中间 $N_{2,3}$、$N_{3,3}$ 曲线分别在左、右半区有峰值。竖直虚线标明 $t=0.6$。

<!-- page: 37 -->

周期均匀B样条(Periodic uniform knot )

周期性均匀节点向量

𝑈𝑖= 𝑖(0 ≤𝑖≤𝑛+ 𝑘+ 1)

例子

周期均匀三次B样条

(𝑘= 3, 𝑛= 3) 
节点数𝑛+ 𝑘+ 2 = 8

(0, 1, 2, 3, 4, 5, 6, 7)

The basis splines over the full domain of u

Uniform BSplines：横轴从 0 至 8，纵轴从 0.00 至 1.00（间隔 0.20）。五条相同形状、依次向右平移且相互重叠的光滑钟形曲线，颜色依次为黑、红、绿、蓝、黑，峰值约 0.67，每条曲线相隔一个单位。

<!-- page: 38 -->


≤
<

= 


u
u
u
N

1
0

当
其它

+

i
i
i

1
,0




−
−

=
+

−
−



B-样条基的推导

u
u
u
u
N
u
N
u
N
u
u
u
u
u

( )
( )
( )

+ +
−
+
−
+
+ +
+

i
i k
i k
i k
i
k
i k
i
i k
i

1
,
,
1
1,
1
1
1

0
0
0

=



定义

k=0

1

i
u
i
N
i
≤
<+

=
=



1
1
0,1,...,6
0
i

当
，
其它

,0

i
i+1

k=1,

+1
+1
=
=1
i k
i
i k
i
u
u
u
u
+
+
−
−

,1
,0
1,0
(
)
( )
(
2
)
( )
i
i
i
N
u
i N
u
i
u N
u
+
=
−
+
+
−

1

1
u
i
i
u
i
−
≤
<+
，

2+ -
1
2
i u
i
u
i
+ ≤
<+
，
= {

i+2

i
i+1

𝑖= 0,1,2, … , 5

38

<!-- page: 39 -->

B-样条基的推导k=2

,1
,0
1,0
(
)
( )
(
2
)
( )
i
i
i
N
u
i N
u
i
u N
u
+
=
−
+
+
−


k=1

1
u
i
i
u
i
−
≤
<+
，

2+ -
1
2
i u
i
u
i
+ ≤
<+
，
= {

1

1

i+2i+3
𝑖= 0,1,2, … , 5

i i+1

i+2

i i+1

,2
,1
1,1
3
( )
( )
2
2
i
i
i
u
i
i
u
N
N
u
N
u
+
−
+
−
=
+

k=2 递推式：

分三段表示：

1
,
1
2
i
N
u
i
i
u
i
=
−
≤
<+

(
)

2
,2

1
1
2
(
3
)( -
1),
2
2
       = +1
2

(
)(
)
,2

=
−
+
−
+
+
−
−

i
N
u
i
i
u
i
u u i

≤
<+

i
u
i

1 (
3
)(3+
),   +2
3
2
i
N
i
u
i
u
i
u
i
=
+
−
−
≤
<+

,2

39

![image](../_visuals/7e6f71c50c21b50ce856333a1b43d89b0c1d733cee2ecc46e496397875f8ae56.jpg)

彩色 B 样条基函数分布和总和曲线；总和在中间区间保持 1，各基函数的局部支撑以底部同色横线表示。



<!-- page: 40 -->

B-样条基的推导k=3?

,3
,2
1,2
4
( )
( )
3
3
i
i
i
u
i
i
u
N
N
u
N
u
+
−
+
−
=
+

k=3？

40

<!-- page: 41 -->

三次周期性均匀B样条：一段

Normalize u (0≤ u ≤ 1,规范化参数域)

N0,3(u) = 1/6 (1-u)3

N1,3(u) = 1/6 (3u3 – 6u2 +4)

N2,3(u) = 1/6 (-3u3 + 3u2 + 3u +1)

N3,3(u) = 1/6 u3

对应的参数曲线

R(u) = N0,4(u)R0 + N1,4(u)R1 + N2,4(u)R2  + N3,4(u)R3

![image](../_visuals/ec794ddc891120e2208456487743547b0140670efa953bca00f3b22fa9c3d56a.jpg)

控制点 P0、P1、P2、P3、P4、P5 形成控制折线；蓝色样条曲线标出红色参数点 u1、u2、u3、u4。



<!-- page: 42 -->

Periodic uniform cubic spline: Matrix

In matrix form (矩阵表示)





R
R

0











[
]

1

=

1
2
3
1
)
(

M
u
u
u
u
R
n

R
R

2





3

−
−





0
3
0
3
0
3
6
3
1
3
3
1











−

6
1

=

n
M

−

0
1
4
1





<!-- page: 43 -->

Periodic uniform knot

P0

<!-- page: 44 -->

Closed periodic

P2

P2

Example: 𝑘= 3, 𝑛= 7;

𝑢= {0,1, 𝟐, 𝟑, 𝟒, 𝟓, 𝟔, 𝟕, 𝟖, 9, 10}

P2

P2

P3

P1

P1

P2

P3

P1

P1

P3

P1

P3

P3

P0

P0

P4

P4

P0

P4

P0

P4

P4

P0

P5

P5

P5

P5

P5

<!-- page: 45 -->

Properties of B-splines (性质)

凸包性(Convex hull)

More strict than Bezier curves

几何不变性(Geometric invariant properties)

closure

Quadratic B-spline (二次B样条)

45

![image](../_visuals/5e6dad8578b26a21486273d463dca69ff55f917be4b5822b85ff02f52b33ad65.png)

闭合二次 B 样条示意：粗黑闭合曲线与细线控制多边形，局部三角区域有点状填充。



<!-- page: 46 -->

Open B-splines(非周期均匀B样条)

节点向量在端点处重复k+1次

B样条曲线会插值端点

端点处切向量与边一致

For n=k+1，the B-spline

degenerates to a Bézier curve

46

![image](../_visuals/5880779f8bed46840984b58e7f0312646aae81bcf4d03ea7bc6fcd127c732130.jpg)

编号 0–10 的控制点连接为不规则开放控制折线，红色平滑曲线附近有蓝色切向标记。



<!-- page: 47 -->

(Continued)

局部性(Local property)

移动一个控制顶点，只影响曲线的局部区域

Local property of B-spline of degree 3

47

<!-- page: 48 -->

Agenda (omitted)

参数曲面表示

参数表示的数学原理

参数曲线

Bézier曲线

B-样条曲线

NURBS曲线

参数曲面

48

<!-- page: 49 -->

引入NURBS曲线的原因

B-样条情形不能精确表示二次曲面与平面

的交线，如圆锥曲线(平面与圆锥的交线)

抛物线
椭圆(上)与圆(下)
双曲线

49

双圆锥和平面截交：左为斜平面平行于圆锥母线，得到抛物线；中间为斜平面仅截一侧圆锥得到椭圆、水平平面得到圆；右为穿过上下两侧圆锥的平面，得到双曲线。

<!-- page: 50 -->

NURBS曲线

NURBS (Non-Uniform Rational B-Spline)：

非均匀有理B-样条的简称

n

= ∑

( )

ω

R
R

N
u
u

i
i
i k
i

,
0

定义：
( )

=

n

∑

( )

ω

N
u

i
i k
i

,
0

=

50

<!-- page: 51 -->

NURBS曲线

{Ni,k(u)}为单位化的B-样条基函数

{Ri}为控制顶点

NURBS曲线新增加的曲线控制手段是权

因子{ωi }，

首末两个权因子ω0>0、ωn>0

其余的权因子满足ωi≥0

51

<!-- page: 52 -->

NURBS曲线的权因子

每一个权因子对应于一个控制顶点

调整权因子的大小可以调整曲线的形状。

当所有的权因子ωi=1时，就是B-样条曲线；

当某个权因子ωi=0时，对应的控制顶点对曲

线的形状没有影响

当ωi→∞时，曲线R(u) →Ri ，即曲线过点Ri

52

<!-- page: 53 -->

NURBS曲线的例子

NURBS曲线权因子对曲线形状的影响

53

NURBS 曲线权因子对曲线形状的影响。橙色控制折线呈两个高点，中间控制点较低。五条曲线保持相同两端点；从上到下权因子 $\omega_3=0.1,\,0.5,\,1,\,2,\,10$。$\omega_3$ 越大，曲线中段越接近第三个低位控制点，凹陷越明显；$\omega_3=0.1$ 时中间基本平坦。

<!-- page: 54 -->

NURBS曲线表示圆

R3

用三个120°圆弧表示圆：

R4

R2

u=[0 0 0 1 1 2 2 3 3 3]

k = 3

[ωi] = [1, ½, 1 , ½, 1,  ½, 1]

R0
R6
R1

R5

控制顶点分布如右图所示
NURBS曲线表示圆

54

NURBS 曲线表示圆：外接三角形顶点为上顶 $B_4$、左下 $B_6$、右下 $B_2$。圆与三角形右边相切于 $B_3$、左边相切于 $B_5$、底边相切于 $B_1=B_7$。控制点顺序 $B_1,B_2,B_3,B_4,B_5,B_6,B_7$ 形成闭合路径。

<!-- page: 55 -->

Agenda

Parametric curves and surfaces

参数表示的数学原理

参数曲线

Parametric surfaces

Bézier surfaces

B-样条曲面

NURBS曲面

55

<!-- page: 56 -->

56

曲面应用实例：弧形大型显示屏，屏幕显示树木和草坪。

曲面应用实例：具有连续弯曲立面和多块曲面分区的建筑外部。

曲面应用实例：蓝色材质渲染的人物胸像，利用连续三维曲面呈现头部与衣服的形态。

<!-- page: 57 -->

双三次Bézier曲面(Bicubic Bézier surfaces)

控制网格

R𝑖𝑗= 𝑥𝑖𝑗, 𝑦𝑖𝑗, 𝑧𝑖𝑗, 0 ≤𝑖, 𝑗≤3

曲面表示

3
σ𝑗=0

3
R𝑖𝑗𝐵𝑖3(𝑢)𝐵𝑗3(𝑣) , 𝑢, 𝑣∈[0,1]

R 𝑢, 𝑣= σ𝑖=0

R30

R23

R13

R30
R03

R20

R02
R01

R10

双三次Bézier曲面实例

R00

57

![image](../_visuals/394fa1f46d7223c7fed68517999355501562cba106accb03bc110f24fd7a84a3.jpg)

双三次 Bézier 曲面实例：棋盘格曲面，四角红色控制点，绿色控制点及黄色控制线。



<!-- page: 58 -->

Bézier曲面

m×n次Bézier曲面：

m
n

=
=
= ∑∑
R
R

(
)
( )
( )
,
,
0
0
,

ij
i m
j n
i
j
u v
B
u B
v

Bi,m(u)  & Bj,n(v)：Bernstein基(bases)

{Rij} 规则连接形成控制网(Control mesh)

v



|
|
|
|
|
|





n row
























−
−
−
−
−
−
−
−
−
−
−
−
−
−
−
−
−
−
−

m col.

u

58

<!-- page: 59 -->

Bézier surfaces性质

The control mesh constrains the coarse

shape of Bézier surfaces

59

![image](../_visuals/dd7fcfdc15d4cbbf93dbb1152b8abd79d4f937616b724b39f16544c5a103088f.jpg)

控制网格约束 Bézier 曲面的粗略形状；绿色曲面及其上方、边缘的标号控制网格。



<!-- page: 60 -->

Continued

插值角点(Interpolate four corner vertices)

=
=

R
R
R
R

(0,0)
     (1,0)

00
0

m

=
=

R
R
R
R

(0,1)
     (1,1)

0

n
mn

60

![image](../_visuals/394fa1f46d7223c7fed68517999355501562cba106accb03bc110f24fd7a84a3.jpg)

双三次 Bézier 曲面实例：棋盘格曲面，四角红色控制点，绿色控制点及黄色控制线。



<!-- page: 61 -->

Continued

角点处切向量计算(Tangents at four

corner vertices)

=
−

R
R
R

(0,0)
(
)

m

u

10
00

=
−

R
R
R

(0,0)
(
)

n

v

01
00

Bézier曲面细分(Subdivision of Bézier

surfaces)

用加密的控制网格来逼近Bézier曲面

61

<!-- page: 62 -->

曲面绘制(Rendering of Bézier surfaces)

Vector3D P[][]={{},…,{}}; // Control mesh
MyBezSurfDisplay()
{  …;float step = 0.01;

glBegin(GL_QUADS);
for (u = 0; u <1; u+=step)

for (v = 0; v<1; v+= step){

ver0 = Bezier(u,v); ver1 = Bezier(u+step, v);
ver2 = Bezier(u+step,v+step); ver1 = Bezier(u,v+step);
计算上述4个点的法向n0,n1,n2,n3;
glNormal3fv(n0); glVertex3fv(v0); glNormal3fv(n1); glVertex3fv(v1);
glNormal3fv(n2); glVertex3fv(v2); glNormal3fv(n3); glVertex3fv(v3);
}
glEnd(); …;
}

62

<!-- page: 63 -->

Bézier surfaces的缺点

全局性(Global property)

改变一个控制顶点位置影响整个曲面形状

光滑拼接困难(smoothly merge multiple Bezier

patches)

63

蓝色拱形三维曲面由多个可见多边形面片组成，局部面片间的棱线和法线变化明显，体现多个曲面片光滑拼接的困难。

<!-- page: 64 -->

内容

参数曲面表示

参数表示的数学原理

参数曲线

参数曲面

Bézier曲面

B-样条曲面

NURBS曲面

64

<!-- page: 65 -->

B样条曲面(B-spline surfaces)

定义

次数：ku + kv

控制顶点数：(nu+1) × (nv+1)

节点向量(Knot vectors)

{
}
0
1
1
,
,
,
,
,

u
u
i
n
k
u u
u
u
+
+
=
u

{
}
0
1
1
,
,
,
,
,

v
v
j
n
k
v v
v
v
+
+
=
v

65

<!-- page: 66 -->

B-spline surfaces (B样条曲面)

The surface (定义成张量积)

n
n

u
v

=
=
=∑∑
R
R

(
)
( )
( )
,
,
0
0
,

ij
i k
j k
i
j
u v
N
u N
v

u
v

{Rij}: 控制网格(control net)

Ni,ku(u) 和Ni,kv(v):B-spline 基

66

B样条曲面的控制网格：离散控制顶点排列成二维曲面网格，相邻顶点连接为控制多边形；曲面由控制顶点与两个方向的B样条基函数确定。

<!-- page: 67 -->

性质

局部性

控制顶点数

次数确定，控制顶点数可任意

(Bézier曲面的次数确定后，控制顶点数目就定了)

其性质与曲线类似

67

<!-- page: 68 -->

B-spline surfaces: examples

R4,4

R5,5
R0,5

R5,5
R0,5

R5,5

R0,5

R5,0

R5,0

R5,0

R0,0

R0,0

R0,0

(a) Uniform knots
(b) 端点重节点
(c)Local property of B-spline

surface

具有6×6个控制顶点双三次B-样条曲面：

(a) 均匀节点向量u= v =[-4, -3, -2, -1, 0, 1, 2, 3, 4, 5]，所构造曲面不插值角点

(b) 具有端点处4阶重节点的节点向量u= v =[0, 0, 0, 0, 1, 2, 3, 3, 3, 3]，曲面插值角点

(c) 采用了与图(b)相同的节点向量，扰动顶点R4,4的位置后，其形状变化的红色区域局限

于变动顶点的邻域中．

68

(a) Uniform knots：均匀节点向量生成的曲面位于6×6控制网格内部，不经过四个角控制顶点。

(b) 端点重节点：使用端点四重节点向量，双三次B样条曲面扩大到经过角控制顶点。

![image](../_visuals/ec43b56fa7185b949713f3c61c42a8776c3c5b299213ebb2aba75f2317364d76.jpg)

(c) Local property of B-spline surface：扰动R4,4后，红色区域表示受影响的局部曲面，其余紫色区域不变，形状变化局限于顶点附近。



<!-- page: 69 -->

Reconstruction(重构，Eck & Hoppe)

69

![image](../_visuals/3cb6e376f378d1b71c52ab96f0e7ecce2210330300b00d40b63d7629c399ef9c.jpg)

Reconstruction（Eck & Hoppe）：(a) Input: 4000 unorganized points P；(b) Step 1: Reconstructed mesh M₀；(c) Step 2a: Voronoi partition of M₀；(d) Step 2b: Delaunay triangulation of M₀；(e) Step 2c: Triangular base complex K△；(f) Step 3: Quadrilateral base complex K□。



<!-- page: 70 -->

70

![image](../_visuals/959348cab352f3115176076adda5972cded522c61ca969af8c0af6a24d9fc6fd.jpg)

(g) Step 4: Optimized control mesh；(h) Step 4: B-spline control net；(i) Step 4: B-spline surface S；(j) Step 5: Adaptively refined K□；(k) Step 5: Optimized control mesh；(l) Step 5: Final B-spline surface S。



<!-- page: 71 -->

Drawbacks of B-spline surfaces

It can not exactly

represent conic
surfaces
(不能精确表示二次
曲面：球面、圆柱面、
圆锥面等)

71

![image](../_visuals/6cf9bb2861b0927bdd4369510281b1695b4615a8cc5c54c5ab592ec30930ba2e.png)

RiCone：圆锥，参数height、radius、θmax，u沿周向、v沿母线；RiCylinder：圆柱，参数zmin、zmax、radius、θmax；RiSphere：球面，参数zmin、zmax、radius、θmax；RiParaboloid：抛物面，参数zmin、zmax、rmax、θmax。各图含x、y、z轴及u、v曲面参数方向。



<!-- page: 72 -->

Drawbacks of B-spline surfaces

Smooth stitching is also difficult(光滑拼接r

仍然困难)

72

![image](../_visuals/45521924284692d0ff963a8b90e3f2c26699c0031b10f01dff2609206f0f4cc8.jpg)

同一兔子模型的三个阶段/结果对比：左图保留了原模型高频细节；中、右图显示由多块样条曲面拼接构成的模型，曲面接缝及局部光滑程度可直接比较。



<!-- page: 73 -->

It is more difficult for complicated objects

73

复杂物体建模示例：具有多处尖角、弯曲身体与细部结构的龙形三维模型。

复杂物体建模示例：带重复球形凸起和鱼尾形瓶盖的蓝色透明容器。

复杂物体建模示例：由交织条带构成的镂空球形物体，以及由密集网格构成的立体雕塑。

<!-- page: 74 -->

内容

参数曲面表示

参数表示的数学原理

参数曲线

参数曲面

Bézier曲面

B-样条曲面

NURBS曲面

74

<!-- page: 75 -->

NURBS曲面(omitted)

NURBS曲面

增加了权因子作为形状控制手段

包含B-样条曲面和Bézier曲面

可以精确表示机械零件中常用的二次曲面

工业产品几何定义的STEP标准(1991年):

自由曲线曲面唯一地采用NURBS表示

75

<!-- page: 76 -->

NURBS曲面表示球面

NURBS精确表示的球面及其控制顶点

76

![image](../_visuals/69ab23a0eeaa4c23a4609a74fc9eb21dafc000a1aec767e478854b9456c4bbc9.png)

NURBS精确表示球面及其控制顶点：球面经纬方向曲线网格置于由控制顶点连接成的外部控制网格中。



<!-- page: 77 -->

小结

物体的参数曲面表示

参数表示的数学原理：曲线、曲面

参数曲线：Bézier、B-样条和NURBS曲线

参数曲面：Bézier、B-样条和NURBS曲面

参数曲线与曲面的绘制

77
