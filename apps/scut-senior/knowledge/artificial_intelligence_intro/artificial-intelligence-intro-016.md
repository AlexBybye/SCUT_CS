---
source_id: artificial-intelligence-intro-016
course_id: artificial_intelligence_intro
title: "第6章 机器学习（0）-框架"
original_file: "学科资料/人工智能导论/神之华工官方PPT，爱来自密歇根大学/第6章 机器学习（0）-框架.pptx"
document_role: note
year: 
locator_type: slide
---

# 第6章 机器学习（0）-框架

<!-- slide: 1 -->

## 机器学习框架

<!-- slide: 2 -->

## Machine Learning ≈ Looking for a Function

- Speech Recognition
- Image Recognition
- Playing Go
- Dialogue System
- “Cat”
- “How are you”
- “5-5”
- “Hello”
![image](../_visuals/ac38b01448a10edcab5e7292f1f57a7c05964333e5aed9dbb585753de86b5142.jpg)

蓝色音频波形图：横轴 0 至 $5\times10^4$，纵轴 −0.5 至 0.5。约 $1.9\times10^4$ 前接近零，随后出现振幅较小的一段信号，约 $3.3\times10^4$ 至 $4.0\times10^4$ 有较强波动，峰值约 ±0.4，之后逐渐衰减。保留原图以表达实际波形与动态包络。


- “Hi”
围棋局面示意：木质棋盘上布置有许多黑白棋子，体现人工智能所面对的围棋博弈问题。
- (what the user said)
- (system response)
图像输入示例：一只橘色猫侧躺，头部倾斜，面对镜头（cat）。
- (next move)

<!-- slide: 3 -->

## Framework

- A set of function
图像输入示例：一只橘色小猫（kitten/cat）坐立在草地边。
- “cat”
- “dog”
图像输入示例：一只白色身体、浅棕耳朵的小狗（dog）在草地上。
图像输入示例：一只橘色小猫（kitten/cat）坐立在草地边。
- “monkey”
- “snake”
图像输入示例：一只白色身体、浅棕耳朵的小狗（dog）在草地上。
- Model
- “cat”
图像输入示例：一只橘色猫侧躺，头部倾斜，面对镜头（cat）。
- Image Recognition:

> 备注：Repeat again

<!-- slide: 4 -->

## Framework



令 $x_c$ 为小猫图像，$x_d$ 为小狗图像。图示两个不同函数对同样输入产生不同输出：

| 输入 | $f_1$ 输出 | $f_2$ 输出 |
|---|---|---|
| $x_c$（小猫） | “cat” | “money” |
| $x_d$（小狗） | “dog” | “snake” |

即 $f_1(x_c)=\text{cat},f_1(x_d)=\text{dog}$；$f_2(x_c)=\text{money},f_2(x_d)=\text{snake}$（原图写 money，照录）。


- A set of function
- “cat”
图像输入示例：一只橘色猫侧躺，头部倾斜，面对镜头（cat）。
- Image Recognition:
- Model
- Training
- Data
- Goodness of function f
- Better!
- “monkey”
图像示例：一只猴子坐在户外，手中拿着展开的报纸，呈现类似阅读的姿态。
图像输入示例：一只橘色小猫（kitten/cat）坐立在草地边。
- “cat”
- “dog”
图像输入示例：一只白色身体、浅棕耳朵的小狗（dog）在草地上。
- function input:
- function output:
- Supervised Learning

> 备注：Repeat again

<!-- slide: 5 -->

## Framework

- A set of function
- “cat”
图像输入示例：一只橘色猫侧躺，头部倾斜，面对镜头（cat）。
- Image Recognition:
- Model
- Training
- Data
- Goodness of function f
- “monkey”
图像示例：一只猴子坐在户外，手中拿着展开的报纸，呈现类似阅读的姿态。
图像输入示例：一只橘色小猫（kitten/cat）坐立在草地边。
- “cat”
- “dog”
图像输入示例：一只白色身体、浅棕耳朵的小狗（dog）在草地上。
- Pick the “Best” Function
- Using
图像输入示例：一只橘色猫侧躺，头部倾斜，面对镜头（cat）。
- “cat”
- Training
- Testing
- Step 1
- Step 2
- Step 3

> 备注：Repeat again

<!-- slide: 6 -->

## Machine Learning is so simple ……



“把大象放入冰箱”三步示意（来源标注 CDC.TENCENT.COM）：
1. 打开冰箱门。
2. 将大象放入冰箱。
3. 关闭冰箱门，大象已在冰箱内。


- 就好像把大象放進冰箱 ……
