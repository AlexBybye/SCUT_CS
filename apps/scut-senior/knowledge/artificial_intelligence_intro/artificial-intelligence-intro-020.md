---
source_id: artificial-intelligence-intro-020
course_id: artificial_intelligence_intro
title: "第7章 深度学习（2）-线性分类器"
original_file: "学科资料/人工智能导论/神之华工官方PPT，爱来自密歇根大学/第7章 深度学习（2）-线性分类器.pdf"
document_role: note
year: 
locator_type: page
---

# 第7章 深度学习（2）-线性分类器

<!-- page: 1 -->

Lecture 3:
Linear Classifiers

Justin Johnson
September 11, 2019

Lecture 3 - 1

<!-- page: 2 -->

Reminder: Assignment 1

• http://web.eecs.umich.edu/~justincj/teaching/eecs498/assignment1.html
• Due Sunday September 15, 11:59pm EST
• We have written a homework validation script to check the
format of your .zip file before you submit to Canvas:
• https://github.com/deepvision-class/tools#homework-
validation
• This script ensures that your .zip and .ipynb files are properly
structured; they do not check correctness
• It is your responsibility to make sure your submitted .zip file
passes the validation script

Justin Johnson
September 11, 2019

Lecture 3 - 2

<!-- page: 3 -->

Last time: Image Classification

Input: image

Output: Assign image to one
of a fixed set of categories

cat
bird
deer
dog
truck

This image by Nikita is
licensed under CC-BY 2.0

Justin Johnson
September 11, 2019

Lecture 3 - 3

图像分类输入示例：一只坐着的银灰色虎斑猫（cat）。

<!-- page: 4 -->

Last Time: Challenges of Recognition

Illumination
Deformation
Occlusion

Viewpoint

This image is CC0 1.0 public domain
This image by Umberto Salvagnin is

licensed under CC-BY 2.0
This image by jonsson is licensed

under CC-BY 2.0

Clutter

Intraclass Variation

This image is CC0 1.0 public domain

This image is CC0 1.0 public domain

Justin Johnson
September 11, 2019

Lecture 3 - 4

图像识别中的姿态/形变示例：一只猫仰躺在地面上、四肢伸展，形态与通常坐姿不同（Deformation）。

图像识别中的光照示例（Illumination）：一只虎斑猫处在暗色背景和局部照明下，眼睛及面部局部可见，身体大部分与阴影混合。

图像识别中的遮挡示例（Occlusion）：一只猫藏在米色沙发坐垫下方，画面中主要只能看到露出的条纹尾巴。

![image](../_visuals/b19320e0d07b8350ab6abc9b1dff17767475f9c9d685c95be4cae09e34f41948.png)

图像识别中的视角示意（Viewpoint）：左侧摄像机图标，中央银灰色猫照片以小黑框选取局部区域，右侧放大该区域为密集的像素数值矩阵；下方粗黑弧形箭头表示取景／观察方向变化。右侧矩阵数值在源图中很小，不作猜读。



图像识别中的背景杂乱示例（Clutter）：一只棕色虎斑猫坐在布满枯叶、树枝、树干和少量绿色植物的地面，毛色与背景色相近，目标难以从环境中分辨。

图像识别中的类内差异示例（Intraclass Variation）：五只不同外观的小猫在草地上，包括橘色、银灰色和棕色虎斑猫，具有不同毛色、姿态和面部形态，但都属于 cat 类别。

<!-- page: 5 -->

Last time: Data-Drive Approach, kNN

1-NN classifier
5-NN classifier

train
test

train
test
validation

Justin Johnson
September 11, 2019

Lecture 3 - 5

![image](../_visuals/c1f684361ed9ea725eee4f2a145d516a3303ef918bd1752616cb2b256f1b89fe.png)

1-NN（1-Nearest Neighbor）分类区域示意：五类训练点分别使用蓝、紫、绿、红、橙色点表示，背景对应五种类别色块；不同类别区域之间还有若干不规则白色间隙。边界随训练点分布弯折，说明最近邻的分区结果。



CIFAR-10 样本示例：每一行给出同一类别的多幅小图；十个类别自上至下是 airplane（飞机）、automobile（汽车）、bird（鸟）、cat（猫）、deer（鹿）、dog（狗）、frog（青蛙）、horse（马）、ship（船）、truck（卡车）。

![image](../_visuals/fb95bae33a766b1e8621973ca09a6e8133f1a5daa7194bb4df1e703e2870fd16.png)

5-NN 分类区域示意：以与前图相同的蓝、紫、绿、红、橙色训练点产生五类背景色块。区域边界重新分布，细碎凸起与局部孤立区域依照近邻投票发生变化；绿色中央区域包围有一个橙色孤立小区域。



![image](../_visuals/51a212a0498840c446d606682bcf45255331c6ee525bc3f3019dde07b9d5cab2.png)

kNN 验证结果示意：蓝色样本散点/竖直误差棒主要集中于横轴左侧，均值折线先上升并多次波动，随后随横轴值增大连续下降；右侧两组误差棒更稀疏。源图未显示可辨认的坐标数值或轴标签。



<!-- page: 6 -->

Today: Linear Classifiers

Justin Johnson
September 11, 2019

Lecture 3 - 6

<!-- page: 7 -->

Neural Network

Linear
classifiers

This image is CC0 1.0 public domain

Justin Johnson
September 11, 2019
Lecture 3 - 7



<!-- page: 8 -->

Recall CIFAR10

50,000 training images
each image is 32x32x3

10,000 test images.

Justin Johnson
September 11, 2019

Lecture 3 - 8

CIFAR-10 样本示例：每一行给出同一类别的多幅小图；十个类别自上至下是 airplane（飞机）、automobile（汽车）、bird（鸟）、cat（猫）、deer（鹿）、dog（狗）、frog（青蛙）、horse（马）、ship（船）、truck（卡车）。

<!-- page: 9 -->

Parametric Approach

Image

f(x,W)
10 numbers giving
class scores

Array of 32x32x3 numbers
(3072 numbers total)

W

parameters

or weights

Justin Johnson
September 11, 2019

Lecture 3 - 9

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

<!-- page: 10 -->

Parametric Approach: Linear Classifier

f(x,W) = Wx

Image

f(x,W)
10 numbers giving
class scores

Array of 32x32x3 numbers
(3072 numbers total)

W

parameters

or weights

Justin Johnson
September 11, 2019

Lecture 3 - 10

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

<!-- page: 11 -->

Parametric Approach: Linear Classifier

(3072,)

f(x,W) = Wx

Image

(10,)
(10, 3072)

f(x,W)
10 numbers giving
class scores

Array of 32x32x3 numbers
(3072 numbers total)

W

parameters

or weights

Justin Johnson
September 11, 2019

Lecture 3 - 11

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

<!-- page: 12 -->

Parametric Approach: Linear Classifier

(3072,)

f(x,W) = Wx + b

(10,)

Image

(10,)
(10, 3072)

f(x,W)
10 numbers giving
class scores

Array of 32x32x3 numbers
(3072 numbers total)

W

parameters

or weights

Justin Johnson
September 11, 2019

Lecture 3 - 12

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

<!-- page: 13 -->

Example for 2x2 image, 3 classes (cat/dog/ship)

Stretch pixels into column

f(x,W) = Wx + b

56

56
231

231

24
2

24

Input image

2

(2, 2)

(4,)

Justin Johnson
September 11, 2019

Lecture 3 - 13

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

<!-- page: 14 -->

Example for 2x2 image, 3 classes (cat/dog/ship)

Stretch pixels into column

f(x,W) = Wx + b

56

0.2
-0.5
0.1
2.0

1.1

-96.8

56
231

231

-1.2
+

61.95
=

1.5
1.3
2.1
0.0

3.2

437.9

24
2

24

0
0.25
0.2
-0.3
W

Input image

2

(2, 2)

b
(4,)
(3, 4)

(3,)

(3,)

Justin Johnson
September 11, 2019

Lecture 3 - 14

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

<!-- page: 15 -->

Linear Classifier: Algebraic Viewpoint

Stretch pixels into column

f(x,W) = Wx + b

56

0.2
-0.5
0.1
2.0

1.1

-96.8

56
231

231

-1.2
+

61.95
=

1.5
1.3
2.1
0.0

3.2

437.9

24
2

24

0
0.25
0.2
-0.3
W

Input image

2

(2, 2)

b
(4,)
(3, 4)

(3,)

(3,)

Justin Johnson
September 11, 2019

Lecture 3 - 15

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

<!-- page: 16 -->

Add extra one to data vector;
bias is absorbed into last
column of weight matrix

Linear Classifier: Bias Trick

Stretch pixels into column

56

0.2
-0.5
0.1
2.0

1.1

-96.8

56
231

231

61.95
=

1.5
1.3
2.1
0.0

3.2

437.9

24
2

24

0
0.25
0.2
-0.3
W

-1.2

Input image

2

(2, 2)

(5,)
(3, 5)
(3,)

1

Justin Johnson
September 11, 2019

Lecture 3 - 16

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

<!-- page: 17 -->

Linear Classifier: Predictions are Linear!

f(x, W) = Wx
(ignore bias)

f(cx, W) = W(cx) = c * f(x, W)

Justin Johnson
September 11, 2019

Lecture 3 - 17

<!-- page: 18 -->

Linear Classifier: Predictions are Linear!

f(x, W) = Wx
(ignore bias)

f(cx, W) = W(cx) = c * f(x, W)

Image
0.5 * Image
Scores

0.5 * Scores

-48.4

-96.8

218.9

437.8

31.0

62.0

Justin Johnson
September 11, 2019

Lecture 3 - 18

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

猫图像示例：银灰色虎斑猫头部和上半身，原图文件尺寸为 269×264 像素。

<!-- page: 19 -->

Interpreting a Linear Classifier

Algebraic Viewpoint

f(x,W) = Wx + b

Stretch pixels into column

56

0.2
-0.5
0.1
2.0

1.1

-96.8

56
231

231

-1.2
+

61.95
=

1.5
1.3
2.1
0.0

3.2

437.9

24
2

24

0
0.25
0.2
-0.3
W

Input image

2

(2, 2)

b
(4,)
(3, 4)

(3,)

(3,)

Justin Johnson
September 11, 2019
Lecture 3 - 19

猫图像示例（缩小图）：银灰色虎斑猫的头部及上半身，图像文件尺寸为 144×141 像素。

<!-- page: 20 -->

Interpreting a Linear Classifier

Algebraic Viewpoint

f(x,W) = Wx + b

Stretch pixels into column

0.2
-0.5

1.5
1.3

0
.25

W

56

0.2
-0.5
0.1
2.0

1.1

-96.8

56
231

0.1
2.0

2.1
0.0

0.2
-0.3

231

-1.2
+

61.95
=

1.5
1.3
2.1
0.0

3.2

437.9

24
2

24

0
0.25
0.2
-0.3
W

Input image

2

b

(2, 2)

1.1
3.2
-1.2

b
(4,)
(3, 4)

(3,)

(3,)

-96.8
437.9
61.95

Justin Johnson
September 11, 2019
Lecture 3 - 20

猫图像示例（缩小图）：银灰色虎斑猫的头部及上半身，图像文件尺寸为 144×141 像素。



将猫照片表示为 $2\times2$ 的图像像素示例：
$$
\begin{bmatrix}
56&231\\
24&2
\end{bmatrix}
$$
左上 56、右上 231、左下 24、右下 2。



<!-- page: 21 -->

Interpreting an Linear Classifier

0.2
-0.5

1.5
1.3

0
.25

W

0.1
2.0

2.1
0.0

0.2
-0.3

b

1.1
3.2
-1.2

-96.8
437.9
61.95

Justin Johnson
September 11, 2019
Lecture 3 - 21



猫图片的 $2\times2$ 像素数值示意：
$$
\begin{bmatrix}
56&231\\
24&2
\end{bmatrix}
$$
依次对应左上、右上、左下、右下。



CIFAR-10 样本示例：每一行给出同一类别的多幅小图；十个类别自上至下是 airplane（飞机）、automobile（汽车）、bird（鸟）、cat（猫）、deer（鹿）、dog（狗）、frog（青蛙）、horse（马）、ship（船）、truck（卡车）。

<!-- page: 22 -->

Interpreting an Linear Classifier: Visual Viewpoint

0.2
-0.5

1.5
1.3

0
.25

W

0.1
2.0

2.1
0.0

0.2
-0.3

b

1.1
3.2
-1.2

-96.8
437.9
61.95

Justin Johnson
September 11, 2019
Lecture 3 - 22



猫图片的 $2\times2$ 像素数值示意：
$$
\begin{bmatrix}
56&231\\
24&2
\end{bmatrix}
$$
依次对应左上、右上、左下、右下。



CIFAR-10 样本示例：每一行给出同一类别的多幅小图；十个类别自上至下是 airplane（飞机）、automobile（汽车）、bird（鸟）、cat（猫）、deer（鹿）、dog（狗）、frog（青蛙）、horse（马）、ship（船）、truck（卡车）。

![image](../_visuals/2eb6bfd58a3b923cf40bfc844100e4166e944d3a5e1adde561767b0eaac36046.png)

线性分类器的可视化模板示例：每类一个图像模板，从左至右标签为 plane、car、bird、cat、deer、dog、frog、horse、ship、truck。各模板是模糊的彩色空间图案，用于直观看出单一类别权重模板对多模式数据的概括局限。



<!-- page: 23 -->

Interpreting an Linear Classifier: Visual Viewpoint

Linear classifier has one
“template” per category

0.2
-0.5

1.5
1.3

0
.25

W

0.1
2.0

2.1
0.0

0.2
-0.3

b

1.1
3.2
-1.2

-96.8
437.9
61.95

Justin Johnson
September 11, 2019
Lecture 3 - 23



猫图片的 $2\times2$ 像素数值示意：
$$
\begin{bmatrix}
56&231\\
24&2
\end{bmatrix}
$$
依次对应左上、右上、左下、右下。



![image](../_visuals/2eb6bfd58a3b923cf40bfc844100e4166e944d3a5e1adde561767b0eaac36046.png)

线性分类器的可视化模板示例：每类一个图像模板，从左至右标签为 plane、car、bird、cat、deer、dog、frog、horse、ship、truck。各模板是模糊的彩色空间图案，用于直观看出单一类别权重模板对多模式数据的概括局限。



<!-- page: 24 -->

Interpreting an Linear Classifier: Visual Viewpoint

Linear classifier has one
“template” per category

0.2
-0.5

1.5
1.3

0
.25

W

A single template cannot capture
multiple modes of the data

0.1
2.0

2.1
0.0

0.2
-0.3

b

1.1
3.2
-1.2

e.g. horse template has 2 heads!

-96.8
437.9
61.95

Justin Johnson
September 11, 2019
Lecture 3 - 24



猫图片的 $2\times2$ 像素数值示意：
$$
\begin{bmatrix}
56&231\\
24&2
\end{bmatrix}
$$
依次对应左上、右上、左下、右下。



![image](../_visuals/2eb6bfd58a3b923cf40bfc844100e4166e944d3a5e1adde561767b0eaac36046.png)

线性分类器的可视化模板示例：每类一个图像模板，从左至右标签为 plane、car、bird、cat、deer、dog、frog、horse、ship、truck。各模板是模糊的彩色空间图案，用于直观看出单一类别权重模板对多模式数据的概括局限。



<!-- page: 25 -->

Interpreting a Linear Classifier: Geometric Viewpoint

f(x,W) = Wx + b

Airplane

Score

Deer Score
Classifier

score

Car Score

Array of 32x32x3 numbers
(3072 numbers total)
Value of pixel (15, 8, 0)

Justin Johnson
September 11, 2019

Lecture 3 - 25

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

<!-- page: 26 -->

Interpreting a Linear Classifier: Geometric Viewpoint

Pixel
(11, 11, 0)

f(x,W) = Wx + b

Car score
increases
this way

Pixel
(15, 8, 0)

Array of 32x32x3 numbers
(3072 numbers total)

Car Score
= 0

Justin Johnson
September 11, 2019

Lecture 3 - 26

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

<!-- page: 27 -->

Interpreting a Linear Classifier: Geometric Viewpoint

Car template
on this line

Pixel
(11, 11, 0)

f(x,W) = Wx + b

Car score
increases
this way

Pixel
(15, 8, 0)

Array of 32x32x3 numbers
(3072 numbers total)

Car Score
= 0

Justin Johnson
September 11, 2019

Lecture 3 - 27

car（汽车）类线性分类器的权重模板：紫褐色背景，顶部偏蓝的横向区域和较深的下部区域。

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

<!-- page: 28 -->

Interpreting a Linear Classifier: Geometric Viewpoint

Car template
on this line

Airplane

Pixel
(11, 11, 0)

f(x,W) = Wx + b

Score

Car score
increases
this way

Pixel (15, 8, 0)

Array of 32x32x3 numbers
(3072 numbers total)

Car Score
= 0

Deer
Score

Justin Johnson
September 11, 2019

Lecture 3 - 28

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

plane / airplane（飞机）类线性分类器权重模板：蓝色背景，中央有较暗的横向区域。

deer（鹿）类线性分类器权重模板：绿色背景、中部偏棕深色区域。

car（汽车）类线性分类器的权重模板：紫褐色背景，顶部偏蓝的横向区域和较深的下部区域。

<!-- page: 29 -->

Interpreting a Linear Classifier: Geometric Viewpoint

Car template
on this line

Airplane

Pixel
(11, 11, 0)

Hyperplanes carving up a
high-dimensional space

Score

Car score
increases
this way

Pixel (15, 8, 0)

Car Score
= 0

Deer
Score

Plot created using Wolfram Cloud

Justin Johnson
September 11, 2019

Lecture 3 - 29

deer（鹿）类线性分类器权重模板：绿色背景、中部偏棕深色区域。

plane / airplane（飞机）类线性分类器权重模板：蓝色背景，中央有较暗的横向区域。

![image](../_visuals/17abfe26402617d75b90f4ea4c9a6669842f50dff8be7120318d57c02e6c346c.png)

蓝色、绿色、橙色三张网格平面彼此相交，坐标轴的水平刻度约为 -2 至 2，竖直轴标有 -4、-2、0、2。用于线性分类器的得分曲面示意。



car（汽车）类线性分类器的权重模板：紫褐色背景，顶部偏蓝的横向区域和较深的下部区域。

<!-- page: 30 -->

Hard Cases for a Linear Classifier

Class 1:
First and third quadrants

Class 1:
1 <= L2 norm <= 2

Class 1:
Three modes

Class 2:
Everything else

Class 2:
Everything else

Class 2:
Second and fourth quadrants

Justin Johnson
September 11, 2019

Lecture 3 - 30

<!-- page: 31 -->

Recall: Perceptron couldn’t learn XOR

y

X
Y
F(x,y)

0
0
0

0
1
1

1
0
1

1
1
0
x

Justin Johnson
September 11, 2019

Lecture 3 - 31

Mark I Perceptron（原图设备顶部铭牌）：黑白照片展示感知机硬件机柜，内部布满连接线和电子器件。

<!-- page: 32 -->

Linear Classifier: Three Viewpoints

Algebraic Viewpoint
Visual Viewpoint
Geometric Viewpoint

One template

Hyperplanes
cutting up space

f(x,W) = Wx

per class

Justin Johnson
September 11, 2019

Lecture 3 - 32



**Input image**（猫图）像素矩阵：

$$\begin{bmatrix}56&231\\24&2\end{bmatrix}$$

Stretch pixels into column，得到 $x=\begin{bmatrix}56&231&24&2\end{bmatrix}^{\mathsf T}$。

$$W=\begin{bmatrix}0.2&-0.5&0.1&2.0\\1.5&1.3&2.1&0.0\\0&0.25&0.2&-0.3\end{bmatrix},\qquad b=\begin{bmatrix}1.1\\3.2\\-1.2\end{bmatrix}$$

$$Wx+b=\begin{bmatrix}-96.8\\437.9\\61.95\end{bmatrix}$$

按顺序分别为 Cat score = -96.8，Dog score = 437.9，Ship score = 61.95。



![image](../_visuals/03ad608b3307bc63f8a56414e0874d2780418c7c561e408535be74d1a02b8d6f.png)

五个线性分类器的可视化权重模板，从左到右：plane、car、bird、cat、deer。



![image](../_visuals/4072ffb0386d59d6fa03e6171d1c4ebb6ba2c2a249e6989f43e1474d79f0cbcc.png)

坐标原点标为 0。蓝色边界为 airplane classifier，红色边界为 car classifier，绿色边界为 deer classifier。图中样本小图位于相应特征位置；三类不同的分数平面和类权重模板也在同一图中示出。



![image](../_visuals/609d0df6d7b842e58ccc95d952523c2d97bfe10abd4f1dd0b41729c147804dcc.png)

五个线性分类器的可视化权重模板，从左到右：dog、frog、horse、ship、truck。



<!-- page: 33 -->

f(x,W) = Wx + b

So Far: Defined a linear score function

Given a W, we can
compute class scores
for an image x.

-3.45
-8.87

-0.51

3.42
4.64
2.65
5.1
2.64
5.55
-4.34

6.04
5.31
-4.22
-4.19

0.09
2.9
4.48
8.02
3.78
1.06
-0.36
-0.72

But how can we
actually choose a
good W?

3.58
4.49
-4.37
-2.09
-2.93

-1.5
-4.79

6.14

Cat image by Nikita is licensed under CC-BY 2.0; Car image is CC0 1.0 public domain; Frog image is in the public domain

Justin Johnson
September 11, 2019

Lecture 3 - 33

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

airplane、automobile、bird、cat、deer、dog、frog、horse、ship、truck。

automobile / car 类输入图像示例：一辆红色 Audi 敞篷汽车的正前方照片，可见前格栅和两侧车灯。

frog 类输入图像示例：一只绿色青蛙趴在绿叶上，眼睛为红色，腿侧可见蓝色与黄色纹样，趾端为橙色。

<!-- page: 34 -->

f(x,W) = Wx + b

Choosing a good W

TODO:

1. Use a loss function to
quantify how good a
value of W is

-3.45
-8.87

-0.51

3.42
4.64
2.65
5.1
2.64
5.55
-4.34

6.04
5.31
-4.22
-4.19

0.09
2.9
4.48
8.02
3.78
1.06
-0.36
-0.72

2. Find a W that minimizes
the loss function
(optimization)

3.58
4.49
-4.37
-2.09
-2.93

-1.5
-4.79

6.14

Justin Johnson
September 11, 2019

Lecture 3 - 34

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

frog 类输入图像示例：一只绿色青蛙趴在绿叶上，眼睛为红色，腿侧可见蓝色与黄色纹样，趾端为橙色。

automobile / car 类输入图像示例：一辆红色 Audi 敞篷汽车的正前方照片，可见前格栅和两侧车灯。

airplane、automobile、bird、cat、deer、dog、frog、horse、ship、truck。

<!-- page: 35 -->

Loss Function

A loss function tells how good our
current classifier is

Low loss = good classifier
High loss = bad classifier

(Also called: objective function;
cost function)

Justin Johnson
September 11, 2019

Lecture 3 - 35

<!-- page: 36 -->

Loss Function

A loss function tells how good our
current classifier is

Low loss = good classifier
High loss = bad classifier

(Also called: objective function;
cost function)

Negative loss function sometimes
called reward function, profit
function, utility function, fitness
function, etc

Justin Johnson
September 11, 2019

Lecture 3 - 36

<!-- page: 37 -->

Loss Function

Given a dataset of examples

A loss function tells how good our
current classifier is

Where       is image and

is (integer) label

Low loss = good classifier
High loss = bad classifier

(Also called: objective function;
cost function)

Negative loss function sometimes
called reward function, profit
function, utility function, fitness
function, etc

Justin Johnson
September 11, 2019

Lecture 3 - 37

$\{(x_i,y_i)\}_{i=1}^{N}$

<!-- page: 38 -->

Loss Function

Given a dataset of examples

A loss function tells how good our
current classifier is

Where       is image and

is (integer) label

Low loss = good classifier
High loss = bad classifier

Loss for a single example is

(Also called: objective function;
cost function)

Negative loss function sometimes
called reward function, profit
function, utility function, fitness
function, etc

Justin Johnson
September 11, 2019

Lecture 3 - 38

$\{(x_i,y_i)\}_{i=1}^{N}$

$L_i(f(x_i,W),y_i)$

<!-- page: 39 -->

Loss Function

Given a dataset of examples

A loss function tells how good our
current classifier is

Where       is image and

is (integer) label

Low loss = good classifier
High loss = bad classifier

Loss for a single example is

(Also called: objective function;
cost function)

Loss for the dataset is average of
per-example losses:

Negative loss function sometimes
called reward function, profit
function, utility function, fitness
function, etc

Justin Johnson
September 11, 2019

Lecture 3 - 39

$$L=\frac{1}{N}\sum_i L_i(f(x_i,W),y_i)$$

$\{(x_i,y_i)\}_{i=1}^{N}$

$L_i(f(x_i,W),y_i)$

<!-- page: 40 -->

Multiclass SVM Loss

”The score of the correct class should
be higher than all the other scores”

Loss

Score for
correct class

Justin Johnson
September 11, 2019

Lecture 3 - 40

<!-- page: 41 -->

Multiclass SVM Loss

”The score of the correct class should
be higher than all the other scores”

Loss

Score for
correct class

Highest score
among other classes

Justin Johnson
September 11, 2019

Lecture 3 - 41

<!-- page: 42 -->

Multiclass SVM Loss

”The score of the correct class should
be higher than all the other scores”

Loss

“Hinge Loss”

Score for
correct class

Highest score
among other classes

“Margin”

Justin Johnson
September 11, 2019

Lecture 3 - 42

<!-- page: 43 -->

Multiclass SVM Loss

Given an example
(       is image,
is label)

”The score of the correct class should
be higher than all the other scores”

Let                             be scores

Loss

Then the SVM loss has the form:
“Hinge Loss”

Score for
correct class

Highest score
among other classes

“Margin”

Justin Johnson
September 11, 2019

Lecture 3 - 43

$(x_i,y_i)$

$s=f(x_i,W)$

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

<!-- page: 44 -->

Multiclass SVM Loss

Given an example
(       is image,
is label)

Let                             be scores

Then the SVM loss has the form:

3.2
cat

1.3

2.2

car

5.1

4.9

2.5

frog

-1.7

2.0

-3.1

Justin Johnson
September 11, 2019

Lecture 3 - 44

$s=f(x_i,W)$

automobile / car 类输入图像示例：一辆红色 Audi 敞篷汽车的正前方照片，可见前格栅和两侧车灯。

$(x_i,y_i)$

frog 类输入图像示例：一只绿色青蛙趴在绿叶上，眼睛为红色，腿侧可见蓝色与黄色纹样，趾端为橙色。

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

<!-- page: 45 -->

Multiclass SVM Loss

Given an example
(       is image,
is label)

Let                             be scores

Then the SVM loss has the form:

3.2
cat

1.3

2.2

car

5.1

4.9

2.5

= max(0, 5.1 - 3.2 + 1)

+ max(0, -1.7 - 3.2 + 1)
= max(0, 2.9) + max(0, -3.9)
= 2.9 + 0
= 2.9
Loss
2.9

frog

-1.7

2.0

-3.1

Justin Johnson
September 11, 2019

Lecture 3 - 45

$(x_i,y_i)$

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

$s=f(x_i,W)$

automobile / car 类输入图像示例：一辆红色 Audi 敞篷汽车的正前方照片，可见前格栅和两侧车灯。

frog 类输入图像示例：一只绿色青蛙趴在绿叶上，眼睛为红色，腿侧可见蓝色与黄色纹样，趾端为橙色。

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

<!-- page: 46 -->

Multiclass SVM Loss

Given an example
(       is image,
is label)

Let                             be scores

Then the SVM loss has the form:

3.2
cat

1.3

2.2

car

5.1

4.9

2.5

= max(0, 1.3 - 4.9 + 1)

+max(0, 2.0 - 4.9 + 1)
= max(0, -2.6) + max(0, -1.9)
= 0 + 0
= 0

frog

-1.7

2.0

-3.1

Loss
2.9
0

Justin Johnson
September 11, 2019

Lecture 3 - 46

frog 类输入图像示例：一只绿色青蛙趴在绿叶上，眼睛为红色，腿侧可见蓝色与黄色纹样，趾端为橙色。

$(x_i,y_i)$

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

$s=f(x_i,W)$

automobile / car 类输入图像示例：一辆红色 Audi 敞篷汽车的正前方照片，可见前格栅和两侧车灯。

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

<!-- page: 47 -->

Multiclass SVM Loss

Given an example
(       is image,
is label)

Let                             be scores

Then the SVM loss has the form:

3.2
cat

1.3

2.2

car

5.1

4.9

2.5

= max(0, 2.2 - (-3.1) + 1)

+max(0, 2.5 - (-3.1) + 1)
= max(0, 6.3) + max(0, 6.6)
= 6.3 + 6.6
= 12.9

frog

-1.7

2.0

-3.1

Loss
2.9
0
12.9

Justin Johnson
September 11, 2019

Lecture 3 - 47

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

$s=f(x_i,W)$

frog 类输入图像示例：一只绿色青蛙趴在绿叶上，眼睛为红色，腿侧可见蓝色与黄色纹样，趾端为橙色。

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

automobile / car 类输入图像示例：一辆红色 Audi 敞篷汽车的正前方照片，可见前格栅和两侧车灯。

$(x_i,y_i)$

<!-- page: 48 -->

Multiclass SVM Loss

Given an example
(       is image,
is label)

Let                             be scores

Then the SVM loss has the form:

3.2
cat

1.3

2.2

car

5.1

4.9

2.5

Loss over the dataset is:

frog

-1.7

2.0

-3.1

L = (2.9 + 0.0 + 12.9) / 3

= 5.27

Loss
2.9
0
12.9

Justin Johnson
September 11, 2019

Lecture 3 - 48

frog 类输入图像示例：一只绿色青蛙趴在绿叶上，眼睛为红色，腿侧可见蓝色与黄色纹样，趾端为橙色。

$(x_i,y_i)$

$s=f(x_i,W)$

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

automobile / car 类输入图像示例：一辆红色 Audi 敞篷汽车的正前方照片，可见前格栅和两侧车灯。

<!-- page: 49 -->

Multiclass SVM Loss

Given an example
(       is image,
is label)

Let                             be scores

Then the SVM loss has the form:

3.2
cat

1.3

2.2

car

5.1

4.9

2.5

Q: What happens to the
loss if the scores for the
car image change a bit?

frog

-1.7

2.0

-3.1

Loss
2.9
0
12.9

Justin Johnson
September 11, 2019

Lecture 3 - 49

$s=f(x_i,W)$

automobile / car 类输入图像示例：一辆红色 Audi 敞篷汽车的正前方照片，可见前格栅和两侧车灯。

frog 类输入图像示例：一只绿色青蛙趴在绿叶上，眼睛为红色，腿侧可见蓝色与黄色纹样，趾端为橙色。

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

$(x_i,y_i)$

<!-- page: 50 -->

Multiclass SVM Loss

Given an example
(       is image,
is label)

Let                             be scores

Then the SVM loss has the form:

3.2
cat

1.3

2.2

car

5.1

4.9

2.5

Q2: What are the min
and max possible loss?

frog

-1.7

2.0

-3.1

Loss
2.9
0
12.9

Justin Johnson
September 11, 2019

Lecture 3 - 50

automobile / car 类输入图像示例：一辆红色 Audi 敞篷汽车的正前方照片，可见前格栅和两侧车灯。

$s=f(x_i,W)$

$(x_i,y_i)$

frog 类输入图像示例：一只绿色青蛙趴在绿叶上，眼睛为红色，腿侧可见蓝色与黄色纹样，趾端为橙色。

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

<!-- page: 51 -->

Multiclass SVM Loss

Given an example
(       is image,
is label)

Let                             be scores

Then the SVM loss has the form:

3.2
cat

1.3

2.2

car

5.1

4.9

2.5

Q3: If all the scores
were random, what
loss would we expect?

frog

-1.7

2.0

-3.1

Loss
2.9
0
12.9

Justin Johnson
September 11, 2019

Lecture 3 - 51

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

$(x_i,y_i)$

frog 类输入图像示例：一只绿色青蛙趴在绿叶上，眼睛为红色，腿侧可见蓝色与黄色纹样，趾端为橙色。

$s=f(x_i,W)$

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

automobile / car 类输入图像示例：一辆红色 Audi 敞篷汽车的正前方照片，可见前格栅和两侧车灯。

<!-- page: 52 -->

Multiclass SVM Loss

Given an example
(       is image,
is label)

Let                             be scores

Then the SVM loss has the form:

3.2
cat

1.3

2.2

car

5.1

4.9

2.5

Q4: What would happen
if the sum were over all
classes? (including i = yi)

frog

-1.7

2.0

-3.1

Loss
2.9
0
12.9

Justin Johnson
September 11, 2019

Lecture 3 - 52

frog 类输入图像示例：一只绿色青蛙趴在绿叶上，眼睛为红色，腿侧可见蓝色与黄色纹样，趾端为橙色。

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

automobile / car 类输入图像示例：一辆红色 Audi 敞篷汽车的正前方照片，可见前格栅和两侧车灯。

$(x_i,y_i)$

$s=f(x_i,W)$

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

<!-- page: 53 -->

Multiclass SVM Loss

Given an example
(       is image,
is label)

Let                             be scores

Then the SVM loss has the form:

3.2
cat

1.3

2.2

car

5.1

4.9

2.5

Q5: What if the loss used
a mean instead of a sum?

frog

-1.7

2.0

-3.1

Loss
2.9
0
12.9

Justin Johnson
September 11, 2019

Lecture 3 - 53

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

automobile / car 类输入图像示例：一辆红色 Audi 敞篷汽车的正前方照片，可见前格栅和两侧车灯。

frog 类输入图像示例：一只绿色青蛙趴在绿叶上，眼睛为红色，腿侧可见蓝色与黄色纹样，趾端为橙色。

$s=f(x_i,W)$

$(x_i,y_i)$

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

<!-- page: 54 -->

Multiclass SVM Loss

Given an example
(       is image,
is label)

Let                             be scores

Then the SVM loss has the form:

3.2
cat

1.3

2.2

car

5.1

4.9

2.5

Q6: What if we used
this loss instead?

frog

-1.7

2.0

-3.1

Loss
2.9
0
12.9

Justin Johnson
September 11, 2019

Lecture 3 - 54

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)^2$$

automobile / car 类输入图像示例：一辆红色 Audi 敞篷汽车的正前方照片，可见前格栅和两侧车灯。

frog 类输入图像示例：一只绿色青蛙趴在绿叶上，眼睛为红色，腿侧可见蓝色与黄色纹样，趾端为橙色。

$(x_i,y_i)$

$s=f(x_i,W)$

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

<!-- page: 55 -->

Multiclass SVM Loss

Q: Suppose we found some W with L = 0. Is it unique?

Justin Johnson
September 11, 2019

Lecture 3 - 55

$$L=\frac{1}{N}\sum_{i=1}^{N}\sum_{j\ne y_i}\max(0,f(x_i;W)_j-f(x_i;W)_{y_i}+1)$$

$f(x,W)=Wx$

<!-- page: 56 -->

Multiclass SVM Loss

Q: Suppose we found some W with L = 0. Is it unique?

No! 2W is also has L = 0!

Justin Johnson
September 11, 2019

Lecture 3 - 56

$$L=\frac{1}{N}\sum_{i=1}^{N}\sum_{j\ne y_i}\max(0,f(x_i;W)_j-f(x_i;W)_{y_i}+1)$$

$f(x,W)=Wx$

<!-- page: 57 -->

Multiclass SVM Loss

Original W:
= max(0, 1.3 - 4.9 + 1)

+max(0, 2.0 - 4.9 + 1)
= max(0, -2.6) + max(0, -1.9)
= 0 + 0
= 0

3.2
cat

1.3

2.2

Using 2W instead:
= max(0, 2.6 - 9.8 + 1)

car

5.1

4.9

2.5

+max(0, 4.0 - 9.8 + 1)
= max(0, -6.2) + max(0, -4.8)
= 0 + 0
= 0

frog

-1.7

2.0

-3.1

Loss
2.9
0
12.9

Justin Johnson
September 11, 2019

Lecture 3 - 57

automobile / car 类输入图像示例：一辆红色 Audi 敞篷汽车的正前方照片，可见前格栅和两侧车灯。

frog 类输入图像示例：一只绿色青蛙趴在绿叶上，眼睛为红色，腿侧可见蓝色与黄色纹样，趾端为橙色。

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)^2$$

$f(x,W)=Wx$

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

<!-- page: 58 -->

Multiclass SVM Loss

How should we choose between
W and 2W if they both perform
the same on the training data?

3.2
cat

1.3

2.2

car

5.1

4.9

2.5

frog

-1.7

2.0

-3.1

Loss
2.9
0
12.9

Justin Johnson
September 11, 2019

Lecture 3 - 58

automobile / car 类输入图像示例：一辆红色 Audi 敞篷汽车的正前方照片，可见前格栅和两侧车灯。

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)^2$$

$f(x,W)=Wx$

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

frog 类输入图像示例：一只绿色青蛙趴在绿叶上，眼睛为红色，腿侧可见蓝色与黄色纹样，趾端为橙色。

<!-- page: 59 -->

Regularization: Beyond Training Error

Data loss: Model predictions
should match training data

Justin Johnson
September 11, 2019

Lecture 3 - 59

$$L(W)=\frac{1}{N}\sum_{i=1}^{N}L_i(f(x_i,W),y_i)$$

<!-- page: 60 -->

Regularization: Beyond Training Error

Data loss: Model predictions
should match training data

Regularization: Prevent the model
from doing too well on training data

Justin Johnson
September 11, 2019

Lecture 3 - 60

$$L(W)=\frac{1}{N}\sum_{i=1}^{N}L_i(f(x_i,W),y_i)+\lambda R(W)$$

<!-- page: 61 -->

Regularization: Beyond Training Error

= regularization strength
(hyperparameter)

Data loss: Model predictions
should match training data

Regularization: Prevent the model
from doing too well on training data

Justin Johnson
September 11, 2019

Lecture 3 - 61

$$L(W)=\frac{1}{N}\sum_{i=1}^{N}L_i(f(x_i,W),y_i)+\lambda R(W)$$

<!-- page: 62 -->

Regularization: Beyond Training Error

= regularization strength
(hyperparameter)

Data loss: Model predictions
should match training data

Regularization: Prevent the model
from doing too well on training data

Simple examples
L2 regularization:
L1 regularization:
Elastic net (L1 + L2):

More complex:
Dropout
Batch normalization
Cutout, Mixup, Stochastic depth, etc…

Justin Johnson
September 11, 2019

Lecture 3 - 62

$$R(W)=\sum_k\sum_lW_{k,l}^{2}$$

$$L(W)=\frac{1}{N}\sum_{i=1}^{N}L_i(f(x_i,W),y_i)+\lambda R(W)$$

$$R(W)=\sum_k\sum_l |W_{k,l}|$$

$$R(W)=\sum_k\sum_l \beta W_{k,l}^{2}+|W_{k,l}|$$

<!-- page: 63 -->

Regularization: Beyond Training Error

= regularization strength
(hyperparameter)

Data loss: Model predictions
should match training data

Regularization: Prevent the model
from doing too well on training data

Purpose of Regularization:
-
Express preferences in among models beyond ”minimize training error”
-
Avoid overfitting: Prefer simple models that generalize better
-
Improve optimization by adding curvature

Justin Johnson
September 11, 2019

Lecture 3 - 63

$$L(W)=\frac{1}{N}\sum_{i=1}^{N}L_i(f(x_i,W),y_i)+\lambda R(W)$$

<!-- page: 64 -->

Regularization: Expressing Preferences

L2 Regularization

Justin Johnson
September 11, 2019

Lecture 3 - 64

$$R(W)=\sum_k\sum_lW_{k,l}^{2}$$

$$w_1=[1,0,0,0]$$

$$x=[1,1,1,1]$$

$$w_2=[0.25,0.25,0.25,0.25]$$

$$w_1^T x=w_2^T x=1$$

<!-- page: 65 -->

Regularization: Expressing Preferences

L2 Regularization

L2 regularization likes to
“spread out” the weights

Justin Johnson
September 11, 2019

Lecture 3 - 65

$$w_1=[1,0,0,0]$$

$$w_2=[0.25,0.25,0.25,0.25]$$

$$w_1^T x=w_2^T x=1$$

$$x=[1,1,1,1]$$

$$R(W)=\sum_k\sum_lW_{k,l}^{2}$$

<!-- page: 66 -->

Regularization: Prefer Simpler Models

y

x

Justin Johnson
September 11, 2019

Lecture 3 - 66

<!-- page: 67 -->

Regularization: Prefer Simpler Models

y
f2
f1

x

The model f1 fits the training data perfectly
The model f2 has training error, but is simpler

Justin Johnson
September 11, 2019

Lecture 3 - 67

<!-- page: 68 -->

Regularization: Prefer Simpler Models

f1
f2

y

F1 is not a linear model; could
be polynomial regression, etc

x

Regularization pushes against fitting the data
too well so we don’t fit noise in the data

Justin Johnson
September 11, 2019

Lecture 3 - 68

<!-- page: 69 -->

Regularization: Prefer Simpler Models

f1
f2

Regularization is
important! You should
(usually) use it.

y

F1 is not a linear model; could
be polynomial regression, etc

x

Regularization pushes against fitting the data
too well so we don’t fit noise in the data

Justin Johnson
September 11, 2019

Lecture 3 - 69

<!-- page: 70 -->

Cross-Entropy Loss (Multinomial Logistic Regression)

Want to interpret raw classifier scores as probabilities

3.2
cat

car

5.1

frog

-1.7

Justin Johnson
September 11, 2019

Lecture 3 - 70

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

<!-- page: 71 -->

Cross-Entropy Loss (Multinomial Logistic Regression)

Want to interpret raw classifier scores as probabilities

Softmax
function

3.2
cat

car

5.1

frog

-1.7

Justin Johnson
September 11, 2019

Lecture 3 - 71

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

$$s=f(x_i;W)$$

$$P(Y=k\mid X=x_i)=\frac{e^{s_k}}{\sum_j e^{s_j}}$$

<!-- page: 72 -->

Cross-Entropy Loss (Multinomial Logistic Regression)

Want to interpret raw classifier scores as probabilities

Softmax
function

3.2
cat

car

5.1

frog

-1.7

Unnormalized log-
probabilities / logits

Justin Johnson
September 11, 2019

Lecture 3 - 72

$$P(Y=k\mid X=x_i)=\frac{e^{s_k}}{\sum_j e^{s_j}}$$

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

$$s=f(x_i;W)$$

<!-- page: 73 -->

Cross-Entropy Loss (Multinomial Logistic Regression)

Want to interpret raw classifier scores as probabilities

Softmax
function

Probabilities
must be >= 0

3.2
cat

24.5

exp

car

5.1

164.0

frog

-1.7

0.18

unnormalized

probabilities
Unnormalized log-
probabilities / logits

Justin Johnson
September 11, 2019

Lecture 3 - 73

$$s=f(x_i;W)$$

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

$$P(Y=k\mid X=x_i)=\frac{e^{s_k}}{\sum_j e^{s_j}}$$

<!-- page: 74 -->

Cross-Entropy Loss (Multinomial Logistic Regression)

Want to interpret raw classifier scores as probabilities

Softmax
function

Probabilities
must be >= 0

Probabilities
must sum to 1

3.2
cat

24.5

0.13

exp
normalize

car

5.1

164.0

0.87

frog

-1.7

0.18

0.00

unnormalized

probabilities
probabilities
Unnormalized log-
probabilities / logits

Justin Johnson
September 11, 2019

Lecture 3 - 74

$$s=f(x_i;W)$$

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

$$P(Y=k\mid X=x_i)=\frac{e^{s_k}}{\sum_j e^{s_j}}$$

<!-- page: 75 -->

Cross-Entropy Loss (Multinomial Logistic Regression)

Want to interpret raw classifier scores as probabilities

Softmax
function

Probabilities
must be >= 0

Probabilities
must sum to 1

3.2
cat

24.5

0.13

Li = -log(0.13)

exp
normalize

= 2.04

car

5.1

164.0

0.87

frog

-1.7

0.18

0.00

unnormalized

probabilities
probabilities
Unnormalized log-
probabilities / logits

Justin Johnson
September 11, 2019

Lecture 3 - 75

$$s=f(x_i;W)$$

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

$$P(Y=k\mid X=x_i)=\frac{e^{s_k}}{\sum_j e^{s_j}}$$

$$L_i=-\log P(Y=y_i\mid X=x_i)$$

<!-- page: 76 -->

Cross-Entropy Loss (Multinomial Logistic Regression)

Want to interpret raw classifier scores as probabilities

Softmax
function

Probabilities
must be >= 0

Probabilities
must sum to 1

3.2
cat

24.5

0.13

Li = -log(0.13)

exp
normalize

= 2.04

car

5.1

164.0

0.87

Maximum Likelihood Estimation
Choose weights to maximize the
likelihood of the observed data
(See EECS 445 or EECS 545)
unnormalized

frog

-1.7

0.18

0.00

probabilities
probabilities
Unnormalized log-
probabilities / logits

Justin Johnson
September 11, 2019

Lecture 3 - 76

$$L_i=-\log P(Y=y_i\mid X=x_i)$$

$$P(Y=k\mid X=x_i)=\frac{e^{s_k}}{\sum_j e^{s_j}}$$

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

$$s=f(x_i;W)$$

<!-- page: 77 -->

Cross-Entropy Loss (Multinomial Logistic Regression)

Want to interpret raw classifier scores as probabilities

Softmax
function

Probabilities
must be >= 0

Probabilities
must sum to 1

3.2
cat

24.5

0.13

1.00

Compare

exp
normalize

car

5.1

164.0

0.87

0.00

frog

-1.7

0.18

0.00

0.00
Correct

unnormalized

probabilities
probabilities
Unnormalized log-
probabilities / logits

probs

Justin Johnson
September 11, 2019

Lecture 3 - 77

$$s=f(x_i;W)$$

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

$$P(Y=k\mid X=x_i)=\frac{e^{s_k}}{\sum_j e^{s_j}}$$

$$L_i=-\log P(Y=y_i\mid X=x_i)$$

<!-- page: 78 -->

Cross-Entropy Loss (Multinomial Logistic Regression)

Want to interpret raw classifier scores as probabilities

Softmax
function

Probabilities
must be >= 0

Probabilities
must sum to 1

3.2
cat

24.5

0.13

1.00

Compare

exp
normalize

Kullback–Leibler

car

5.1

164.0

0.87

0.00

divergence

frog

-1.7

0.18

0.00

0.00
Correct

unnormalized

probabilities
probabilities
Unnormalized log-
probabilities / logits

probs

Justin Johnson
September 11, 2019

Lecture 3 - 78

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

$$s=f(x_i;W)$$

$$P(Y=k\mid X=x_i)=\frac{e^{s_k}}{\sum_j e^{s_j}}$$

$$L_i=-\log P(Y=y_i\mid X=x_i)$$

$$\sum_y P(y)\log\frac{P(y)}{Q(y)}$$

$$D_{KL}(P\|Q)=$$

<!-- page: 79 -->

Cross-Entropy Loss (Multinomial Logistic Regression)

Want to interpret raw classifier scores as probabilities

Softmax
function

Probabilities
must be >= 0

Probabilities
must sum to 1

3.2
cat

24.5

0.13

1.00

Compare

exp
normalize

car

5.1

164.0

0.87

0.00

Cross Entropy

frog

-1.7

0.18

0.00

0.00
Correct

unnormalized

probabilities
probabilities
Unnormalized log-
probabilities / logits

probs

Justin Johnson
September 11, 2019

Lecture 3 - 79

$$H(p)+D_{KL}(P\|Q)$$

$$P(Y=k\mid X=x_i)=\frac{e^{s_k}}{\sum_j e^{s_j}}$$

$$s=f(x_i;W)$$

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

$$L_i=-\log P(Y=y_i\mid X=x_i)$$

$$H(P,Q)=$$

<!-- page: 80 -->

Cross-Entropy Loss (Multinomial Logistic Regression)

Want to interpret raw classifier scores as probabilities

Softmax
function

Maximize probability of correct class
Putting it all together:

3.2
cat

car

5.1

frog

-1.7

Justin Johnson
September 11, 2019

Lecture 3 - 80

$$P(Y=k\mid X=x_i)=\frac{e^{s_k}}{\sum_j e^{s_j}}$$

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

$$s=f(x_i;W)$$

$$L_i=-\log P(Y=y_i\mid X=x_i)$$

$$L_i=-\log\left(\frac{e^{s_{y_i}}}{\sum_j e^{s_j}}\right)$$

<!-- page: 81 -->

Cross-Entropy Loss (Multinomial Logistic Regression)

Want to interpret raw classifier scores as probabilities

Softmax
function

Maximize probability of correct class
Putting it all together:

3.2
cat

car

5.1

Q: What is the min /
max possible loss Li?

frog

-1.7

Justin Johnson
September 11, 2019

Lecture 3 - 81

$$P(Y=k\mid X=x_i)=\frac{e^{s_k}}{\sum_j e^{s_j}}$$

$$s=f(x_i;W)$$

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

$$L_i=-\log P(Y=y_i\mid X=x_i)$$

$$L_i=-\log\left(\frac{e^{s_{y_i}}}{\sum_j e^{s_j}}\right)$$

<!-- page: 82 -->

Cross-Entropy Loss (Multinomial Logistic Regression)

Want to interpret raw classifier scores as probabilities

Softmax
function

Maximize probability of correct class
Putting it all together:

3.2
cat

car

5.1

Q: What is the min /
max possible loss Li?
A: Min 0, max +infinity

frog

-1.7

Justin Johnson
September 11, 2019

Lecture 3 - 82

$$s=f(x_i;W)$$

$$L_i=-\log P(Y=y_i\mid X=x_i)$$

$$P(Y=k\mid X=x_i)=\frac{e^{s_k}}{\sum_j e^{s_j}}$$

$$L_i=-\log\left(\frac{e^{s_{y_i}}}{\sum_j e^{s_j}}\right)$$

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

<!-- page: 83 -->

Cross-Entropy Loss (Multinomial Logistic Regression)

Want to interpret raw classifier scores as probabilities

Softmax
function

Maximize probability of correct class
Putting it all together:

3.2
cat

car

5.1

Q: If all scores are
small random values,
what is the loss?

frog

-1.7

Justin Johnson
September 11, 2019

Lecture 3 - 83

$$L_i=-\log P(Y=y_i\mid X=x_i)$$

$$L_i=-\log\left(\frac{e^{s_{y_i}}}{\sum_j e^{s_j}}\right)$$

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

$$s=f(x_i;W)$$

$$P(Y=k\mid X=x_i)=\frac{e^{s_k}}{\sum_j e^{s_j}}$$

<!-- page: 84 -->

Cross-Entropy Loss (Multinomial Logistic Regression)

Want to interpret raw classifier scores as probabilities

Softmax
function

Maximize probability of correct class
Putting it all together:

3.2
cat

car

5.1

Q: If all scores are
small random values,
what is the loss?

A: -log(C)

frog

-1.7

log(10) ≈ 2.3

Justin Johnson
September 11, 2019

Lecture 3 - 84

输入图像示例：银灰色虎斑猫的头部及上半身照片（cat）。

$$s=f(x_i;W)$$

$$L_i=-\log P(Y=y_i\mid X=x_i)$$

$$L_i=-\log\left(\frac{e^{s_{y_i}}}{\sum_j e^{s_j}}\right)$$

$$P(Y=k\mid X=x_i)=\frac{e^{s_k}}{\sum_j e^{s_j}}$$

<!-- page: 85 -->

Cross-Entropy vs SVM Loss

Q: What is cross-entropy loss?

assume scores:
[10, -2, 3]
[10, 9, 9]
[10, -100, -100]
and

What is SVM loss?

A: Cross-entropy loss > 0

SVM loss = 0

Justin Johnson
September 11, 2019

Lecture 3 - 85

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

$$L_i=-\log\left(\frac{e^{s_{y_i}}}{\sum_j e^{s_j}}\right)$$

<!-- page: 86 -->

Cross-Entropy vs SVM Loss

Q: What is cross-entropy loss?

assume scores:
[10, -2, 3]
[10, 9, 9]
[10, -100, -100]
and

What is SVM loss?

A: Cross-entropy loss > 0

SVM loss = 0

Justin Johnson
September 11, 2019

Lecture 3 - 86

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

$$L_i=-\log\left(\frac{e^{s_{y_i}}}{\sum_j e^{s_j}}\right)$$

<!-- page: 87 -->

Cross-Entropy vs SVM Loss

Q: What happens to each loss if I
slightly change the scores of the last
datapoint?

assume scores:
[10, -2, 3]
[10, 9, 9]
[10, -100, -100]
and

A: Cross-entropy loss will change;

SVM loss will stay the same

Justin Johnson
September 11, 2019

Lecture 3 - 87

$$L_i=-\log\left(\frac{e^{s_{y_i}}}{\sum_j e^{s_j}}\right)$$

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

<!-- page: 88 -->

Cross-Entropy vs SVM Loss

Q: What happens to each loss if I
slightly change the scores of the last
datapoint?

assume scores:
[10, -2, 3]
[10, 9, 9]
[10, -100, -100]
and

A: Cross-entropy loss will change;

SVM loss will stay the same

Justin Johnson
September 11, 2019

Lecture 3 - 88

$$L_i=-\log\left(\frac{e^{s_{y_i}}}{\sum_j e^{s_j}}\right)$$

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

<!-- page: 89 -->

Cross-Entropy vs SVM Loss

Q: What happens to each loss if I
double the score of the correct class
from 10 to 20?

assume scores:
[10, -2, 3]
[10, 9, 9]
[10, -100, -100]
and

A: Cross-entropy loss will decrease,

SVM loss still 0

Justin Johnson
September 11, 2019

Lecture 3 - 89

$$L_i=-\log\left(\frac{e^{s_{y_i}}}{\sum_j e^{s_j}}\right)$$

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

<!-- page: 90 -->

Cross-Entropy vs SVM Loss

Q: What happens to each loss if I
double the score of the correct class
from 10 to 20?

assume scores:
[10, -2, 3]
[10, 9, 9]
[10, -100, -100]
and

A: Cross-entropy loss will decrease,

SVM loss still 0

Justin Johnson
September 11, 2019

Lecture 3 - 90

$$L_i=-\log\left(\frac{e^{s_{y_i}}}{\sum_j e^{s_j}}\right)$$

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

<!-- page: 91 -->

Recap: Three ways to think about linear classifiers

Algebraic Viewpoint
Visual Viewpoint
Geometric Viewpoint

One template

Hyperplanes
cutting up space

f(x,W) = Wx

per class

Justin Johnson
September 11, 2019

Lecture 3 - 91

![image](../_visuals/03ad608b3307bc63f8a56414e0874d2780418c7c561e408535be74d1a02b8d6f.png)

五个线性分类器的可视化权重模板，从左到右：plane、car、bird、cat、deer。



![image](../_visuals/609d0df6d7b842e58ccc95d952523c2d97bfe10abd4f1dd0b41729c147804dcc.png)

五个线性分类器的可视化权重模板，从左到右：dog、frog、horse、ship、truck。





**Input image**（猫图）像素矩阵：

$$\begin{bmatrix}56&231\\24&2\end{bmatrix}$$

Stretch pixels into column，得到 $x=\begin{bmatrix}56&231&24&2\end{bmatrix}^{\mathsf T}$。

$$W=\begin{bmatrix}0.2&-0.5&0.1&2.0\\1.5&1.3&2.1&0.0\\0&0.25&0.2&-0.3\end{bmatrix},\qquad b=\begin{bmatrix}1.1\\3.2\\-1.2\end{bmatrix}$$

$$Wx+b=\begin{bmatrix}-96.8\\437.9\\61.95\end{bmatrix}$$

按顺序分别为 Cat score = -96.8，Dog score = 437.9，Ship score = 61.95。



![image](../_visuals/4072ffb0386d59d6fa03e6171d1c4ebb6ba2c2a249e6989f43e1474d79f0cbcc.png)

坐标原点标为 0。蓝色边界为 airplane classifier，红色边界为 car classifier，绿色边界为 deer classifier。图中样本小图位于相应特征位置；三类不同的分数平面和类权重模板也在同一图中示出。



<!-- page: 92 -->

Recap: Loss Functions quantify preferences

-
We have some dataset of (x, y)

-
We have a score function:

-
We have a loss function:

Linear classifier

Softmax

SVM

Full loss

Justin Johnson
September 11, 2019

Lecture 3 - 92

$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$



损失函数流程：
- 权重 $W$ 与训练样本 $x_i$ 共同输入 score function（评分函数）$f(x_i,W)$。
- 评分结果和对应真实标签 $y_i$ 一起产生 data loss（数据损失），送至总损失 $L$。
- 权重 $W$ 另一路计算 regularization loss（正则化损失），也送至 $L$。
- 图中绿色线路为正则损失，红色线路为评分输入，蓝色线路为数据损失与标签输入。



$$L_i=-\log\left(\frac{e^{s_{y_i}}}{\sum_j e^{s_j}}\right)$$

$$L=\frac{1}{N}\sum_{i=1}^{N}L_i+R(W)$$

$$s=f(x;W)=Wx$$

<!-- page: 93 -->

Recap: Loss Functions quantify preferences

Q: How do we find the best W?

-
We have some dataset of (x, y)

-
We have a score function:

-
We have a loss function:

Linear classifier

Softmax

SVM

Full loss

Justin Johnson
September 11, 2019

Lecture 3 - 93

$$L_i=-\log\left(\frac{e^{s_{y_i}}}{\sum_j e^{s_j}}\right)$$

$$s=f(x;W)=Wx$$



损失函数流程：
- 权重 $W$ 与训练样本 $x_i$ 共同输入 score function（评分函数）$f(x_i,W)$。
- 评分结果和对应真实标签 $y_i$ 一起产生 data loss（数据损失），送至总损失 $L$。
- 权重 $W$ 另一路计算 regularization loss（正则化损失），也送至 $L$。
- 图中绿色线路为正则损失，红色线路为评分输入，蓝色线路为数据损失与标签输入。



$$L_i=\sum_{j\ne y_i}\max(0,s_j-s_{y_i}+1)$$

$$L=\frac{1}{N}\sum_{i=1}^{N}L_i+R(W)$$

<!-- page: 94 -->

Next time:
Optimization

Justin Johnson
September 11, 2019

Lecture 3 - 94
