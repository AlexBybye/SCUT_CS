---
source_id: computer-graphics-005
course_id: computer_graphics
title: 2-Transformations
original_file: "学科资料/计算机图形学/2-Transformations.pdf"
document_role: note
year: 
locator_type: page
---

# 2-Transformations

<!-- page: 1 -->



# 计算机图形学与虚拟现实
冼楚华
Email: chhxian@scut.edu.cn
华南理工大学计算机科学与工程学院



<!-- page: 2 -->



## 课程信息
- 授课老师姓名：冼楚华
- Email: chhxian@scut.edu.cn
- 个人主页：https://chuhuaxian.github.io/
- QQ：89071086（比较少用，非急事请不要私聊）
- 办公室：B3-202-2
- 课程QQ群：2025计算机图形学@SCUT，群号134660465（原图附有二维码）。



<!-- page: 3 -->



- 2D 变换
  - 使用矩阵进行变换
  - 缩放、旋转、平移
- 齐次坐标



<!-- page: 4 -->



### 缩放

示例：对位于第一象限、左下角为原点的正方形钟面施加等比缩放 $S_{0.5}$，长宽各变成原来的一半，形状不变。



<!-- page: 5 -->



### 缩放变换

示例：$S_{0.5}$ 对第一象限钟面作等比缩放，横纵方向均缩小至原来的一半。

$$x'=sx$$
$$y'=sy$$



<!-- page: 6 -->



### 缩放矩阵

示例：$S_{0.5}$，将钟面和正方形相对原点等比缩小一半。

$$
\begin{bmatrix}x'\\y'\end{bmatrix}
=\begin{bmatrix}s&0\\0&s\end{bmatrix}
\begin{bmatrix}x\\y\end{bmatrix}
$$



<!-- page: 7 -->



### 非等比缩放

示例：$S_{0.5,1.0}$ 将钟面横向压缩一半而纵向保持不变，圆变为椭圆。

$$
\begin{bmatrix}x'\\y'\end{bmatrix}
=\begin{bmatrix}s_x&0\\0&s_y\end{bmatrix}
\begin{bmatrix}x\\y\end{bmatrix}
$$



<!-- page: 8 -->



### 反射矩阵

Horizontal reflection（水平反射）：钟面相对于纵轴镜像，横坐标取反，纵坐标不变。

$$x'=-x,\qquad y'=y$$

$$
\begin{bmatrix}x'\\y'\end{bmatrix}
=\begin{bmatrix}-1&0\\0&1\end{bmatrix}
\begin{bmatrix}x\\y\end{bmatrix}
$$



<!-- page: 9 -->



### 剪切变换

钟面所在正方形经水平剪切变为平行四边形。Hints：
- Horizontal shift is 0 at $y=0$（底边不发生水平位移）。
- Horizontal shift is $a$ at $y=1$（上边水平移动 $a$）。
- Vertical shift is always 0（纵坐标始终不变）。

$$
\begin{bmatrix}x'\\y'\end{bmatrix}
=\begin{bmatrix}1&a\\0&1\end{bmatrix}
\begin{bmatrix}x\\y\end{bmatrix}
$$



<!-- page: 10 -->



### 旋转变换

示例：$R_{45}$ 将左下角位于原点的钟面正方形绕原点逆时针旋转 $45^\circ$，旋转后的正方形其中一个顶点仍在原点，两条相邻边相对水平轴分别倾斜为 $45^\circ$ 和 $135^\circ$。



<!-- page: 11 -->



### 旋转矩阵

绕原点逆时针旋转 $\theta$，单位基向量 $(1,0)$ 旋转后为 $(\cos\theta,\sin\theta)$，$(0,1)$ 旋转后为 $(-\sin\theta,\cos\theta)$。两个结果作为旋转矩阵的列：

$$
\mathbf R_\theta=
\begin{bmatrix}
\cos\theta&-\sin\theta\\
\sin\theta&\cos\theta
\end{bmatrix}
$$



<!-- page: 12 -->



### Linear Transforms = Matrices

（of the same dimension，同维度）

$$x'=ax+by,\qquad y'=cx+dy$$

$$
\begin{bmatrix}x'\\y'\end{bmatrix}
=\begin{bmatrix}a&b\\c&d\end{bmatrix}
\begin{bmatrix}x\\y\end{bmatrix}
$$

$$\mathbf x'=\mathbf M\mathbf x$$



<!-- page: 13 -->



### 平移？

$T_{t_x,t_y}$ 将钟面整体向右、向上移动，形状和朝向不变：

$$x'=x+t_x$$
$$y'=y+t_y$$



<!-- page: 14 -->



显然，平移不能直接表示为矩阵相乘的形式：

$$
\begin{bmatrix}x'\\y'\end{bmatrix}
=\begin{bmatrix}a&b\\c&d\end{bmatrix}
\begin{bmatrix}x\\y\end{bmatrix}
+\begin{bmatrix}t_x\\t_y\end{bmatrix}
$$

So, translation is NOT linear transform!（平移不是线性变换。）



<!-- page: 15 -->



### 齐次坐标的引入

- 齐次坐标：每个坐标，新增一个分量。
- 2D point（二维点）$=(x,y,1)^{\mathrm T}$
- 2D vector（二维向量）$=(x,y,0)^{\mathrm T}$



<!-- page: 16 -->



### 齐次坐标的引入

在齐次坐标表示下，平移变换可以用矩阵相乘表示：

$$
\begin{pmatrix}x'\\y'\\w'\end{pmatrix}
=\begin{pmatrix}1&0&t_x\\0&1&t_y\\0&0&1\end{pmatrix}
\begin{pmatrix}x\\y\\1\end{pmatrix}
=\begin{pmatrix}x+t_x\\y+t_y\\1\end{pmatrix}
$$



<!-- page: 17 -->



### 齐次坐标

一般的，齐次坐标的形式：

$$
\begin{pmatrix}x\\y\\w\end{pmatrix}
\quad\text{is the 2D point}\quad
\begin{pmatrix}x/w\\y/w\\1\end{pmatrix},\quad w\ne0
$$



<!-- page: 18 -->



### 仿射变换

Affine map = linear map + translation（仿射映射是线性映射加平移）。

$$
\begin{pmatrix}x'\\y'\end{pmatrix}
=\begin{pmatrix}a&b\\c&d\end{pmatrix}
\begin{pmatrix}x\\y\end{pmatrix}
+\begin{pmatrix}t_x\\t_y\end{pmatrix}
$$

Using homogeneous coordinates（使用齐次坐标）：

$$
\begin{pmatrix}x'\\y'\\1\end{pmatrix}
=\begin{pmatrix}a&b&t_x\\c&d&t_y\\0&0&1\end{pmatrix}
\begin{pmatrix}x\\y\\1\end{pmatrix}
$$



<!-- page: 19 -->



### 二维变换

Scale（缩放）：

$$
\mathbf S(s_x,s_y)=\begin{pmatrix}s_x&0&0\\0&s_y&0\\0&0&1\end{pmatrix}
$$

Rotation（旋转）：

$$
\mathbf R(\alpha)=\begin{pmatrix}\cos\alpha&-\sin\alpha&0\\\sin\alpha&\cos\alpha&0\\0&0&1\end{pmatrix}
$$

Translation（平移）：

$$
\mathbf T(t_x,t_y)=\begin{pmatrix}1&0&t_x\\0&1&t_y\\0&0&1\end{pmatrix}
$$



<!-- page: 20 -->



### 逆变换

$$\mathbf M^{-1}$$

$\mathbf M^{-1}$ is the inverse of transform $\mathbf M$ in both a matrix and geometric sense.

即 $\mathbf M^{-1}$ 在矩阵意义和几何意义上都是变换 $\mathbf M$ 的逆。示意中原始钟面经 $\mathbf M$ 变为旋转钟面，旋转钟面再经 $\mathbf M^{-1}$ 回到原始位置及朝向。



<!-- page: 21 -->



### 组合

示例：如何使第一象限中左下角位于原点的轴对齐钟面正方形，变为沿水平轴右移且旋转成菱形、下顶点位于水平轴上的钟面？（用组合变换实现。）



<!-- page: 22 -->



### 先平移，后旋转

从左下角位于原点的钟面开始：
1. $T_{(1,0)}$：整体沿 $x$ 轴正向移动 1。
2. $R_{45}$：再绕原点逆时针旋转 $45^\circ$，钟面正方形变成位于第一象限的菱形。

组合矩阵为 $R_{45}\cdot T_{(1,0)}$。



<!-- page: 23 -->



### 先旋转，后平移

1. $R_{45}$：先绕原点逆时针旋转 $45^\circ$，钟面正方形的下顶点保持在原点。
2. $T_{(1,0)}$：整体沿 $x$ 轴正向移动 1，菱形下顶点位于$x$轴上。

组合矩阵为 $T_{(1,0)}\cdot R_{45}$。



<!-- page: 24 -->



### 变换顺序很重要！

- 上排：原图 $\to T_{(1,0)}\to R_{45}\cdot T_{(1,0)}$，先向右平移，再绕原点旋转，结果整体抬离水平轴。
- 下排：原图 $\to R_{45}\to T_{(1,0)}\cdot R_{45}$，先旋转，再向右平移，结果下顶点仍在水平轴上。

两者的结果不同，矩阵乘法的顺序不能互换。



<!-- page: 25 -->



### 组合变换

Sequence of affine transforms $A_1,A_2,A_3,\ldots$（一系列仿射变换）。

- Compose by matrix multiplication（通过矩阵相乘进行组合）。
- Very important for performance!（对性能非常重要。）

$$
A_n(\ldots A_2(A_1(\mathbf x)))=
\mathbf A_n\cdots \mathbf A_2\cdot\mathbf A_1\cdot
\begin{pmatrix}x\\y\\1\end{pmatrix}
$$

Pre-multiply $n$ matrices to obtain a single matrix representing combined transform（预先将 $n$ 个矩阵相乘，得到表示整个组合变换的单一矩阵）。



<!-- page: 26 -->



### 组合变换的分解

How to rotate around a given point $\mathbf c$?（如何绕指定点 $\mathbf c$ 旋转？）

1. Translate center to origin（把中心平移至原点）：$T(-\mathbf c)$。
2. Rotate（旋转）：$R(\alpha)$。
3. Translate back（平移回来）：$T(\mathbf c)$。

Matrix representation?（矩阵表示）

$$\mathbf T(\mathbf c)\cdot\mathbf R(\alpha)\cdot\mathbf T(-\mathbf c)$$



<!-- page: 27 -->



### 三维变换

Use homogeneous coordinates again（同样使用齐次坐标）：

- 3D point（3D点）$=(x,y,z,1)^{\mathrm T}$
- 3D vector（三维向量）$=(x,y,z,0)^{\mathrm T}$

In general, $(x,y,z,w)$ ($w\ne0$) is the 3D point:

$$ (x/w,\ y/w,\ z/w) $$



<!-- page: 28 -->



**三维变换**

Use 4×4 matrices for affine transformations

$$\begin{pmatrix}x'\\y'\\z'\\1\end{pmatrix}=\begin{pmatrix}a&b&c&t_x\\d&e&f&t_y\\g&h&i&t_z\\0&0&0&1\end{pmatrix}\cdot\begin{pmatrix}x\\y\\z\\1\end{pmatrix}$$

What’s the order?

Linear Transform first or Translation first?



<!-- page: 29 -->

本课件主要内容来源于 Games 101 课程，在此表示感谢！
