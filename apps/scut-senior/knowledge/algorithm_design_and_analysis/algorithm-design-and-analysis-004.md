---
source_id: algorithm-design-and-analysis-004
course_id: algorithm_design_and_analysis
title: 0-introduction
original_file: "学科资料/算法设计与分析/PPT-英文版/0-introduction.pdf"
document_role: note
year: 
locator_type: page
---

# 0-introduction

<!-- page: 1 -->

Design and Analysis ofAlgorithms

Course Introduction

Si  Wu

School of CSE, SCUT

cswusi@scut.edu.cn

TA: 1684350406@qq.com

1

<!-- page: 2 -->

Outline

Part I: About thecourse

Part II: Aboutalgorithms

– What arealgorithms?
– Why are they important tostudy?

2

<!-- page: 3 -->

Part I: About thecourse

3

<!-- page: 4 -->

Course Information

Lecturer:

Prof. Si Wu (吴斯)
E-mail:cswusi@scut.edu.cn

Office: B3-302

TeachingAssistants：

Mr. Wen Xue(薛文)

E-mail:  1684350406@qq.com
Office: B3-535
If you have any questions, please feel free to contact me by email.
Pleaselist your nameand student IDwhenyousendmeanemail….

4

<!-- page: 5 -->

Course Information

Reference

Algorithms Design Techniques and Analysis.
(Saudi Arabia) M. H.Alsuwaiyel.
Publishing House of ElectronicIndustry.

Introduction to Algorithms, 3rded.
T. H. Cormen, C. E. Leiserson, R. L.
Rivest, C. Stein, MIT Press.

5

*Introduction to Algorithms*, Third Edition. Thomas H. Cormen, Charles E. Leiserson, Ronald L. Rivest, Clifford Stein.



国外计算机科学教材系列

**《算法设计技巧与分析》（Algorithms Design Techniques and Analysis）**

[沙特] M. H. Alsuwaiyel 著。

[封面译者、审校者姓名为模糊小字，未能可靠辨认。]

中国工信出版集团 · 电子工业出版社。



<!-- page: 6 -->

Main Topics

• Algorithm Analysis
• Sorting algorithms
• Recurrence
• Divide and Conquer
• Dynamic Programming
• Greedy Algorithms
• Linear Programming
• Network Flow
• Approximation

6

<!-- page: 7 -->

Course Information

Couse Time：64 Teaching hours

Lecture: 3:50pm-5:25pm, Wednesday, Weeks 1-10, A2302

7:00pm-9:25pm, Friday, Weeks 1-9, A2302
Lab: TBD

Final Grade：

Performance + Experiments (30%)

Final  Examination (70%)

7

<!-- page: 8 -->

Lecture

Teaching Session

Tutorial Session：

8



## Asymptotic performance

When n gets large enough, a Θ(n²) algorithm always beats a Θ(n³) algorithm.

- We shouldn’t ignore asymptotically slower algorithms, however.
- Real-world design situations often call for a careful balancing of engineering objectives.
- Asymptotic analysis is a useful tool to help to structure our thinking.

图示：横轴为 n，纵轴为 T(n)，两条性能曲线在 n₀ 处相交，之后渐近复杂度较低的算法更快。





$$
\max z=3x_1+2x_2
$$
约束：$2x_1+x_2\le4$，$2x_1+3x_2\le6$，$x_i\ge0$（$i=1,2$）。

（2）用单纯形法求解 z 的最大值，并且给出 z 最大时各个变量的值。

| | | 1 | 3 | 0 | 0 | | |
|---|---|---:|---:|---:|---:|---:|---:|
| $C_B$ | 基变量 | $x_1$ | $x_2$ | $x_3$ | $x_4$ | RHS | Ratio |
| 0 | $x_3$ | 2 | 1 | 1 | 0 | 4 | 4/2 |
| 0 | $x_4$ | 2 | 3 | 0 | 1 | 6 | 6/2 |
| | 检验数 | 3 | 2 | 0 | 0 | | |

当前基本可行解 (0,0,4,6)，z=0。



<!-- page: 9 -->

Course Information

Online Judge：

– http://www.scut.edu.cn/ACM/

(South China  University of Technology)
– http://acm.zju.edu.cn/onlinejudge/

(Zhejiang  University)
– http://poj.org (Peking University)

9

<!-- page: 10 -->

About the Flavor

It’s more of a math flavor thana programming

one.

You will need to write pseudo-code,and

implement it usingC/C++…

You will design and analyze, think andprove

(rather thancoding)

10

<!-- page: 11 -->

Prerequisites

Officially:

Discrete Mathematics
Programming
Data Structures

Effectively: Basic mathematical maturity

functions, polynomial, exponential;
proof by induction;
basic data structure operations (stack, queue, …);
basic math manipulations…

11

<!-- page: 12 -->

Experiment Policy

Discussions and searchingon the web areallowed in general

But you have to implement the solution by yourself

And you should fully understand your codes.

12

<!-- page: 13 -->

Zero Tolerance for Cheating/Plagiarism

You may get 0 score for this course

Will check your codes by software; scores of both

the code provider and the copier will be 0 once the
cheating/plagiarism behavior isconfirmed

13

<!-- page: 14 -->

Suggestions

In class:

– Try to come on time.
– Try your best to get more involved in theclass.
– Please don’t chitchat.
–Treat experimentsseriously

14

<!-- page: 15 -->

Suggestions

Your suggestions will be highlyappreciated.

– Please send me/TA an e-mail

Any questions about thecourse?

My questions:

– What are yourgoals?
– Whatdoyouliketo learnfrom this course?
– What excite you the most ingeneral?

15

<!-- page: 16 -->

Part II: About algorithms

16

<!-- page: 17 -->

Factors of Programming

• Programming Languages？

18

17

BASIC

示意：用 0、1 和 Enter 键向计算机输入二进制数据。

<!-- page: 18 -->

Algorithms

• Algorithm. (webster.com)

-A well-defined computational procedure that takes some
value, or set of values, as input and produces some value, or
set of values, as output.

-Broadly: a step-step procedure for solving a problem or
accomplishing some end especially by a computer.

Input
Algorithm
Output

-Issues: correctness, efficiency (amount of work done and
space used), storage, simplicity, clarity, optimality, etc.

18

<!-- page: 19 -->

Importance of Algorithms

Problem: sorting 10,000,000integers

– Case 1: Computer A executes one billion instructions per

second(1GHz), an algorithm taking time roughly equal to 2n2 to
sort n integers.
– Case 2: Computer B executes one hundred million instructions

per second(100MHz), an algorithm taking time roughly equal to
50nlogn to sort n integers.


Case 1:

=200000seconds ≈55hours
2×(107)2instructions

109instructions/second


Case 2:

105seconds
108instructions/second
50×107 ×log107 instructions=

19

<!-- page: 20 -->

Importance of Algorithms

20

23



| Run time (nanoseconds) | 1.3 N³ | 10 N² | 47 N log₂N | 48 N |
|---|---:|---:|---:|---:|
| 1000 | 1.3 seconds | 10 msec | 0.4 msec | 0.048 msec |
| 10000 | 22 minutes | 1 second | 6 msec | 0.48 msec |
| 100000 | 15 days | 1.7 minutes | 78 msec | 4.8 msec |
| 1 million | 41 years | 2.8 hours | 0.94 seconds | 48 msec |
| 10 million | 41 millennia | 1.7 weeks | 11 seconds | 0.48 seconds |

| Max problem size solved in | 1.3 N³ | 10 N² | 47 N log₂N | 48 N |
|---|---:|---:|---:|---:|
| one second | 920 | 10000 | 1 million | 21 million |
| one minute | 3600 | 77000 | 49 million | 1.3 billion |
| one hour | 14000 | 600000 | 2.4 trillion | 76 trillion |
| one day | 41000 | 2.9 million | 50 trillion | 1800 trillion |
| N multiplied by 10: time multiplied by | 1000 | 100 | 10+ | 10 |



<!-- page: 21 -->

21



### Information Explosion

- 988 EB (1 EB = 1024 PB) data will be produced in 2010 (IDC), approximately 18 million times of all information in books.
- IT: 850m photos & 8m videos every day (Facebook); 50 PB web pages; 500 PB log (Baidu).
- Public Utilities: health care (medical images – photos); public traffic (surveillance – videos); …



<!-- page: 22 -->

22



### Research Frontier and Hot

**Science — Dealing with Data** (special online collection; 11 February 2011, Vol. 331, www.sciencemag.org).

In this, Science joins with colleagues from Science Signaling, Science Translational Medicine, and Science Careers to provide a broad look at the issues surrounding the increasingly huge influx of research data. This collection of articles highlights both the challenges posed by the data deluge and the opportunities that can be realized if we can better organize and access the data.

**Nature — Big data, but are we ready?** Oswaldo Trelles, Piotr Prins, Marc Snir and Ritsert C. Jansen.



<!-- page: 23 -->

Data!! Data!!Data!!

23



### 4% of All Photos Ever Taken Are On Facebook

- 人类共拍了35000亿张照片。
- 其中1400亿在Facebook上，占据4%。
- Facebook已经成为世界上最大的图像数据库。

**TODAY IN AMAZING STATISTICS**（插图文字：BIG BROTHER / facebook / IS WATCHING YOU）

So this is why people are intensely creeped out by Facebook's facial recognition database.

In a historical overview of consumer photography from the Kodak Brownie to Instagram, the photo-sharing site 1000memories' company blog estimated that humans have taken 3.5 trillion pictures so far -- and Facebook's servers host 140 billion of them. That's 4% of all photos taken ... ever.

Pretty incredible for a social network that's only been around since 2003. But it makes sense when you consider just how central Facebook is to online life, and the sheer volume of photos people take today.

With smartphone adoption growing like gangbusters since the iPhone's introduction in 2007, it's increasingly the norm to have a decent camera in your pocket at all times. And with flash memory prices at an all-time low (remember when you had to watch to make sure you wouldn't fill up the 128-megabyte card on your dedicated digital camera?), trends like taking photos of all one's meals have become convenient, if cringe-inducing.

Sure, Instagram's growth has been impressive, and new photo-sharing mobile apps launch seemingly every week. But as Facebook continues to dominate social networking -- recent estimates put its membership at 750 million, up 50% from the summer of 2010 -- it's hard to imagine any of the startups as more than a speed bump in Facebook's race to control the world's personal data.

As this infographic from 1000memories shows, compared to its nearest rivals in the photo-hoarding universe -- Flickr, Instagram, and the downright puny Library of Congress -- Facebook is the Borg unicomplex, and resistance is futile:

**THE WORLD'S LARGEST PHOTO LIBRARIES**



<!-- page: 24 -->

Various Problems

Human Genome Project

– 100,000 genes，sequences of the 3 billionchemical base

pairs

Internet

– Finding good routes on which the data willtravel
– Searchengine

Electronic commerce

– Public-key cryptography and digital signatures

Manufacturing

– Allocate scarce resources in the most beneficialway

…

24

<!-- page: 25 -->

About the Course

Design andAnalysis

– How can I propose an algorithm for a specific

problem?
– Is the algorithm goodenough?

25

<!-- page: 26 -->

Analysis of Algorithms

• The theoretical study of computer-program performance
and resource usage.

• What’s more important than performance?

- modularity
- correctness
- maintainability
- functionality
- robustness

- user-friendliness

- programmertime
- simplicity
- extensibility

- reliability

26
