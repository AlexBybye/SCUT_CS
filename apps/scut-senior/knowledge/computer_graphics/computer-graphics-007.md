---
source_id: computer-graphics-007
course_id: computer_graphics
title: "5- Line & Polygon Clipping"
original_file: "学科资料/计算机图形学/5- Line & Polygon Clipping.pdf"
document_role: note
year: 
locator_type: page
---

# 5- Line & Polygon Clipping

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

二维线段裁剪(Line Clipping)

二维多边形裁剪(Polygon Clipping)

三维裁剪(3D Polygon Clipping)

3

<!-- page: 4 -->

为什么需要裁剪---剔除不可见部分

透视投影中视域四棱锥是指位于“前面”和

“后面”之间的四棱台

平行投影的视域形状一般

为长方体

投影时，要剔出位于视域

体外部的物体部分。

V

U

N

4

![image](../_visuals/0ea8b34e8e0612329ce0de8943d20b98f2dbff5bdd068d71f8c06a45ea023212.jpg)

三维奶牛模型及其周围裁剪平面示意。



<!-- page: 5 -->

为什么需要裁剪---实体造型

实体造型

多面体裁剪：实体造型布尔运算
图形反走样、消隐

5

![image](../_visuals/e960f3831bd14ab2c3ce9aae7d7a6df17fe641ade28b05b514c46a6937dd92f0.jpg)

耳部模型、球体、圆环以及组合后的耳饰效果。



![image](../_visuals/3d524a79c2c7f4c84e7666035446d03695322df69d152cf10a2a68a7a15cd888.jpg)

裁剪前的网图；裁剪后的网图。



<!-- page: 6 -->

内容(Section 2.5)

二维变换

三维变换

裁剪

二维线段裁剪

二维多边形裁剪

三维裁剪

关于三维变换与裁剪

6

<!-- page: 7 -->

三维变换流程图

局部坐标系
世界坐标系

造型变换

视点坐标系

取景变换
投影变换

图像坐标系
规格化设备

设备变换

坐标系

三维裁剪？

屏幕坐标系

视窗变换

二维裁剪？

7

<!-- page: 8 -->

裁剪

裁剪算法分类：

裁剪窗口维数：二维、三维

裁剪窗口类型：规则(矩形、六面体)和不规

则的(任意多边形和多面体)

裁剪对象类型：点、线、多边形、多面体

实现方式：软件和硬件实现

8

<!-- page: 9 -->

1 二维线裁剪

图形裁剪

确定画面中哪些点、线段或部分线段在裁剪窗口内。

显示位于窗口内的，

丢弃其它的。

裁剪效率

需要对大量的点、线段进行裁剪，因此裁剪算法的效

率十分重要

尽可能快速拒绝和接受，尽量少求交点

9

![image](../_visuals/34398179699eb3436892fb965ba554db25ff337126ecbc5e0f508a2b2af343bc.jpg)

考拉照片经不规则边界窗口裁剪后的图像。



<!-- page: 10 -->

二维线裁剪示意

10

<!-- page: 11 -->

一个简单的方法

11

<!-- page: 12 -->

12

<!-- page: 13 -->

二维线裁剪主要方法

Sutherland-Cohen 裁剪：编码

中点分割裁剪：除以2，移位运算

参数化裁剪与梁友栋-Barsky 裁剪：高效

率的裁剪

Nicholl-Lee-Nicholl裁剪：更为精细的判

断

……

13

<!-- page: 14 -->

I. E. Sutherland

Ivan Edward Sutherland (born 1938 in

Hastings, Nebraska)

Carnegie-Mellon Univ, Caltech, MIT

MIT: Sketchpad, 1963, MIT

1964: 入伍，国防部

Asso. Prof., 1966, Harvard

Prof., 1968, Utah

Dean, 1976, Caltech

Turing Award, 1988

14



<!-- page: 15 -->

In Utah

图灵奖得主Alan Kay，(oriented object programming,

graphical user interface)

z缓冲等技术的发明者Edwin Catmull

提出了反走样技术的Frank Crow

开发了Warnock算法的John Warnock，

发明Gouraud着色技术的Henri Gouraud

几何流水线之父Jimes H. Clark等。

Phong光照，B.T. Phong

15

<!-- page: 16 -->

Companies

犹他大学期间创办：Evans & Sutherland, 现在

仍在提供数字影院

发明虚拟现实头盔

Caltech：1980

Sutherland, Sproull and Associates 咨询公司

被SUN收购

VLSI

16

<!-- page: 17 -->

Cohen-Sutherland线段裁剪(2.5)

裁剪窗口为长方形, 裁剪对象为线段

裁剪平面被裁剪窗口分成9个区域

x𝑚𝑎𝑥
x𝑚𝑖𝑛

每个区域编码

8
9
10

如图所示.

𝑦𝑚𝑎𝑥

(outcode)

0
1
2

How to encode?

𝑦𝑚𝑎𝑥

5

4
6

17

<!-- page: 18 -->

Outcodes计算

已知窗口四条边的方程分别为

y = 𝑌𝑚𝑎𝑥; x= 𝑋𝑚𝑖𝑛; y= 𝑌𝑚𝑖𝑛; x = 𝑋𝑚𝑎𝑥;
int ComputeOutode(float x, float y){

int code = 0;

if y > 𝑌𝑚𝑎𝑥then code = 8；

0001

else if y < 𝑌𝑚𝑖𝑛;  code = 4；

if x > 𝑋𝑚𝑎𝑥code = code + 2;

else if x < 𝑋𝑚𝑖𝑛= code + 1;

return code;

0110

}

18

<!-- page: 19 -->

裁剪算法(Clipping algorithm)

1. code1=ComputeOutCode(p1), code2=ComputeOutCode(p2);
2.  if code1 & code2 ≠ 0 则位于窗口外
3.  else if code1 = 0 && code2 = 0 则位于窗口内
4.  else {
找到两端点中位于窗口外的一个端点p(设为p1);
依次判断p1位于下面哪条直线外侧

code1









code2

y = 𝑌𝑚𝑎𝑥, x= 𝑋𝑚𝑖𝑛, y = 𝑌𝑚𝑖𝑛, x = 𝑋𝑚𝑎𝑥,
有一个成立则做{

与外侧直线求交点c, 并把cp段丢掉, p1=c;
计算交点p1的outcode;
}
}
5.  对c到另一端点间的线段重复上述过程直到接受或拒绝;
19

<!-- page: 20 -->

例

1001

𝑥= 𝑋𝑚𝑎𝑥



0000

𝑦= 𝑌𝑚𝑎𝑥





𝑦= 𝑌𝑚𝑖𝑛



0110

0110

𝑥= 𝑋𝑚𝑖𝑛

0000

0000

0000

0110

20

<!-- page: 21 -->

例









21

<!-- page: 22 -->

Cohen-Sutherland的改进与扩展

C-S算法依固定次序对裁剪窗口的边进行

相交测试, 有可能会求得窗口外的交点.
Nicholl等提出了改进:

Nicholl et al. An efficient new algorithm for 2-D line

clipping: its development and analysis.
Siggraph 1987, 253-262.

易于推广到三维裁剪

22

<!-- page: 23 -->

梁-Barsky线段裁剪算法

ACM Transactions on Graphics,1984 (国内第

一篇TOG论文)

列入计算机图形学教科书唯一一个中国人提出

的算法

p1

直线段的参数化表示

𝑥= 𝑥0 + 𝑡∆𝑥

𝑦= 𝑦0 + 𝑡∆𝑦

p2

点位于矩形内:

ቊ𝑥𝑚𝑖𝑛≤𝑥0 + 𝑡∆𝑥<𝑥𝑚𝑎𝑥

𝑦𝑚𝑖𝑛≤𝑦0 + 𝑡∆y<𝑦𝑚𝑎𝑥

23

<!-- page: 24 -->

ቊ𝑥𝑚𝑖𝑛≤𝑥0 + 𝑡∆𝑥<𝑥𝑚𝑎𝑥

𝑦𝑚𝑖𝑛≤𝑦0 + 𝑡∆y<𝑦𝑚𝑎𝑥

于是有

上述条件用参数表示为

𝑡𝑝𝑘≤𝑞𝑘(𝑘= 1,2,3,4)
其中：

𝑝1 = −∆𝑥; 𝑞1= 𝑥1 −𝑥𝑚𝑖𝑛
𝑝2 = ∆𝑥;
𝑞1= 𝑥𝑚𝑎𝑥−𝑥1
𝑝3 = −∆y; 𝑞1= 𝑦1 −𝑦𝑚𝑖𝑛
𝑝4 = ∆𝑥;
𝑞4= 𝑦𝑚𝑎𝑥−𝑦1

24

<!-- page: 25 -->

25



给定 $p_i,q_i$，分情况：

- 若 $p_i<0,q_i<0$：$t\ge q_i/p_i$，线段由不可视半面进入可视半面。
- 若 $p_i=0$：$0\le q_i$。若 $q_i<0$，舍弃线段；若 $q_i\ge 0$，保留线段。
- 若 $p_i>0,q_i<p_i$：$t\le q_i/p_i$，线段由可视半面进入不可视半面。





$$\begin{aligned}
p_1&=-\Delta x;&q_1&=x_1-x_{\min}\\
p_2&=\Delta x;&q_1&=x_{\max}-x_1\\
p_3&=-\Delta y;&q_1&=y_1-y_{\min}\\
p_4&=\Delta x;&q_4&=y_{\max}-y_1
\end{aligned}$$
（原图第二、三行右式均标 $q_1$，第四行左式标 $\Delta x$；忠实保留，不擅自订正。）



<!-- page: 26 -->

P1

P0

26



举个例子来解释 Liang-Barsky 线段裁剪算法，设线段 $P_0P_1$ 的两个端点分别是 $P_0(-1,-2)$ 和 $P_1(2,4)$，矩形的边界分别是 $x_{\min}=0,x_{\max}=1,y_{\min}=0$ 和 $y_{\max}=1$，则有 $\Delta x=3$ 和 $\Delta y=6$。等式（6），得到
$$\begin{aligned}
p_1=-\Delta x=-3,\quad q_1=x_0-x_{\min}=-1,&\quad q_1/p_1=1/3;\\
p_2=\Delta x=3,\quad q_2=x_{\max}-x_0=2,&\quad q_2/p_2=2/3;\\
p_3=-\Delta y=-6,\quad q_3=y_0-y_{\min}=-2,&\quad q_3/p_3=1/3;\\
p_4=\Delta y=6,\quad q_4=y_{\max}-y_0=3,&\quad q_3/p_3=1/2;
\end{aligned}$$
根据这些数值，可以计算出 t0 和 t1 的值，即
$$\begin{cases}
t_0=\max(\{q_i/p_i\mid p_i<0,i=1,2,3,4\}\cup\{0\})=\max(1/3,1/3,0)=1/3\\
t_1=\min(\{q_i/p_i\mid p_i<0,i=1,2,3,4\}\cup\{1\})=\max(2/3,1/2,1)=1/2
\end{cases}$$
在实现中特别注意，当 $p_i<0,q_i\ge0$ 或者 $p_i>0,q_i\ge p_i$ 时，可以忽略 $q_i/p_i$ 的计算。
（原图第四项右式重复 $q_3/p_3$，$t_1$ 式中的条件与第二处 max 亦照录。）



<!-- page: 27 -->

2 二维多边形裁剪

裁剪窗口和被裁剪对象：多边形

对每条边作线裁剪：线裁剪

适合线框图,不适用于多边形着色

正确的多边形裁剪：区域裁剪

结果仍为封闭多边形

可能会并入一部分窗口作为多边形边界

可能是多个不相连的多边形

27

<!-- page: 28 -->

二维多边形裁剪问题描述

输入

裁剪窗口顶点坐标序列

{ 𝑢1, 𝑣1 , … , 𝑢𝑛, 𝑣𝑛}

被裁多边形顶点坐标序

列{ 𝑥1, 𝑦1 , … , 𝑥𝑚, 𝑦𝑚}

输出

按顺序输出裁剪结果

的顶点序列

保证多边形区域的封

闭性

28

<!-- page: 29 -->

Sutherland-Hodgman多边形裁剪(Section 8.5)

裁剪多边形(裁剪窗口): 凸多边形

被裁剪多边形: 任意简单多边形

(I. Sutherland and G. Hodgman. Reentrant polygon clipping.
Communication of ACM, 1974, 17(1):32-42.)

29

<!-- page: 30 -->

Sutherland-Hodgman多边形裁剪

结果多边形边分类

结果多边形顶点分类

被裁剪多边形的边(部分)

被裁剪多边形的顶点★

裁剪窗口的边(部分)

裁剪窗口的顶点■

两多边形的交点◎

◎

★

■

30

<!-- page: 31 -->

Sutherland-Hodgment算法

逐条取裁剪窗口的边对待裁多边形进行裁剪

31

<!-- page: 32 -->

每条边情况

输入: 上一条边得到的新的被裁剪多边形

输出: 新的多边形

方法: 按顺序取出被裁剪多边形的边进行裁剪

。共4种可能情况，产生0, 1或2个新顶点.

0个
1个
1个
2个

32

<!-- page: 33 -->

缺点与改进

可能包含非多边形内部的窗口边界:需后处理

artifact

33

<!-- page: 34 -->

Example: http://public.rz.fh-wolfenbuettel.de/~ludwiga/cg/polygonclipping_example.pdf

34

![image](../_visuals/5c571d4285666518bdeeb028d52caa1513d54ac62ed39dcff4b408ec53a40932.png)

原多边形顶点依序 v1 至 v15（v_n=v15）；窗口右、下、左、上边分别为 e1、e2、e3、e4。



<!-- page: 35 -->

35



1st run: Clip edge: e1; inputlist = {v1, v2, ..., v14, v15}, the given polygon:

|from|to|First point|Second point|Case|Add to output-list|remark|
|---|---|---|---|---|---|---|
|v15|v1|inside|inside|1|v1|n = 15, edge e1!|
|v1|v2|inside|inside|1|v2||
|v2|v3|inside|inside|1|v3||
|v3|v4|inside|inside|1|v4||
|v4|v5|inside|inside|1|v5||
|v5|v6|inside|outside|2|i1||
|v6|v7|outside|outside|3|||
|v7|v8|outside|inside|4|i2,v8||
|v8|v9|inside|inside|1|v9||
|v9|v10|inside|inside|1|v10||
|v10|v11|inside|inside|1|v11||
|v11|v12|inside|inside|1|v12||
|v12|v13|inside|inside|1|v13||
|v13|v14|inside|inside|1|v14||
|v14|v15|inside|inside|1|v15||

Output list after first clipping: o1 = {v1, v2, v3, v4, v5, i1, i2, v8, v9, v10, v11, v12, v13, v14, v15}



<!-- page: 36 -->

36



2nd run: Clip edge: e2; inputlist = o1:

|from|to|First point|Second point|Case|Add to output-list|remark|
|---|---|---|---|---|---|---|
|v15|v1|outside|inside|4|i3, v1|v_n = v15, edge e2!|
|v1|v2|inside|inside|1|v2||
|v2|v3|inside|inside|1|v3||
|v3|v4|inside|inside|1|v4||
|v4|v5|inside|inside|1|v5||
|v5|i1|inside|inside|1|i1||
|i1|i2|inside|inside|1|i2||
|i2|v8|inside|inside|4|v8||
|v8|v9|inside|inside|1|v9||
|v9|v10|inside|inside|1|v10||
|v10|v11|inside|inside|1|v11||
|v11|v12|inside|inside|1|v12||
|v12|v13|inside|inside|1|v13||
|v13|v14|inside|inside|1|v14||
|v14|v15|inside|outside|2|i4||

Output list after second clipping: o2 = {i3, v1, v2, v3, v4, v5, i1, i2, v8, v9, v10, v11, v12, v13, v14, i4}



<!-- page: 37 -->

37



3rd run: Clip edge: e3; inputlist = o2:

|from|to|First point|Second point|Case|Add to output-list|remark|
|---|---|---|---|---|---|---|
|i4|i3|inside|inside|1|i3|v_n=i4; edge e3!|
|i3|v1|inside|inside|1|v1||
|v1|v2|inside|inside|1|v2||
|v2|v3|inside|inside|1|v3||
|v3|v4|inside|inside|1|v4||
|v4|v5|inside|inside|1|v5||
|v5|i1|inside|inside|1|i1||
|i1|i2|inside|inside|1|i2||
|i2|v8|inside|inside|1|v8||
|v8|v9|inside|inside|1|v9||
|v9|v10|inside|inside|1|v10||
|v10|v11|inside|inside|1|v11||
|v11|v12|inside|inside|1|v12||
|v12|v13|inside|outside|2|i5||
|v13|v14|outside|inside|4|i6, v14||
|v14|i4|inside|inside|1|i4||

Output list after third clipping: o3 = {i3, v1, v2, v3, v4, v5, i1, i2, v8, v9, v10, v11, v12, i5, i6, v14, i4}



<!-- page: 38 -->

38



4th run: Clip edge: e4; inputlist = o3:

|from|to|First point|Second point|Case|Add to output-list|remark|
|---|---|---|---|---|---|---|
|i4|i3|inside|inside|1|i3|vn=i4; edge e4!|
|i3|v1|inside|inside|1|v1||
|v1|v2|inside|inside|1|v2||
|v2|v3|inside|inside|1|v3||
|v3|v4|inside|inside|1|v4||
|v4|v5|inside|inside|1|v5||
|v5|i1|inside|inside|1|i1||
|i1|i2|inside|inside|1|i2||
|i2|v8|inside|inside|1|v8||
|v8|v9|inside|outside|2|i7||
|v9|v10|outside|outside|3|||
|v10|v11|outside|inside|4|i8, v11||
|v11|v12|inside|outside|2|i9||
|v12|i5|outside|outside|3|||
|i5|i6|outside|inside|4|i10, i6||
|i6|v14|inside|inside|1|v14||
|v14|i4|inside|inside|1|i4||

Output list after fourth clipping: o4 = {i3, v1, v2, v3, v4, v5, i1, i2, v8, i7, i8, v11, i9, i10, i6, v14, i4}



<!-- page: 39 -->

39

![image](../_visuals/ac46095fd6273082c6cedd6d7768c8e5053f2c6f425e3336dbba6bc6867fe907.png)

e1（first run）：i1、i2；e2（second run）：i3、i4；e3（third run）：i5、i6；e4（fourth run）：i7、i8、i9、i10。蓝色原多边形与最终窗口内边界叠加。



<!-- page: 40 -->

一般多边形裁剪

裁剪多边形为凹多边形

被裁剪多边形为任意多边形

Weiler-Artherton算法

[1] K. Weiler and P. Artherton.

Hidden surface removal using
polygon area sorting. Siggraph
1997, 214-222.
[2] K. Weiler. Polygon comparison

using a graph representation.
Siggraph 1980, 10-18.

40

<!-- page: 41 -->

文本裁剪(Text clipping)

矢量文本裁剪：采用多边

完全位于裁剪窗口内才显示裁剪ABC

形裁剪算法实现文本的裁剪

点阵文本裁剪：

如果点阵是由软件生成的，点阵式文本的裁剪可以

归结为点的裁剪问题；

如果点阵式文本由硬件生成，可作简单处理：字符

41

文字旋转示例：字符串“教育 ABC”沿左上至右下的斜向基线排列，白色填充、蓝紫色外轮廓；各字符整体同步旋转，保持相对顺序。

<!-- page: 42 -->

文本裁剪

文本裁剪

42

文本裁剪（Text Clipping）：上图原字符串“Text Clipping”的左侧字母T完全位于虚线矩形窗口外，e与左窗口边界相交，其余字符在窗口内。下方左图按完整字符裁剪：删去T及不完整的e，显示“xt Clipping”。下方右图按字形边界裁剪：删去T和e在窗口外的笔画，保留e在窗口内的残余笔画以及“xt Clipping”。

<!-- page: 43 -->

3 三维裁剪

用途

实体造型中的布尔运算

图形流水线中的视见体裁剪

裁剪对象：线裁剪、面裁剪

裁剪窗口：规范的立方体、视域四棱锥

裁剪算法

Sutherland-Cohen、梁-Basky裁剪的推广

多边形Sutherland-Hodgman最初即针对三维裁剪

(I. Sutherland and G. Hodgman. Reentrant polygon clipping.
Communication of ACM, 1974, 17(1):32-42.)

43

<!-- page: 44 -->

关于三维变换与裁剪

何时裁剪?

投影前裁剪—三维裁剪

优点：只对可见的物体进

行投影，提高消隐效率

缺点：裁剪实现复杂

投影后裁剪—二维裁剪

优点：裁剪实现容易

缺点：需要对所有的物体

进行投影变换

44

室内三维场景的俯视投影示例：墙壁、门窗、沙发、茶几及其他家具均投影到同一视图中。

螺旋形零件的二维投影线框示例：以竖直红线为轴，轮廓由多圈相连的螺旋边界及上下端部构成。

<!-- page: 45 -->

三维裁剪实例

45

![image](../_visuals/0ea8b34e8e0612329ce0de8943d20b98f2dbff5bdd068d71f8c06a45ea023212.jpg)

三维奶牛模型及其周围裁剪平面示意。



<!-- page: 46 -->

三维裁剪窗口的规范化

什么是规范化

梯形正方形(中心在原点、边长为2)

视域体立方体(中心在原点心、边

长为2)

为什么引入规范视域体

简化投影：将透视投影转为正交投影

简化裁剪：棱台裁剪转为长方体裁剪

规范化变换

实现规范化的变换

46

<!-- page: 47 -->

三维裁剪窗口的规范化

规范化窗口再裁剪

平行投影：[0,1][0,1][−1,0] or [−1,1][−1,1][−1,1]

透视投影：[−1,1][−1,1][−1,1]

y

y

y

-z

-z

-z

x

x

x

透视投影

平行投影

规范化的视域体

47

<!-- page: 48 -->

二维情形的规范化

梯形矩形方法

y

(𝑦2, −𝑓)

梯形腰上的点矩形边上点

(𝑦1, −𝑛)

(𝑦, 𝑧)
s

𝑧+𝑓
𝑓−𝑛𝑦1 +

−𝑛+𝑧

-z

𝑓−𝑛𝑦2𝑦2

𝑠=

(−𝑦1, −𝑛)

(𝑛:near, 𝑓: far)

(−𝑦2, −𝑓)

梯形内部点矩形边内部点

𝑦2

y

𝑠𝑦;
𝑧’ = 𝑧

𝑦’ =

(𝑦2, 𝑛)
(𝑦2, 𝑓)

-z
(𝑦’,𝑧’)

(−𝑦2, 𝑛)
(−𝑦2, 𝑓)

48

<!-- page: 49 -->

三维规范化(Section 5.7.1)

y

一般情形

-z

棱台正方体(右图)
𝑧= −𝑓𝑧′ = 1;𝑧= −𝑛𝑧′ = −1

𝑧= −𝑓

张角为45°时

𝑧= −𝑛

𝑥′ 𝑦′ 𝑧′ 1 𝑇= N 𝑥𝑦𝑧1 𝑇，

x

透视投影

y

1
0
0
0
0
1
0
0
0
0
0
0
𝛼
−1

(1,1, −1)

(−1,1, −1)

N =

𝛽

(−1,1,1)

(1,1,1)

0

x
z

(1, −1, −1)

𝑛+𝑓
𝑛−𝑓, 𝛽= −

2𝑛𝑓
𝑛−𝑓

𝛼= −

(−1, −1,1)

(1, −1,1)

49

<!-- page: 50 -->

总结

裁剪

二维线裁剪

二维多边形裁剪

文本裁剪

三维裁剪

关于三维变换与裁剪

50
