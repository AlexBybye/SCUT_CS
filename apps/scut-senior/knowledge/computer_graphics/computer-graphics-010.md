---
source_id: computer-graphics-010
course_id: computer_graphics
title: "8- Half edge data structure and Euler Operation"
original_file: "学科资料/计算机图形学/8- Half edge data structure and Euler Operation.pdf"
document_role: note
year: 
locator_type: page
---

# 8- Half edge data structure and Euler Operation

<!-- page: 1 -->

计算机图形学与虚拟现实

冼楚华
Email: chhxian@scut.edu.cn
华南理工大学计算机科学与工程学院



<!-- page: 2 -->

课程信息

• 授课老师姓名：冼楚华
• Email: chhxian@scut.edu.cn
• 个人主页：https://chuhuaxian.github.io/
• QQ：89071086 （比较少用，非急事请不要私聊）
• 办公室：B3-202-2
• 课程QQ群（见二维码）



课程 QQ 群：2025计算机图形学@SCUT；群号：134660465。

<!-- page: 3 -->

内容

边界表示(B-rep)半边数据结构

实体造型欧拉操作

3

<!-- page: 4 -->

二维流型的概念（2D Manifold）

在数学中，一个二维流形是一种拓扑空间，其中每一点附近都类似于

二维欧几里得空间。更准确地说，二维流形上的每个点都有一个邻域
，该邻域与二维欧几里得空间同胚。

例子：非边界点邻域与圆同胚

4

非边界点邻域与圆同胚：绿色三角网格的内部点 $O$ 及其邻域映射至蓝色圆域，$O$ 对应圆域内部的点 $O'$。

<!-- page: 5 -->

二维流型的概念（2D Manifold）

在数学中，一个二维流形是一种拓扑空间，其中每一点附近都类似于

二维欧几里得空间。更准确地说，二维流形上的每个点都有一个邻域
，该邻域与二维欧几里得空间同胚。

例子：边界点的邻域与半圆同胚

5

边界点的邻域与半圆同胚：原绿色网格边界点 $O$ 通过映射 $f:O\mapsto O'$ 对应蓝色半圆域直径上的点 $O'$。

<!-- page: 6 -->

非流型(Non-manifold)

碟状相邻

非流型点

非流型边

6

![image](../_visuals/0d6426970ec3cbc82211ae5fb316a7e7eed39c965b315478e66a7eeda8153bd5.png)

非流形点与非流形边示意：左图上下两个三角面集合仅在一个共同的黑色顶点连接（非流形点）；右图三块三角面共享一条粗黑边（非流形边）。



<!-- page: 7 -->

非流型(Non-manifold)

非流型点

非流型边

7

![image](../_visuals/8d92c106aaa9ceceee46ae9ef6e7476f662117d06467c96cb3d17b58dcc51199.jpg)

非流形点和非流形边的立体示例：左组黄色立方体在尖角处接触，并与用球体连接的情况对比；右组绿色立方体沿边相接，并与通过圆柱状过渡连接的情况对比。



<!-- page: 8 -->

实体模型半边数据结构


体Body

体
Body


first face


面Face


first Loop


next

previous
next

面
Face


previous


环Loop


first half edge

previous
next

环
Loop


半边Halfedge


next


previous


opposite

previous
next

半边
HalfEdge


start vertex


to vertex


edge

边
Edge


顶点Vertex

顶点

Vertex


half edge

8

带方孔的立方体实体：正面有方形开口，孔内可见内壁；图中蓝色坐标轴标示孔上边界附近位置。

![image](../_visuals/cbc33aaf60a88c763f7b43223357c315f20e6a22d55335bbfe217a745a1da30e.png)

半边（half edge）示意：四个顶点构成菱形，中央竖边划为两个三角面；每条边含两个方向相反的半边。红色加亮中央由下至上的半边，并以不同红色箭头提示到相邻半边、反向半边与面的关系。



<!-- page: 9 -->

实体模型半边数据结构

start_vertex

to_vertex

next_halfedge

opposite_halfedge

loop

9

![image](../_visuals/d144913170109a436f42d8dd79f0ce075ab2674e6d85160055a768def8627c59.jpg)

半边数据结构的网格引用示意：黑色双向半边沿三角形边界布置，黄色、绿色、橙色及紫色箭头展示在顶点、相邻半边、反向半边（opposite_halfedge）、环（loop）之间的引用和遍历关系。



<!-- page: 10 -->

半边数据结构的一邻域访问



## 半边数据结构的一邻域访问

1. Start at vertex（从顶点出发）。

图中红色中心顶点连接周围五个蓝色顶点；外围相邻顶点也两两连边，构成五个三角面。每条边均由两个相反方向的半边组成。



<!-- page: 11 -->

半边数据结构的一邻域访问



### 半边数据结构的一邻域访问

1. Start at vertex（从顶点出发）。
2. Outgoing halfedge（取一条出射半边）。

图中取由中心顶点指向上方邻点的半边（红色箭头）。



<!-- page: 12 -->

半边数据结构的一邻域访问



### 半边数据结构的一邻域访问

1. Start at vertex（从顶点出发）。
2. Outgoing halfedge（取一条出射半边）。
3. Opposite halfedge（取反向半边）。

红色箭头切换为从上方邻点指向中心顶点的半边。



<!-- page: 13 -->

半边数据结构的访问



### 半边数据结构的访问

1. Start at vertex（从顶点出发）。
2. Outgoing halfedge（取一条出射半边）。
3. Opposite halfedge（取反向半边）。
4. Next halfedge（取下一条半边）。

沿当前面的边界访问下一条半边，红色箭头由中心顶点指向右上方邻点。



<!-- page: 14 -->

半边数据结构的一邻域访问



### 半边数据结构的一邻域访问

1. Start at vertex（从顶点出发）。
2. Outgoing halfedge（取一条出射半边）。
3. Opposite halfedge（取反向半边）。
4. Next halfedge（取下一条半边）。
5. Opposite（取反向）。

红色箭头反转为由右上方邻点指向中心顶点。



<!-- page: 15 -->

半边数据结构的一邻域访问



### 半边数据结构的一邻域访问

1. Start at vertex（从顶点出发）。
2. Outgoing halfedge（取一条出射半边）。
3. Opposite halfedge（取反向半边）。
4. Next halfedge（取下一条半边）。
5. Opposite（取反向）。
6. Next（取下一条半边）。
7. ...

红色箭头此时由中心顶点指向右下方邻点。如此反复执行 opposite 与 next，可绕中心顶点访问一邻域。



<!-- page: 16 -->

实体模型欧拉操作

欧拉操作旨在有效的构建B-rep

r

中的拓扑结构(通用、有效)

欧拉公式：V+F-E=2

扩展（欧拉–庞加莱公式）：

V+F-E=2(s-h)+r，其中s是

h

体的个数，h(hole or
handle) 是柄（亏格）的个
数，r（ring）是“内环面边
界”的数量

16

环面（torus）三角网格示例：绿色环面中央有一个贯穿的柄（handle），环面左上侧另有一个缺失网格形成的局部多边形内环边界。

<!-- page: 17 -->

实体模型欧拉操作

欧拉的选择(6维空间的5维超平面)

e
v
f
h
r
s
操作

1
1
0
0
0
0
mev

0
1
1
0
0
0
mef

1
0
1
0
0
1
mvfs

0
-1
0
0
1
0
kemr

0
0
-1
1
1
0
kfmrh

17

<!-- page: 18 -->

实体模型欧拉操作

相关缩写

h : hole (or handle)

s : solid

m : make

r : ring

f : face

k : kill

e : edge

s : split

v : vertex

j : join

18

<!-- page: 19 -->

欧拉操作-具体功能

mvfs: 定义一个体、一个面、一个外环、

一个点

反操作为kvfs

f

v

19

<!-- page: 20 -->

欧拉操作-具体功能

mvfs的实现：

f

v

20



```cpp
Vertex* EulerOperations::mvfs(const Point& _p)
{
    Vertex* v = nullptr;
    if (!body_)
    {
        delete body_;
        body_ = nullptr;
    }
    body_ = new Body;
    Face* face = new Face;
    Loop* loop = new Loop;

    v = new Vertex{_p, nullptr};

    body_->first_face_ = face;
    face->first_loop_ = loop;
    face->body_ = body_;
    loop->face_ = face;

    return v;
}
```
（按原图转写。）



<!-- page: 21 -->

欧拉操作-具体功能

mev:定义一个新点，同时定义一条连接

新点与另一给定点的边

反操作为kev

v0
v1

v0
v1

v0

v1

v0
v1

v0
v1

v0

v1

21

<!-- page: 22 -->

欧拉操作-具体功能

mev的实现：主要分两种情况(实现见源

代码)

v1

he1

he0

v0

22

![image](../_visuals/c34288cb49e2863a0da716598baba19bb48dd2718cd3e2a832a7f6678b697f46.png)

示意：上方橙色线连接三个蓝色节点和一个黄色末端节点；下方增加绿色顶点，黄色与绿色节点之间由两条方向相反的红色弧线连接，并有紫色与蓝色箭头表明新建半边间的引用关系。



<!-- page: 23 -->

欧拉操作-具体功能

mef: 以两给定点为端点定义一条新的边

，同时定义一个新的面(含一个新的环)

反操作为kef

v0
v1

v1

v0

v0
v1

v1

v0

<!-- page: 24 -->

欧拉操作-具体功能

kemr: 消去环中的一条边，定义一个内环

反操作为mekr

<!-- page: 25 -->

欧拉操作-具体功能

kfmrh:删除一个面，并将其定义为另一个

面的内环，进而在体中生成一个通孔或将
两物体合并成一个物体。

反操作为mfkrh

kfmrh 操作示例：黄色长方柱与蓝色底板在绿色四边形接触面相接，红色虚实边线标示接触面边界。通过删除一个面并将其定义为另一个面的内环，形成通孔或合并物体。其反操作是 mfkrh。

<!-- page: 26 -->

欧拉操作-具体功能

两个辅助操作：

semv(e0, v, e1): 将e0分割成两段，生成一个新的点v和一条新

的边e1

jemv(e0, e1): 合并两条相邻的边e0、e1，删除它们的公共端点v

e0

e0
e1

v

e0
e1

v

e0

<!-- page: 27 -->

欧拉操作-一个具体例子

![image](../_visuals/312d5c483d5a6f36a7befcb3b4c8b943ee694a69c91d4c69ef33226f96b125e2.png)

欧拉操作具体例子（上排 a–f、下排 g–l；每步含立体及俯视图）：

(a) mvfs；(b) mev 三次；(c) mef；(d) mev 四次；(e) mef 四次；(f) mev；(g) kemr；(h) mev 三次；(i) mef；(j) mev 四次；(k) mef 四次；(l) kfmrh。

通过顶点、边、面和内环的连续操作，从孤立顶点创建闭合四边形面、长方柱实体，再在上方形成内环，向底面延伸并最终形成矩形贯穿孔。



<!-- page: 28 -->

欧拉操作的结论

欧拉操作是有效的；用欧拉操作对形体操作结果在物理

上是可实现的，欧拉操作是完备的，任何形体可在有限
步的欧拉操作中构造出来。

所有流型体的边界表示都可由欧拉操作构造出来；

由欧拉操作构造出的边界表示在拓扑结构上一定是有效

的;

将其正确嵌入三维空间结果一定是流型体。

这些操作都给CAD模型中流形体的构建提供了理论的

依据，所以底层的大厦由此慢慢开始建立，就像数学的
光辉殿堂一样，理论的强有力的证明为它带来了严谨而
且让人信服的意义。

28

<!-- page: 29 -->

小结

半边数据结构

实体造型欧拉操作

29
