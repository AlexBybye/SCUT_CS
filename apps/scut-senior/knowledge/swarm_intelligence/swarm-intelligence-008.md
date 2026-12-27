---
source_id: swarm-intelligence-008
course_id: swarm_intelligence
title: "3 多智能体系统"
original_file: "学科资料/群体智能/PPT/3 多智能体系统.pdf"
document_role: note
year: 
locator_type: page
---

# 3 多智能体系统

<!-- page: 1 -->

群 体 智 能  Crowd Intelligence

第三章 多智能体系统

华南理工大学 计算机科学与工程学院

陈伟能

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。







<!-- page: 2 -->

Outline
一、智能体与多智能体系统

二、多智能体的协同与控制

三、强化学习与多智能体强化学习

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

<!-- page: 3 -->

多智能体系统——概念与起源

随着计算机网络和人工智能技术的发展，常常需要协同多个“智能体”来
求解复杂问题，因而出现了“多智能体系统”（Multi-Agent Systems，MAS）

3

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。





<!-- page: 4 -->

多智能体系统——智能体的概念

Agent可以看做是一个程序或者一个实体，它嵌入在环境中，通过传感器
(sensors)感知环境，通过效应器(effectors)自治地作用于环境并满足设计要求。

Agent与环境的交互：感知环境，通过执行动作作用于环境。

传感器

感知

作用

执行器

4
环境
智能体

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

自然环境示意：山脉、草地、湖泊和植被。

卡通机器人示意。

<!-- page: 5 -->

多智能体系统——智能体的特点

Agent具有独立的局部于自身的知识和知识处理方法，能够根
据其内部状态和感知到的环境信息自主决定和控制自身的状态
和行为。

自主性

Agent能够感知、影响环境。Agent的行为是为了实现自身内在的目标，
在某些情况下，Agent能够采取主动的行为，改变周围的环境，以实
现自身的目标。

反应性

很多Agent同时存在，形成多智能体系统，模拟社会性的群体。Agent
具有和外部环境中其它Agent相互协作的能力，在遇到冲突时能够通
过协商来解决问题。

社会性

进化性
Agent应该能够在交互过程中逐步适应环境，自主学习，自主进化。

5

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

自主性

反应性

社会性

进化性

<!-- page: 6 -->

多智能体系统——智能体的结构

Ø Agent结构接收传感器的输入，然后运行

传感器

Agent程序，并把执行的结果传送到效应

器进行动作。

Ø Agent系统的结构直接影响到系统的性能。

Ø Agent、体系结构和程序之间的关系：

执行器

智能体

            Agent = 体系结构 + 程序

6

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

卡通机器人示意。

<!-- page: 7 -->

多智能体系统——智能体的结构

Ø 反应式agent

 具备对当时处境的实时反应能力的Agent

7

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



Agent 内部：条件-作用规则、作用决策、世界现状、执行器、传感器。环境在 Agent 虚线边界之外。

条件-作用规则 → 作用决策；作用决策 → 世界现状 → 传感器；作用决策 → 执行器 → 环境 → 传感器。



<!-- page: 8 -->

多智能体系统——智能体的结构

Ø 慎思式agent

基于知识的系统，包括环境描述和丰富的智能行为的
逻辑推理能力。

8

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



Agent 内部：目标、知识库、状态、作用决策、规划、信息融合、执行器、传感器；环境在 Agent 虚线边界之外。

目标→作用决策；知识库→规划；状态→信息融合。信息融合→规划→作用决策→执行器→环境→传感器→信息融合。



<!-- page: 9 -->

多智能体系统——智能体的结构

Ø 复合式agent

组合多种相对独立和并行执行的智能形态，其结构包
括感知、动作、反应、建模、规划、通信和决策等模块。

9

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



Agent 内部：通信、决策生成、规划、建模、执行器、反射、感知器；Agent 外部：环境、其他Agent。

- 其他Agent ↔ 通信
- 通信 ↔ 决策生成（协作与协商）
- 决策生成 → 规划
- 建模 → 决策生成（预测）
- 决策生成 → 执行器（请求/应答信息）
- 感知器 → 建模（一般情况）
- 感知器 → 反射（紧急和简单情况）
- 反射 → 执行器（动作）
- 执行器 → 环境 → 感知器



<!-- page: 10 -->

多智能体系统——智能体系统的特点

自主性
多智能体系统中，每个智能体相对来说是独立、自主的。

由于智能体的自主性，多智能体系统可支持分布式的计算与应用，具
有很好的模块性、可扩展性和鲁棒性。

分布式

协调性
多智能体系统是一个协调式的系统，智能体之间相互通讯、相互协调，
并行分布式地求解问题，从而可以高效可扩展地解决复杂难题。

异构性
各个智能体可以是异构的，从而可以协调具有不同特性的智能体来合
作解决复杂问题。

10

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

自主性

分布式

协调性

异构性

<!-- page: 11 -->

多智能体系统——智能体系统的协作模型

BDI模型
BDI架构是一种对智能体的组成表示方法，将智
能体划分为信念、意愿、意图三个部分。

信念

Agent

意愿
Desire

意图
Intention

信念
Belief

完成

智能体的能力、
知识，以及对环
境及自身的认知

智能体的
的行动顺序及

计划
目标

智能体的
特定目标

采用的计划

选择

11

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

信念

Belief

Desire

Intention

<!-- page: 12 -->

多智能体系统——智能体系统的协作模型

事先制定协调各个智能体的规划，并用该规
划来协调和控制智能体。

协作规划模型

规 划

12

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

卡通机器人示意。

<!-- page: 13 -->

多智能体系统——智能体系统的协作模型

智能体通过相互协商来完成协作，从而可解
决任务分配、资源冲突、知识冲突等问题。

协商模型

协商
协商

协商

协商
协商

协商

协商

协商

协商

协商

协商

协商

13

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

卡通机器人示意。

<!-- page: 14 -->

多智能体系统——智能体系统的协作模型

自协调模型
智能体之间并不协商，而通过随环境的变化
而调整行为，以环境为中介完成协调。

14

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

卡通机器人示意。

自然环境示意：山脉、草地、湖泊和植被。

<!-- page: 15 -->

多智能体系统——智能体系统的通信结构

网络结构

联盟结构

黑板结构

黑板
共享存储

智能体组织成一个
网络拓扑结构来通信

智能体基于距离等关系组

智能体均通过共享的
黑板来实现数据共享

织成联盟

（静态、移动）

15

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

卡通机器人示意。

<!-- page: 16 -->

Outline
一、智能体与多智能体系统

二、多智能体的协同与控制

三、强化学习与多智能体强化学习

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

<!-- page: 17 -->

多智能体系统的协调与协作

Ø协调和协作是MAS研究的核心问题之一，是一个系统智能

水平的重要体现。

Ø协调是一组Agent完成集体活动时相互作用的性质。

Ø协作是非对抗的Agent之间保持行为协调的特例。

ØMAS中的协调是指多个Agent为了一致和谐的方式工作而

进行交互的过程，避免Agent之间的死锁或活锁。

l 死锁指多个Agent无法进行各自的下一步动作；

l 活锁指多个Agent不断工作却无任何进展。

17

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

<!-- page: 18 -->

多智能体系统的协调方法

l 将具备其他Agent的知识、能力和环境知识的Agent可

作为主控Agent，对该MAS的目标进行分解，对任务进
行规划，并指示或建议其他Agent执行相关任务。
l 特别适用于环境和任务相对固定、动态行为集可预计和

基于集中规划

需要集中监控的情况。

主控Agent负责对其他Agents进行规划

18

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

卡通机器人示意。

<!-- page: 19 -->

多智能体系统的协调方法

基于集中规划

优势
简单、高效、便于
协调，全局性强

适用性有效，灵活
性低，无法应对动
态不确定场景，易
受攻击

缺点

目前的无人机群表演往往是集中规划的

19

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



优势

缺点

<!-- page: 20 -->

多智能体系统的协调方法

基于协商
智能体间通过协商来实现任务的分配。协商是Agent
间交换信息、讨论和达成共识的方式。

协商
协商

协商

协商
协商

协商

协商

协商

协商

协商

协商

协商

20

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

卡通机器人示意。

<!-- page: 21 -->

多智能体系统的协调方法

基于协商

优势
通用性强、可扩展
性强、鲁棒性强

协商机制较难设计，
需要精心设计以确
保冲突消除；较难
进行全局协作

缺点

工业场景的多智能体系统

21

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

优势

缺点

5G CLOUD / MasterLink 示意：智能化生产线，工厂生产设备、机器与云端网络相连，屏幕展示生产管理数据和状态。

<!-- page: 22 -->

多智能体系统的协调方法

•
分成有通信协调和无通信协调两类。
•
无通信协调是在没有通信的情况下，Agent根据对方
及自身效益模型，按照对策论选择适当行为，Agent
至多也只能达到协调的平衡解。（非合作博弈）
•
在有通信协调中则可得到协作解。（合作博弈）

基于博弈

Agent
Agent
博弈
（对策论）

22

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

卡通机器人示意。

<!-- page: 23 -->

多智能体系统的协调方法

基于博弈

通用性强，功能强
大，可实现智能体
自主智能决策

优势

智能体能力要求较高，
在多Agents、异构、
非合作等场景下的对
策论设计比较复杂

缺点

AlphaGO围棋Agent

23

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

优势

缺点

AlphaGo：机器人与人类棋手面对面进行围棋对弈的示意插画。

<!-- page: 24 -->

多智能体系统的协调方法

•
以每个Agent必须遵循的社会规则、过滤策略、标准
和惯例为基础的协调方法。
•
这些规则对于Agent的行为加以限制，过滤某些有冲
突的意图和行为，保证其他Agent必须的行为方式。

基于社会规划

社会、环境中事先制定的社会规则

24

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

卡通机器人示意。

自然环境示意：山脉、草地、湖泊和植被。

<!-- page: 25 -->

多智能体系统的协调方法

基于社会规则

优势
简单、能有效避免
冲突

一般只用于冲突消
除，较难获取社会
层面的全局最优

缺点

交通规则

25

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

优势

缺点

道路交通信号照片：独立左转红灯、直行绿灯、右转绿灯；倒计时37，蓝色标志“待转区”；远处限速40。

<!-- page: 26 -->

多智能体系统的协作类型

完全协作型
系统中的智能体围绕一个共同的全局目标全力以赴地协
作，各个智能体没有自己的局部目标。

协作型
系统中的智能体具有一个共同的全局目标，同时各个智
能体还有与全局目标一致的局部目标。

自私型
一般不存在全局目标，各智能体都围绕自身的目标来工
作，仅在智能体间存在冲突时进行协调和协作。

完全自私型
不存在全局目标，各智能体都围绕自身的目标来工作，
而且不考虑任何协作行为。

协作与自私共存
系统中既存在共同的全局目标，某些智能体也可能还具
有与全局目标无直接联系的局部目标。

26

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

<!-- page: 27 -->

举例：目标冲突的分布式共识进化优化

分布式共识优化

多智能体系统中，节点通信协作，优化全局目标并达成共识。

目标1: 最小化全局目标

特征1: 每个节点有
一个局部目标

%

min
! 𝐹𝑥= '

𝑓" (𝑥)

"#$

目标2: 系统达成共识

%

特征2: 节点只与邻
近节点通信

𝑙𝑖𝑚&→(𝑥" = 1

𝑛'

𝑥)

)#$

27

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



无向网络图：节点1至7分别标注 $(f_1,x),(f_2,x),(f_3,x),(f_4,x),(f_5,x),(f_6,x),(f_7,x)$。

边集合：1–2，1–5，1–7，2–3，2–5，2–7，3–4，4–5，4–6，5–6，6–7。



<!-- page: 28 -->

举例：目标冲突的分布式共识进化优化

分布式共识优化的应用

无线传感器网络协同定位
智能电网潮流计算

多智能体系统
传感器组成的通信网络
发电站、配电站等构成网络

节点局部信息
范围有限的探测数据
区域内的电力数据

局部目标
自身估计误差
自身电力成本

全局目标
最小化传感器误差累和
最小化电网电力成本累和

系统共识
保证传感器对目标的定义相同
保证电网输电不冲突

挑
战

1.
优化目标黑箱：涉及仿真评估、超参数评估、双层优化时，梯度不可算
2.
目标函数非凸：现实应用建模复杂，简化模型难以表达

28

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

<!-- page: 29 -->

经典的多智能体分布式优化算法

Ø经典的分布式优化算法是分布式梯度下降算法，该算法包括⼀致

性算法和(次)梯度下降⽅法两个部分。⼀致性部分确保所有智能
体达到状态⼀致，次梯度部分确保⼀致的状态是全局最优解。

步⻓
⽹络连接权重

次梯度下降
简化形式

⼀致性

Agent i 的次梯度

Agent i 在k+1步的结果
Agent j 在k步的结果

每个智能体随机
生成一个初始解
分别计算梯度
求解次梯度
更新解

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

$$x_{(i)}^{k+1}=\sum_{j=1}^n w_{ij}x_{(j)}^k-\alpha_k\nabla f_i(x_{(i)}^k)$$

<!-- page: 30 -->

梯度与次梯度

Ø 梯度下降

•
要求光滑（可导），可计算梯度

•
步⻓的选择

——固定步⻓

——可变步⻓
步⻓太⼩，收敛慢
步⻓太⼤，错过最优点

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

$$x_{k+1}=x_k-t_k\nabla f(x_k),\quad k=0,1,\ldots$$



1. $f$ convex 且可导，$\operatorname{dom}f=\mathbb{R}^n$
2. $\nabla f$ 关于2范数 L-Lipschitz continuous
3. 最优解有限且可取



蓝色曲线 $f(y)$ 在蓝点 $(x,f(x))$ 处与倾斜红色虚线相切；另有红色上凸开口向上的抛物线状近似曲线，在该点附近与蓝线重合，远离时高于蓝线。

两幅双谷目标函数示意。左图从左上开始，多个红色迭代点逐渐下降到第一个蓝色谷底（局部/图示较深最小点）；右图从左坡红点跨越中间谷峰，沿黑箭头跳到第二谷右侧红点，错过第一谷的蓝色最小点。说明下降步长不适当可能越过较优谷底。

<!-- page: 31 -->

梯度与次梯度

Ø 次梯度下降

如果优化函数本身存在不可导的点，就没有办法计算梯度了，这个时候就需要引
入次梯度(Subgradient)。

次梯度g实际上也是下水平集的一个支撑超平面

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

$$\partial f(x)=\{g\mid f(y)\ge f(x)+g^T(y-x),\ \forall y\in\operatorname{dom}f\}$$

蓝色凸函数曲线，点 $(x,f(x))$ 处红色直线与曲线相切，红箭头垂直于切线指向右下，标记法向量 $\begin{bmatrix}\nabla f(x)\\-1\end{bmatrix}$。

蓝色凸函数 $f(y)$ 在 $x_1$ 有折角，在 $x_2$ 光滑。过 $x_1$ 的两条红色支撑直线为 $f(x_1)+g_1^T(y-x_1)$ 和 $f(x_1)+g_2^T(y-x_1)$，斜率不同而均不高于函数；在 $x_2$ 红色切线为 $f(x_2)+g_3^T(y-x_2)$。



对于任意的下水平集 $\{y\mid f(y)\le f(x)\}$，都有
$$f(y)\le f(x)\Longrightarrow g^T(y-x)\le0$$





次梯度下降的一般形式为
$$x^{(k)}=x^{(k-1)}-t_kg^{(k-1)},\quad k=1,2,\ldots\quad g\in\partial f(x^{(k-1)})$$



<!-- page: 32 -->

经典的多智能体分布式优化算法

Ø EXTRA算法（Shi et al., 2015, EXTRA: An Exact First-Order Algorithm for

Decentralized Consensus Optimization, SIMA Journal on Optimization,

https://epubs.siam.org/doi/abs/10.1137/14096668X）
Ø 分布式次梯度下降算法固定步⻓⽆法保证最优，可变步⻓则收敛

较慢，EXTRA可以在固定步⻓下精确收敛到最优

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



EXTRA的迭代过程为：
$$\begin{aligned}
\mathbf{x}^{k+2}&=W\mathbf{x}^{k+1}-\alpha\nabla\mathbf{f}(\mathbf{x}^{k+1}),\\
\mathbf{x}^{k+1}&=\widetilde W\mathbf{x}^{k}-\alpha\nabla\mathbf{f}(\mathbf{x}^{k}),
\end{aligned}\tag{4}$$
其中 $\widetilde W=\frac{I+W}{2}$





ALGORITHM 1. EXTRA.
Choose $\alpha>0$ and mixing matrices $W\in\mathbb{R}^{n\times n}$ and $\widetilde W\in\mathbb{R}^{n\times n}$;
Pick any $\mathbf{x}^0\in\mathbb{R}^{n\times p}$;
1. $\mathbf{x}^1\leftarrow W\mathbf{x}^0-\alpha\nabla\mathbf{f}(\mathbf{x}^0)$;
2. **for** $k=0,1,\ldots$ **do**
   $$\mathbf{x}^{k+2}\leftarrow(I+W)\mathbf{x}^{k+1}-\widetilde W\mathbf{x}^k-\alpha[\nabla\mathbf{f}(\mathbf{x}^{k+1})-\nabla\mathbf{f}(\mathbf{x}^k)];$$
   **end for**



$$\mathbf{x}^{k+2}-\mathbf{x}^{k+1}=W\mathbf{x}^{k+1}-\widetilde W\mathbf{x}^{k}-\alpha\nabla\mathbf{f}(\mathbf{x}^{k+1})+\alpha\nabla\mathbf{f}(\mathbf{x}^{k})$$

<!-- page: 33 -->

基于内外部学习的多智能体粒子群优化

多智能体系统下新型学习机制
现有理论

外部
学习

提供复杂黑箱优化能力

粒子群优化算法

常用于解决
黑箱非凸问题

将粒子群学习机制
应用于多智能体系统

内部
学习

提供理论支撑与保障

多智能体共识理论

常用于解决
分布式凸优化问题

v! = 𝑟"𝑣! + 𝑟# 𝑥$ −𝑥! + 𝜙𝑟%(𝑥& −𝑥!)
内部学习：

基于共识理论设计

粒子群学习系数

𝜔+,((𝑥( −𝑥+)
外部学习：

v! = 𝜑𝑟'𝑣! + 5

(∈*!

将现有理论优势互补，提出多智能体系统下新型粒子群学习机制

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

四个智能体 Agent 1: $f_1$、Agent 2: $f_2$、Agent 3: $f_3$、Agent 4: $f_4$。每个Agent $i$ 含个体 $p_{i,1},p_{i,2},p_{i,3},\ldots,p_{i,m}$ 纵向排列。红色竖直双向虚线标 Internal Learning，代表同一Agent内学习；黑色横向和斜向双箭头标 External Learning，代表Agent间相同个体编号的连接。图中Agent连接环为1↔2↔3↔4↔1，各个体编号1、2、3、…、m在相邻Agent间对应连接；不同个体编号的横向学习层分别用不同浅色带突出。

<!-- page: 34 -->

基于内外部学习的多智能体粒子群优化

1 将多智能体粒子群演化建模为动力学系统

2 分析动力学系统的收敛性
    当状态转移矩阵的特征值<1，代表系统收敛

3 分析收敛条件下系统的共识性

分析得出，粒子群速度V将趋近于0，
位置X将趋于共识

34
在两种基本情形下，算法的系统共识得到理论保证

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



## IV. PROOF OF CONSENSUS
In this section, we give a theoretical analysis of the system consensus of MASOIE. In distributed optimization, it is important and necessary for a multi-agent system to reach a consensus about solutions. Therefore, a population-based distributed optimization algorithm not only requires the population of each agent converges (that is, $x^*_{i,a}=x^*_{i,b}\ \forall 1\le a,b\le\|\mathcal{P}\|$), but also requires all agents have a same solution finally (that is, $x^*_{i,a}=x^*_{j,a}\ \forall1\le i,j\le n$). In the following analysis, we discuss the deterministic implementation of MASOIE, where $r_1,r_2,r_3$ and $r_4$ is set to their expected value $\frac12$. Besides, $\phi$ and $\varphi$ are set to 1.

1) Theorem 1: Given a connected graph $G=<V,E>$ and a stochastic matrix $W$, where $W_{i,j}>0$ if $(i,j)\in E$ or $i=j$. When internal learning is performed once per iteration in the deterministic implementation of MASOIE, the distributed system can finally reach a consensus on the solution.





$$V_i(t+1)=\frac12 WV_i(t)+\frac12(W-I)(M_i(t)+N_i(t))$$
$$X_i(t+1)=\frac12(W+I)V_i(t)+\frac12 W(M_i(t)+N_i(t))$$





Because $x_1^Tx_1+x_2^Tx_2=1$, let $\cos\theta=\|x_1\|$ and $\sin\theta=\|x_2\|$, then we have:
$$\begin{aligned}
\lambda\le\frac14\big[&\sqrt{-8\sin^2\theta\cos^2\theta\cos^2\alpha+(-2+6\sin^2\theta)\cos\theta\sin\theta\cos\alpha+1+3\sin^2\theta}\\
&+\cos^2\theta+4\cos\theta\sin\theta\cos\alpha\big]
\end{aligned}\tag{S9}$$
where $\theta\in[0,\frac{\pi}{2}]$.
The right-side of the inequality is a function of two variables $\theta$ and $\alpha$. It reaches maximum when $\alpha=0$ and $\theta\approx0.9757$. The maximum value is about 0.9231. Thus, $\lambda<1$.



<!-- page: 35 -->

基于内外部学习的多智能体粒子群优化

实验结果

Ø 在80%的基准函数上优于现有分布式优化算法

Ø 在20、40、60节点网络上比现有算法取得了更稳定的共识效果

Ø 在无线传感器协同定位问题验证了算法的应用效果

适
应
值

共
识
性

Tai-You Chen, Wei-Neng Chen（通讯作者), et al., “Multi-Agent Swarm Optimization With Adaptive Internal
and External Learning for Complex Consensus-Based Distributed Optimization”, IEEE Transactions on
Evolutionary Computation, 2024.

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



|Function|Statistic|MASOIE|GFPDO|RGF|DPSO|DA-PSO|
|---|---|---|---|---|---|---|
|F1|mean|**6.23E+04**|2.44E+06|4.58E+08|1.42E+07|1.10E+07|
|F1|median|6.12E+04|2.34E+06|4.50E+08|1.40E+07|9.52E+06|
|F1|std|7.78E+03|6.97E+05|1.96E+07|4.55E+06|4.39E+06|
|F1|p-value|-|7.08e-10#|7.08e-10#|7.08e-10#|7.08e-10#|
|F2|mean|**6.49E+04**|1.57E+07|1.45E+08|1.02E+08|7.02E+07|
|F2|median|6.18E+04|1.46E+07|1.45E+08|1.04E+08|6.94E+07|
|F2|std|8.48E+03|7.22E+06|0.00E+00|2.53E+07|8.22E+06|
|F2|p-value|-|7.08e-10#|4.86e-11#|7.08e-10#|7.08e-10#|
|F3|mean|**9.70E+03**|2.60E+09|3.57E+07|4.53E+04|4.02E+08|
|F3|median|9.58E+03|2.53E+09|3.54E+07|4.53E+04|4.06E+08|
|F3|std|2.36E+03|2.23E+08|7.68E+05|3.64E+02|7.01E+07|
|F3|p-value|-|7.08e-10#|6.83e-10#|7.08e-10#|7.08e-10#|
|F4|mean|2.42E+01|**1.56E+01**|2.80E+01|2.93E+02|3.46E+01|
|F4|median|2.41E+01|1.56E+01|2.79E+01|2.93E+02|3.52E+01|
|F4|std|1.06E+00|3.50E-01|1.88E+00|0.00E+00|3.15E+00|
|F4|p-value|-|7.08e-10*|8.20e-09#|4.86e-11#|7.08e-10#|
|F5|mean|**1.98E+07**|5.39E+08|1.81E+09|3.56E+10|6.52E+08|
|F5|median|1.97E+07|5.32E+08|1.81E+09|8.52E+09|6.73E+08|
|F5|std|1.56E+06|3.78E+07|9.19E+06|6.64E+10|1.07E+08|
|F5|p-value|-|7.08e-10#|7.08e-10#|7.08e-10#|7.08e-10#|
|F6|mean|**2.09E+06**|2.77E+09|2.98E+09|9.19E+10|1.82E+09|
|F6|median|1.99E+06|2.84E+09|2.99E+09|7.88E+10|1.80E+09|
|F6|std|6.27E+05|2.17E+08|2.71E+07|5.54E+10|3.18E+08|
|F6|p-value|-|7.08e-10#|7.08e-10#|7.08e-10#|7.08e-10#|
|F7|mean|**1.83E+05**|2.31E+09|2.82E+09|1.83E+11|2.05E+09|
|F7|median|1.94E+05|2.32E+09|2.82E+09|1.55E+11|1.89E+09|
|F7|std|7.53E+04|1.75E+08|0.00E+00|6.54E+10|4.62E+08|
|F7|p-value|-|7.08e-10#|4.86e-11#|7.08e-10#|7.08e-10#|
|F8|mean|4.50E+07|4.41E+08|1.52E+09|**4.16E+06**|1.51E+09|
|F8|median|4.49E+07|4.42E+08|1.54E+09|3.92E+06|1.42E+09|
|F8|std|3.84E+06|2.09E+07|2.55E+08|1.32E+06|5.19E+08|
|F8|p-value|-|7.08e-10#|7.08e-10#|7.08e-10*|7.08e-10#|
|F9|mean|**2.02E+05**|3.64E+07|4.46E+07|5.39E+07|3.31E+08|
|F9|median|2.00E+05|3.50E+07|2.71E+07|5.15E+07|1.93E+08|
|F9|std|1.93E+04|1.20E+07|5.71E+07|1.15E+07|3.70E+08|
|F9|p-value|-|7.08e-10#|7.08e-10#|7.08e-10#|7.08e-10#|
|F10|mean|1.02E+07|2.30E+09|2.46E+09|**2.27E+04**|5.52E+09|
|F10|median|9.27E+06|2.30E+09|2.42E+09|2.27E+04|5.26E+09|
|F10|std|3.02E+06|9.69E+07|5.15E+08|1.25E+02|9.95E+08|
|F10|p-value|-|7.08e-10#|7.08e-10#|7.08e-10*|7.08e-10#|
|F11|mean|**7.14E+05**|9.28E+12|4.85E+07|6.66E+07|1.30E+08|
|F11|median|7.06E+05|9.20E+12|4.85E+07|6.50E+07|1.23E+08|
|F11|std|3.01E+04|1.31E+12|0.00E+00|1.80E+07|4.83E+07|
|F11|p-value|-|1.42e-09#|9.73e-11#|1.42e-09#|1.42e-09#|
|F12|mean|**2.00E+04**|4.89E+11|5.05E+08|3.08E+04|3.39E+09|
|F12|median|1.98E+04|4.89E+11|5.05E+08|3.05E+04|3.49E+09|
|F12|std|3.25E+03|1.24E+10|2.92E+06|3.08E+02|8.85E+08|
|F12|p-value|-|1.42e-09#|8.34e-10#|1.41e-09#|1.42e-09#|
|F13|mean|**2.36E+04**|8.67E+04|1.98E+05|8.25E+05|1.90E+07|
|F13|median|2.48E+04|8.60E+04|1.96E+05|8.03E+05|1.85E+07|
|F13|std|4.49E+03|1.17E+04|2.37E+04|7.65E+04|2.25E+06|
|F13|p-value|-|1.42e-09#|1.42e-09#|1.42e-09#|1.42e-09#|
|F14|mean|**3.69E+04**|8.54E+07|1.45E+08|3.98E+04|6.69E+06|
|F14|median|3.69E+04|8.42E+07|1.43E+08|4.00E+04|6.45E+06|
|F14|std|2.93E+03|6.34E+06|8.47E+06|7.01E+02|1.34E+06|
|F14|p-value|-|1.42e-09#|1.42e-09#|3.88e-06#|1.42e-09#|
|F15|mean|**4.21E+04**|1.98E+05|6.16E+05|2.29E+05|2.01E+05|
|F15|median|4.15E+04|1.97E+05|6.06E+05|2.31E+05|1.98E+05|
|F15|std|3.87E+03|4.18E+03|6.99E+04|2.70E+04|1.49E+04|
|F15|p-value|-|1.42e-09#|1.42e-09#|1.42e-09#|1.42e-09#|



![image](../_visuals/751fa8544fcd24ac45b7fa47ce54ec6724d580ff8b8960af948f47035c64d2eb.jpg)

横轴 Evaluations Numbers，0–800000；纵轴 disagreement，对数刻度约 $10^1,10^{-2},10^{-5},10^{-8},10^{-11},10^{-14}$。图例 ring（红）、grid（蓝）、smallworld（绿）、rand（紫）。grid约260000次评估降至10^-13；ring和rand约400000次，smallworld约780000次达到相近量级。各曲线带浅色波动区域。



<!-- page: 36 -->

基于目标激励的多智能体协同进化算法

算法思想
挑战

节点目标函数冲突，
且只能访问自身目标函数

𝑓! + h
𝑓" + h

协同

𝑓"

𝑓%

𝑓# + h
𝑓$ + h
𝑓% + h
冲突

加入
目标激励

𝑓#
𝑓$

激励目标  =   原局部目标  + 激励项（惩罚函数）

𝑓!

*∈+!,#
(𝑡',* 𝑥* −𝑥&,-./

*
)

ℎ& 𝑥= 𝑓& 𝑥+ 𝜔5

5

'∈)!

设计激励目标引导节点协同优化

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

<!-- page: 37 -->

基于目标激励的多智能体协同进化算法

1 算法框架

𝑓! + h
𝑓! + h

激励目标引导
适应性调整激励目标

候选解

多智能体通信与协商

评估->竞争->共享
开始
局部优化
粒子群优化、遗传算法、差分进化
结束

共识解

2 冲突检测

∆𝑓$
−150 < 0

∆!,#! 𝑓$
𝑥= 𝑓$ 𝑥%, … , 𝑥& + 𝜎, … , 𝑥' −𝑓$ 𝑥%, … , 𝑥&, … , 𝑥'

∆𝑓$
−100 < 0

1. 不同维度的冲突程度不同
2. 不同优化阶段冲突程度不同

∆𝑓%
−100 > 0
∆𝑓%
−150 < 0

适应性调整：只在节点冲突时进行目标激励

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

三条凸曲线：f1 蓝实线、f2 橙实线、F=f1+f2 黄虚线。横轴可见 -150、-100、0。在 -150 和 -100 处分别画蓝虚线竖线；f1两个蓝点均位于下降段，箭头指向右下；f2在 -150 处红点右下箭头，在 -100 处红点邻近自身谷底且向左箭头；总函数F谷底位置在 -100 右侧。表示不同局部函数的梯度方向及联合目标的最小点并不相同。

<!-- page: 38 -->

基于目标激励的多智能体协同进化算法

实验结果

Ø 在所有基准函数上优于/等于现有分布式优化算法

Ø 相比于现有主从优化模型有着更低的计算损耗，且优势随着通信/评估比的增加而增加

Ø 在分布式电力分配问题上验证了算法的应用效果

Tai-You Chen, Wei-Neng Chen（通讯作者), et al., “A Multi-Agent Co-evolutionary Algorithm with Penalty-Based
Objective for Network-Based Distributed Optimization”, IEEE Transactions on Systems, Man and Cybernetics:
Systems, 2024.

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



## Embedded EC: LLSO
|Function|Statistic|MACPO|MACPO-NC|MAC-CC|MAC-FEA|DPSO|GFPDO|
|---|---|---|---|---|---|---|---|
|F1|mean|**1.75E+08**|2.14E+08|4.41E+08|1.16E+09|2.90E+11|8.46E+08|
|F1|median|1.77E+08|2.05E+08|4.01E+08|1.02E+09|2.90E+11|8.29E+08|
|F1|std|1.62E+07|3.62E+07|1.74E+08|3.10E+08|1.55E+09|8.46E+07|
|F1|p-value|-|5.66e-03#|1.24e-05#|2.73e-06#|5.46e-06#|5.46e-06#|
|F2|mean|**7.65E+05**|9.00E+05|1.25E+07|8.07E+07|1.27E+14|9.43E+06|
|F2|median|7.64E+05|9.01E+05|1.65E+06|3.88E+07|1.23E+14|9.26E+06|
|F2|std|6.64E+04|4.72E+04|1.68E+07|1.15E+08|1.60E+13|4.13E+06|
|F2|p-value|-|3.84e-04#|2.73e-06#|2.73e-06#|5.46e-06#|5.46e-06#|
|F3|mean|**2.13E+10**|2.31E+10|7.11E+10|1.18E+11|3.07E+12|5.86E+10|
|F3|median|2.13E+10|2.26E+10|7.21E+10|1.14E+11|3.07E+12|5.83E+10|
|F3|std|8.53E+08|1.52E+09|4.29E+09|1.36E+10|9.34E+08|4.22E+09|
|F3|p-value|-|2.29e-03#|2.73e-06#|2.73e-06#|5.37e-06#|5.46e-06#|
|F4|mean|**2.70E+07**|4.01E+07|8.91E+07|8.43E+09|1.89E+14|4.53E+08|
|F4|median|2.54E+07|3.62E+07|8.78E+07|2.93E+09|1.89E+14|4.67E+08|
|F4|std|5.78E+06|1.34E+07|2.58E+07|1.94E+10|4.10E+10|6.74E+07|
|F4|p-value|-|7.01e-03#|2.73e-06#|2.73e-06#|5.43e-06#|5.46e-06#|
|F5|mean|6.58E+08|**5.42E+08**|2.17E+09|1.02E+10|1.76E+12|2.11E+10|
|F5|median|5.34E+08|4.86E+08|1.99E+09|9.83E+09|1.77E+12|2.05E+10|
|F5|std|3.20E+08|2.15E+08|7.41E+08|1.90E+09|2.67E+10|2.24E+09|
|F5|p-value|-|2.40E-01|3.86e-06#|2.73e-06#|5.46e-06#|5.46e-06#|
|F6|mean|2.39E+08|**2.12E+08**|5.91E+09|7.82E+09|4.86E+15|4.00E+10|
|F6|median|2.17E+08|2.04E+08|4.17E+09|5.42E+09|4.86E+15|3.93E+10|
|F6|std|7.20E+07|4.75E+07|4.21E+09|7.01E+09|5.60E+10|4.31E+09|
|F6|p-value|-|1.90E-01|2.73e-06#|2.73e-06#|5.39e-06#|5.46e-06#|
|w/t/l||-|4/2/0|6/0/0|6/0/0|6/0/0|6/0/0|

## Embedded EC: CSO
|Function|Statistic|MACPO|MACPO-NC|MAC-CC|MAC-FEA|DPSO|GFPDO|
|---|---|---|---|---|---|---|---|
|F1|mean|**3.42E+08**|3.87E+08|1.11E+09|1.83E+09|2.91E+11|2.06E+10|
|F1|median|3.27E+08|3.76E+08|1.05E+09|1.70E+09|2.91E+11|2.06E+10|
|F1|std|6.52E+07|9.29E+07|2.53E+08|6.81E+08|2.31E+09|3.15E+09|
|F1|p-value|-|2.60E-01|9.13e-05#|9.13e-05#|5.46e-06#|5.46e-06#|
|F2|mean|**1.41E+06**|1.46E+06|1.91E+07|1.43E+08|8.83E+15|2.37E+09|
|F2|median|1.46E+06|1.47E+06|2.17E+06|6.63E+07|1.40E+14|7.07E+08|
|F2|std|1.11E+05|1.41E+05|4.99E+07|2.13E+08|3.27E+16|4.34E+09|
|F2|p-value|-|2.10E-01|6.57e-04#|9.13e-05#|5.46e-06#|5.46e-06#|
|F3|mean|**2.08E+10**|2.22E+10|6.60E+10|1.55E+11|3.07E+12|1.04E+11|
|F3|median|2.07E+10|2.22E+10|6.54E+10|1.53E+11|3.07E+12|1.03E+11|
|F3|std|6.64E+08|1.07E+09|8.87E+09|2.88E+10|1.19E+09|3.92E+09|
|F3|p-value|-|8.53e-04#|9.13e-05#|9.13e-05#|5.46e-06#|5.46e-06#|
|F4|mean|**1.02E+08**|1.24E+08|4.98E+08|1.45E+09|1.89E+14|8.62E+09|
|F4|median|8.95E+07|1.35E+08|4.46E+08|1.49E+09|1.89E+14|7.43E+09|
|F4|std|2.42E+07|2.37E+07|2.80E+08|4.29E+08|6.90E+11|3.16E+09|
|F4|p-value|-|3.20e-02#|9.13e-05#|9.13e-05#|5.45e-06#|5.46e-06#|
|F5|mean|**3.31E+08**|3.97E+08|5.45E+09|2.53E+10|1.78E+12|5.60E+10|
|F5|median|3.27E+08|3.85E+08|5.81E+09|2.41E+10|1.77E+12|5.57E+10|
|F5|std|3.51E+07|6.25E+07|1.30E+09|6.79E+09|4.25E+10|3.77E+09|
|F5|p-value|-|4.55e-03#|9.13e-05#|9.13e-05#|5.46e-06#|5.46e-06#|
|F6|mean|**1.61E+08**|2.69E+08|4.82E+10|1.23E+11|8.47E+15|5.23E+10|
|F6|median|1.52E+08|2.41E+08|4.31E+10|1.20E+11|5.16E+15|5.22E+10|
|F6|std|3.04E+07|1.06E+08|2.35E+10|3.93E+10|9.72E+15|4.16E+09|
|F6|p-value|-|5.66e-03#|9.13e-05#|9.13e-05#|5.46e-06#|5.46e-06#|
|w/t/l||-|4/2/0|6/0/0|6/0/0|6/0/0|6/0/0|



<!-- page: 39 -->

Outline
一、智能体与多智能体系统

二、多智能体的协同与控制

三、强化学习与多智能体强化学习

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

<!-- page: 40 -->

强化学习（Reinforcement Learning）

Ø 强化学习是一种机器学习方法，其思想来源于行为主义，是（多）智能体系

统自主学习、行动和协作中最常用的方法之一。

40

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

AlphaGo示意图：一台人形机器人与一名棋手相对坐在围棋桌旁，桌上标 AlphaGo，背景为棋盘与黑白棋子。

海洋馆中驯养海豚从水池跃起表演，训导人员在池边；用于生物学习/强化学习相关概念举例。

<!-- page: 41 -->

机器学习的主要分类

有监督学习通过对已有标记数据进⾏学习，训练模型能够从未
标记数据中进⾏预测和分类。在监督学习中，每个样本都有标
签（标记），模型可以利⽤这些标签来学习分类模型。

有监督学习

⽆监督学习⽤于处理未标记的数据，即没有给定输出标签的数据。⽆
监督学习的⽬标是学习数据中的模式和结构，以便在未知数据上进⾏
分类和预测。

无监督学习

半监督学习（Semi-supervised Learning）是介于监督学习和⽆监督
学习之间的⼀种学习⽅式。半监督学习利⽤⼀⼩部分已标记数据和⼤
量未标记数据进⾏训练，以提⾼模型的预测能⼒。

半监督学习

⽤于培养智能体（Agent）通过与环境的交互来学习最佳决策策略。强
化学习的⽬标是使智能体获得最⼤的累积奖励，从⽽学会在特定环境
下做出最佳决策。

强化学习

41

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

有监督学习

无监督学习

半监督学习

强化学习

<!-- page: 42 -->

强化学习的发展历程

1957年

2016年

Bellman提出马
尔科夫决策过程

2013年

1989年

AlphaGo击败围棋

1972年

1953年

Watkins提出Q-
Learning算法

Minh首次
将深度学
习与强化
学习结合

世界冠军，是深度

Klopf把试错学习

Bellman提出动态

强化学习应用的重

和时序差分结合

规划方法

要里程碑

2018以来

1977年

1961年

2015年

1992年

1954年

强化学习研究热潮，

盒子和箭头模型被
提出，是Q-
Learning算法的原
型

强化学习一词
最早出现在
Minsky的论文
“Steps
toward AI”

Minsky在博
士论文中实
现了计算上
的试错学习

Tesauro成功将强
化学习应用于西
洋

在自动驾驶等领域

提出A3C算法，通

1950年
以前

有广泛应用

过异步更新和价值

函数进一步提升学

心理学家研究条件反
射，奠定强化学习的
生物学借鉴基础

习效率

奠定生物学与数学基础
发展强化学习基本算法
强化学习研究与应用快速发展

42

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

<!-- page: 43 -->

强化学习的在（多）智能体系统中的应用

电子游戏AI

无人机控制

机器人行为训练

自动驾驶

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

![image](../_visuals/a85ddcdd1693834e4b18b9da149b0ebe7a26a33c4b1f251169d409413f4d2946.jpg)

AlphaStar、MaNa 游戏画面对比，下部以 Raw Observations、Spatial Network Activations 等可见标签展示空间特征激活及预测图。原图分辨率较低，其他小字不清晰。









<!-- page: 44 -->

强化学习的基本概念

传感器

感知

作用

执行器

环境
智能体

回顾：智能体的概念
强化学习的基本要素

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

自然环境示意：山脉、草地、湖泊和植被。

卡通机器人示意。

智能体（Agent）接收状态 $S_t$、奖励 $R_t$，向环境（Environment）发出动作 $A_t$；环境返回下一时刻状态 $S_{t+1}$ 和奖励 $R_{t+1}$，智能体据此继续交互。

<!-- page: 45 -->

强化学习的基本概念

基本要素

ØAgent（智能体）：强化学习训练的主体

ØEnvironment（环境）：智能体所处的环境

ØState（状态）： 当前 Environment和Agent

所处的状态

ØAction（⾏动）： 基于当前的状态，Agent

可以采取哪些行动

ØReward（奖励）： Agent在当前状态下，

强化学习的基本要素

采取了某个特定的行动后，会获得环境的一

定反馈就是Reward

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

智能体（Agent）接收状态 $S_t$、奖励 $R_t$，向环境（Environment）发出动作 $A_t$；环境返回下一时刻状态 $S_{t+1}$ 和奖励 $R_{t+1}$，智能体据此继续交互。

<!-- page: 46 -->

强化学习的基本概念

ØAgent（智能体）：

下棋的程序

ØEnvironment（环

境）：棋盘

ØState（状态）：、

棋盘当前状态

ØAction（⾏动）：

在哪里下子

ØReward（奖励）：

强化学习的基本要素

下子后棋局形势的好

坏变化的反馈

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

智能体（Agent）接收状态 $S_t$、奖励 $R_t$，向环境（Environment）发出动作 $A_t$；环境返回下一时刻状态 $S_{t+1}$ 和奖励 $R_{t+1}$，智能体据此继续交互。

![image](../_visuals/ba1cbe52261b8db37a116dc2a850480088cb127130ab27a79b1c7fff8d331fe4.png)

黑白棋子分布于围棋格点，作为强化学习环境的棋盘状态例图。



<!-- page: 47 -->

强化学习的基本概念

⻢尔科夫决策过程（Markov Decision Process，MDP）

奖励1
奖励2
奖励

状态1
状态2
状态3
状态n
动作1
动作2
动作3

…

Ø强化学习的应用场景一般都涉及连续多步决策

Ø目前训练强化学习的主要过程都基于一个前提：整个过程都是符合马尔可夫

决策过程，即下一步的State只和当前的状态State以及当前状态将要采取的

Action有关，只回溯一步。

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

<!-- page: 48 -->

强化学习的基本概念

上述决策过程形成了强化学习智能体与环境交互的轨迹：

强化学习与其他机器学习⽅法的不同：

Ø 没有教师信号、没有数据标签，只有激励反馈

Ø 反馈有延时，⼀般不能⽴即返回

Ø 输⼊的数据是时序序列，⽽不是独⽴同分布的数据

Ø Agent执⾏动作后，会对后续的数据产⽣影响

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

<!-- page: 49 -->

强化学习的基本概念

转移过程：

确定性
随机性

探索（Exploitation）与开发（Exploration）：

Ø 利⽤当前已知信息来使智能体表现最佳

Ø 通过与环境尝试不同的交互来获得更多的信息

⻓期回报（long-term return）与短期回报（short-term return）：

Ø 智能体的表现是⽤期望的奖励来评估的
Ø ⻓期回报：智能体着眼于较⻓期（轨迹）后获得的期望回报 （全局，反馈滞后）

Ø 短期回报：智能体着眼于较短期（轨迹）后获得的期望回报 （贪⼼，交易评估）

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

<!-- page: 50 -->

强化学习的基本概念

五元组：

Ø  S： 状态集合

Ø A：动作集合

Ø P： 策略（Policy）——智能体根据它对环境的观测来⾏动的⽅式

Ø R：期望回报——在⼀个策略下给定所有可能轨迹的回报的期望值

——St状态下执⾏动作At ，得到的⽴即回报Rt

——S状态下执⾏动作a 的概率分布

给定起始状态分布ρ0 和策略π，⻢尔可夫决策过程中⼀个T步⻓的轨迹的发⽣概率

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

$$p(\tau\mid\pi)=\rho_0(S_0)\prod_{t=0}^{T-1}p(S_{t+1}\mid S_t,A_t)\pi(A_t\mid S_t)$$

<!-- page: 51 -->

强化学习的基本概念

五元组：

给定奖励函数 R 和所有可能的轨迹 τ，策略π的期望回报 J(π) 可以定义为

Ø 强化学习优化的⽬标是，改进策略，从⽽最⼤化期望回报，即

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

<!-- page: 52 -->

强化学习的基本概念

Ø 状态S基于策略π的价值函数： 状态S在策略π 下的期望回报定义为：

折扣值
例如：评价一个棋局整体状态的价值

Ø 动作的价值函数：状态S下给定⼀个动作a，可以定义其动作的价值函数

例如：评价一个棋局在某状态S下执行下子动作a的价值

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

$$=\mathbb{E}_{A_t\sim\pi(\cdot\mid S_t)}\left[\sum_{t=0}^{\infty}\gamma^tR(S_t,A_t)\mid S_0=s\right]$$

$$\begin{aligned}Q^\pi(s,a)&=\mathbb{E}_{\tau\sim\pi}[R(\tau)\mid S_0=s,A_0=a]\\&=\mathbb{E}_{A_t\sim\pi(\cdot\mid S_t)}\left[\sum_{t=0}^{\infty}\gamma^tR(S_t,A_t)\mid S_0=s,A_0=a\right]\end{aligned}$$

<!-- page: 53 -->

强化学习的基本概念

⻉尔曼⽅程：

状态S
的价值v(S)

奖励
立即回报
后继状态
折扣价值

Rt+1

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

$$\begin{aligned}v(s)&=\mathbb{E}[G_t\mid S_t=s]\\&=\mathbb{E}[R_{t+1}+\gamma R_{t+2}+\gamma^2R_{t+3}+\cdots\mid S_t=s]\\&=\mathbb{E}[R_{t+1}+\gamma(R_{t+2}+\gamma R_{t+3}+\cdots)\mid S_t=s]\\&=\mathbb{E}[R_{t+1}+\gamma G_{t+1}\mid S_t=s]\\&=\mathbb{E}[R_{t+1}+\gamma v(S_{t+1})\mid S_t=s]\end{aligned}$$

$$v(s)=\mathbb{E}[R_{t+1}+\gamma v(S_{t+1})\mid S_t=s]$$

<!-- page: 54 -->

强化学习的基本概念

举例：

Ø Agent从start开始，⾛迷宫通往

Goal

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



Start、Goal 迷宫。8列6行，`#`为黑色墙、`.`为白色通道，S起点、G目标，外侧另有黑色边框：
```text
#......#
S.##.#.#
#..##..#
##..#.##
#.#.#..#
#....#.G
```





- Rewards: -1 per time-step
- Actions: N, E, S, W
- States: Agent's location



<!-- page: 55 -->

强化学习的基本概念——策略与价值

智能体应该采⽤的策略Policy
定义智能体在每种状态下的价值Value

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



Start 在第2行第1列；Goal 在第6行第8列右端。墙用`#`表示；各白格中的策略方向依次为：
```text
# → → → → → ↓ #
→ ↑ # # ↑ # ↓ #
# ↑ ← # # ↓ ← #
# # ↑ ← # ↓ # #
# ↓ # ↑ # → ↓ #
# → → ↑ ← # → →
```





Start 在第2行第1列，Goal 在第6行第8列右端。墙用—表示，白格数值为状态价值：

| c1 | c2 | c3 | c4 | c5 | c6 | c7 | c8 |
|---|---|---|---|---|---|---|---|
| —|-14|-13|-12|-11|-10|-9|—|
| -16|-15|—|—|-12|—|-8|—|
| —|-16|-17|—|—|-6|-7|—|
| —|—|-18|-19|—|-5|—|—|
| —|-24|—|-20|—|-4|-3|—|
| —|-23|-22|-21|-22|—|-2|-1|



<!-- page: 56 -->

强化学习的基本概念——有模型与免模型

有模型：智能体知道环境模型，通过

⽆模型：智能体不具备环境模型，通过与

学习环境的模型来规划和决策

环境的交互来获取经验数据并进⾏优化

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



Start 在第2行第1列，Goal 在第6行第8列右端。墙用—表示，白格数值为状态价值：

| c1 | c2 | c3 | c4 | c5 | c6 | c7 | c8 |
|---|---|---|---|---|---|---|---|
| —|-14|-13|-12|-11|-10|-9|—|
| -16|-15|—|—|-12|—|-8|—|
| —|-16|-17|—|—|-6|-7|—|
| —|—|-18|-19|—|-5|—|—|
| —|-24|—|-20|—|-4|-3|—|
| —|-23|-22|-21|-22|—|-2|-1|





<!-- page: 57 -->

强化学习的基本分类

基于价值：

Ø 智能体通过价值函数来决定选择什么

⾏动（选择Q值“最”⼤的⾏动）

基于策略：

Ø 直接计算能使回报最⼤化的策略

基于模型：

Ø 建⽴⼀个环境的模型，使智能体可以

直接依赖模型来计算价值和选择动作

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

强化学习方法：Value Function（左圆）、Policy（右圆）、Model（下圆）。Value-Based 对应价值函数区域；Policy-Based 对应策略区域；Actor Critic 位于价值函数和策略交叠处；上方共同区域标记 Model-Free，下方与模型交叠处标记 Model-Based。

$$v_\pi(s)=\mathbb{E}_\pi[R_{t+1}+\gamma R_{t+2}+\gamma^2 R_{t+3}+\cdots\mid S_t=s]$$

<!-- page: 58 -->

强化学习的基本分类

基于价值：

Ø 学习吃某种草药（动作）对

治疗某病（状态）的价值

基于策略：

Ø 学习治疗某病（状态），应

该选⽤什么草药（动作）
基于模型：

Ø 学习⼀本能描述各种草药各

种特性的书（环境）

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

神农尝百草的传说。

<!-- page: 59 -->

强化学习的基本分类

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



序贯决策问题→马尔科夫决策过程 MDP $(S,A,P,R,\gamma)$。

- 已知 $(S,A,P,R,\gamma)$：基于模型的动态规划方法→策略迭代、值迭代、策略搜索。
- $(S,A,P?,R?,\gamma?)$：无模型的强化学习方法→策略迭代（online/offline）、值迭代（online/offline）、策略搜索（online/offline）。



<!-- page: 60 -->

动态规划方法

动态规划（Dynamic Programming）⼀般应⽤于有模型，且问题

符合最优⼦结构(Optimal Substructure) 的简单⻢尔科夫决策过程。

Ø 策略迭代⽅法

•
给定任意⼀个策略 πt，对于每⼀次迭代 t 中的每⼀个状态 s，我们

⾸先评估 vπt (s)，然后找到⼀个更好的策略 πt+1

Ø 价值迭代⽅法

•
如果我们知道⼦问题 v∗(s ′) 的解，就可以通过⼀步完全回溯

(One-Step Full Backup)找到任意⼀个初始状态s的解

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

<!-- page: 61 -->

动态规划方法

初始化：所有格子状态初
始化为0，并且选择随机策

⾛到左上或右下
的终⽌格

Ø 策略迭代⽅法——策略评估

略（上下左右四个方向均

等可能）

定义每次移动得到的回报为-1，仅当到了终止格价值为0，例如

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



4×4状态格子，左上、右下为蓝色终止状态：

| 终止 | 1 | 2 | 3 |
|---|---|---|---|
| 4 | 5 | 6 | 7 |
| 8 | 9 | 10 | 11 |
| 12 | 13 | 14 | 终止 |





$v_k$ for the Random Policy；Greedy Policy w.r.t. $v_k$。

$k=0$:
$$v_0=\begin{bmatrix}0.0&0.0&0.0&0.0\\0.0&0.0&0.0&0.0\\0.0&0.0&0.0&0.0\\0.0&0.0&0.0&0.0\end{bmatrix}$$
Greedy policy（*表示四方向均可，T表示终止）：
```text
T * * *
* * * *
* * * *
* * * T
```
$k=1$:
$$v_1=\begin{bmatrix}0.0&-1.0&-1.0&-1.0\\-1.0&-1.0&-1.0&-1.0\\-1.0&-1.0&-1.0&-1.0\\-1.0&-1.0&-1.0&0.0\end{bmatrix}$$
Greedy policy：
```text
T ← * *
↑ * * *
* * * ↓
* * → T
```





$k=2$:
$$v_2=\begin{bmatrix}0.0&-1.7&-2.0&-2.0\\-1.7&-2.0&-2.0&-2.0\\-2.0&-2.0&-2.0&-1.7\\-2.0&-2.0&-1.7&0.0\end{bmatrix}$$
Greedy policy（*表示四方向，T表示终止，双箭头表示两个并列选项）：
```text
T ← ← *
↑ ←↑ * ↓
↑ * →↓ ↓
* → → T
```
$k=3$:
$$v_3=\begin{bmatrix}0.0&-2.4&-2.9&-3.0\\-2.4&-2.9&-3.0&-2.9\\-2.9&-3.0&-2.9&-2.4\\-3.0&-2.9&-2.4&0.0\end{bmatrix}$$
Greedy policy：
```text
T ← ← ←↓
↑ ←↑ ←↓ ↓
↑ ↑→ →↓ ↓
↑→ → → T
```



$$v_1^{(31)}=\frac14\times(-1+0)+\frac14\times(-1+0)+\frac14\times(-1+0)+\frac14\times(-1+0)=-1$$

$$v_2^{(31)}=\frac14\times(-1-1)+\frac14\times(-1-1)+\frac14\times(-1-1)+\frac14\times(-1-1)=-2$$

<!-- page: 62 -->

动态规划方法

Ø 策略迭代⽅法——策略改进

更新其最优策略为向上

得到Q表
上
下
左
右

…

策略评估到达收敛状态

V3,1
-14
-22
-20

…

注意：这样得到的策略不一定是最优的。如果
不是，可返回策略评估步骤，再进行策略改进，

多次迭代至收敛。

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



**$v_k$ for the Random Policy** 

$k=10$

$$\begin{bmatrix}
0.0&-6.1&-8.4&-9.0\\
-6.1&-7.7&-8.4&-8.4\\
-8.4&-8.4&-7.7&-6.1\\
-9.0&-8.4&-6.1&0.0
\end{bmatrix}$$

$k=\infty$

$$\begin{bmatrix}
0.0&-14.&-20.&-22.\\
-14.&-18.&-20.&-20.\\
-20.&-20.&-18.&-14.\\
-22.&-20.&-14.&0.0
\end{bmatrix}$$

**Greedy Policy w.r.t. $v_k$** (both $k=10$ and $k=\infty$):

| | | | |
|---|---|---|---|
| terminal | ← | ← | ←↓ |
| ↑ | ↑← | ←↓ | ↓ |
| ↑ | ↑→ | ↓→ | ↓ |
| ↑→ | → | → | terminal |



<!-- page: 63 -->

动态规划方法

Ø 价值迭代⽅法 —— 通常⽤“填表”的⽅式填写Q表

根据贝尔曼方程，写出
其递归推导的形式，然

后迭代计算直至收敛

根据Q表得到最优策略

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



输入：MDP五元组：$\mathcal S,\mathcal A,P,r,\gamma$；
1. 初始化：$\forall s\in\mathcal S,V(s)=0$；
2. **repeat**
3. $\forall s,V(s)\leftarrow\max_a\mathbb E_{s'}[r(s,a,s')+\gamma V(s')]$；
4. **until** $\forall s,V(s)$ 收敛；
5. 根据公式 $Q^\pi(s,a)=\mathbb E_{s'}[r(s,a,s')+\gamma V^\pi(s')]$ 计算 $Q(s,a)$；
6. $\forall s,\pi(s)=\arg\max_a Q(s,a)$；



<!-- page: 64 -->

蒙特卡洛方法

Ø 动态规划⽅法需要依赖环境的模型（状态转换及其回报明确）

Ø ⼤部分实际问题环境模型未知，或包含的状态数量太⼤

蒙特卡洛⽅法（Monte Carlo）是不依赖

于模型的⽅法，在策略评估时不是求的回报的

期望，⽽是使⽤经验平均回报（empirical

mean return）。随着样本越来越多，这个平均

值是会收敛于期望。

⽤蒙特卡洛⽅法估计圆周率

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



$$n=30000\ (\pi\approx3.1436)$$

Monte Carlo 散点分布图：横轴、纵轴均在[0,1]，刻度为0.2；以(0,0)为圆心的单位四分之一圆内是红色点，圆外的正方形部分为蓝色点。



<!-- page: 65 -->

蒙特卡洛方法

主要步骤

Ø 根据策略，反复⽣成情节episode

(2,2)→(1,2)→(1,3)→(2,3)→(2,2)→(1,2)→(1,1)

(2,2)→(2,1)→(2,2)→(2,3)→(3,3)→(3,4)→(4,4)

……
Ø 根据策略⽤到达某状态后产⽣的

return的均值来估计

•
return是情节中每步reward的总和
•
例如走迷宫，仅当情节（经一系列
步骤走到出口）结束，才评估中间
状态的returns

•
First-visit ⽤第⼀次出现s后的return

•
Every-visit⽤每⼀次出现后的returns

Ø注意：仅当episode接收后，才进

增量式平均数

⾏更新

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



Initialize:
- $\pi\leftarrow$ policy to be evaluated
- $V\leftarrow$ an arbitrary state-value function
- $Returns(s)\leftarrow$ an empty list, for all $s\in S$

Repeat forever:
- (a) Generate an episode using $\pi$
- (b) For each state $s$ appearing in the episode:
  - $G\leftarrow$ return following the first occurrence of $s$
  - Append $G$ to $Returns(s)$
  - $V(s)\leftarrow average(Returns(s))$





$$N(S_t)\leftarrow N(S_t)+1$$

$$V(S_t)\leftarrow V(S_t)+\frac{1}{N(S_t)}(G_t-V(S_t))$$



<!-- page: 66 -->

时序差分学习方法

• 不需要依赖模型
• 仅当情节结束后，
才能获得回报

• 可直接利用每一
步得到的奖励
• 必须依赖模型
蒙特卡洛

动态规划

• 不需要依赖模型
• 一边采样一边学习，加快
速度

时序差分学习

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

动态规划

蒙特卡洛

时序差分学习

<!-- page: 67 -->

时序差分学习方法

时序差分（temporal-difference，TD）可以像蒙特卡罗⽅法那样直接从经验中

进⾏学习⽽不需要知道完整的环境模型，同时它⼜可以像动态规划⽅法那样根据

已学习到的价值函数的估计进⾏当前估计的更新（步步更新）

蒙特卡洛⽅法
⽤平均数近似期望值

改为步⻓系数α

需要episode结束之后才能计算

时序差分⽅法

一步估计：即从状态St转换到St+1获得的即时回报+当前状态价值的折扣值

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



$$N(S_t)\leftarrow N(S_t)+1$$

$$V(S_t)\leftarrow V(S_t)+\frac{1}{N(S_t)}(G_t-V(S_t))$$



$$V(S_t)\leftarrow V(S_t)+\alpha[G_t-V(S_t)]$$



$$V(S_t)\leftarrow V(S_t)+\alpha[R_{t+1}+\gamma V(S_t)-V(S_t)]$$

（原图两个 $V(S_t)$ 均如此。）



<!-- page: 68 -->

Sarsa

上述时序差分⽅法评估的是状态的价值V(st)，也可以对st下动作价

值进⾏评估，即Sarsa⽅法。

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

$$Q(S_t,A_t)\leftarrow Q(S_t,A_t)+\alpha[R_{T+1}+\gamma Q(S_{t+1},A_{t+1})-Q(S_t,A_t)]$$

价值函数在每一次行为状态转换之后进行更新，如果 $S_{t+1}$ 是终止状态，那么我们就将 $Q(S_{t+1},A_{t+1})$ 定义为0。



**Sarsa (on-policy TD control) for estimating $Q\approx q_*$**

Initialize $Q(s,a)$, for all $s\in\mathcal S,a\in\mathcal A(s)$, arbitrarily, and $Q(terminal-state,\cdot)=0$.

Repeat (for each episode):
- Initialize $S$
- Choose $A$ from $S$ using policy derived from $Q$ (e.g., $\epsilon$-greedy)
- Repeat (for each step of episode):
  - Take action $A$, observe $R,S'$
  - Choose $A'$ from $S'$ using policy derived from $Q$ (e.g., $\epsilon$-greedy)
  - $Q(S,A)\leftarrow Q(S,A)+\alpha[R+\gamma Q(S',A')-Q(S,A)]$
  - $S\leftarrow S';A\leftarrow A';$
- until $S$ is terminal



<!-- page: 69 -->

Q-Learning

Q-Learning⽅法是强化学习⽅法的重⼤突破，它与Sarsa⽅法的类

似，唯⼀不同点是直接求解关于动作值函数的⻉尔曼⽅程。

Sarsa⽅法

Q-学习⽅法

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

$$Q(S_t,A_t)\leftarrow Q(S_t,A_t)+\alpha[R_{T+1}+\gamma\max_a Q(S_{t+1},a)-Q(S_t,A_t)]$$



**Q-learning (off-policy TD control) for estimating $\pi\approx\pi_*$**

Initialize $Q(s,a)$, for all $s\in\mathcal S,a\in\mathcal A(s)$, arbitrarily, and $Q(terminal-state,\cdot)=0$.

Repeat (for each episode):
- Initialize $S$
- Repeat (for each step of episode):
  - Choose $A$ from $S$ using policy derived from $Q$ (e.g., $\epsilon$-greedy)
  - Take action $A$, observe $R,S'$
  - $Q(S,A)\leftarrow Q(S,A)+\alpha[R+\gamma\max_a Q(S',a)-Q(S,A)]$
  - $S\leftarrow S'$
- until $S$ is terminal



$$Q(S_t,A_t)\leftarrow Q(S_t,A_t)+\alpha[R_{T+1}+\gamma Q(S_{t+1},A_{t+1})-Q(S_t,A_t)]$$

<!-- page: 70 -->

Sarsa与Q-Learning的比较

Ø Sarsa使⽤ε-greedy作为⾏为策略和评估策略

Ø Q学习使⽤ε-greedy作为⾏动策略，使⽤贪

婪作为评估策略

Ø On-policy：⾏为策略和评估策略⼀致，先通

过ε-greedy策略执⾏动作，然后根据所执⾏
的动作，更新值函数

Ø Off-policy：⾏为策略和评估策略不⼀致，

先假设下⼀步选取最⼤奖赏的动作（并没
有执⾏），更新值函数，然后再通过ε-
greedy策略选择动作。

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



**Sarsa (on-policy TD control) for estimating $Q\approx q_*$**

Initialize $Q(s,a)$, for all $s\in\mathcal S,a\in\mathcal A(s)$, arbitrarily, and $Q(terminal-state,\cdot)=0$.

Repeat (for each episode):
- Initialize $S$
- Choose $A$ from $S$ using policy derived from $Q$ (e.g., $\epsilon$-greedy)
- Repeat (for each step of episode):
  - Take action $A$, observe $R,S'$
  - Choose $A'$ from $S'$ using policy derived from $Q$ (e.g., $\epsilon$-greedy)
  - $Q(S,A)\leftarrow Q(S,A)+\alpha[R+\gamma Q(S',A')-Q(S,A)]$
  - $S\leftarrow S';A\leftarrow A';$
- until $S$ is terminal





**Q-learning (off-policy TD control) for estimating $\pi\approx\pi_*$**

Initialize $Q(s,a)$, for all $s\in\mathcal S,a\in\mathcal A(s)$, arbitrarily, and $Q(terminal-state,\cdot)=0$.

Repeat (for each episode):
- Initialize $S$
- Repeat (for each step of episode):
  - Choose $A$ from $S$ using policy derived from $Q$ (e.g., $\epsilon$-greedy)
  - Take action $A$, observe $R,S'$
  - $Q(S,A)\leftarrow Q(S,A)+\alpha[R+\gamma\max_a Q(S',a)-Q(S,A)]$
  - $S\leftarrow S'$
- until $S$ is terminal



<!-- page: 71 -->

举例——冰湖问题

将⼀个结冰的湖看成是⼀个4×4的⽅格，每个格⼦可以是起始块（S），⽬标块

（G）、冻结块（F）或者危险块（H），⽬标是通过上下左右的移动，找出能最快

从起始块到⽬标块的最短路径，同时避免⾛到危险块上。

Sarsa⽅法

学习率0.1
每⾛⼀步的奖励-0.4

初始化
第⼀步
Q(1,1) ⟵ Q(1,1) + 0.1 × [-0.4 + 0.5 × (0) – 0] = 0.04

折现率0.5

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



| 行\列 |1|2|3|4|
|---|---|---|---|---|
|1|S|F|F|F|
|2|F|H|F|H|
|3|F|F|F|H|
|4|H|F|F|G|

S灰色，F蓝色，H橙色，G绿色。

| State | Value |
|---|---:|
|(1,1)|0|
|(1,2)|0|
|(1,3)|0|
|...|0|
|(4,4)|0|





| 行\列 |1|2|3|4|
|---|---|---|---|---|
|1|S|F|F|F|
|2|F|H|F|H|
|3|F|F|F|H|
|4|H|F|F|G|

S灰色，F蓝色，H橙色，G绿色。

Right: (1,1)→(1,2).

| State | Value |
|---|---:|
|(1,1)|-0.04|
|(1,2)|0|
|(1,3)|0|
|...|0|
|(4,4)|0|



$$Q(S_t,A_t)\leftarrow Q(S_t,A_t)+\alpha[R_{T+1}+\gamma Q(S_{t+1},A_{t+1})-Q(S_t,A_t)]$$

<!-- page: 72 -->

举例——冰湖问题

Sarsa⽅法

选择向右一步，类似的方法进行更新

假设现在智能体到达了如上右图所示的位置，根据公式更新（3，2）的Q value，由于向下走的Q-value

最大，假定学习率是0.1，折现率是0.5，那么（3，2）这个点向下走这个策略的更新后的Q value就是

Q((3,2)down)=Q((3,2)down)+0.1×(−0.4+0.5×(Q((4,2)down))−Q((3,2),down）

Sarsa会随机选一个action,比如这里选择的是(Q(4,2),down)

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



| 行\列 |1|2|3|4|
|---|---|---|---|---|
|1|S|F|F|F|
|2|F|H|F|H|
|3|F|F|F|H|
|4|H|F|F|G|

S灰色，F蓝色，H橙色，G绿色。

Right: (1,2)→(1,3).

| State | Value |
|---|---:|
|(1,1)|-0.04|
|(1,2)|-0.04|
|(1,3)|0|
|...|0|
|(4,4)|0|





| 行\列 |1|2|3|4|
|---|---|---|---|---|
|1|S|F|F|F|
|2|F|H|F|H|
|3|F|F|F|H|
|4|H|F|F|G|

S灰色，F蓝色，H橙色，G绿色。

Arrow Down from circled (3,2)→(4,2).

| State | Action | Value |
|---|---|---:|
|(3,2)|Left|0.2|
|(3,2)|Right|0.4|
|(3,2)|Down|0.6|
|(4,2)|Up|0.2|
|(4,2)|Down|0.4|
|(4,2)|Right|0.6|



<!-- page: 73 -->

举例——冰湖问题

Q-Learning⽅法

假设现在智能体到达了如上右图所示的位置，根据公式更新（3，2）的Q value，由于向下走的Q-value
最大，假定学习率是0.1，折现率是0.5，那么（3，2）这个点向下走这个策略的更新后的Q value就是：

Q((3,2)down)=Q((3,2)down)+0.1×(−0.4+0.5×max[Q((4,2)action)]−Q((3,2),down））

Q((3,2),down)=0.6+0.1×(−0.4+0.5×max[0.2,0.4,0.6]–0.6)=0.53

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



| 行\列 |1|2|3|4|
|---|---|---|---|---|
|1|S|F|F|F|
|2|F|H|F|H|
|3|F|F|F|H|
|4|H|F|F|G|

S灰色，F蓝色，H橙色，G绿色。

Arrow Down from circled (3,2)→(4,2).

| State | Action | Value |
|---|---|---:|
|(3,2)|Left|0.2|
|(3,2)|Right|0.4|
|(3,2)|Down|0.6|
|(4,2)|Up|0.2|
|(4,2)|Down|0.4|
|(4,2)|Right|0.6|





| 行\列 |1|2|3|4|
|---|---|---|---|---|
|1|S|F|F|F|
|2|F|H|F|H|
|3|F|F|F|H|
|4|H|F|F|G|

S灰色，F蓝色，H橙色，G绿色。

Left: (1,3)→(1,2).

| State | Value |
|---|---:|
|(1,1)|-0.04|
|(1,2)|-0.04|
|(1,3)|-0.042|
|...|0|
|(4,4)|0|



<!-- page: 74 -->

Sarsa与Q-Learning的比较

Sarsa⽅法

Ø适⽤于需要稳定学习过程、重视

探索的任务，或者在与环境进⾏

交互时进⾏在线学习的情况。

Q-Learning⽅法

Ø适⽤于倾向于学习最优策略的任

务，或者在需要快速收敛时的情

况。

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



Transition tuple $\langle s,a,r,s'\rangle$.

$$S\overset{a,\epsilon\text{-greedy策略}}{\longrightarrow}S'\overset{a',greedy策略}{\longrightarrow}\cdots$$

第一步采用 $\epsilon$-greedy 策略，动作 a；第二步采用 greedy 策略，动作 a'。



SARSA 状态转移示意：$s\xrightarrow{a}s'\xrightarrow{a'}\cdots$。在状态$s$根据$\varepsilon$-greedy策略选择动作$a$，在状态$s'$同样根据$\varepsilon$-greedy策略选择动作$a'$。记录五元组 $\langle s,a,r,s',a'\rangle$。

<!-- page: 75 -->

深度Q-Learning （DQN）

Sarsa和Q-Learning⽅法⼀般只能处理离散、较⼩规模状态空间

的问题。

Ø前述的Sarsa和Q-learning⽅

法都涉及到要迭代来计算Q表
Ø实际问题中Q表可能是连续空

间的（状态或动作值为连续变

量），或者存在组合爆炸现象

将Q-Learning⽅法与深度学习相结合，⽤⼀个神经⽹络来近似Q

表，则得到深度Q⽹络⽅法（Deep Q Network，DQN）。

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



| 所有可能状态 / 所有可能动作 | a1 | a2 | a3 |
|---|---|---|---|
|s1|Q(s1,a1)|Q(s1,a2)|Q(s1,a3)|
|s2|Q(s2,a1)|...|...|
|s3|Q(s3,a1)|...|...|



<!-- page: 76 -->

深度Q-Learning （DQN）

DQN的流程

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

Agent：state $s$→DNN（parameter $\theta$）→policy $\pi_\theta(s,a)$。Agent向 Environment 发出 Take action $a$；Environment 向 Agent 返回 Reward $r$，并经 Observe state $s$ 返回状态输入。

<!-- page: 77 -->

深度Q-Learning （DQN）

DQN的流程

Ø训练样本：⼀批四元组（s, a, r, s’）

Ø训练⽬标：⽤神经⽹络拟合Q学习中的

误差项，使其最⼩化
神经网络参数

Ø训练样本：⼀批四元组（s, a, r, s’）

Ø挑战：⾮独⽴同分布，因此通过经验回放等机制进⾏训练

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

深度网络控制游戏摇杆示意：游戏图像输入→Convolution→非线性激活→Convolution→非线性激活→Fully connected→非线性激活→Fully connected→18种离散摇杆动作输出：No input；↑、↗、→、↘、↓、↙、←、↖；仅红色按钮；↑+按钮、↗+按钮、→+按钮、↘+按钮、↓+按钮、↙+按钮、←+按钮、↖+按钮。



$$L(\theta)=\mathrm{E}\left((R+\gamma\max_a(s,a,\theta)-Q(s,a,\theta))^2\right)$$
（公式照原图，max后未另写Q。）



$$Q(S_t,A_t)\leftarrow Q(S_t,A_t)+\alpha[R_{T+1}+\gamma\max_a Q(S_{t+1},a)-Q(S_t,A_t)]$$

<!-- page: 78 -->

策略梯度（Policy Gradient）

DQN⽤神经⽹络拟合Q表，策略梯度PG⽅法则尝试⽤神经⽹络来

学习在某状态下使⽤某种策略的概率分布。

ØPG⽅法实际上是神经⽹络与蒙特卡洛⽅法的

结合

Ø多种设计PG的⽬标函数⽅法，例如

l 平均奖励，⽤于没有开始和结束状态情况

l 起始状态，⽤于有开始和结束状态情况

l ⽆论哪种形式的⽬标函数，其对策略参数的梯度值在形式上都是⼀致的

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

状态$s$输入神经网络，输出执行动作$a_1$的概率、执行动作$a_2$的概率、……、执行动作$a_n$的概率。

$$V(S_t)\leftarrow V(S_t)+\alpha[G_t-V(S_t)]$$



$$L(\pi)=\lim_{n\to+\infty}\frac{1}{n}\mathrm{E}[r_1+r_2+\cdots+r_n\mid\pi]$$
$$=\sum_s p_\pi(s)\sum_a\pi(a\mid s)R(a,s)$$



$$L(\pi)=\mathrm{E}\left[\sum_{t=1}^{+\infty}\gamma^t r_t\mid s_0,\pi\right]$$

<!-- page: 79 -->

评论家方法Critic

Critic（评论家）⽅法（如Q-Learning）：计算当前状态 s, 采取某个

动作 a 后会获得的未来的奖励的期望，这个值就是 Q(s,a)

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

Environment → Critic（state、reward）；Critic 输出多个 Q-value；Pick action 根据 Q-value 选择动作；action 回到 Environment。

<!-- page: 80 -->

演员方法Actor

Actor（演员）⽅法（如策略梯度⽅法）：根据当前状态，直接算出下

一个动作是什么或下一个动作的概率分布是什么

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

Environment → Actor（state、reward）；Actor 输出多个 Action probability；Pick action 选择动作；action 回到 Environment。

<!-- page: 81 -->

Actor-Critic方法

Actor-Critic（演员-评论家）⽅法：将上述两者结合

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

Actor-Critic 架构：Environment 将 State 分别输入 Actor 网络及 Critic 网络；Actor 输出 action 并送回 Environment；Critic 输出 value；Environment 的 reward、Actor 的策略输出与 Critic 的 value 共同输入 Update。图中更新式：$$\sum\log\pi_\theta(s_t,a_t)(r+V(s_{t+1})-V(s_t))$$

<!-- page: 82 -->

Actor-Critic方法

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



输入：迭代轮数 T，状态特征维度 n，动作集 A，步长 $\alpha,\beta$，衰减因子 $\gamma$，探索率 $\epsilon$，Critic 网络结构和 Actor 网络结构。

输出：Actor 网络参数 $\theta$，Critic 网络参数 $w$。

1. 随机初始化所有的状态和动作对应的价值 Q；
2. for i from 1 to T，进行迭代：
   1. 初始化 S 为当前状态序列的第一个状态，拿到其特征向量 $\phi(S)$。
   2. 在 Actor 网络中使用 $\phi(S)$ 作为输入，输出动作 A，基于动作 A 得到新的状态 S'，反馈 R；
   3. 在 Critic 网络中分别使用 $\phi(S)$，$\phi(S')$ 作为输入，得到 Q 值输出 V(S), V(S')；
   4. 计算 TD 误差 $\delta=R+\gamma V(S')-V(S)$。
   5. 使用均方差损失函数 $\sum(R+\gamma V(S')-V(S,w))^2$ 作 Critic 网络参数 w 的梯度更新；
   6. 更新 Actor 网络参数 $\theta$：$\theta=\theta+\alpha\nabla_\theta\log\pi_\theta(S_t,A)\delta$。



<!-- page: 83 -->

Actor-Critic方法

Ø优点

l 相⽐以值函数为中⼼的算法，Actor - Critic 应⽤了策略梯度的做法，这能让它在连续动

作或者⾼维动作空间中选取合适的动作，⽽ Q-learning 难以处理连续⾼维动作空间

l 相⽐单纯策略梯度，Actor - Critic 应⽤了 Q-learning 或其他策略评估的做法，使得

Actor Critic 能进⾏单步更新⽽不是回合更新，⽐单纯的 Policy Gradient 的效率要⾼。
Ø缺点

l 训练不容易收敛
Ø⽬前改进的⽐较好的有两个经典算法：

l DDPG 算法，使⽤了双 Actor 神经⽹络和双 Critic 神经⽹络的⽅法来改善收敛性。

l A3C 算法，使⽤了多线程的⽅式，⼀个主线程负责更新 Actor 和 Critic 的参数，多个辅

线程负责分别和环境交互，得到梯度更新值，汇总更新主线程的参数。⽽所有的辅线程会

定期从主线程更新⽹络参数。这些辅线程起到了类似 DQN 中经验回放的作⽤。

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

<!-- page: 84 -->

多智能体系统与博弈

Ø多智能体系统特点

l 多个智能体共同和环境发⽣

a1

st

交互

智能体1

l 智能体不仅受到环境交互的

r1

影响，还受到其他智能体⾏

联合
动作

st

a2

为的影响

智能体1

l 单个智能体回报的获得，不

r2

环境

a

仅与⾃身的动作有关，还和

其他智能体的动作有关
Ø⻢尔科夫博弈

st

an

智能体n

rn

84

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

$$ (n,\mathcal{S},\mathcal{A}_1,\mathcal{A}_2,\ldots,\mathcal{A}_n,T,r_1,r_2,\ldots,r_n,\gamma) $$

<!-- page: 85 -->

多智能体系统与博弈

Ø矩阵博弈

l ⼀个矩阵博弈可以表示为                                            ，，n表示智能体数量， Ai是第

i个智能体的动作集，                                表示第i个智能体的奖励函数。

l 从奖励函数可以看出每个智能体获得的奖励与多智能体系统的联结动作有关，联结动作空

间为                      。每个智能体的策略是⼀个关于其动作空间的概率分布，每个智能体

的⽬标是最⼤化其获得的奖励值。

l 令                             表示智能体i在，联结策略                   下的期望奖励，即值函数。
Ø纳什均衡

l 若在矩阵博弈中，如果联结策略                 满⾜

     则为⼀个纳什均衡。【即任何智能体都不能仅改变⾃⼰的策略来获取更⼤的奖励】

85

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

$$ (n,A_1,A_2,\ldots,A_n,R_1,R_2,\ldots,R_n) $$

$$V_i(\pi_1^*,\ldots,\pi_i^*,\ldots,\pi_n^*)\ge V_i(\pi_1^*,\ldots,\pi_i,\ldots,\pi_n^*),\ \forall\pi_i\in\Pi_i,i=1,\ldots,n$$

<!-- page: 86 -->

多智能体系统与博弈

Ø混合策略

l 若⼀个策略对于智能体动作集中的所有动作的概率都⼤于0，则这个策略为⼀个完全混合策略。
Ø例⼦：⽯头剪⼑布博弈

石头
剪刀
布

0
1
−1
−1
0
1
1
−1
0

0
1
−1
−1
0
1
1
−1
0

石头
0,0
1,-1
-1,1

剪刀
-1,1
0,0
1,-1

布
1,-1
-1,1
0,0
智能体1

智能体2

l 纳什均衡：⽯头、剪⼑和布都以1/3概率

86

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

<!-- page: 87 -->

多智能体系统与博弈

Ø纯策略

l 若智能体的策略对⼀个动作的概率分布为1，对其余的动作的概率分布为0，则为⼀个纯策略。
Ø例⼦：囚徒困境博弈

坦白
抵赖

坦白
-2,-2
-3,0

抵赖
0,-3
-1,-1

l 纳什均衡：双⽅都坦⽩（-2，-2）

l 但实际最优结果是都抵赖（-1，-1），但除

⾮两者合作共谋，否则（-1，-1）并⾮是⼀

个稳定的均衡解

87

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



囚徒困境，行表示甲、列表示乙；表内为甲、乙刑期。
| | defect | cooperate |
|---|---|---|
|defect|two years in jail；two years in jail|free；three years in jail|
|cooperate|three years in jail；free|one year in jail；one year in jail|



<!-- page: 88 -->

多智能体系统与博弈

Ø混合策略

l 若⼀个策略对于智能体动作集中的所有动作的概率都⼤于0，则这个策略为⼀个完全混合策略。
Ø例⼦：⽯头剪⼑布博弈

石头
剪刀
布

0
1
−1
−1
0
1
1
−1
0

0
1
−1
−1
0
1
1
−1
0

石头
0,0
1,-1
-1,1

剪刀
-1,1
0,0
1,-1

布
1,-1
-1,1
0,0
智能体1

智能体2

l 纳什均衡：⽯头、剪⼑和布都以1/3概率

88

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

<!-- page: 89 -->

多智能体系统与博弈

Ø零和博弈

l 两个智能体是完全竞争对抗关系，则                 。在零和博弈中只有⼀个纳什均衡值，即使

可能有很多纳什均衡策略，但是期望的奖励是相同的。

Ø⼀般和博弈

l ⼀般和博弈是指任何类型的矩阵博弈，包括完全对抗博弈、完全合作博弈以及⼆者的混合博弈。

在⼀般和博弈中可能存在多个纳什均衡点。
Ø静态博弈：static/stateless game是指没有状态s，不存在动⼒学使状态能够转移的博弈。例如

⼀个矩阵博弈。

Ø阶段博弈：stage game，是随机博弈的组成成分，状态s是固定的，相当于⼀个状态固定的静态

博弈，随机博弈中的Q值函数就是该阶段博弈的奖励函数。若⼲状态的阶段博弈组成⼀个随机博弈。
Ø重复博弈：智能体重复访问同⼀个状态的阶段博弈，并且在访问同⼀个状态的阶段博弈的过程中

收集其他智能体的信息与奖励值，并学习更好的Q值函数与策略。

89

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

<!-- page: 90 -->

多智能体系统与博弈

智能体之间的关系

完全合作：智能体的目标值完全一致
完全竞争：智能体之间构成零和博弈

竞争与合作并存
利己主义：智能体只关心自身的回报

90

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

多智能体协同工业应用示意：多台工业机械臂在汽车车身生产线上协同工作。

多智能体机器人互动应用示意：红色、蓝色两个机器人相互对抗或竞技。

多智能体应用示意：多个人形机器人在球场中参与机器人足球比赛。

多智能体应用示意：金融交易市场中的行情数字、折线趋势与柱状图叠加插画（无特定时间、资产或数据集标注）。

<!-- page: 91 -->

多智能体强化学习的困难与挑战

Ø环境的不稳定性：

l 智能体在做决策的同时，其他智能体也在采取动作；环境状态的变化与所有智能体

的联合动作相关；
Ø智能体获取信息的局限性：

l 不⼀定能够获得全局的信息，智能体仅能获取局部的观测信息，但⽆法得知其他智

能体的观测信息、动作和奖励等信息；

Ø个体的⽬标⼀致性或竞争性：

l 各智能体的⽬标可能是最优的全局回报，也可能是各⾃局部回报的最优，在如零和

博弈中智能体的个体⽬标存在⽭盾和竞争；
Ø可拓展性：

l 在⼤规模的多智能体系统中，就会涉及到⾼维度的状态和动作空间，对于模型表达

能⼒和真实场景中的硬件算⼒有⼀定的要求。

91

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

<!-- page: 92 -->

多智能体强化学习的困难与挑战

Ø智能体在同⼀个状态下的同⼀个动作，会因为其他智能体的不同动作影响

⽽得到不同的回报，因此单智能体算法在多智能体问题中不稳定

92

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

单智能体学习 vs 多智能体学习：单智能体学习由一个模型和数据之间的学习目标双向连接；多智能体学习由多个模型共同与数据建立学习目标双向联系，模型之间也存在相互连接。

<!-- page: 93 -->

多智能体强化学习代表性方法与思路

完全中⼼化⽅法
Ø 将多智能体的整体决策，当做一个超级大智能体决策，把所有智能体的动作

结合起来成为一个联合动作
    优点：克服环境不稳定问题         缺点：组合爆炸，复杂度太高
完全去中⼼化⽅法
Ø 每个智能体都独立地在环境中学习，不考虑其他智能体的改变，每个智能体

单独采用一个单智能体方法学习
    优点：简单容易实现            缺点：环境不确定性，学习可能不收敛
集中式训练，分散式执⾏
Ø 训练时使用全局信息，达到更好效果；执行时各个智能体根据自己策略直接

行动，从而达到去中心化执行的效果
优点：兼顾中心化和去中心化方法的优势   缺点：算法设计较复杂、信用分配难

93

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

<!-- page: 94 -->

多智能体强化学习代表性方法与思路

完全中⼼化⽅法

Ø 大智能体： 将多智能体合并看成是一个大的智能体

                 以每个智能体的奖励和作为大智能体的奖励

智能体1动作空间
（向前，向后，向左，向右，传球，射门）
智能体2动作空间
（向前，向后，向左，向右，传球，射门）
大智能体联合动作空间
（（智能体1向前，智能体2向前）,（智能体1向前，
智能体2向后）,……) 共36个联合动作

缺点：动作空间组合爆炸，无法处理智能体非合作的任务

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

多智能体机器人足球应用示意：多个小型人形机器人在足球场上围绕足球互动。

<!-- page: 95 -->

多智能体强化学习代表性方法与思路

完全中⼼化⽅法

Minimax-Q算法：⽤于两智能体的零和博弈

在两玩家零和随机博弈中，给定⼀个状态s，则定义第i个智能体的状态值函数为

Minimax剪枝：本⽅——希望最⼤化收益，对⽅——希望最⼩化本⽅的收益

95

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

$$V_i^*(s)=\max_{\pi_i(s,\cdot)}\min_{a_{-i}\in A_{-i}}\sum_{a_i\in A_i} Q_i^*(s,a_i,a_{-i})\pi_i(s,a_i),\ i=1,2$$

井字棋（Tic-tac-toe）博弈树：根节点为空的3×3棋盘；第一层X可落在九个位置，按(行,列)依次为(1,1)、(1,2)、(1,3)、(2,1)、(2,2)、(2,3)、(3,1)、(3,2)、(3,3)。图中展开 X=(1,1) 分支，O可选择(1,2)、(1,3)、(2,1)等；进一步展开 O=(1,2) 分支，X可选择(1,3)、(2,1)、(2,2)等。省略号表示其余合法分支，博弈树可继续展开。



极大极小搜索树：深度0、1、2、3、4；0→1与2→3为 Max（红色选边），1→2与3→4为 Min（蓝色选边）。叶节点及节点值如下（括号内为对应子节点，*为图中彩色选边）：
- 根（深度0）：−7 → [−10, −7*]
- 深度1左 −10 → [10, −10*]；右 −7 → [5, −7*]
- 深度2：
  - 10 → [10*,5]
  - −10 → [−10*]
  - 5 → [5*,−∞]
  - −7 → [−7*]
- 深度3六节点到深度4：
  - 10 → [10*,+∞]
  - 5 → [5*]
  - −10 → [−10*]
  - 5 → [7,5*]
  - −∞ → [−∞*]
  - −7 → [−7*,−5]
根值为−7。



<!-- page: 96 -->

多智能体强化学习代表性方法与思路

Minimax-Q算法：

Ø 双⼈零和博弈和矩阵博弈的纳什均衡解，等价于求解下列⽅程的最⼩解

max
𝝅∈AB(C()
min
D)*∈CE(,D*∈C( &

𝑹𝒊𝝅𝒊(𝑎")

D*∈C(

因此可以使⽤线性规划⽅法进⾏求解

Ø 实际应⽤中，⾮静态博弈（⽆模型）往往不清楚𝑹𝒊，因此可以借鉴Q-

Learning的时序差分⽅法来学习

96

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

<!-- page: 97 -->

多智能体强化学习代表性方法与思路

完全中⼼化⽅法

Nash Q-Learning算法：⽤于⼀般和博弈

Ø 给定联合策略𝝅，则智能体i的价值函数是

Ø 因此，针对智能体i优化        依赖于联合策略𝝅
Ø 随机博弈中，纳什均衡可以表示为

Ø 如果没有⼀个智能体能通过改变它的策略来提升收益，则

97

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

$$V_i^\pi(s)=V_i(s;\pi)=\sum_{t=0}^\infty \gamma^t\mathbb{E}_{\pi,p}[r_i^t\mid s_0=s]$$



$$\pi^*=[\pi_1^*,\pi_2^*,\ldots,\pi_N^*]$$
如果没有任何一个智能体有动机去进一步修改它的策略：
$$V_i^{\pi^*}(s)=V_i(s;\pi^*)=V_i(s;\pi_i^*,\pi_{-i}^*)\ge V_i(s;\pi_i,\pi_{-i}^*)\quad\text{for }\forall\pi_i$$
$$\pi_{-i}^*=[\pi_1^*,\pi_2^*,\ldots,\pi_{i-1}^*,\pi_{i+1}^*,\ldots,\pi_N^*]$$



<!-- page: 98 -->

多智能体强化学习代表性方法与思路

完全中⼼化⽅法

Nash Q-Learning算法

传统Q学习

多智能体Q学习

98

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



Initialize $Q(s,a)$ arbitrarily; Initialize $s$.
**loop**
- $a_i\leftarrow$ probabilistic outcome of Nash policy derived from $Q(s,a)$, for player $i$ {Mixed with exploration policy}.
- Take action $a_i$, observe reward $r$, next state $s'$ and the joint action of other players $a_{-i}$.
- **for** $i=1\ldots n$ **do**
$$Q_i(s,\langle a_i,a_{-i}\rangle)\leftarrow Q_i(s,\langle a_i,a_{-i}\rangle)+\alpha(r_i+\gamma V_i(s')-Q_i(s,\langle a_i,a_{-i}\rangle))$$
- **end for**
- where $V(s)=Nash([Q(s,a)])$，代替Q学习中的 $\max_a$ 操作。
- $s\leftarrow s'$
**end loop**



状态1 → 动作1 → 状态2 → 动作2 → 状态3 → 动作3 → ……

状态1 → 博弈1（矩阵） → 状态2 → 博弈2（矩阵） → 状态3 → 博弈3（矩阵） → ……

<!-- page: 99 -->

多智能体强化学习代表性方法与思路

完全去中⼼化⽅法

独⽴Q-Learning算法

Ø 每个智能体假设其他智能体策略是不变（未知）的，直接做Q学习

Ø 奖励不稳定问题、信⽤分配问题

99

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



对智能体 $i$，建设其他智能体策略是不变（但未知）的，直接做Q学习（原图「建设」）：
$$Q_i(s,a_i)\leftarrow Q_i(s,a_i)+\alpha\left(r(s,a_i,a_{-i})+\gamma\max_{a_i'}Q_i(s',a_i')-Q_i(s,a_i)\right)$$
环境给出的奖励信号实际基于联合动作。



<!-- page: 100 -->

多智能体强化学习代表性方法与思路

中⼼化训练分散式执⾏

100

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

集中训练、分布执行示意。虚线外框为训练，内框为执行：策略1、策略i、策略N 各自感知自身状态并决策自身动作。三个状态/动作模块分别将信息通过交叉连接传入所有价值评估（价值评估1、价值评估i、价值评估N）；价值评估向对应策略提供指导。原图注释：策略感知环境并执行动作决策时使用自身信息；策略获得的评估指导使用了全局的信息。

<!-- page: 101 -->

多智能体强化学习代表性方法与思路

中⼼化训练分散式执⾏

MADDPG（Multi-agent Deep Deterministic Policy Gradient）

101

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。



- 随机初始化每个智能体的Actor网络和Critic网络
- **for** 序列 $e=1\to E$ **do**
  - 初始化一个随机过程 $N$ 用于动作探索；
  - 获取所有智能体的初始观测 $\mathbf{x}$；
  - **for** $t=1\to T$ **do**:
    - 对于每个智能体 $i$，用当前的策略选择一个动作 $a_i=\mu_{\theta_i}(o_i)+\mathcal N_t$；
    - 执行动作 $a=(a_1,\ldots,a_N)$ 并且获得奖励 $r$ 和新的观测 $\mathbf{x}'$；
    - 把 $(\mathbf{x},a,r,\mathbf{x}')$ 存到经验回放池 $\mathcal D$ 中；
    - 从 $\mathcal D$ 中随机采样一些数据；
    - 对于每个智能体 $i$，中心化训练Critic网络
    - 对于每个智能体 $i$，训练自身的Actor网络
    - 对于每个智能体 $i$，更新目标Actor网络和目标Critic网络
  - **end for**
- **end for**



<!-- page: 102 -->

强化学习的实现环境与平台

OPENAI GYM

Ø OpenAI Gym: ⼀款⽤于研发和⽐较强化学习算法的⼯具包
Ø 主要⽀持 python

https://gym.openai.com/
⽂档:https://gym.openai.com/docs
代码:https://github.com/openai/gym

102

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。

强化学习实验环境拼图：小车沿山谷坡道移动并以山顶旗帜为目标；终端围棋（To play: black，Move 14，Komi 0.0，Handicap 0，Captures B:0 W:0，9×9棋盘）；蓝色背景街机飞行/射击游戏（200分）；探测器在崎岖地面两旗之间降落；序列输入/输出磁带任务（Total length of input instance: 4, step: 3；Observation Tape: BBA；Output Tape: BA；Targets: BA；Current reward 1.000；Cumulative reward 2.010）；棋盘格地面上的人形机器人；第一人称游戏场景；框内蓝色机械臂与红色目标点。各截图用作任务类型示例。

<!-- page: 103 -->

本 章 作 业

Ø 1、从本章提及的强化学习/多智能体强化学

习算法中，选择1种算法，编程实现，并分析
测试实验结果，并完成实验报告。

Outline

l 建议基于GYM平台来进行实现和应用
l 应用场景不限。

Ø 2、围绕下列两个问题，对该方向进行文献阅

读，形成文献阅读报告。同时课堂上将对这
两个问题开展讨论。

l 多智能体强化学习中，如何克服训练的训练效

率问题、不稳定性问题和信用分配问题？
l 大语言模型Agent是什么，为什么需要大语言

模型之间协作？

华南理工大学 SOUTH CHINA UNIVERSITY OF TECHNOLOGY 1934。
