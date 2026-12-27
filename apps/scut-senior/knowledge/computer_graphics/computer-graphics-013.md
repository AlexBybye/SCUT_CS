---
source_id: computer-graphics-013
course_id: computer_graphics
title: GAMES101_Lecture
original_file: "学科资料/计算机图形学/GAMES101_Lecture_06.pdf"
document_role: note
year: 
locator_type: page
---

# GAMES101_Lecture

<!-- page: 1 -->

Introduction to Computer Graphics

GAMES101, Lingqi Yan, UC Santa Barbara

Lecture 6:

Rasterization 2
(Antialiasing and Z-Buﬀering)

http://www.cs.ucsb.edu/~lingqi/teaching/games101.html



<!-- page: 2 -->

Announcements

• Homework 1
- Already 49 submissions so far!
- In general, start early

• Today’s topics are not easy
- Having knowledge on Signal Processing is appreciated
- But no worries if you don’t

 2

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 3 -->

Last Lectures

• Viewing
- View + Projection + Viewport

• Rasterizing triangles
- Point-in-triangle test
- Aliasing

 3

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 4 -->

Today

• Antialiasing
- Sampling theory
- Antialiasing in practice

• Visibility / occlusion
- Z-buffering

 4

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 5 -->

Recap: Testing in/out △ at pixels’ centers

 5

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 6 -->

Pixels are uniformly-colored squares

 6

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 7 -->

Compare: The Continuous Triangle Function

 7

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 8 -->

What’s Wrong With This Picture?

Jaggies!

 8

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 9 -->

Aliasing

Is this the best we can do?

Slide courtesy of Prof. Ren Ng, UC Berkeley

 9

CS180, Winter 2020
Lingqi Yan, UC Santa Barbara

放大后的放射状三角形与圆环边缘呈现像素级阶梯状锯齿（Aliasing）。

![必要图示](../_visuals/453f5b0e260bb9d02fbd60b08619a37d20375601ff17ed01e07092435b31184d.png)

![必要图示](../_visuals/4f07885e3ad221d247b0bf936d1f0430eb95d8ce1bfb12c17a363b8bbf572644.png)

软件光栅化示例：Software Renderer - Reference；中心为黄色圆及青、橙、红色放射图案，右上将两条斜边按像素网格放大，显示阶梯状锯齿。



<!-- page: 10 -->

Sampling is Ubiquitous in

Computer Graphics

<!-- page: 11 -->

Rasterization = Sample 2D Positions

 11

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 12 -->

Photograph = Sample Image Sensor Plane

 12

GAMES101
Lingqi Yan, UC Santa Barbara

Photograph = Sample Image Sensor Plane。照片是对图像传感器平面进行空间采样；放大局部可见由离散像素构成的图像。

<!-- page: 13 -->

Video = Sample Time

Harold Edgerton Archive, MIT

 13

GAMES101
Lingqi Yan, UC Santa Barbara

Video = Sample Time。网球运动员挥拍过程的多次曝光记录在一幅图中，球拍呈多个离散位置，说明运动过程可用不同时刻的采样表示。来源：Harold Edgerton Archive, MIT。

<!-- page: 14 -->

Sampling Artifacts
(Errors / Mistakes / Inaccuracies) in

Computer Graphics

<!-- page: 15 -->

Jaggies (Staircase Pattern)

This is also an example of “aliasing” – a sampling error

 15

GAMES101
Lingqi Yan, UC Santa Barbara

放大后的放射状三角形与圆环边缘呈现像素级阶梯状锯齿（Aliasing）。

![必要图示](../_visuals/453f5b0e260bb9d02fbd60b08619a37d20375601ff17ed01e07092435b31184d.png)

![必要图示](../_visuals/4f07885e3ad221d247b0bf936d1f0430eb95d8ce1bfb12c17a363b8bbf572644.png)

软件光栅化示例：Software Renderer - Reference；中心为黄色圆及青、橙、红色放射图案，右上将两条斜边按像素网格放大，显示阶梯状锯齿。



<!-- page: 16 -->

Moiré Patterns in Imaging

[mwɑ:]

lystit.com

Skip odd rows and columns

 16

GAMES101
Lingqi Yan, UC Santa Barbara

![image](../_visuals/a62c57e1eca3eb5787a85e0a92ddf1d189eeef8c8b893569c25e71961050d8ce.jpg)

原始图像（375×500）：细密蓝白织纹的衬衣和红、蓝、白相间的格纹领带，纹理频率较高。



![image](../_visuals/5366390ca245cf31f674cf566261712702b063a2783c3d954bad4f37725c2f50.jpg)

跳过奇数行与列（Skip odd rows and columns）后的图像（188×251）：衬衣和领带出现原图中不明显的粗大条纹、波纹和失真，这是欠采样导致的摩尔纹（aliasing）。



<!-- page: 17 -->

Wagon Wheel Illusion (False Motion)

 17

GAMES101
Lingqi Yan, UC Santa Barbara

Wagon Wheel Illusion（False Motion，车轮假运动）：一个具有重复放射条纹和同心环的旋转圆盘。对周期图样进行时间采样时，连续帧可能误呈现较慢旋转、停转甚至反向旋转。

<!-- page: 18 -->

Sampling Artifacts in Computer Graphics

Artifacts due to sampling - “Aliasing”

• Jaggies – sampling in space
• Moire – undersampling images
• Wagon wheel effect – sampling in time
• [Many more] …

Behind the Aliasing Artifacts

• Signals are changing too fast (high frequency),
but sampled too slowly

 18

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 19 -->

Antialiasing Idea:
Blurring (Pre-Filtering) Before

Sampling

<!-- page: 20 -->

Rasterization: Point Sampling in Space

Sample

Note jaggies in rasterized triangle
where pixel values are pure red or white

 20

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 21 -->

Rasterization: Antialiased Sampling

Pre-Filter

Sample

(remove frequencies above Nyquist) (?)

Note antialiased edges in rasterized triangle

where pixel values take intermediate values

 21

GAMES101
Lingqi Yan, UC Santa Barbara

抗走样三角形示例：白色背景上的红色三角形边缘并非红白两色突然切换，而是由红色经浅红色等中间像素值逐渐过渡（Note antialiased edges in rasterized triangle where pixel values take intermediate values）。

<!-- page: 22 -->

Point Sampling

 22

GAMES101
Lingqi Yan, UC Santa Barbara

放大后的放射状三角形与圆环边缘呈现像素级阶梯状锯齿（Aliasing）。

![必要图示](../_visuals/453f5b0e260bb9d02fbd60b08619a37d20375601ff17ed01e07092435b31184d.png)

![必要图示](../_visuals/4f07885e3ad221d247b0bf936d1f0430eb95d8ce1bfb12c17a363b8bbf572644.png)

软件光栅化示例：Software Renderer - Reference；中心为黄色圆及青、橙、红色放射图案，右上将两条斜边按像素网格放大，显示阶梯状锯齿。



<!-- page: 23 -->

Antialiasing

 23

GAMES101
Lingqi Yan, UC Santa Barbara

放大后的放射状三角形与圆环边缘呈现像素级阶梯状锯齿（Aliasing）。

抗走样的测试图案：黄色中心圆盘，周围有浅蓝色、橙红色及大量尖锐放射三角形；曲线、尖端与密集交界可用来观察边缘采样效果。

![必要图示](../_visuals/59189b502654136113d80c2922871fb29f5fa37876a255e92802a7dfa1cd2364.png)

![必要图示](../_visuals/b730f838fb69c57e0ca951af1616fa10f998fa7e204909be4dea85e5d5b7345d.png)

Software Renderer - Reference (16x SSAA)。画面中是黄色圆心与红、青色放射状锯齿图样，右上像素网格放大显示斜边采用不同覆盖率的边缘像素，使尖锐轮廓过渡更自然。



<!-- page: 24 -->

Point Sampling vs Antialiasing

 24

GAMES101
Lingqi Yan, UC Santa Barbara

![image](../_visuals/7e6004099be9f73ae1027d7bcf1bdf13cf89f910c08a07b105478fc570b6d00e.png)

Point Sampling（点采样）示例：灰白棋盘和弯曲边缘呈明显台阶状锯齿，远处格纹有失真。



![image](../_visuals/6079e4448bd3288a58518a45b54acd750430e1c6cafc083e39b5dfc388dc39c1.png)

Antialiasing（抗走样）示例：同一棋盘格和弯曲反射表面，像素之间有中间灰度，边缘与远处纹理较为连续。



<!-- page: 25 -->

Antialiasing vs Blurred Aliasing

(Sample then filter, WRONG!)
(Filter then sample)

 25

GAMES101
Lingqi Yan, UC Santa Barbara

![image](../_visuals/9a0cbfd65d8ba20123c53f388916b103d2829cf3cc023bf17a08fa7f1cfcb263.png)

Sample then filter（先采样后滤波，错误）示例：棋盘格和球面整体变模糊，但原先采样产生的台阶状轮廓和错误图案仍然可见，无法通过事后滤波消除已产生的混叠。正确流程是 Filter then sample。



![image](../_visuals/7e6004099be9f73ae1027d7bcf1bdf13cf89f910c08a07b105478fc570b6d00e.png)

Point Sampling（点采样）示例：灰白棋盘和弯曲边缘呈明显台阶状锯齿，远处格纹有失真。



![image](../_visuals/6079e4448bd3288a58518a45b54acd750430e1c6cafc083e39b5dfc388dc39c1.png)

Antialiasing（抗走样）示例：同一棋盘格和弯曲反射表面，像素之间有中间灰度，边缘与远处纹理较为连续。



<!-- page: 26 -->

But why?

1. Why undersampling introduces aliasing?

2. Why pre-filtering then sampling can do antialiasing?

Let’s dig into fundamental reasons

And look at how to implement antialiased rasterization

 26

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 27 -->

Frequency Domain

<!-- page: 28 -->

Sines and Cosines

cos 2⇡x

sin 2⇡x

 28

GAMES101
Lingqi Yan, UC Santa Barbara

正弦函数 $y=\sin(2\pi x)$，频率 $f=1$，周期1，振幅1。从 $x=0,y=0$ 向上经过原点，横坐标显示约 $-5$ 至5。

余弦函数 $y=\cos(2\pi x)$，频率 $f=1$，周期1，振幅1，$x=0$ 处达到峰值1。

<!-- page: 29 -->

Frequencies

cos 2⇡fx

f = 1

f = 1

T

cos 2⇡x

f = 2

cos 4⇡x

 29

GAMES101
Lingqi Yan, UC Santa Barbara

余弦函数 $y=\cos(4\pi x)$，频率 $f=2$，周期 $1/2$，振幅1；在相同横坐标范围内的振荡次数是频率1时的两倍。

余弦函数 $y=\cos(2\pi x)$，频率 $f=1$，周期1，振幅1，$x=0$ 处达到峰值1。

<!-- page: 30 -->

Fourier Transform

Represent a function as a
weighted sum of sines and
cosines

Joseph Fourier 1768 - 1830

2 + 2A cos(t⇥)
π
−2A cos(3t⇥)

3π
+ 2A cos(5t⇥)

5π
−2A cos(7t⇥)

f(x) = A

7π
+ · · ·

 30

GAMES101
Lingqi Yan, UC Santa Barbara



<!-- page: 31 -->

Fourier Transform Decomposes A Signal Into Frequencies

Z 1

f(x)
F(ω)

f(x)e−2⇡i!xdx

F(!) =

−1

Fourier transform

spatial
domain

frequency

domain

Inverse transform

Z 1

F(!)e2⇡i!xd!

f(x) =

−1

eix = cos x + i sin x
Recall

 31

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 32 -->

Higher Frequencies Need Faster Sampling

Periodic sampling locations

Low-frequency signal:
sampled adequately
for reasonable
reconstruction

f1(x)

f1(x)

f2(x)

f2(x)

f3(x)

f3(x)

f4(x)

f4(x)

High-frequency signal
is insufﬁciently
sampled:
reconstruction
incorrectly appears to
be from a low
frequency signal

f5(x)

f5(x)

x

 32

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 33 -->

Undersampling Creates Frequency Aliases

High-frequency signal is insufficiently sampled: samples
erroneously appear to be from a low-frequency signal

Two frequencies that are indistinguishable at a given sampling
rate are called “aliases”

 33

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 34 -->

Filtering = Getting rid of
certain frequency contents

<!-- page: 35 -->

Visualizing Image Frequency Content

 35

GAMES101
Lingqi Yan, UC Santa Barbara

![image](../_visuals/2867fd3ee9ffda45c8596af7930df13126272e124349f753a4d689da5118f599.png)

Visualizing Image Frequency Content（可视化图像频率成分）：一幅含人物、头发、衣服及背景纹理的灰度原图，是后续频谱与滤波示例的输入。



![image](../_visuals/f2bc4adf1f52836d14d785cabb70b896d8f362c5568d5de2c2930ce9e267c180.png)

原灰度图像的二维傅里叶频谱（零频位于中央）：中心附近集中大量低频能量并呈亮区，沿水平、竖直轴存在十字亮线，向外高频成分逐渐减弱。



<!-- page: 36 -->

Filter Out Low Frequencies Only (Edges)

High-pass ﬁlter

 36

GAMES101
Lingqi Yan, UC Santa Barbara

![image](../_visuals/f2bc4adf1f52836d14d785cabb70b896d8f362c5568d5de2c2930ce9e267c180.png)

原灰度图像的二维傅里叶频谱（零频位于中央）：中心附近集中大量低频能量并呈亮区，沿水平、竖直轴存在十字亮线，向外高频成分逐渐减弱。



频率滤波结果之一：仅提取某一频率范围的灰度图像，原图中大面积均匀亮度被减弱，保留下的人物轮廓呈粗略的明暗条纹。

频谱筛选：以零频为中心，屏蔽中心及外部，仅保留靠近中心的一圈窄环状频率区域（环带通）。

选取另一频带后的图像：人物整体低频明暗被压低，轮廓和衣服纹理呈现更细密的波纹状成分。

频谱筛选：以零频为中心，选取比上一小环带更外侧的环状频率范围；环内中央圆形区域与环外区域均屏蔽。

![image](../_visuals/2867fd3ee9ffda45c8596af7930df13126272e124349f753a4d689da5118f599.png)

Visualizing Image Frequency Content（可视化图像频率成分）：一幅含人物、头发、衣服及背景纹理的灰度原图，是后续频谱与滤波示例的输入。



![image](../_visuals/a2b56c09af51363b10b7864f6bf780f54a250b97fc7526bb11a0a34369b150ae.png)

高通滤波结果：人物轮廓、头发和衣服边界在黑色背景上显示为较亮的细线与高频纹理；均匀区域与整体明暗信息大幅减弱。



高通频谱示意：以频谱中央零频为圆心遮蔽一个黑色圆形区域，保留其外部频率成分（含水平和垂直高频结构），因此去除低频。

<!-- page: 37 -->

Filter Out High Frequencies (Blur)

Low-pass ﬁlter

 37

GAMES101
Lingqi Yan, UC Santa Barbara

![image](../_visuals/2867fd3ee9ffda45c8596af7930df13126272e124349f753a4d689da5118f599.png)

Visualizing Image Frequency Content（可视化图像频率成分）：一幅含人物、头发、衣服及背景纹理的灰度原图，是后续频谱与滤波示例的输入。



![image](../_visuals/eea8b2a0b5a48cabeae9c8464a4bcaf341aaa05e4d317880330b0b482735c24b.png)

Low-pass filter（低通滤波）的图像结果：屏蔽高频后，原人物图像的整体明暗与粗略形状仍可辨认，但头发、边缘和衣服细节显著模糊。



![image](../_visuals/f2bc4adf1f52836d14d785cabb70b896d8f362c5568d5de2c2930ce9e267c180.png)

原灰度图像的二维傅里叶频谱（零频位于中央）：中心附近集中大量低频能量并呈亮区，沿水平、竖直轴存在十字亮线，向外高频成分逐渐减弱。



<!-- page: 38 -->

Filter Out Low and High Frequencies

 38

GAMES101
Lingqi Yan, UC Santa Barbara

![image](../_visuals/2867fd3ee9ffda45c8596af7930df13126272e124349f753a4d689da5118f599.png)

Visualizing Image Frequency Content（可视化图像频率成分）：一幅含人物、头发、衣服及背景纹理的灰度原图，是后续频谱与滤波示例的输入。



频率滤波结果之一：仅提取某一频率范围的灰度图像，原图中大面积均匀亮度被减弱，保留下的人物轮廓呈粗略的明暗条纹。

频谱筛选：以零频为中心，屏蔽中心及外部，仅保留靠近中心的一圈窄环状频率区域（环带通）。

![image](../_visuals/f2bc4adf1f52836d14d785cabb70b896d8f362c5568d5de2c2930ce9e267c180.png)

原灰度图像的二维傅里叶频谱（零频位于中央）：中心附近集中大量低频能量并呈亮区，沿水平、竖直轴存在十字亮线，向外高频成分逐渐减弱。



<!-- page: 39 -->

Filter Out Low and High Frequencies

 39

GAMES101
Lingqi Yan, UC Santa Barbara

![image](../_visuals/2867fd3ee9ffda45c8596af7930df13126272e124349f753a4d689da5118f599.png)

Visualizing Image Frequency Content（可视化图像频率成分）：一幅含人物、头发、衣服及背景纹理的灰度原图，是后续频谱与滤波示例的输入。



频率滤波结果之一：仅提取某一频率范围的灰度图像，原图中大面积均匀亮度被减弱，保留下的人物轮廓呈粗略的明暗条纹。

频谱筛选：以零频为中心，屏蔽中心及外部，仅保留靠近中心的一圈窄环状频率区域（环带通）。

选取另一频带后的图像：人物整体低频明暗被压低，轮廓和衣服纹理呈现更细密的波纹状成分。

频谱筛选：以零频为中心，选取比上一小环带更外侧的环状频率范围；环内中央圆形区域与环外区域均屏蔽。

![image](../_visuals/f2bc4adf1f52836d14d785cabb70b896d8f362c5568d5de2c2930ce9e267c180.png)

原灰度图像的二维傅里叶频谱（零频位于中央）：中心附近集中大量低频能量并呈亮区，沿水平、竖直轴存在十字亮线，向外高频成分逐渐减弱。



<!-- page: 40 -->

Filtering = Convolution

(= Averaging)

<!-- page: 41 -->

Convolution

1
3
5
3
7
1
3
8
6
4

Signal

Filter

1/4
1/2
1/4

Point-wise local averaging in a “sliding window”

 41

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 42 -->

Convolution

1
3
5
3
7
1
3
8
6
4

Signal

Filter

1/4
1/2
1/4

1 x (1/4) + 3 x (1/2) + 5 x (1/4) = 3

Result

3

 42

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 43 -->

Convolution

1
3
5
3
7
1
3
8
6
4

Signal

Filter

1/4
1/2
1/4

3 x (1/4) + 5 x (1/2) + 3 x (1/4) = 4

Result

3
4

 43

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 44 -->

Convolution Theorem

Convolution in the spatial domain is equal to multiplication
in the frequency domain, and vice versa

Option 1:

• Filter by convolution in the spatial domain

Option 2:

• Transform to frequency domain (Fourier transform)
• Multiply by Fourier transform of convolution kernel
• Transform back to spatial domain (inverse Fourier)

 44

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 45 -->

Convolution Theorem

1
1
1

Spatial
Domain

1

*
=

1
1
1

9

1
1
1

Inv. Fourier

Fourier
Transform

Transform

x
=

Frequency
Domain

 45

GAMES101
Lingqi Yan, UC Santa Barbara

频域图像处理输入示例：一幅清晰彩色儿童肖像，可见发丝、五官、衣物纹理和背景轮廓。

与上一幅彩色儿童肖像对应的模糊结果：保留主要颜色及低频轮廓，发丝、五官边缘、衣物纹理等高频细节变得不清晰。

![image](../_visuals/cd44b0a3a557d87eb437234d5733cea3164f16442daf1c6824fde6373f980c40.jpg)

二维频谱示例：灰色背景包含密集噪点，中心存在明亮点，水平及垂直方向具有穿过中心的亮线。



![image](../_visuals/425dbeb7d9912574dcd4452647e11783ff17ca72ac27ac4f45c0d24bda148c3b.jpg)

二维频谱示例：黑色背景下中央亮斑最强，水平和垂直方向均有周期分布的亮斑，离中心较远时亮度减弱。



<!-- page: 46 -->

Box Filter

1
1
1

1

1
1
1

9

1
1
1

Example: 3x3 box ﬁlter

 46

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 47 -->

Box Function = “Low Pass” Filter

 47

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 48 -->

Wider Filter Kernel = Lower Frequencies

 48

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 49 -->

Sampling = Repeating

Frequency Contents

<!-- page: 50 -->

Sampling = Repeating Frequency Contents

https://www.researchgate.net/ﬁgure/The-evolution-of-sampling-theorem-a-The-time-domain-of-the-band-limited-signal-and-b_ﬁg5_301556095

 50

GAMES101
Lingqi Yan, UC Santa Barbara

![image](../_visuals/3e99819c48823d686c17ca29928d8b0e4b587eac0968aa63f5ad4b88342e1e2c.png)

采样的时域/频域对应示意：

- (a) 原连续时间信号 $X_a(t)$：正负变化的连续红色曲线。
- (b) 原信号的频谱 $X_a(f)$：集中在 $[-f_0,f_0]$，以零频为中心的三角形。
- (c) 采样脉冲列 $P_\delta(t)$：等距冲激。
- (d) 频域脉冲列 $P_\delta(f)$：在 $0,\pm f_s,\pm2f_s,\ldots$ 处出现，标注幅度 $1/T$。
- (e) 采样信号 $S(t)$：蓝色冲激幅度由原红色连续曲线确定。
- (f) $S(f)$：原三角形频谱以 $f_s$ 为周期复制，零频附近标注 $1/(2\pi T)$、$-f_0$、$f_0$，并标出 $f_s/2$ 及 $f_s$。



<!-- page: 51 -->

Aliasing = Mixed Frequency Contents

Dense sampling:

Sparse sampling:

 51

GAMES101
Lingqi Yan, UC Santa Barbara

降采样（Decimation，Reduction of $F_s$ to $F_{s_d}$）导致混叠（Aliasing）：原频谱为按频率间隔重复排列的梯形频谱，在 $\pm F_s/2$ 处恰不重叠；降低采样率至 $F_{s_d}$ 后，频谱副本间隔减小，邻近频谱在 $\pm F_{s_d}/2$ 附近叠加，出现混叠。纵轴为 mag（幅值），横轴为 freq（频率）。

<!-- page: 52 -->

Antialiasing

<!-- page: 53 -->

How Can We Reduce Aliasing Error?

Option 1: Increase sampling rate

• Essentially increasing the distance between replicas in the
Fourier domain
• Higher resolution displays, sensors, framebuffers…
• But: costly & may need very high resolution

Option 2: Antialiasing

• Making Fourier contents “narrower” before repeating
• i.e. Filtering out high frequencies before sampling

 53

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 54 -->

Antialiasing = Limiting, then repeating

Filtering

Then sparse sampling

 54

GAMES101
Lingqi Yan, UC Santa Barbara

降低采样率时先滤波以避免混叠（Filter to Avoid Aliasing When Reducing $F_s$）。在原梯形频谱上应用图中虚线表示的滤波范围，限制频谱带宽，再作降采样（Decimation，Reduction of $F_s$ to $F_{s_d}$）。降采样后的相邻频谱彼此分开，无重叠。纵轴为 mag，横轴为 freq；上图分界为 $\pm F_s/2$，下图分界为 $\pm F_{s_d}/2$（原图右侧标签亦写为负号）。

<!-- page: 55 -->

Regular Sampling

Sample

Note jaggies in rasterized triangle
where pixel values are pure red or white

 55

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 56 -->

Antialiased Sampling

Pre-Filter

Sample

(remove frequencies above Nyquist)

Note antialiased edges in rasterized triangle

where pixel values take intermediate values

 56

GAMES101
Lingqi Yan, UC Santa Barbara

抗走样三角形示例：白色背景上的红色三角形边缘并非红白两色突然切换，而是由红色经浅红色等中间像素值逐渐过渡（Note antialiased edges in rasterized triangle where pixel values take intermediate values）。

<!-- page: 57 -->

A Practical Pre-Filter

A 1 pixel-width box filter (low pass, blurring)

Spatial Domain
Frequency Domain

 57

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 58 -->

Antialiasing By Averaging Values in Pixel Area

Solution:

• Convolve f(x,y) by a 1-pixel box-blur
- Recall: convolving = filtering = averaging
• Then sample at every pixel’s center

 58

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 59 -->

Antialiasing by Computing Average Pixel Value

In rasterizing one triangle, the average value inside a pixel
area of f(x,y) = inside(triangle,x,y) is equal to the area of the
pixel covered by the triangle.

Original

Filtered

1 pixel width

 59

GAMES101
Lingqi Yan, UC Santa Barbara

像素覆盖面积与灰度示例：上行四个方格中黑色部分从左上小三角、对角线划分的一半、绝大部分到全部逐渐增加，分别对应下行逐渐加深的浅灰、中灰、深灰和全黑方格。

<!-- page: 60 -->

Antialiasing By Supersampling

(MSAA)

<!-- page: 61 -->

Supersampling

Approximate the effect of the 1-pixel box filter by sampling
multiple locations within a pixel and averaging their values:

4x4 supersampling

 61

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 62 -->

Point Sampling: One Sample Per Pixel

 62

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 63 -->

Supersampling: Step 1

Take NxN samples in each pixel.

2x2 supersampling

 63

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 64 -->

Supersampling: Step 2

Average the NxN samples “inside” each pixel.

Averaging down

 64

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 65 -->

Supersampling: Step 2

Average the NxN samples “inside” each pixel.

Averaging down

 65

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 66 -->

Supersampling: Step 2

Average the NxN samples “inside” each pixel.

 66

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 67 -->

Supersampling: Result

This is the corresponding signal emitted by the display

75%

100%
100%
50%

50%
50%
50%
25%

 67

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 68 -->

Point Sampling

 68

GAMES101
Lingqi Yan, UC Santa Barbara

放大后的放射状三角形与圆环边缘呈现像素级阶梯状锯齿（Aliasing）。

![必要图示](../_visuals/453f5b0e260bb9d02fbd60b08619a37d20375601ff17ed01e07092435b31184d.png)

![必要图示](../_visuals/4f07885e3ad221d247b0bf936d1f0430eb95d8ce1bfb12c17a363b8bbf572644.png)

软件光栅化示例：Software Renderer - Reference；中心为黄色圆及青、橙、红色放射图案，右上将两条斜边按像素网格放大，显示阶梯状锯齿。



<!-- page: 69 -->

4x4 Supersampling

 69

GAMES101
Lingqi Yan, UC Santa Barbara

放大后的放射状三角形与圆环边缘呈现像素级阶梯状锯齿（Aliasing）。

抗走样的测试图案：黄色中心圆盘，周围有浅蓝色、橙红色及大量尖锐放射三角形；曲线、尖端与密集交界可用来观察边缘采样效果。

![必要图示](../_visuals/59189b502654136113d80c2922871fb29f5fa37876a255e92802a7dfa1cd2364.png)

![必要图示](../_visuals/b730f838fb69c57e0ca951af1616fa10f998fa7e204909be4dea85e5d5b7345d.png)

Software Renderer - Reference (16x SSAA)。画面中是黄色圆心与红、青色放射状锯齿图样，右上像素网格放大显示斜边采用不同覆盖率的边缘像素，使尖锐轮廓过渡更自然。



<!-- page: 70 -->

Antialiasing Today

No free lunch!

• What’s the cost of MSAA?

Milestones (personal idea)

• FXAA (Fast Approximate AA)
• TAA (Temporal AA)

Super resolution / super sampling

• From low resolution to high resolution
• Essentially still “not enough samples” problem
• DLSS (Deep Learning Super Sampling)

 70

GAMES101
Lingqi Yan, UC Santa Barbara

<!-- page: 71 -->

Thank you!
