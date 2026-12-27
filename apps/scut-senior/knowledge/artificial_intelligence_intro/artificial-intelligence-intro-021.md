---
source_id: artificial-intelligence-intro-021
course_id: artificial_intelligence_intro
title: "第7章 深度学习（4）-神经网络"
original_file: "学科资料/人工智能导论/神之华工官方PPT，爱来自密歇根大学/第7章 深度学习（4）-神经网络.pdf"
document_role: note
year: 
locator_type: page
---

# 第7章 深度学习（4）-神经网络

<!-- page: 1 -->

Lecture 5:
Neural Networks

Justin Johnson
September 18, 2019

Lecture 5 - 1

<!-- page: 2 -->

Waitlist update

I was confused about the way waitlists work on Monday =(

We have set enrollment sizes of 35 / 85 for 498 / 598

Each day overrides will be sent automatically in waitlist order to fill up
to capacity

If you don’t enroll within a day of getting an override you will be
dropped from the waitlist

Justin Johnson
September 18, 2019

Lecture 5 - 2

<!-- page: 3 -->

Assignment 1

Was due on Sunday

If you use all 3 late days then you can turn it in today with no penalty

If you enrolled late, your A1 will be due one week from the time you
enrolled

Justin Johnson
September 18, 2019

Lecture 5 - 3

<!-- page: 4 -->

Assignment 2

Due Monday, September 30

Much longer than A1 – Start early

Your submission must pass the validation script to be graded!

We will be lenient on A1 submissions, but starting with A2 we will not
grade your assignment if it does not pass the validation script

Justin Johnson
September 18, 2019

Lecture 5 - 4

<!-- page: 5 -->

Where we are:

1. Use Linear Models for image
classification problems

2. Use Loss Functions to express
preferences over different
choices of weights

Softmax
SVM

3. Use Stochastic Gradient
Descent to minimize our loss
functions and train the model

Justin Johnson
September 18, 2019

Lecture 5 - 5



```python
v = 0
for t in range(num_steps):
    dw = compute_gradient(w)
    v = rho * v + dw
    w -= learning_rate * v
```



$$L=\frac{1}{N}\sum_{i=1}^{N} L_i+R(W)$$

$$s=f(x;W)=Wx$$

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

![image](../_visuals/d9fb0fe8a38bfb5be7c4ee0853ece0b2588bdf53fbe8a680dbe0a016e3c5329a.png)

用于随机梯度下降示例的彩色损失空间：中央存在沿左下—右上方向延伸的红色斜椭圆状区域；颜色由中心向外依次过渡为橙黄、绿色、蓝色、紫色，左上与右下角的颜色层级变化明显。保留原图呈现连续二维目标曲面。



![image](../_visuals/609d0df6d7b842e58ccc95d952523c2d97bfe10abd4f1dd0b41729c147804dcc.png)

五个线性分类器的可视化权重模板，从左到右：dog、frog、horse、ship、truck。



![image](../_visuals/03ad608b3307bc63f8a56414e0874d2780418c7c561e408535be74d1a02b8d6f.png)

五个线性分类器的可视化权重模板，从左到右：plane、car、bird、cat、deer。



![image](../_visuals/4072ffb0386d59d6fa03e6171d1c4ebb6ba2c2a249e6989f43e1474d79f0cbcc.png)

坐标原点标为 0。蓝色边界为 airplane classifier，红色边界为 car classifier，绿色边界为 deer classifier。图中样本小图位于相应特征位置；三类不同的分数平面和类权重模板也在同一图中示出。



$$L_i=-\log\left(\frac{e^{s_{y_i}}}{\sum_j e^{s_j}}\right)$$

<!-- page: 6 -->

Problem: Linear Classifiers aren’t that powerful

y
Geometric Viewpoint
Visual Viewpoint

One template per class:
Can’t recognize different

modes of a class

x

Justin Johnson
September 18, 2019

Lecture 5 - 6

![image](../_visuals/03ad608b3307bc63f8a56414e0874d2780418c7c561e408535be74d1a02b8d6f.png)

五个线性分类器的可视化权重模板，从左到右：plane、car、bird、cat、deer。



![image](../_visuals/609d0df6d7b842e58ccc95d952523c2d97bfe10abd4f1dd0b41729c147804dcc.png)

五个线性分类器的可视化权重模板，从左到右：dog、frog、horse、ship、truck。



<!-- page: 7 -->

One solution: Feature Transforms

Original space

y

r = (x2 + y2)1/2
θ = tan-1(y/x)

x

Feature
transform

Justin Johnson
September 18, 2019

Lecture 5 - 7

<!-- page: 8 -->

One solution: Feature Transforms

Original space

Feature space

θ

y

r = (x2 + y2)1/2
θ = tan-1(y/x)

r

x

Feature
transform

Justin Johnson
September 18, 2019

Lecture 5 - 8

<!-- page: 9 -->

One solution: Feature Transforms

Original space

Feature space

θ

y

r = (x2 + y2)1/2
θ = tan-1(y/x)

r

x

Feature
transform

Linear classifier
in feature space

Justin Johnson
September 18, 2019

Lecture 5 - 9

<!-- page: 10 -->

One solution: Feature Transforms

Original space

Feature space

θ

y

r = (x2 + y2)1/2
θ = tan-1(y/x)

r

x

Feature
transform

Linear classifier
in feature space
Nonlinear classifier
in original space!

Justin Johnson
September 18, 2019

Lecture 5 - 10

<!-- page: 11 -->

Image Features: Color Histogram

+1
Ignores texture,
spatial positions

Frog image is in the public domain

Justin Johnson
September 18, 2019

Lecture 5 - 11

![image](../_visuals/478ea6aa8fdf72e986acc5049d3c9469bf312b9298fc7d54fc9d1bfc604f4317.png)

Image Features: Color Histogram（颜色直方图）的颜色示意：水平由粉红/红、黄、绿、青、蓝、紫逐渐变化；垂直方向从顶部浅色/白色到下部暗色/黑色。保留实际色彩映射以了解色相和亮度的二维分布。



frog 类输入图像示例：一只绿色青蛙趴在绿叶上，眼睛为红色，腿侧可见蓝色与黄色纹样，趾端为橙色。

<!-- page: 12 -->

Image Features: Histogram of Oriented Gradients (HoG)

1.
Compute edge direction /
strength at each pixel
2.
Divide image into 8x8 regions
3.
Within each region compute a
histogram of edge directions
weighted by edge strength

Lowe, “Object recognition from local scale-invariant features”, ICCV 1999
Dalal and Triggs, "Histograms of oriented gradients for human detection," CVPR 2005

Justin Johnson
September 18, 2019

Lecture 5 - 12

![image](../_visuals/3f89219c61b4e8e5a34e8dd5a56cf8ed8cb05c94804f7f543bad2e93290be5a1.png)

彩色原始输入图片：一只红眼树蛙，身体黄绿、腿侧蓝色、足趾橙色，立于斜向的大叶片上。保留图片用于与随后图像梯度/方向直方图特征示例作直接对照。



<!-- page: 13 -->

Image Features: Histogram of Oriented Gradients (HoG)

1.
Compute edge direction /
strength at each pixel
2.
Divide image into 8x8 regions
3.
Within each region compute a
histogram of edge directions
weighted by edge strength

Example: 320x240 image gets
divided into 40x30 bins; 8
directions per bin; feature vector
has 30*40*9 = 10,800 numbers

Lowe, “Object recognition from local scale-invariant features”, ICCV 1999
Dalal and Triggs, "Histograms of oriented gradients for human detection," CVPR 2005

Justin Johnson
September 18, 2019
Lecture 5 - 13

![image](../_visuals/3f89219c61b4e8e5a34e8dd5a56cf8ed8cb05c94804f7f543bad2e93290be5a1.png)

彩色原始输入图片：一只红眼树蛙，身体黄绿、腿侧蓝色、足趾橙色，立于斜向的大叶片上。保留图片用于与随后图像梯度/方向直方图特征示例作直接对照。



![image](../_visuals/ea7c82d88ecb6163988187471bf22a0dc8eadcb266ad4e3b0629be224e1d08bd.png)

HOG（Histogram of Oriented Gradients）可视化：黑底上按网格区域显示许多白色不同方向的线段，线段方向对应局部梯度方向、强度对应边缘强弱；整体形成原图中树蛙和叶片斜线纹理的轮廓。保留图示以观察各空间区块的方向与强度分布。



<!-- page: 14 -->

Weak edges
Image Features: Histogram of Oriented Gradients (HoG)

Strong diagonal

edges

Edges in all

directions

1.
Compute edge direction /
strength at each pixel
2.
Divide image into 8x8 regions
3.
Within each region compute a
histogram of edge directions
weighted by edge strength

Example: 320x240 image gets
divided into 40x30 bins; 8
directions per bin; feature vector
has 30*40*9 = 10,800 numbers

Lowe, “Object recognition from local scale-invariant features”, ICCV 1999
Dalal and Triggs, "Histograms of oriented gradients for human detection," CVPR 2005

Justin Johnson
September 18, 2019
Lecture 5 - 14

![image](../_visuals/ea7c82d88ecb6163988187471bf22a0dc8eadcb266ad4e3b0629be224e1d08bd.png)

HOG（Histogram of Oriented Gradients）可视化：黑底上按网格区域显示许多白色不同方向的线段，线段方向对应局部梯度方向、强度对应边缘强弱；整体形成原图中树蛙和叶片斜线纹理的轮廓。保留图示以观察各空间区块的方向与强度分布。



![image](../_visuals/3f89219c61b4e8e5a34e8dd5a56cf8ed8cb05c94804f7f543bad2e93290be5a1.png)

彩色原始输入图片：一只红眼树蛙，身体黄绿、腿侧蓝色、足趾橙色，立于斜向的大叶片上。保留图片用于与随后图像梯度/方向直方图特征示例作直接对照。



<!-- page: 15 -->

Image Features: Histogram of Oriented Gradients (HoG)

Weak edges

Strong diagonal

edges

Edges in all

directions

Captures
texture and
position,
robust to
small image
changes

1.
Compute edge direction /
strength at each pixel
2.
Divide image into 8x8 regions
3.
Within each region compute a
histogram of edge directions
weighted by edge strength

Example: 320x240 image gets
divided into 40x30 bins; 8
directions per bin; feature vector
has 30*40*9 = 10,800 numbers

Lowe, “Object recognition from local scale-invariant features”, ICCV 1999
Dalal and Triggs, "Histograms of oriented gradients for human detection," CVPR 2005

Justin Johnson
September 18, 2019
Lecture 5 - 15

![image](../_visuals/ea7c82d88ecb6163988187471bf22a0dc8eadcb266ad4e3b0629be224e1d08bd.png)

HOG（Histogram of Oriented Gradients）可视化：黑底上按网格区域显示许多白色不同方向的线段，线段方向对应局部梯度方向、强度对应边缘强弱；整体形成原图中树蛙和叶片斜线纹理的轮廓。保留图示以观察各空间区块的方向与强度分布。



![image](../_visuals/3f89219c61b4e8e5a34e8dd5a56cf8ed8cb05c94804f7f543bad2e93290be5a1.png)

彩色原始输入图片：一只红眼树蛙，身体黄绿、腿侧蓝色、足趾橙色，立于斜向的大叶片上。保留图片用于与随后图像梯度/方向直方图特征示例作直接对照。



<!-- page: 16 -->

Image Features: Bag of Words (Data-Driven!)

Step 1: Build codebook

Cluster patches to
form “codebook”
of “visual words”

Extract random

patches

Fei-Fei and Perona, “A bayesian hierarchical model for learning natural scene categories”, CVPR 2005

Car image is CC0 1.0 public domain

Justin Johnson
September 18, 2019

Lecture 5 - 16

![image](../_visuals/12443af8b715ead6c172fcb1dfa39c2e3ae6b8a57e8e8b071f901bfafa6fb2b4.png)

Bag of Words（视觉词袋）中的 visual words/codebook（视觉词汇/码本）示例：6×6 网格中每个方块为聚类得到的一类局部图像 patch 的外观，有棕、蓝、红、黄、灰、白、黑等色块及不同方向、不同强度的模糊灰阶边缘。保留这组实际图像词汇以展示聚类所得视觉原型。



局部图像块：红色汽车车身上的前灯特写，具有明亮白色灯面、黑色边界及橙色灯角。

automobile / car 类输入图像示例：一辆红色 Audi 敞篷汽车的正前方照片，可见前格栅和两侧车灯。

局部图像块：红色汽车引擎盖/车身表面，包含红色区域、接缝和斜向边界。

局部图像块：绿色叶片上的绿蛙，带红眼睛、橙色趾端及蓝/黄色身体条纹。

局部图像块：汽车前挡风玻璃与车顶边缘，玻璃上可见多条深色斜线反射，上方为暗色竖条背景。

局部图像块：红色汽车车身与黑色前格栅，格栅中央有四个白色相连圆环的 Audi 标志。

<!-- page: 17 -->

Image Features: Bag of Words (Data-Driven!)

Step 1: Build codebook

Cluster patches to
form “codebook”
of “visual words”

Extract random

patches

Step 2: Encode images

Fei-Fei and Perona, “A bayesian hierarchical model for learning natural scene categories”, CVPR 2005

Justin Johnson
September 18, 2019

Lecture 5 - 17

![image](../_visuals/ac554d71e5c2e327fd39861b82a87bdb7ae27e7ab397d7a2694887762781291d.png)

从左至右的六个局部特征块：棕灰到浅灰纵向渐变、深灰到近白纵向渐变、亮到暗纵向渐变、浅灰到深灰纵向渐变、左亮右暗横向渐变、近白块。



![image](../_visuals/89ac1de38a1ce1c9be6ab4ddaaa0d643919368102c05aed3184497ca5fc92b0e.png)

从左至右：棕灰、浅灰、左亮右暗、棕橙、带水平灰色亮带的深灰块、金黄。



局部图像块：红色汽车车身上的前灯特写，具有明亮白色灯面、黑色边界及橙色灯角。

![image](../_visuals/7d4a6b8e94b3d3c0e32148a07787f097761b60ced03ea00a9aa933ac9fb7aa4e.png)

从左至右：近黑、上方浅色下方棕灰渐变、灰绿色、蓝灰色、深棕色、深灰棕色。



![image](../_visuals/7e4913bb767e81376b3bedb4735f55aab5bdf9eaeaaa86496024b18ee61127fd.png)

从左至右：淡蓝色、灰棕色、左暗右亮渐变、棕橙色、深蓝色、左暗右亮灰棕渐变。



![image](../_visuals/e3852f2cb89ef85aaf3ced4c52fed7b93272a1921c3a9ab02722890bf2d6ca1c.png)

从左至右：左浅右深灰棕、上暗下浅灰、红色、左暗右近白、浅蓝灰色、浅棕色。



局部图像块：红色汽车引擎盖/车身表面，包含红色区域、接缝和斜向边界。

automobile / car 类输入图像示例：一辆红色 Audi 敞篷汽车的正前方照片，可见前格栅和两侧车灯。

局部图像块：汽车前挡风玻璃与车顶边缘，玻璃上可见多条深色斜线反射，上方为暗色竖条背景。

![image](../_visuals/12443af8b715ead6c172fcb1dfa39c2e3ae6b8a57e8e8b071f901bfafa6fb2b4.png)

Bag of Words（视觉词袋）中的 visual words/codebook（视觉词汇/码本）示例：6×6 网格中每个方块为聚类得到的一类局部图像 patch 的外观，有棕、蓝、红、黄、灰、白、黑等色块及不同方向、不同强度的模糊灰阶边缘。保留这组实际图像词汇以展示聚类所得视觉原型。



![image](../_visuals/3d41ad132e3816890b83702221527a2ab5bc5baa740ab5e692659bd067308040.png)

从左至右：上灰下白、浅米色、左暗右亮、上亮下近黑、暗绿灰色、左下亮至右上暗的斜向渐变。



局部图像块：绿色叶片上的绿蛙，带红眼睛、橙色趾端及蓝/黄色身体条纹。

局部图像块：绿色叶片上的绿蛙，带红眼睛、橙色趾端及蓝/黄色身体条纹。

局部图像块：红色汽车车身与黑色前格栅，格栅中央有四个白色相连圆环的 Audi 标志。

<!-- page: 18 -->

Image Features

Justin Johnson
September 18, 2019

Lecture 5 - 18

frog 类输入图像示例：一只绿色青蛙趴在绿叶上，眼睛为红色，腿侧可见蓝色与黄色纹样，趾端为橙色。

<!-- page: 19 -->

Example: Winner of 2011 ImageNet challenge

F. Perronnin, J. Sánchez, “Compressed Fisher vectors for LSVRC”, PASCAL VOC / ImageNet workshop, ICCV, 2011.

Justin Johnson
September 18, 2019

Lecture 5 - 19



Low-level feature extraction ≈ 10k patches per image

- SIFT: 128-dim
- color: 96-dim

两者 reduced to 64-dim with PCA。

FV extraction and compression:

- N=1,024 Gaussians, R=4 regions ⇒ 520K dim x 2
- compression: G=8, b=1 bit per dimension

One-vs-all SVM learning with SGD

Late fusion of SIFT and color systems



<!-- page: 20 -->

Image Features

f

Feature Extraction

10 numbers giving
scores for classes

training

Justin Johnson
September 18, 2019

Lecture 5 - 20

frog 类输入图像示例：一只绿色青蛙趴在绿叶上，眼睛为红色，腿侧可见蓝色与黄色纹样，趾端为橙色。

<!-- page: 21 -->

Image Features vs Neural Networks

f

Feature Extraction

10 numbers giving
scores for classes

training

Krizhevsky, Sutskever, and Hinton, “Imagenet classification
with deep convolutional neural networks”, NIPS 2012.
Figure copyright Krizhevsky, Sutskever, and Hinton, 2012.
Reproduced with permission.

10 numbers giving
scores for classes

training

Justin Johnson
September 18, 2019

Lecture 5 - 21

![image](../_visuals/92e849b1025133c24ab84b1036b578e7619c1749a8ccb5b9feb496a773351534.png)

CNN 结构图：输入为 224×224×3，第一步卷积核标为 11×11、Stride of 4；随后各层可见尺寸和通道标注 55、48，27、128，13、192，192，128；池化标为 Max pooling。深层全连接（dense）以两组各 2048 标示，并连接至 1000 输出。



frog 类输入图像示例：一只绿色青蛙趴在绿叶上，眼睛为红色，腿侧可见蓝色与黄色纹样，趾端为橙色。

frog 类输入图像示例：一只绿色青蛙趴在绿叶上，眼睛为红色，腿侧可见蓝色与黄色纹样，趾端为橙色。

<!-- page: 22 -->

Neural Networks

(Before) Linear score function:

Justin Johnson
September 18, 2019

Lecture 5 - 22

<!-- page: 23 -->

Neural Networks

(Before) Linear score function:

(Now) 2-layer Neural Network

(In practice we will usually add a learnable bias at each layer as well)

Justin Johnson
September 18, 2019

Lecture 5 - 23

$$f=W_2\max(0,W_1x)$$

<!-- page: 24 -->

Neural Networks

(Before) Linear score function:

(Now) 2-layer Neural Network

or 3-layer Neural Network

(In practice we will usually add a learnable bias at each layer as well)

Justin Johnson
September 18, 2019

Lecture 5 - 24

$$f=W_3\max(0,W_2\max(0,W_1x))$$

$$f=W_2\max(0,W_1x)$$

<!-- page: 25 -->

Neural Networks

(Before) Linear score function:

(Now) 2-layer Neural Network

x
h
W1
s
W2
Input:

3072

Output: 10

Hidden layer:

100

Justin Johnson
September 18, 2019

Lecture 5 - 25

$$f=W_2\max(0,W_1x)$$

$$x\in\mathbb{R}^{D},\quad W_1\in\mathbb{R}^{H\times D},\quad W_2\in\mathbb{R}^{C\times H}$$

<!-- page: 26 -->

Neural Networks

(Before) Linear score function:

(Now) 2-layer Neural Network

Element (i, j)
of W2 gives
the effect on
si from hj

Element (i, j)
of W1 gives
the effect on
hi from xj

x
h
s
Input:

W1
W2

3072

Output: 10

Hidden layer:

100

Justin Johnson
September 18, 2019

Lecture 5 - 26

$$x\in\mathbb{R}^{D},\quad W_1\in\mathbb{R}^{H\times D},\quad W_2\in\mathbb{R}^{C\times H}$$

$$f=W_2\max(0,W_1x)$$

<!-- page: 27 -->

Neural Networks

(Before) Linear score function:

(Now) 2-layer Neural Network

Element (i, j) of W2
gives the effect on
si from hj

Element (i, j) of W1
gives the effect on
hi from xj

x
h
W1
s
W2
Input:

3072

All elements
of h affect all
elements of s
Fully-connected neural network
Also “Multi-Layer Perceptron” (MLP)

All elements
of x affect all
elements of h

Output: 10

Hidden layer:

100

Justin Johnson
September 18, 2019

Lecture 5 - 27

$$f=W_2\max(0,W_1x)$$

<!-- page: 28 -->

Neural Networks

(Before) Linear score function:

(Now) 2-layer Neural Network

Linear classifier: One template per class

x
h
W1
s
W2
Input:

3072

Output: 10

Hidden layer:

100

Justin Johnson
September 18, 2019

Lecture 5 - 28

线性分类器的五个类别权重模板（由左至右）：dog（棕灰）、frog（黄绿）、horse（棕红/绿）、ship（蓝）、truck（灰紫）。

$$x\in\mathbb{R}^{D},\quad W_1\in\mathbb{R}^{H\times D},\quad W_2\in\mathbb{R}^{C\times H}$$

线性分类器的五个类别权重模板（由左至右）：plane（蓝）、car（紫褐）、bird（绿）、cat（红褐/灰）、deer（绿棕）。

<!-- page: 29 -->

Neural Networks

Neural net: first layer is bank of templates;
Second layer recombines templates

(Before) Linear score function:

(Now) 2-layer Neural Network

x
h
s
Input:

W1
W2

3072

Output: 10

Hidden layer:

100

Justin Johnson
September 18, 2019

Lecture 5 - 29

$$x\in\mathbb{R}^{D},\quad W_1\in\mathbb{R}^{H\times D},\quad W_2\in\mathbb{R}^{C\times H}$$

![image](../_visuals/5e072bdd92e3fc2e4107961ceffd85786fbd96d301912a76b4fc3a0e28702ca3.png)

一组视觉特征模板以 8×8 方格排列，共 64 个彩色小图，展示不同颜色、局部结构及纹理分布。



<!-- page: 30 -->

Neural Networks

Can use different templates to
cover multiple modes of a class!

(Before) Linear score function:

(Now) 2-layer Neural Network

x
h
s
Input:

W1
W2

3072

Output: 10

Hidden layer:

100

Justin Johnson
September 18, 2019

Lecture 5 - 30

$$x\in\mathbb{R}^{D},\quad W_1\in\mathbb{R}^{H\times D},\quad W_2\in\mathbb{R}^{C\times H}$$

![image](../_visuals/5e072bdd92e3fc2e4107961ceffd85786fbd96d301912a76b4fc3a0e28702ca3.png)

一组视觉特征模板以 8×8 方格排列，共 64 个彩色小图，展示不同颜色、局部结构及纹理分布。



<!-- page: 31 -->

Neural Networks

“Distributed representation”:
Most templates not interpretable!

(Before) Linear score function:

(Now) 2-layer Neural Network

x
h
s
Input:

W1
W2

3072

Output: 10

Hidden layer:

100

Justin Johnson
September 18, 2019

Lecture 5 - 31

$$x\in\mathbb{R}^{D},\quad W_1\in\mathbb{R}^{H\times D},\quad W_2\in\mathbb{R}^{C\times H}$$

![image](../_visuals/5e072bdd92e3fc2e4107961ceffd85786fbd96d301912a76b4fc3a0e28702ca3.png)

一组视觉特征模板以 8×8 方格排列，共 64 个彩色小图，展示不同颜色、局部结构及纹理分布。



<!-- page: 32 -->

Deep Neural Networks

Depth = number of layers

Width:
Size of
each
layer

x
h1
W1
s
W6

h2
h3
h4
h5
W2
W3
W4
W5

Output: 10

Input:

3072

Justin Johnson
September 18, 2019

Lecture 5 - 32

<!-- page: 33 -->

Activation Functions

2-layer Neural Network

The function
is called “Rectified Linear Unit”

This is called the activation function of
the neural network

Justin Johnson
September 18, 2019

Lecture 5 - 33

$$f=W_2\max(0,W_1x)$$

Rectified Linear Unit (ReLU)：$$f(x)=\max(0,x)=\begin{cases}0,&x\le0,\\x,&x>0.\end{cases}$$ 图中横轴为 -10 至 10，负半轴函数值为 0，正半轴按斜率 1 线性增长至 10。

<!-- page: 34 -->

Activation Functions

2-layer Neural Network

The function
is called “Rectified Linear Unit”

This is called the activation function of
the neural network

Q: What happens if we build a neural
network with no activation function?

Justin Johnson
September 18, 2019

Lecture 5 - 34

$$f=W_2\max(0,W_1x)$$

Rectified Linear Unit (ReLU)：$$f(x)=\max(0,x)=\begin{cases}0,&x\le0,\\x,&x>0.\end{cases}$$ 图中横轴为 -10 至 10，负半轴函数值为 0，正半轴按斜率 1 线性增长至 10。

<!-- page: 35 -->

Activation Functions

2-layer Neural Network

The function
is called “Rectified Linear Unit”

This is called the activation function of
the neural network

Q: What happens if we build a neural
network with no activation function?

A: We end up with a linear classifier!

Justin Johnson
September 18, 2019

Lecture 5 - 35

$$f=W_2\max(0,W_1x)$$

Rectified Linear Unit (ReLU)：$$f(x)=\max(0,x)=\begin{cases}0,&x\le0,\\x,&x>0.\end{cases}$$ 图中横轴为 -10 至 10，负半轴函数值为 0，正半轴按斜率 1 线性增长至 10。

<!-- page: 36 -->

Activation Functions

Leaky ReLU

Sigmoid

tanh

Maxout

ELU

ReLU

Justin Johnson
September 18, 2019

Lecture 5 - 36

Rectified Linear Unit (ReLU)：$$f(x)=\max(0,x)=\begin{cases}0,&x\le0,\\x,&x>0.\end{cases}$$ 图中横轴为 -10 至 10，负半轴函数值为 0，正半轴按斜率 1 线性增长至 10。

Exponential Linear Unit (ELU) 激活函数：$$f(x)=\begin{cases}\alpha(e^x-1),&x<0,\\x,&x\ge0.\end{cases}$$ 图中横轴约 -10 至 10，负半轴平滑趋于负的水平渐近值，经过原点，正半轴线性增长，未明确标出 $\alpha$ 的具体取值；竖轴显示 -2、10 刻度。

tanh 激活函数：$$f(x)=\tanh x=\frac{e^x-e^{-x}}{e^x+e^{-x}}$$ 图中横轴 -10 至 10；S 形曲线过原点，两端分别渐近 -1 和 1。

Sigmoid 激活函数：$$f(x)=\frac{1}{1+e^{-x}}$$ 横轴 -10 至 10，S 形曲线在负端趋近 0，正端趋近 1，中心 $f(0)=0.5$。

Leaky ReLU 激活函数：$$f(x)=\begin{cases}\alpha x,&x<0,\\x,&x\ge0,\end{cases}$$ 图中 $x=-10$ 时约 $f(x)=-1$，负段小正斜率约 0.1；过原点后按斜率 1 线性增长至 $f(10)=10$。

<!-- page: 37 -->

Activation Functions

ReLU is a good default choice
for most problems

Leaky ReLU

Sigmoid

tanh

Maxout

ELU

ReLU

Justin Johnson
September 18, 2019

Lecture 5 - 37

tanh 激活函数：$$f(x)=\tanh x=\frac{e^x-e^{-x}}{e^x+e^{-x}}$$ 图中横轴 -10 至 10；S 形曲线过原点，两端分别渐近 -1 和 1。

Rectified Linear Unit (ReLU)：$$f(x)=\max(0,x)=\begin{cases}0,&x\le0,\\x,&x>0.\end{cases}$$ 图中横轴为 -10 至 10，负半轴函数值为 0，正半轴按斜率 1 线性增长至 10。

Exponential Linear Unit (ELU) 激活函数：$$f(x)=\begin{cases}\alpha(e^x-1),&x<0,\\x,&x\ge0.\end{cases}$$ 图中横轴约 -10 至 10，负半轴平滑趋于负的水平渐近值，经过原点，正半轴线性增长，未明确标出 $\alpha$ 的具体取值；竖轴显示 -2、10 刻度。

Leaky ReLU 激活函数：$$f(x)=\begin{cases}\alpha x,&x<0,\\x,&x\ge0,\end{cases}$$ 图中 $x=-10$ 时约 $f(x)=-1$，负段小正斜率约 0.1；过原点后按斜率 1 线性增长至 $f(10)=10$。

Sigmoid 激活函数：$$f(x)=\frac{1}{1+e^{-x}}$$ 横轴 -10 至 10，S 形曲线在负端趋近 0，正端趋近 1，中心 $f(0)=0.5$。

<!-- page: 38 -->

Neural Net in <20 lines!

Justin Johnson
September 18, 2019

Lecture 5 - 38



**Neural Net in <20 lines!**

```python
import numpy as np
from numpy.random import randn

N, Din, H, Dout = 64, 1000, 100, 10
x, y = randn(N, Din), randn(N, Dout)
w1, w2 = randn(Din, H), randn(H, Dout)
for t in range(10000):
    h = 1.0 / (1.0 + np.exp(-x.dot(w1)))
    y_pred = h.dot(w2)
    loss = np.square(y_pred - y).sum()
    dy_pred = 2.0 * (y_pred - y)
    dw2 = h.T.dot(dy_pred)
    dh = dy_pred.dot(w2.T)
    dw1 = x.T.dot(dh * h * (1 - h))
    w1 -= 1e-4 * dw1
    w2 -= 1e-4 * dw2
```



神经网络结构：input layer（输入层，3 个节点）→ hidden layer（隐藏层，4 个节点）→ output layer（输出层，2 个节点），每一层的节点通过有向连接指向下一层全部节点。

<!-- page: 39 -->

Neural Net in <20 lines!

Initialize weights
and data

Justin Johnson
September 18, 2019

Lecture 5 - 39



**Neural Net in <20 lines!**

```python
import numpy as np
from numpy.random import randn

N, Din, H, Dout = 64, 1000, 100, 10
x, y = randn(N, Din), randn(N, Dout)
w1, w2 = randn(Din, H), randn(H, Dout)
for t in range(10000):
    h = 1.0 / (1.0 + np.exp(-x.dot(w1)))
    y_pred = h.dot(w2)
    loss = np.square(y_pred - y).sum()
    dy_pred = 2.0 * (y_pred - y)
    dw2 = h.T.dot(dy_pred)
    dh = dy_pred.dot(w2.T)
    dw1 = x.T.dot(dh * h * (1 - h))
    w1 -= 1e-4 * dw1
    w2 -= 1e-4 * dw2
```



神经网络结构：input layer（输入层，3 个节点）→ hidden layer（隐藏层，4 个节点）→ output layer（输出层，2 个节点），每一层的节点通过有向连接指向下一层全部节点。

<!-- page: 40 -->

Neural Net in <20 lines!

Initialize weights
and data

Compute loss
(sigmoid activation,
L2 loss)

Justin Johnson
September 18, 2019

Lecture 5 - 40



**Neural Net in <20 lines!**

```python
import numpy as np
from numpy.random import randn

N, Din, H, Dout = 64, 1000, 100, 10
x, y = randn(N, Din), randn(N, Dout)
w1, w2 = randn(Din, H), randn(H, Dout)
for t in range(10000):
    h = 1.0 / (1.0 + np.exp(-x.dot(w1)))
    y_pred = h.dot(w2)
    loss = np.square(y_pred - y).sum()
    dy_pred = 2.0 * (y_pred - y)
    dw2 = h.T.dot(dy_pred)
    dh = dy_pred.dot(w2.T)
    dw1 = x.T.dot(dh * h * (1 - h))
    w1 -= 1e-4 * dw1
    w2 -= 1e-4 * dw2
```



神经网络结构：input layer（输入层，3 个节点）→ hidden layer（隐藏层，4 个节点）→ output layer（输出层，2 个节点），每一层的节点通过有向连接指向下一层全部节点。

<!-- page: 41 -->

Neural Net in <20 lines!

Initialize weights
and data

Compute loss
(sigmoid activation,
L2 loss)

Compute
gradients

Justin Johnson
September 18, 2019

Lecture 5 - 41



**Neural Net in <20 lines!**

```python
import numpy as np
from numpy.random import randn

N, Din, H, Dout = 64, 1000, 100, 10
x, y = randn(N, Din), randn(N, Dout)
w1, w2 = randn(Din, H), randn(H, Dout)
for t in range(10000):
    h = 1.0 / (1.0 + np.exp(-x.dot(w1)))
    y_pred = h.dot(w2)
    loss = np.square(y_pred - y).sum()
    dy_pred = 2.0 * (y_pred - y)
    dw2 = h.T.dot(dy_pred)
    dh = dy_pred.dot(w2.T)
    dw1 = x.T.dot(dh * h * (1 - h))
    w1 -= 1e-4 * dw1
    w2 -= 1e-4 * dw2
```



神经网络结构：input layer（输入层，3 个节点）→ hidden layer（隐藏层，4 个节点）→ output layer（输出层，2 个节点），每一层的节点通过有向连接指向下一层全部节点。

<!-- page: 42 -->

Neural Net in <20 lines!

Initialize weights
and data

Compute loss
(sigmoid activation,
L2 loss)

Compute
gradients

SGD
step

Justin Johnson
September 18, 2019

Lecture 5 - 42



**Neural Net in <20 lines!**

```python
import numpy as np
from numpy.random import randn

N, Din, H, Dout = 64, 1000, 100, 10
x, y = randn(N, Din), randn(N, Dout)
w1, w2 = randn(Din, H), randn(H, Dout)
for t in range(10000):
    h = 1.0 / (1.0 + np.exp(-x.dot(w1)))
    y_pred = h.dot(w2)
    loss = np.square(y_pred - y).sum()
    dy_pred = 2.0 * (y_pred - y)
    dw2 = h.T.dot(dy_pred)
    dh = dy_pred.dot(w2.T)
    dw1 = x.T.dot(dh * h * (1 - h))
    w1 -= 1e-4 * dw1
    w2 -= 1e-4 * dw2
```



神经网络结构：input layer（输入层，3 个节点）→ hidden layer（隐藏层，4 个节点）→ output layer（输出层，2 个节点），每一层的节点通过有向连接指向下一层全部节点。

<!-- page: 43 -->

This image by Fotis Bobolas is

licensed under CC-BY 2.0

Justin Johnson
September 18, 2019
Lecture 5 - 43

生物神经元示意：多个分支状神经细胞互相连接，沿细胞纤维传播的信号以亮光表示。

<!-- page: 44 -->

Our brains are made of Neurons

Presynaptic
terminal

Axon

Cell
body

Dendrite

Neuron image by Felipe Perucho

is licensed under CC-BY 3.0

Justin Johnson
September 18, 2019

Lecture 5 - 44

<!-- page: 45 -->

Our brains are made of Neurons

Presynaptic
terminal

Axon

Synapse

Cell
body

Dendrite

Justin Johnson
September 18, 2019

Lecture 5 - 45

<!-- page: 46 -->

Our brains are made of Neurons

Presynaptic
terminal

Axon

Impulses carried
away from cell body

Synapse

Cell
body

Impulses
carried toward
cell body

Dendrite

Justin Johnson
September 18, 2019

Lecture 5 - 46

<!-- page: 47 -->

Our brains are made of Neurons

Presynaptic
terminal

Axon

Impulses carried
away from cell body

Synapse

Cell
body

Firing rate is a
nonlinear function
of inputs

Impulses
carried toward
cell body

Dendrite

Justin Johnson
September 18, 2019

Lecture 5 - 47



Sigmoid 型曲线示意：
$$\sigma(x)=\frac{1}{1+e^{-x}}.$$
图中横轴从 -10 到 10（刻度 -10、-5、0、5、10），纵轴 0.0 至 1.0（间隔 0.2）。曲线单调上升，$x=0$ 时约为 0.5，左侧趋近 0，右侧趋近 1。



<!-- page: 48 -->

terminal
Biological Neuron

presynaptic

Artificial Neuron

dendrite

axon

cell
body

Neuron image by Felipe Perucho

is licensed under CC-BY 3.0

Justin Johnson
September 18, 2019
Lecture 5 - 48

神经网络结构：input layer（3 个输入节点）→ hidden layer 1（4 个隐藏节点）→ hidden layer 2（4 个隐藏节点）→ output layer（1 个输出节点）。每一层节点与下一层各节点全连接，箭头均由左向右。



人工神经元模型与生物神经元类比：

- 来自上一个神经元的 axon from a neuron（轴突）提供输入 $x_0$，经过 synapse（突触）权重 $w_0$，得到 $w_0x_0$，沿 dendrite（树突）输入 cell body（细胞体）。
- 其余输入示例 $w_1x_1,w_2x_2$ 也进入 cell body，在其中作加权和并加偏置：
$$z=\sum_i w_i x_i+b.$$
- 接下来经过 activation function（激活函数）$f$，由 output axon（输出轴突）输出：
$$f\left(\sum_i w_i x_i+b\right).$$



<!-- page: 49 -->

Biological Neurons:
Complex connectivity patterns

Neurons in a neural network:
Organized into regular layers for
computational efficiency

This image is CC0 Public Domain

Justin Johnson
September 18, 2019
Lecture 5 - 49

神经网络结构：input layer（3 个输入节点）→ hidden layer 1（4 个隐藏节点）→ hidden layer 2（4 个隐藏节点）→ output layer（1 个输出节点）。每一层节点与下一层各节点全连接，箭头均由左向右。

生物神经网络形态示意：蓝色背景上多个金黄色神经元及其分支状树突彼此连接，连接不呈规则分层结构，与为了计算效率按规则层组织的人工神经网络形成对照。

<!-- page: 50 -->

Biological Neurons:
Complex connectivity patterns

But neural networks with random
connections can work too!

This image is CC0 Public Domain

Xie et al, “Exploring Randomly Wired Neural Networks for Image Recognition”, ICCV 2019

Justin Johnson
September 18, 2019
Lecture 5 - 50

生物神经网络形态示意：蓝色背景上多个金黄色神经元及其分支状树突彼此连接，连接不呈规则分层结构，与为了计算效率按规则层组织的人工神经网络形成对照。

![image](../_visuals/ca614cedb3c024614e77c50dcb2b62989f8f1faa1ac846a9dfde5f74c6e6bca9.png)

随机布线神经网络示意（课件引用 Xie et al., “Exploring Randomly Wired Neural Networks for Image Recognition”, ICCV 2019）：并列三个网络，每列从顶部 conv1 开始，经过多个具有不同非规则内部连接拓扑的模块，最后到 classifier。展示具有随机连接结构的网络也能进行图像识别。



<!-- page: 51 -->

Be very careful with brain analogies!

Biological Neurons:

●
Many different types

●
Dendrites can perform complex non-linear computations

●
Synapses are not a single weight but a complex non-
linear dynamical system

●
Rate code may not be adequate

[Dendritic Computation. London and Hausser]

Justin Johnson
September 18, 2019

Lecture 5 - 51

<!-- page: 52 -->

Space Warping

Consider a linear transform: h = Wx
Where x, h are both 2-dimensional

x2

x1

Justin Johnson
September 18, 2019

Lecture 5 - 52

<!-- page: 53 -->

Space Warping

Consider a linear transform: h = Wx
Where x, h are both 2-dimensional

x2

h2

Feature transform:

h = Wx

h1

x1

Justin Johnson
September 18, 2019

Lecture 5 - 53

<!-- page: 54 -->

Space Warping

Consider a linear transform: h = Wx
Where x, h are both 2-dimensional

x2

h2

A
A
B
B

Feature transform:

h = Wx

D

h1

x1

C
C
D

Justin Johnson
September 18, 2019

Lecture 5 - 54

<!-- page: 55 -->

Space Warping

Consider a linear transform: h = Wx
Where x, h are both 2-dimensional
Points not linearly
separable in original space

x2

x1

Justin Johnson
September 18, 2019

Lecture 5 - 55

<!-- page: 56 -->

Space Warping

Consider a linear transform: h = Wx
Where x, h are both 2-dimensional
Points not linearly
separable in original space
Not linearly separable
in feature space

x2

h2

Feature transform:

h = Wx

h1

x1

Justin Johnson
September 18, 2019

Lecture 5 - 56

<!-- page: 57 -->

Space Warping

Consider a neural net hidden layer:
h = ReLU(Wx) = max(0, Wx)
Where x, h are both 2-dimensional

x2

h2

Feature transform:

h = ReLU(Wx)

h1

x1

Justin Johnson
September 18, 2019

Lecture 5 - 57

Rectified Linear Unit (ReLU)：$$f(x)=\max(0,x)=\begin{cases}0,&x\le0,\\x,&x>0.\end{cases}$$ 图中横轴为 -10 至 10，负半轴函数值为 0，正半轴按斜率 1 线性增长至 10。

<!-- page: 58 -->

Space Warping

Consider a neural net hidden layer:
h = ReLU(Wx) = max(0, Wx)
Where x, h are both 2-dimensional

x2

h2

h = ReLU(Wx)
A
A

Feature transform:

h1

x1

Justin Johnson
September 18, 2019

Lecture 5 - 58

Rectified Linear Unit (ReLU)：$$f(x)=\max(0,x)=\begin{cases}0,&x\le0,\\x,&x>0.\end{cases}$$ 图中横轴为 -10 至 10，负半轴函数值为 0，正半轴按斜率 1 线性增长至 10。

<!-- page: 59 -->

Space Warping

Consider a neural net hidden layer:
h = ReLU(Wx) = max(0, Wx)
Where x, h are both 2-dimensional

x2

h2

h = ReLU(Wx)
A
A
B
B
B is “collapsed”
onto +h2 axis

Feature transform:

h1

x1

Justin Johnson
September 18, 2019

Lecture 5 - 59

Rectified Linear Unit (ReLU)：$$f(x)=\max(0,x)=\begin{cases}0,&x\le0,\\x,&x>0.\end{cases}$$ 图中横轴为 -10 至 10，负半轴函数值为 0，正半轴按斜率 1 线性增长至 10。

<!-- page: 60 -->

Space Warping

Consider a neural net hidden layer:
h = ReLU(Wx) = max(0, Wx)
Where x, h are both 2-dimensional

x2

h2

h = ReLU(Wx)
A
A
B
B
B is “collapsed”
onto +h2 axis

Feature transform:

D

h1

x1

D

D “collapsed”
onto +h1 axis

Justin Johnson
September 18, 2019

Lecture 5 - 60

Rectified Linear Unit (ReLU)：$$f(x)=\max(0,x)=\begin{cases}0,&x\le0,\\x,&x>0.\end{cases}$$ 图中横轴为 -10 至 10，负半轴函数值为 0，正半轴按斜率 1 线性增长至 10。

<!-- page: 61 -->

Space Warping

Consider a neural net hidden layer:
h = ReLU(Wx) = max(0, Wx)
Where x, h are both 2-dimensional

x2

h2

h = ReLU(Wx)
A
A
B
B
B is “collapsed”
onto +h2 axis

Feature transform:

D

h1

x1

D “collapsed”
onto +h1 axis
C
C

D

C “collapsed”
onto origin

Justin Johnson
September 18, 2019

Lecture 5 - 61

Rectified Linear Unit (ReLU)：$$f(x)=\max(0,x)=\begin{cases}0,&x\le0,\\x,&x>0.\end{cases}$$ 图中横轴为 -10 至 10，负半轴函数值为 0，正半轴按斜率 1 线性增长至 10。

<!-- page: 62 -->

Space Warping

Consider a neural net hidden layer:
h = ReLU(Wx) = max(0, Wx)
Where x, h are both 2-dimensional

Points not linearly
separable in original space

x2

h2

Feature transform:

h = Wx

h1

x1

Justin Johnson
September 18, 2019

Lecture 5 - 62

<!-- page: 63 -->

Space Warping

Consider a neural net hidden layer:
h = ReLU(Wx) = max(0, Wx)
Where x, h are both 2-dimensional

Points not linearly
separable in original space

x2

h2

Feature transform:

h = ReLU(Wx)

h1

x1

Justin Johnson
September 18, 2019

Lecture 5 - 63

Rectified Linear Unit (ReLU)：$$f(x)=\max(0,x)=\begin{cases}0,&x\le0,\\x,&x>0.\end{cases}$$ 图中横轴为 -10 至 10，负半轴函数值为 0，正半轴按斜率 1 线性增长至 10。

<!-- page: 64 -->

Space Warping

Consider a neural net hidden layer:
h = ReLU(Wx) = max(0, Wx)
Where x, h are both 2-dimensional

Points not linearly
separable in original space

x2

h2

Feature transform:

h = ReLU(Wx)

h1

x1

Points are linearly
separable in features space!

Justin Johnson
September 18, 2019

Lecture 5 - 64

Rectified Linear Unit (ReLU)：$$f(x)=\max(0,x)=\begin{cases}0,&x\le0,\\x,&x>0.\end{cases}$$ 图中横轴为 -10 至 10，负半轴函数值为 0，正半轴按斜率 1 线性增长至 10。

<!-- page: 65 -->

Space Warping

Consider a neural net hidden layer:
h = ReLU(Wx) = max(0, Wx)
Where x, h are both 2-dimensional

Points not linearly
separable in original space

x2

h2

Feature transform:

h = ReLU(Wx)

h1

x1

Points are linearly
separable in features space!

Linear classifier in feature
space gives nonlinear
classifier in original space

Justin Johnson
September 18, 2019

Lecture 5 - 65

Rectified Linear Unit (ReLU)：$$f(x)=\max(0,x)=\begin{cases}0,&x\le0,\\x,&x>0.\end{cases}$$ 图中横轴为 -10 至 10，负半轴函数值为 0，正半轴按斜率 1 线性增长至 10。

<!-- page: 66 -->

Setting the number of layers and their sizes

3 hidden units
6 hidden units
20 hidden units

More hidden units = more capacity

Justin Johnson
September 18, 2019

Lecture 5 - 66

![image](../_visuals/d586ac3f7df4bb332ec67688e8d3da18d0de9a1bea93031150b6da8921ba0bfb.png)

隐藏层节点数对分类能力的影响。三幅图从左至右分别为 3 hidden units、6 hidden units、20 hidden units；相同红、绿训练样本对应的红绿决策区域随节点数增加变得越来越复杂，20个隐藏单元时可形成细窄分支及局部不规则区域。More hidden units = more capacity。



<!-- page: 67 -->

Don’t regularize with size; instead use stronger L2

(Web demo with ConvNetJS:
http://cs.stanford.edu/people/karpathy/convnetjs/demo/classify2d.html)

Justin Johnson
September 18, 2019

Lecture 5 - 67

![image](../_visuals/80246f885e00b9b9af43045f1f5493c0c1323fa3352d778be1ece6b01198c223.png)

不要用网络规模进行正则化，应使用更强的 L2 正则化。三幅分类图自左向右的标注为 $\lambda=0.001$、$\lambda=0.01$、$\lambda=0.1$；红绿训练点不变，随着 $\lambda$ 增大，红绿决策边界由复杂细碎变得平滑简单，较大正则化系数对应近似直线分隔。



<!-- page: 68 -->

Universal Approximation

A neural network with one hidden layer can approximate
any function f: RN -> RM with arbitrary precision*

*Many technical conditions: Only holds on compact subsets of RN; function must be continuous; need to define “arbitrary precision”; etc

Justin Johnson
September 18, 2019

Lecture 5 - 68

<!-- page: 69 -->

Universal Approximation

Example: Approximating a function f: R -> R with a two-layer ReLU network

h1

u1

w1

w2

u2

Output:

h2

y

x

u3
Input:

y (1,)

x (1,)

w3

h3

First layer weights: w (3,1)

Second layer weights: u (1,3)

First layer bias: b (3,)

First layer bias: p (1,)

Justin Johnson
September 18, 2019

Lecture 5 - 69

<!-- page: 70 -->

Universal Approximation

Example: Approximating a function f: R -> R with a two-layer ReLU network

h1

u1

w1

w2

u2

Output:

h2

y

x

u3
Input:

y (1,)

x (1,)

w3

h3

First layer weights: w (3,1)

Second layer weights: u (1,3)

First layer bias: b (3,)

First layer bias: p (1,)

h1 = max(0, w1 * x + b1)
h2 = max(0, w2 * x + b2)
h3 = max(0, w3 * x + b3)
y = u1 * h1 + u2 * h2 + u3 * h3 + p

Justin Johnson
September 18, 2019

Lecture 5 - 70

<!-- page: 71 -->

Universal Approximation

Example: Approximating a function f: R -> R with a two-layer ReLU network

h1

u1

w1

w2

u2

Output:

h2

y

x

u3
Input:

y (1,)

x (1,)

w3

h3

First layer weights: w (3,1)

Second layer weights: u (1,3)

First layer bias: b (3,)

First layer bias: p (1,)

h1 = max(0, w1 * x + b1)
h2 = max(0, w2 * x + b2)
h3 = max(0, w3 * x + b3)
y = u1 * h1 + u2 * h2 + u3 * h3 + p

y = u1 * max(0, w1 * x + b1)

+ u2 * max(0, w2 * x + b2)
+ u3 * max(0, w3 * x + b3)
+ p

Justin Johnson
September 18, 2019

Lecture 5 - 71

<!-- page: 72 -->

Universal Approximation

Example: Approximating a function f: R -> R with a two-layer ReLU network

h1

u1

w1

Output is a sum of shifted, scaled ReLUs:

w2

u2

Output:

h2

y

x

u3
Input:

y (1,)

x (1,)

w3

h3

First layer weights: w (3,1)

Second layer weights: u (1,3)

First layer bias: b (3,)

First layer bias: p (1,)

h1 = max(0, w1 * x + b1)
h2 = max(0, w2 * x + b2)
h3 = max(0, w3 * x + b3)
y = u1 * h1 + u2 * h2 + u3 * h3 + p

y = u1 * max(0, w1 * x + b1)

+ u2 * max(0, w2 * x + b2)
+ u3 * max(0, w3 * x + b3)
+ p

Justin Johnson
September 18, 2019

Lecture 5 - 72



分段线性函数图：横轴 $x$ 范围 0 至 5，纵轴范围 0 至 -6；曲线在 $x=0$ 到 $x=2$ 间保持 0，随后从 $(2,0)$ 线性下降到 $(5,-6)$。即此区间可写为
$$y=-2\max(0,x-2).$$



<!-- page: 73 -->

Universal Approximation

Example: Approximating a function f: R -> R with a two-layer ReLU network

h1

u1

w1

Output is a sum of shifted, scaled ReLUs:

w2

u2

Output:

h2

y

x

u3
Input:

Flip left / right based on sign of wi

y (1,)

x (1,)

w3

h3

Slope is given
by ui * wi

First layer weights: w (3,1)

Second layer weights: u (1,3)

First layer bias: b (3,)

First layer bias: p (1,)

Position of
“bend” given by bi

h1 = max(0, w1 * x + b1)
h2 = max(0, w2 * x + b2)
h3 = max(0, w3 * x + b3)
y = u1 * h1 + u2 * h2 + u3 * h3 + p

y = u1 * max(0, w1 * x + b1)

+ u2 * max(0, w2 * x + b2)
+ u3 * max(0, w3 * x + b3)
+ p

Justin Johnson
September 18, 2019

Lecture 5 - 73



分段线性函数图：横轴 $x$ 范围 0 至 5，纵轴范围 0 至 -6；曲线在 $x=0$ 到 $x=2$ 间保持 0，随后从 $(2,0)$ 线性下降到 $(5,-6)$。即此区间可写为
$$y=-2\max(0,x-2).$$



<!-- page: 74 -->

Universal Approximation

Example: Approximating a function f: R -> R with a two-layer ReLU network

We can build a “bump function”
using four hidden units

h1

u1

y

w1

t

w2

u2

Output:

h2

y

x

u3
Input:

y (1,)

x (1,)

w3

h3

x

s1 s2
s3 s4

First layer weights: w (3,1)

Second layer weights: u (1,3)

First layer bias: b (3,)

First layer bias: p (1,)

h1 = max(0, w1 * x + b1)
h2 = max(0, w2 * x + b2)
h3 = max(0, w3 * x + b3)
y = u1 * h1 + u2 * h2 + u3 * h3 + p

y = u1 * max(0, w1 * x + b1)

+ u2 * max(0, w2 * x + b2)
+ u3 * max(0, w3 * x + b3)
+ p

Justin Johnson
September 18, 2019

Lecture 5 - 74

<!-- page: 75 -->

Universal Approximation

Example: Approximating a function f: R -> R with a two-layer ReLU network

We can build a “bump function”
using four hidden units

h1

u1

y

w1

t

m1 = t / (s2 – s1)
m2 = t / (s4 – s3)
m2
m1

w2

u2

Output:

h2

y

x

u3
Input:

y (1,)

x (1,)

w3

h3

x

s1 s2
s3 s4

First layer weights: w (3,1)

Second layer weights: u (1,3)

First layer bias: b (3,)

First layer bias: p (1,)

h1 = max(0, w1 * x + b1)
h2 = max(0, w2 * x + b2)
h3 = max(0, w3 * x + b3)
y = u1 * h1 + u2 * h2 + u3 * h3 + p

y = u1 * max(0, w1 * x + b1)

+ u2 * max(0, w2 * x + b2)
+ u3 * max(0, w3 * x + b3)
+ p

Justin Johnson
September 18, 2019

Lecture 5 - 75

<!-- page: 76 -->

Universal Approximation

Example: Approximating a function f: R -> R with a two-layer ReLU network

We can build a “bump function”
using four hidden units

h1

u1

y

w1

t

m1 = t / (s2 – s1)
m2 = t / (s4 – s3)

w2

u2

Output:

h2

y

x

u3
Input:

m2
m1

y (1,)

x (1,)

w3

h3

x

s1 s2
s3

First layer weights: w (3,1)

Second layer weights: u (1,3)

First layer bias: b (3,)

First layer bias: p (1,)

h1 = max(0, w1 * x + b1)
h2 = max(0, w2 * x + b2)
h3 = max(0, w3 * x + b3)
y = u1 * h1 + u2 * h2 + u3 * h3 + p

y = u1 * max(0, w1 * x + b1)

m1 * max(0, x – s1)

+ u2 * max(0, w2 * x + b2)
+ u3 * max(0, w3 * x + b3)
+ p

Justin Johnson
September 18, 2019

Lecture 5 - 76

<!-- page: 77 -->

Universal Approximation

Example: Approximating a function f: R -> R with a two-layer ReLU network

We can build a “bump function”
using four hidden units

h1

u1

y

w1

t

m1 = t / (s2 – s1)
m2 = t / (s4 – s3)

w2

u2

Output:

h2

y

x

u3
Input:

m2
m1

y (1,)

x (1,)

w3

h3

x

s1 s2
s3 s4

First layer weights: w (3,1)

Second layer weights: u (1,3)

First layer bias: b (3,)

First layer bias: p (1,)

h1 = max(0, w1 * x + b1)
h2 = max(0, w2 * x + b2)
h3 = max(0, w3 * x + b3)
y = u1 * h1 + u2 * h2 + u3 * h3 + p

y = u1 * max(0, w1 * x + b1)

m1 * max(0, x – s1)
-m1 * max(0, x – s2)

+ u2 * max(0, w2 * x + b2)
+ u3 * max(0, w3 * x + b3)
+ p

Justin Johnson
September 18, 2019

Lecture 5 - 77

<!-- page: 78 -->

Universal Approximation

Example: Approximating a function f: R -> R with a two-layer ReLU network

We can build a “bump function”
using four hidden units

h1

u1

y

w1

t

m1 = t / (s2 – s1)
m2 = t / (s4 – s3)

w2

u2

Output:

h2

y

x

u3
Input:

m2
m1

y (1,)

x (1,)

w3

h3

x

s1 s2
s3 s4

First layer weights: w (3,1)

Second layer weights: u (1,3)

First layer bias: b (3,)

First layer bias: p (1,)

h1 = max(0, w1 * x + b1)
h2 = max(0, w2 * x + b2)
h3 = max(0, w3 * x + b3)
y = u1 * h1 + u2 * h2 + u3 * h3 + p

y = u1 * max(0, w1 * x + b1)

m1 * max(0, x – s1)
-m1 * max(0, x – s2)

+ u2 * max(0, w2 * x + b2)
+ u3 * max(0, w3 * x + b3)
+ p

-m2 * max(0, x – s3)

Justin Johnson
September 18, 2019

Lecture 5 - 78

<!-- page: 79 -->

Universal Approximation

Example: Approximating a function f: R -> R with a two-layer ReLU network

We can build a “bump function”
using four hidden units

h1

u1

y

w1

t

m1 = t / (s2 – s1)
m2 = t / (s4 – s3)

w2

u2

Output:

h2

y

x

u3
Input:

m2
m1

y (1,)

x (1,)

w3

h3

x

s1 s2
s3 s4

First layer weights: w (3,1)

Second layer weights: u (1,3)

First layer bias: b (3,)

First layer bias: p (1,)

h1 = max(0, w1 * x + b1)
h2 = max(0, w2 * x + b2)
h3 = max(0, w3 * x + b3)
y = u1 * h1 + u2 * h2 + u3 * h3 + p

y = u1 * max(0, w1 * x + b1)

m1 * max(0, x – s1)
-m1 * max(0, x – s2)

+ u2 * max(0, w2 * x + b2)
+ u3 * max(0, w3 * x + b3)
+ p

-m2 * max(0, x – s3)
m2 * max(0, x – s4)

Justin Johnson
September 18, 2019

Lecture 5 - 79

<!-- page: 80 -->

Universal Approximation

Example: Approximating a function f: R -> R with a two-layer ReLU network

We can build a “bump function”
using four hidden units

h1

u1

y

w1

t

w2

u2

Output:

h2

y

x

u3
Input:

y (1,)

x (1,)

w3

h3

x

s1 s2
s3 s4

First layer weights: w (3,1)

Second layer weights: u (1,3)

First layer bias: b (3,)

First layer bias: p (1,)

With 4K hidden units we can
build a sum of K bumps

h1 = max(0, w1 * x + b1)
h2 = max(0, w2 * x + b2)
h3 = max(0, w3 * x + b3)
y = u1 * h1 + u2 * h2 + u3 * h3 + p

y = u1 * max(0, w1 * x + b1)

+ u2 * max(0, w2 * x + b2)
+ u3 * max(0, w3 * x + b3)
+ p

x

Justin Johnson
September 18, 2019

Lecture 5 - 80

<!-- page: 81 -->

Universal Approximation

Example: Approximating a function f: R -> R with a two-layer ReLU network

We can build a “bump function”
using four hidden units

h1

u1

y

w1

t

w2

u2

Output:

h2

y

x

u3
Input:

y (1,)

x (1,)

w3

h3

x

s1 s2
s3 s4

First layer weights: w (3,1)

Second layer weights: u (1,3)

First layer bias: b (3,)

First layer bias: p (1,)

With 4K hidden units we can
build a sum of K bumps

h1 = max(0, w1 * x + b1)
h2 = max(0, w2 * x + b2)
h3 = max(0, w3 * x + b3)
y = u1 * h1 + u2 * h2 + u3 * h3 + p

y = u1 * max(0, w1 * x + b1)

+ u2 * max(0, w2 * x + b2)
+ u3 * max(0, w3 * x + b3)
+ p

x

Approximate functions with bumps!

Justin Johnson
September 18, 2019

Lecture 5 - 81

用于通用近似示意的目标曲线：从左下方向右上方单调上升，呈向下弯曲的凹形，斜率逐渐减小；粗灰线，无标注数值。

<!-- page: 82 -->

Universal Approximation

Example: Approximating a function f: R -> R with a two-layer ReLU network

h1

What about…
- Gaps between bumps?
- Other nonlinearities?
- Higher-dimensional functions?

u1

w1

w2

u2

Output:

h2

y

x

u3
Input:

y (1,)

x (1,)

w3

h3

First layer weights: w (3,1)

Second layer weights: u (1,3)

See Nielsen, Chapter 4

First layer bias: b (3,)

First layer bias: p (1,)

h1 = max(0, w1 * x + b1)
h2 = max(0, w2 * x + b2)
h3 = max(0, w3 * x + b3)
y = u1 * h1 + u2 * h2 + u3 * h3 + p

y = u1 * max(0, w1 * x + b1)

+ u2 * max(0, w2 * x + b2)
+ u3 * max(0, w3 * x + b3)
+ p
x
Approximate functions with bumps!

Justin Johnson
September 18, 2019

Lecture 5 - 82

用于通用近似示意的目标曲线：从左下方向右上方单调上升，呈向下弯曲的凹形，斜率逐渐减小；粗灰线，无标注数值。

<!-- page: 83 -->

Universal Approximation

Example: Approximating a function f: R -> R with a two-layer ReLU network

Reality check: Networks don’t really learn bumps!

h1

u1

w1

w2

u2

Output:

h2

y

x

u3
Input:

y (1,)

x (1,)

w3

h3

First layer weights: w (3,1)

Second layer weights: u (1,3)

First layer bias: b (3,)

First layer bias: p (1,)

h1 = max(0, w1 * x + b1)
h2 = max(0, w2 * x + b2)
h3 = max(0, w3 * x + b3)
y = u1 * h1 + u2 * h2 + u3 * h3 + p

y = u1 * max(0, w1 * x + b1)

+ u2 * max(0, w2 * x + b2)
+ u3 * max(0, w3 * x + b3)
+ p
x
Approximate functions with bumps!

Justin Johnson
September 18, 2019

Lecture 5 - 83

用于通用近似示意的目标曲线：从左下方向右上方单调上升，呈向下弯曲的凹形，斜率逐渐减小；粗灰线，无标注数值。

Approximate functions with bumps：蓝色分段近似曲线与灰色虚线目标函数基本重合。两条波状曲线都依次上升到第一个峰值、下降到谷值、上升到第二个峰值、再下降到第二个谷值后回升；蓝色折线在峰谷处存在局部尖角或偏差。

<!-- page: 84 -->

Universal Approximation

Example: Approximating a function f: R -> R with a two-layer ReLU network

Reality check: Networks don’t really learn bumps!

h1

u1

w1

w2

u2

Output:

h2

y

x

u3
Input:

y (1,)

x (1,)

w3

h3

Universal approximation tells us:
-
Neural nets can represent any function

Universal approximation DOES NOT tell us:
-
Whether we can actually learn any function with SGD
-
How much data we need to learn a function

x
Approximate functions with bumps!

Remember: kNN is also a universal approximator!

Justin Johnson
September 18, 2019

Lecture 5 - 84

用于通用近似示意的目标曲线：从左下方向右上方单调上升，呈向下弯曲的凹形，斜率逐渐减小；粗灰线，无标注数值。

Approximate functions with bumps：蓝色分段近似曲线与灰色虚线目标函数基本重合。两条波状曲线都依次上升到第一个峰值、下降到谷值、上升到第二个峰值、再下降到第二个谷值后回升；蓝色折线在峰谷处存在局部尖角或偏差。

<!-- page: 85 -->

Convex Functions

A function                                      is convex if for all                                     ,

Justin Johnson
September 18, 2019

Lecture 4 - 85

<!-- page: 86 -->

Convex Functions

A function                                      is convex if for all                                     ,

Example:                          is convex:

Justin Johnson
September 18, 2019

Lecture 4 - 86

凸函数示意：形如 $y=x^2$ 的开口向上抛物线，关于纵轴对称，在 $(0,0)$ 达到全局最低值。图中横轴主要刻度 -1.0、-0.5、0、0.5、1.0，纵轴由 0 到约 1.4。

<!-- page: 87 -->

Convex Functions

A function                                      is convex if for all                                     ,

Example:                          is convex:

x1
x2

Justin Johnson
September 18, 2019

Lecture 4 - 87

凸函数示意：形如 $y=x^2$ 的开口向上抛物线，关于纵轴对称，在 $(0,0)$ 达到全局最低值。图中横轴主要刻度 -1.0、-0.5、0、0.5、1.0，纵轴由 0 到约 1.4。

<!-- page: 88 -->

Convex Functions

A function                                      is convex if for all                                     ,

Example:                          is convex:

x1
x2

Justin Johnson
September 18, 2019

Lecture 4 - 88

凸函数示意：形如 $y=x^2$ 的开口向上抛物线，关于纵轴对称，在 $(0,0)$ 达到全局最低值。图中横轴主要刻度 -1.0、-0.5、0、0.5、1.0，纵轴由 0 到约 1.4。

<!-- page: 89 -->

Convex Functions

A function                                      is convex if for all                                     ,

x1
x2

Example:
is not convex:

Justin Johnson
September 18, 2019

Lecture 4 - 89

非凸函数示意：形如 $y=\cos x$ 的周期曲线，横轴约 -6 至 6，纵轴 -1 至 1。$x=0$ 附近为峰值 1，$x\approx-\pi$ 和 $x\approx\pi$ 附近为谷值 -1；曲线两端 $x\approx\pm 2\pi$ 附近又回到峰值。

<!-- page: 90 -->

Convex Functions

A function                                      is convex if for all                                     ,

Intuition: A convex function
is a (multidimensional) bowl

*Many technical details! See e.g. IOE 661 / MATH 663

Justin Johnson
September 18, 2019

Lecture 4 - 90

多维凸函数的三维直观示意（Intuition: A convex function is a (multidimensional) bowl）：黄色／橙色网格表面呈向上开口的平滑碗形，在中部有一个低谷，向外围升高。

<!-- page: 91 -->

Convex Functions

A function                                      is convex if for all                                     ,

Intuition: A convex function
is a (multidimensional) bowl

Generally speaking, convex
functions are easy to optimize: can
derive theoretical guarantees about
converging to global minimum*

*Many technical details! See e.g. IOE 661 / MATH 663

Justin Johnson
September 18, 2019

Lecture 4 - 91

多维凸函数的三维直观示意（Intuition: A convex function is a (multidimensional) bowl）：黄色／橙色网格表面呈向上开口的平滑碗形，在中部有一个低谷，向外围升高。

<!-- page: 92 -->

Convex Functions

A function                                      is convex if for all                                     ,

Linear classifiers optimize
a convex function!

Intuition: A convex function
is a (multidimensional) bowl

Generally speaking, convex
functions are easy to optimize: can
derive theoretical guarantees about
converging to global minimum*

Softmax

SVM

R(W) = L2 or L1 regularization

*Many technical details! See e.g. IOE 661 / MATH 663

Justin Johnson
September 18, 2019

Lecture 4 - 92

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

$$s=f(x;W)=Wx$$

$$L_i=-\log\left(\frac{e^{s_{y_i}}}{\sum_j e^{s_j}}\right)$$

$$L=\frac{1}{N}\sum_{i=1}^{N}L_i+R(W)$$

<!-- page: 93 -->

Convex Functions

A function                                      is convex if for all                                     ,

Neural net losses sometimes look
convex-ish:

Intuition: A convex function
is a (multidimensional) bowl

Generally speaking, convex
functions are easy to optimize: can
derive theoretical guarantees about
converging to global minimum*

1D slice of loss landscape for a 4-layer ReLU network with 10 input features, 32 units
per hidden layer, 10 categories, with softmax loss

*Many technical details! See e.g. IOE 661 / MATH 663

Justin Johnson
September 18, 2019

Lecture 4 - 93

四层 ReLU 网络损失曲面一维切片：横轴 w1[0, 0]，纵轴 loss。蓝色折线呈 V 形／近似碗形，从高处下降至中间唯一低谷，随后再逐渐上升至右侧高处。

<!-- page: 94 -->

Convex Functions

A function                                      is convex if for all                                     ,

But often clearly nonconvex:

Intuition: A convex function
is a (multidimensional) bowl

Generally speaking, convex
functions are easy to optimize: can
derive theoretical guarantees about
converging to global minimum*

1D slice of loss landscape for a 4-layer ReLU network with 10 input features, 32 units
per hidden layer, 10 categories, with softmax loss

*Many technical details! See e.g. IOE 661 / MATH 663

Justin Johnson
September 18, 2019

Lecture 4 - 94

四层 ReLU 网络损失曲面一维切片：横轴 w1[0, 0]，纵轴 loss。曲线从左侧向下缓降至最低谷，随后陡峭上升至右侧附近峰值，在峰值后稍有下降，并在高损失平台上趋于平坦。

<!-- page: 95 -->

Convex Functions

A function                                      is convex if for all                                     ,

With local minima:

Intuition: A convex function
is a (multidimensional) bowl

Generally speaking, convex
functions are easy to optimize: can
derive theoretical guarantees about
converging to global minimum*

1D slice of loss landscape for a 4-layer ReLU network with 10 input features, 32 units
per hidden layer, 10 categories, with softmax loss

*Many technical details! See e.g. IOE 661 / MATH 663

Justin Johnson
September 18, 2019

Lecture 4 - 95

四层 ReLU 网络损失曲面一维切片：横轴 w1[0, 0]，纵轴 loss。曲线由左侧升到第一峰值，急降至一个局部谷值，又上升到更高的第二峰值，最后连续下降至右侧较低值，呈非凸多峰走势。

<!-- page: 96 -->

Convex Functions

A function                                      is convex if for all                                     ,

Can get very wild!

Intuition: A convex function
is a (multidimensional) bowl

Generally speaking, convex
functions are easy to optimize: can
derive theoretical guarantees about
converging to global minimum*

1D slice of loss landscape for a 4-layer ReLU network with 10 input features, 32 units
per hidden layer, 10 categories, with softmax loss

*Many technical details! See e.g. IOE 661 / MATH 663

Justin Johnson
September 18, 2019

Lecture 4 - 96

四层 ReLU 网络损失曲面一维切片：横轴 w1[0, 0]，纵轴 loss。曲线从左侧微降后上升到尖峰，下降后有一小次反弹，再陡降至深谷，之后上升到较低峰值，右段小幅下落并波动趋平。这表明损失函数具有多个局部极值。

<!-- page: 97 -->

Convex Functions

A function                                      is convex if for all                                     ,

Most neural networks need
nonconvex optimization
-
Few or no guarantees
about convergence
-
Empirically it seems to
work anyway
-
Active area of research

Intuition: A convex function
is a (multidimensional) bowl

Generally speaking, convex
functions are easy to optimize: can
derive theoretical guarantees about
converging to global minimum*

*Many technical details! See e.g. IOE 661 / MATH 663

Justin Johnson
September 18, 2019

Lecture 4 - 97

<!-- page: 98 -->

Summary

Feature transform + Linear classifier
allows nonlinear decision boundaries

Neural Networks as learnable feature transforms

Original space

Feature space

Feature Extraction

θ

10 numbers giving
scores for classes

y

r = (x2 + y2)1/2
θ = tan-1(y/x)

training

r

x

Feature
transform

Krizhevsky, Sutskever, and Hinton, “Imagenet classification
with deep convolutional neural networks”, NIPS 2012.
Figure copyright Krizhevsky, Sutskever, and Hinton, 2012.
Reproduced with permission.

Linear classifier
in feature space
Nonlinear classifier
in original space!

10 numbers giving
scores for classes

training

Justin Johnson
September 18, 2019

Lecture 5 - 98

输入图像示例：一只绿身红眼、橙色趾的青蛙（frog）附着在绿色叶片上。

输入图像示例：一只绿身红眼、橙色趾的青蛙（frog）附着在绿色叶片上。



卷积网络结构示意：
- 输入 $224\times224\times3$，Stride of 4；输入小方框标 11。
- 两个并行分组，逐层特征图尺寸为每组 $55\times55\times48$ → $27\times27\times128$ → $13\times13\times192$ → $13\times13\times192$ → $13\times13\times128$。
- 图中见 Max pooling 标签（分别位于阶段1、阶段2及最后卷积阶段之后）。
- 后接两层 Dense，各有两个分组，每组 2048；末端 Dense 输出1000。



<!-- page: 99 -->

Summary

Linear classifier: One template per class

From linear classifiers to
fully-connected networks

Neural networks: Many reusable templates

x
h
W1
s
W2
Input:

3072

Output: 10

Hidden layer:

100

Justin Johnson
September 18, 2019

Lecture 5 - 99

![image](../_visuals/5e072bdd92e3fc2e4107961ceffd85786fbd96d301912a76b4fc3a0e28702ca3.png)

一组视觉特征模板以 8×8 方格排列，共 64 个彩色小图，展示不同颜色、局部结构及纹理分布。



$$f=W_2\max(0,W_1x)$$

线性分类器的五个类别权重模板（由左至右）：plane（蓝）、car（紫褐）、bird（绿）、cat（红褐/灰）、deer（绿棕）。

线性分类器的五个类别权重模板（由左至右）：dog（棕灰）、frog（黄绿）、horse（棕红/绿）、ship（蓝）、truck（灰紫）。

<!-- page: 100 -->

Summary

From linear classifiers to
fully-connected networks

Neural networks loosely inspired by biological
neurons but be careful with analogies

x
h
W1
s
W2
Input:

3072

Output: 10

Hidden layer:

100

Justin Johnson
September 18, 2019
Lecture 5 - 100

$$f=W_2\max(0,W_1x)$$

<!-- page: 101 -->

Summary
Space Warping
Universal Approximation

From linear classifiers to
fully-connected networks

Nonconvex

x
h
W1
s
W2
Input:

3072

Output: 10

Hidden layer:

100

Justin Johnson
September 18, 2019
Lecture 5 - 101

$$f=W_2\max(0,W_1x)$$

用于通用近似示意的目标曲线：从左下方向右上方单调上升，呈向下弯曲的凹形，斜率逐渐减小；粗灰线，无标注数值。

![image](../_visuals/9b5da4cc7bf8bc97abec1e39d5fb2ff00feea66d14160f6a2886b7ccb061f0c6.png)

红绿二维分类区域图：中央坐标轴两旁有两种颜色的训练点。红色与绿色决策区的边界具有复杂弯折、窄条、细长对角线状延伸及夹入一类中的另一类区域。



四层 ReLU 网络损失曲面一维切片：横轴 w1[0, 0]，纵轴 loss。曲线从左侧微降后上升到尖峰，下降后有一小次反弹，再陡降至深谷，之后上升到较低峰值，右段小幅下落并波动趋平。这表明损失函数具有多个局部极值。

<!-- page: 102 -->

Problem: How to compute gradients?

Nonlinear score function

SVM Loss on predictions

Regularization

Total loss: data loss + regularization

If we can compute                     then we can learn W1 and W2

Justin Johnson
September 18, 2019

Lecture 5 - 102

$$\frac{\partial L}{\partial W_1},\quad \frac{\partial L}{\partial W_2}.$$



$$\begin{aligned}
s&=f(x;W_1,W_2)=W_2\max(0,W_1x)\\
L_i&=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)\\
R(W)&=\sum_k W_k^2\\
L&=\frac1N\sum_{i=1}^N L_i+\lambda R(W_1)+\lambda R(W_2).
\end{aligned}$$



<!-- page: 103 -->

Next time:
Backpropagation

Justin Johnson
September 18, 2019

Lecture 5 - 103
