---
source_id: computer-graphics-009
course_id: computer_graphics
title: "7- Geometric representations （Chap 11-13）"
original_file: "学科资料/计算机图形学/7- Geometric representations （Chap 11-13）.pdf"
document_role: note
year: 
locator_type: page
---

# 7- Geometric representations （Chap 11-13）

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



课程QQ交流群：2025计算机图形学@SCUT；群号：134660465。

<!-- page: 3 -->

内容

网格曲面(Meshes)

数据获取(Data acquisition)

数据结构(Data structure for proximity

retrieving)

法向量计算(Normal computation)

3

<!-- page: 4 -->

Example: Polyhedral wigeon

(b) Flat shading

(a) Wireframe

(c) Smooth shading

线框图

6656 faces(面)，3474 vertices(顶点)

4

鸭子三角网格线框示例：由大量离散顶点和三角形边构成鸭身、头部和上举的翅膀，网格包含6656 faces（面）、3474 vertices（顶点）。

![image](../_visuals/6f300c7fe9a92ccb38549797d0ccadcc37cd191b830a8f50b29d743d47b1d662.jpg)

鸭子网格模型的平面着色（Flat shading）示例：三角面片之间亮度变化突兀，身体与两翼可见明显多边形棱面；网格含6656面、3474顶点。



![image](../_visuals/5be47e91cac5b9391b6c6f61fdb664302776a30acb47e45fc01066a28945a13f.jpg)

鸭子网格模型的 Smooth shading（平滑着色）示例：仍是同一几何网格（6656面，3474顶点），面片之间的颜色逐渐过渡，视觉上呈连续、平滑的曲面。



<!-- page: 5 -->

网格模型分类(classification of meshes)

网格是曲面的逐片线性逼近(linear approximation)

网格模型分类—按多边形

三角网格(Triangular mesh)

四边形网格(Quadrilateral mesh)

多边形网格(Polygonal mesh)

5

网格表达示例：同一人像雕塑左侧为较粗且稀疏的四边形网格，右侧为密集四边形网格；提高网格分辨率后轮廓、面部、手臂等形状的几何细节能够具体表达。

多边形网格（Polygonal mesh）示例：细长不规则三维物体采用较少且较大的三角面进行近似，轮廓较粗糙，局部形态细节不足。

同一细长不规则物体采用更多、较细的三角面表示，轮廓与部分局部凹凸形状更清晰。

同一细长不规则物体采用密集的小三角形构成网格，与较粗的网格相比能表现更多曲面变化、细节以及相对平滑的轮廓。

<!-- page: 6 -->

6

多边形网格示例：人物胸像由红色线框表示，面部五官和衣领附近的网格较密，其他相对平坦的区域网格较稀疏。

与线框胸像相对应的黄色多边形表面渲染：不同多边形面显示不同的颜色明暗，头发、衣服和脸部表面可见明显的几何分片。

<!-- page: 7 -->

内容

世界坐标系和景物(局部)坐标系

网格模型(Meshes)

多边形网格模型的数据来源

多边形网格的数据结构

多边形网格的优势与不足

7

<!-- page: 8 -->

三维数据获取(Data source)

三维扫描仪(3D scanner)

点云(Point cloud)

三角网格重建

(Mesh reconstruction)

断层扫描(CT, MRI)

等值面提取

(Marching cube)

照相机立体视觉

双目视觉

8

建筑物三维点云：黑底上的大量白色离散点构成建筑立面、窗户、平地和树木的空间轮廓。

X线断层扫描数据示例：一组4×4排列的头部横断面灰度图像，表示沿头部不同高度获取的一系列二维切片；各层颅骨轮廓与内部组织形态存在变化。

断层数据三维重建示例：红色人体头部表面模型，头顶和面部保留了逐层切片所产生的层状纹理及部分表面伪影。

植物三维重建示例：大量彩色点呈现植株的主干、分枝和叶片形态。

<!-- page: 9 -->

3D扫描仪

9

3D扫描仪应用：设备向大卫雕像头部投射橙红色激光线，由扫描装置读取物体表面几何信息。

<!-- page: 10 -->

Kinect

10

Kinect 深度感知设备（XBOX 360 Kinect）：长条形设备正面有多个光学窗口和状态指示灯，下方为支座。

Kinect 采集得到的室内三维场景数据：可辨认椅背、座垫、扶手、椅脚与周边物品，表面由密集采样点构成，部分遮挡区域存在数据缺失。

<!-- page: 11 -->

3D Scanners

11

3D Scanners：人体站于扫描区域的立柱之间，计算机显示人体三维重建结果；右侧绿色模型展示胸部、腰部等不同截面或测量位置。

<!-- page: 12 -->

X线断层摄影术(Computed Tomography)

12

X线断层摄影术（Computed Tomography，CT）设备：扫描机具有圆环形扫描孔和可以进入圆环的移动检查床。

<!-- page: 13 -->

计算机视觉(Camera)

13



**MonoPerfCap: Human Performance Capture from Monocular Video**（with voiceover）

Weipeng Xu¹, Avishek Chatterjee¹, Michael Zollhöfer¹, Helge Rhodin², Dushyant Mehta¹, Hans-Peter Seidel¹, Christian Theobalt¹

¹Max Planck Institute for Informatics, Saarland Informatics Campus；²EPFL（École Polytechnique Fédérale de Lausanne）



<!-- page: 14 -->

造型系统生成

网格曲面

细分曲面

参数曲面

隐式曲面

Parametric surfaces

Subdivision surfaces

Implicit surfaces

14

多边形网格与平滑曲面渲染对照：左侧为蓝色人体躯干状模型的三角网格线框，右侧为相同几何的蓝色光滑表面渲染。

![image](../_visuals/e46ad5a39dfc6419c91982611504cf70388bb56a30ff5dddcdfe4370d1582e0a.png)

细分曲面（Subdivision surfaces）示例：从左上粗糙控制网格开始，依次沿上排和下排细分，生成顶点、边和面越来越密集的网格，形状逐渐光滑并逼近最终曲面。图中红色线为坐标轴，蓝色线为不同细分阶段的网格。



![image](../_visuals/3e00902ba8b914339adda41494e85f671c97e6ff283adf212d7af1f882a7ce8d.png)

隐式曲面（Implicit surfaces）离散示意：上排为从粗到细的三维规则格网与黑色近似球面；格网密度提高后球面近似更加圆滑。下排展示较粗与较密的球面网格。



<!-- page: 15 -->

内容

世界坐标系和景物(局部)坐标系

网格(meshes)

多边形表示物体的主要来源

数据结构

法向量计算

参数曲面表示

15

<!-- page: 16 -->

OFF文件格式

三维网格模型存储格式

OFF, VRML, WRL, PLY, OBJ,

3DS,…

OFF格式

顶点数，面数，边数

顶点坐标列表(𝑥, 𝑦, 𝑧)

面索引列表(Facet list)

(顶点数顶点索引1 顶点索引2…)

16

<!-- page: 17 -->

OBJ文件格式

3474 vertices

Obj格式

顶点坐标列表(𝑥, 𝑦, 𝑧)

纹理坐标列表(𝑢, 𝑣)

法向量列表(𝑛𝑥, 𝑛𝑦, 𝑛𝑧)

Face normals

Vertex normals

三角面列表(Facet list)

17

三角面列表（Facet list）示例：展翅的鸭子三维模型采用密集三角网格表达，头部、翅膀、腹部等区域均由相互连接的顶点和三角面组成。

对应鸭子模型的着色效果：紫灰色主体、淡黄色鸭嘴、粉色脚和黑色眼睛，翅膀向上张开；三角网格经材质着色后形成完整模型。

<!-- page: 18 -->

主要信息

顶点坐标表
𝑣𝑖= (𝑥𝑖, 𝑦𝑖, 𝑧𝑖) 𝑖= 1,2, … ,顶点数

纹理坐标表
𝑣𝑡𝑝= 𝑢𝑝, 𝑣𝑝, 𝑝= 1, … , 纹理坐标数

法向表
𝑣𝑛𝑎= (𝑛𝑥𝑎, 𝑛𝑦𝑎, 𝑛𝑧𝑎), 𝑎= 1,…,法向数

面表
𝑓𝑠= (𝑣𝑖/𝑣𝑡𝑝/𝑣𝑛𝑎, 𝑣𝑗/𝑣𝑡𝑞/𝑣𝑛𝑏, 𝑣𝑘/𝑣𝑡𝑟/𝑣𝑛𝑐, … ),

s = 1,…,面片数

Reference for details：

https://en.wikipedia.org/wiki/Wavefront_.obj_file
http://ozviz.wasp.uwa.edu.au/~pbourke/dataformats/obj/

18

<!-- page: 19 -->

Obj文件例子

# List of geometric vertices, …

v 0.123 0.234 0.345 1.0

v ... ...

# List of texture coordinates, in (u, v [,w]) coordinates...

vt 0.500 1 [0]

vt ... ...

# List of vertex normals in (x,y,z) form...

vn 0.707 0.000 0.707

vn ... ...

# Parameter space vertices in ( u [,v] [,w] ) form;

vp 0.310000 3.210000 2.100000

vp ... ...

# Polygonal face element (see below)

f 1 2 3

f 3/1 4/2 5/3

f 6/4/1 3/5/3 7/6/5

f 7//1 8//2 9//3 f ... ...

19

OBJ三维模型示例：灰色人物头部模型，表面呈现头发纹理、五官和脸部细节。

<!-- page: 20 -->

三角网格模型顶点的法向估计

记网格模型为M = 𝑉, 𝐸, 𝐹

顶点集合𝑉= {v𝑖∈𝑅3, 𝑖= 1,2, … , 𝑁}

边集合𝐸⊂1,2, … , 𝑁× 1,2, … , 𝑁

= [1,2, … , 𝑁]2

面集合𝐹⊂[1,2, … , 𝑁]3

v𝑘

三角形(𝑖, 𝑗, 𝑘) ∈F的法向

n

v𝑖= (𝑥𝑖, 𝑦𝑖, 𝑧𝑖)

(v𝑗−v𝑖)×(v𝑘−v𝑖)

v𝑖

n =

v𝑗

(v𝑗−v𝑖)×(v𝑘−v𝑖)

20

同一细长不规则物体采用更多、较细的三角面表示，轮廓与部分局部凹凸形状更清晰。

<!-- page: 21 -->

三角网格模型顶点的法向近似计算

记网格模型为M = 𝑉, 𝐸, 𝐹

顶点集合𝑉= {v𝑖∈𝑅3, 𝑖= 1,2, … , 𝑁}，v𝑖= (𝑥𝑖, 𝑦𝑖, 𝑧𝑖)

边集合𝐸⊂[1,2, … , 𝑁]2；面集合𝐹⊂[1,2, … , 𝑁]3

顶点法向估计(很多方法)

vi
𝐧

Laplace算子法
𝛅𝑖= 𝐴σ𝑘=1

…
vi1

v𝑖

𝑛
𝑤𝑘(v𝑖𝑘−v𝑖).

𝛽𝑘

1
𝑛(𝑛为v𝑖的邻接顶点个数);

𝑤𝑘=

𝛼𝑘

vi𝑘

或𝑤𝑘= (𝑐𝑜𝑡𝛼𝑘+ 𝑐𝑜𝑡𝛽𝑘)

…

vi𝑘−1

𝛅𝑖
𝛅𝑖.

∴𝐧=

21

同一细长不规则物体采用更多、较细的三角面表示，轮廓与部分局部凹凸形状更清晰。

<!-- page: 22 -->

2 数据结构(Data structure)

支持局部信息存取

绘制(Rendering)

形状编辑(Mesh editing)

拓扑编辑(Topology editing)

邻接关系查询(Proximity query)
(顶点的邻边、邻面？边的顶点、邻面？面的顶点、边、邻面)

22

拓扑及邻接关系示例：左侧兔子由稀疏三角网格表示，右侧为密集三角面组成的金色兔子模型，网格密度显著增加。

<!-- page: 23 -->

半边结构(Half-Edge  Structure)

可定向的二维流形(Orientable 2D manifolds)

又名Doubly connected edge list (DCEL)

指向顶点
指向半边
指向相邻半边
指向面

23

莫比乌斯带（Möbius strip）示例：矩形长带一端旋转半圈后与另一端连接，形成具有单一侧面、单条边界且不可定向的曲面。

![image](../_visuals/744a78b15f053ad589c01e3fc3600918f94ebfac60021f779e73432ba7457525.jpg)

网格邻接/非流形连接的几何示意：左图以红点和黄色面突出显示两个顶点及与其相邻的三角面；中图黄色三角面与绿色三角扇共享红色中心顶点；右图多个异色多边形沿红色边相接。紫色点表示顶点，黑线表示面边界。



![image](../_visuals/42fe0e8fc24353e4905bf44cf445e5cd275965c73f7fdd1ca892b93ce6820036.png)

半边（half-edge）数据结构引用示意：黄色箭头 to_vertex 指向该半边的终止顶点；绿色 next_halfedge 指向同一面边界环中下一半边；橙红色 opposite_halfedge 指向同一无向边上方向相反的配对半边；紫色 face 指向该半边邻接的面。黑色箭头显示各半边方向。



<!-- page: 24 -->

半边结构----半边信息

每条半边存储如下信息

指向其末端顶点

指向其另一半

指向所在的面

指向所在面的下一半边

struct HE_edge {

HE_vert* vert;  //末端点
HE_edge* pair; //同一边的另一半
HE_face* face; //邻接面
HE_edge* next;//下一半边
};

24

半边网格示意：橙色圆点为顶点，蓝色带状箭头表示各多边形面边界的有向半边，黄色小箭头表示半边之间的连接/配对关系；相邻面共用的边具有两条方向相反的半边。

<!-- page: 25 -->

半边结构----面信息

每个面存储信息

指向该面的一条半边

struct HE_face {

HE_edge* edge;

// one of the half-edges
// bordering the face
};

25

半边网格示意：橙色圆点为顶点，蓝色带状箭头表示各多边形面边界的有向半边，黄色小箭头表示半边之间的连接/配对关系；相邻面共用的边具有两条方向相反的半边。

<!-- page: 26 -->

半边结构----顶点信息

每个顶点存储如下信息

3D 坐标(coordinates)

指向以其为顶点的半边

struct HE_vert {

float x; float y; float z;
HE_edge* edge; // one of the half-edges

// emanating from the vertex
};

How to create?
Reference for details：books in computational geometry

26

半边网格示意：橙色圆点为顶点，蓝色带状箭头表示各多边形面边界的有向半边，黄色小箭头表示半边之间的连接/配对关系；相邻面共用的边具有两条方向相反的半边。

<!-- page: 27 -->

例子(continued)

𝒗𝟓

𝒗𝟐

𝒆𝟓, 𝟏

𝒆𝟒, 𝟏

𝒇𝟐

𝒆𝟑, 𝟏𝒆𝟑, 𝟐

𝒆𝟕, 𝟏

𝒇𝟑
𝒆𝟏, 𝟏

𝒇𝟏

𝒆𝟒, 𝟐

𝒗𝟒

𝒆𝟔, 𝟏

𝒗𝟑

𝒆𝟐, 𝟏

𝒗𝟏

半边
起点
相邻半边
面
下条半边前条半边
𝑒3,1
𝑣3
𝑒3,2
𝑓1
𝑒1,1
𝑒2,1
𝑒3,2
𝑣2
𝑒3,1
𝑓2
𝑒4,1
𝑒5,1
𝑒4,1
𝑣3
𝑒4,2
𝑓2
𝑒5,1
𝑒3,2
𝑒4,2
𝑣5
𝑒4,1
𝑓3
𝑒6,1
𝑒7,1

27

<!-- page: 28 -->

例子: half-edge structure

𝒗𝟓

𝒗𝟐

𝒆𝟓, 𝟏

𝒆𝟒, 𝟏

𝒇𝟐

𝒆𝟑, 𝟏𝒆𝟑, 𝟐

𝒆𝟕, 𝟏

𝒇𝟑
𝒆𝟏, 𝟏

𝒇𝟏

𝒆𝟒, 𝟐

𝒗𝟒

𝒆𝟔, 𝟏

𝒗𝟑

𝒆𝟐, 𝟏

𝒗𝟏

顶点
坐标
以此为起点的半边
𝑣1
(𝑥1, 𝑦1, 𝑧1)
𝑒2,1
𝑣2
(𝑥2, 𝑦2, 𝑧2)
𝑒1,1
𝑣3
(𝑥3, 𝑦3, 𝑧3)
𝑒4,1
𝑣4
(𝑥4, 𝑦4, 𝑧4)
𝑒7,1
𝑣5
(𝑥5, 𝑦5, 𝑧5)
𝑒5,1

面
半边
𝑓1
𝑒1,1
𝑓2
𝑒3,2
𝑓3
𝑒4,2

28

<!-- page: 29 -->

创建半边结构伪代码

map< pair<unsigned int, unsigned int>, HalfEdge* > Edges;
1.遍历网格模型的所有面F{
2.      遍历F的每条边(u,v){
//创建节点
3.            Edges[pair(u,v)] = new HalfEdge();
4.            Edges[pair(u,v)]→face = F;
5.            Edges[pair(u,v)]→vert = v;
6.       }

v5

v2

e3,1 e3,2
e4,1
e5,1

f2
f3
e1,1

e7,1

f1

e4,2

v4

e6,1

v3

e2,1

v1

7.
遍历F的每条边(u,v) {
//完善节点信息
8.            Edges[pair(u,v)] →nextHalfEdge = next half-edge in F;
9.            if ( Edges.find(pair(v,u))!= Edges.end() ) {
10.               Edges[pair(u,v)] →oppoHalfEdge = Edges[pair(v,u)];
11.               Edges[pair(v,u)] →oppoHalfEdge = Edges[pair(u,v)];
12            }
13.     }
14. }

29

<!-- page: 30 -->

半边结构支持网格的基本操作


Mark mesh boundary(标记边界点)


Create edge adjacency(创建邻接边)


Add vertex(增加顶点)


Add edge(增加边)


Add polygonal face(增加面)


Delete polygonal face(删除面)


Delete edge(删除边)


Delete vertex(删除顶点)

…

30

网格模型示例：办公转椅的靠背、座面、支撑柱、轮脚等组件都用网格曲面表达，能观察到各组件的三角形或多边形网格边界。

<!-- page: 31 -->

简单讨论

优缺点

Adv.：查询时间𝑂(1)，操作时间𝑂(1)

Disadv.：数据有冗余、只适用于2D流形表面

更多信息

CGAL：the Computational Geometry

Algorithms Library，http://www.cgal.org

OpenMesh：http://www.openmesh.org

Meshlab: http://www.meshlab.net/

31

网格处理/可视化示例：绿色多面体表面由多个三角面片构成，白色线段标出它们的网格边，红色线位于其中一条边上。

<!-- page: 32 -->

顶点法向量另一种计算

𝑣𝑖与三角形𝑡1, 𝑡2, … , 𝑡𝑘相邻,

其法向n𝑖用下式计算

𝑘
𝐴𝑡𝑗n𝑡𝑗,

n𝑖= σ𝑗=1

𝐴𝑡𝑗是𝑡𝑗的面积

32

顶点法向示意：共享顶点周围有四个面，其面法向分别为 N1、N2、N3、N4（橙色箭头）；综合这些邻接面法向得到最终顶点法向 Nfinal（绿色向上箭头）。

<!-- page: 33 -->

内容

世界坐标系和景物(局部)坐标系

多边形表示

多边形表示物体的主要来源

多边形表示的数据结构

多边形表示的优势与不足

33

<!-- page: 34 -->

多边形表示的优势

简单

任意拓扑

丰富细节

图形硬件支持多

边形物体的加速
绘制

34

多边形物体示例：红色人物状模型，表面由多个多边形面片构成，可见明显棱面与高光，几何结构呈现复杂细节。

多边形物体示例：红色站立人体模型具备较完整人体比例、面部和服装表面细节，两臂向下斜伸；表面反射及轮廓呈连续外形。

<!-- page: 35 -->

多边形表示的不足

是一种逼近表示，难以满足交互时放大要求

难以用传统方法修改(编辑)物体外形

缺乏解析表达式，几何属性计算困难

在表示复杂拓扑和具有丰富细节的物体时，数

据量庞大，建模、编辑、绘制、存储的负担重

35

<!-- page: 36 -->

网格曲面的数字几何处理(1)

网格曲面的来源

输入数据的预处理

三维扫描

几何误差的消除

CAD输出

拓扑误差的消除

断层扫描

36

Input Data（输入数据）：Range-Scan（距离/深度扫描，示例为座姿雕像点云及重建曲面）；CAD（计算机辅助设计，示例为机械部件网格）；Tomography（断层扫描，示例为头部三维断层数据）。

![image](../_visuals/1e8733b3038198297eda43a81ae932c5913c3578d738853bd72a29eef6c63989.jpg)

Removal of topological and geometrical errors（去除拓扑与几何错误）：汽车格栅模型中以绿色标出破裂/开口等边界；放大的中图显示原有不规则缺口，右图展示修复后的网格局部。



<!-- page: 37 -->

网格曲面的数字几何处理(2)

网格曲面的质量检测

网格去噪与光顺

曲率图

几何特征、细节与噪音

曲率线图

保持几何特征与细节的

前提下去噪音

37

![必要图示](../_visuals/e4a36dc67d47fccf31ed0c9393f7a7230b9ced91837804721f4cbf8722db1aea.png)

Analysis of surface quality（曲面质量分析）：同一汽车外壳的三种分析图，前两图使用不同颜色显示表面几何性质的分布，第三幅显示密集曲线纹理，用于观察曲面特征与质量。



![image](../_visuals/d9e9cfcd7b01fa503b59e4915789cd854484c52695a781b27a0e3e133438c1f4.jpg)

Surface smoothing for noise removal（曲面平滑以去除噪声）：人头像模型及眼部放大图，显示平滑曲面细节和另一种彩色表面分析结果；目标是在保持几何特征与细节前提下消除噪声。



<!-- page: 38 -->

网格曲面的数字几何处理(3)

网格曲面的参数化

网格曲面的简化

重新网格化

降低几何复杂性

形状编辑

提高处理、显式效

率

纹理映射

……

38

Parameterization（参数化）：将汽车外壳的三维曲面设定网格参数坐标（左图为覆盖车身的经纬状线条），并映射/展开成二维参数域（右图为车身展开状图）。可用于纹理映射等。

Simplification for complexity reduction（为降低复杂度进行简化）：同一曲面模型由密集三角形网格逐步变成更少、较大的三角面片，同时尽量维持总体轮廓与几何特征。

<!-- page: 39 -->

网格曲面的数字几何处理(4)

重新网格化以提高网

网格曲面编辑

格曲面的质量

多分辨率编辑

面片简化

自由编辑

逼近与拟合

39

![image](../_visuals/21e274ac899a5bf10c872f26e9a5fb5cf77aae336a25a3775274928266f3cf21.jpg)

Remeshing for improving mesh quality（重构网格以提高网格质量）：左侧原始网格局部可见大小悬殊、细长、不规则的三角形；右侧重网格后局部面片大小及形状更均匀，网格划分规则性提高，维持整体外形。



Freeform and multiresolution modeling（自由形状与多分辨率建模）：从原始汽车前部曲面出发，拖动不同位置的控制点（红色小球/控制杆），局部改变前保险杠或翼子板轮廓，保留其余模型的整体形状。

<!-- page: 40 -->

多边形表示的大规模场景：草地

16.7×106个多边形

40

多边形表示的大规模草地场景：草、花朵、树木和远景树林组成复杂三维自然场景；课件标注为 $16.7\times10^6$ 个多边形。

<!-- page: 41 -->

多边形表示的复杂物体：油轮

41

多边形表示的复杂物体：油轮及其管道设备的整体与局部三维CAD模型，图中文字为“82 million polygons”（8200万个多边形）。

<!-- page: 42 -->

大规模网格模型：雕塑

42

大规模网格模型：David（大卫），56,230,343 polygons；St. Matthew（圣马太），372,422,615 polygons。图示来源：Courtesy Digital Michelangelo Project, Stanford University（斯坦福大学数字米开朗基罗项目）。



<!-- page: 43 -->

Michelangelo，1475年3月6日－1564年2月18日

43



米开朗基罗作品示例：大理石《圣殇》（Pietà），表现圣母抱着基督的雕塑。

米开朗基罗作品背景示例：由立柱、龛位和多尊人物雕塑组成的纪念性建筑雕塑构图，中央下方为坐姿雕像。

米开朗基罗绘画示例：宗教题材壁画中的人物局部，体现复杂的人体姿态及绘画艺术。

罗马圣彼得大教堂的圆顶，米开朗基罗设计。圆顶在他逝世时还没有完成。

<!-- page: 44 -->

小结

多边形网格表示的相关概念

多边形网格表示的半边结构

法向量计算

网格渲染

44
