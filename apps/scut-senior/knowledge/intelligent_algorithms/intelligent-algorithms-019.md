---
source_id: intelligent-algorithms-019
course_id: intelligent_algorithms
title: "9. 强化学习基础pr"
original_file: "学科资料/智能算法/智能算法PPT与笔记（开源）/9. 强化学习基础pr.pdf"
document_role: note
year: 
locator_type: page
---

# 9. 强化学习基础pr

<!-- page: 1 -->



智能算法及应用
9. 强化学习基础



<!-- page: 2 -->



人类不会通过死记硬背学习知识。能否让人工智能的学习过程更加拟合人类习惯？
强化学习（RL）。



<!-- page: 3 -->



|阶段|人类（打碎杯子）|人类（成绩提升）|强化学习（夹碎苹果）|强化学习（苹果稳定）|
|---|---|---|---|---|
|交互|打碎杯子|成绩提升|夹碎苹果|苹果稳定|
|反馈|受到惩罚|获得奖励|得到惩罚|得到奖励|
|分析|“打碎杯子”的收益小|“好成绩”的收益大|“面对苹果用大力度”的期望收益小|“面对苹果用当前力度”的期望收益大|
|学习|轻拿轻放|努力学习|减小力度|维持力度|



<!-- page: 4 -->

马尔可夫决策过程（MDP）：时间轴上，初始环境→环境状态→智能体→交互动作→新环境，同时环境产生奖励反馈→智能体观察新状态→交互动作→新环境……依次重复。

<!-- page: 5 -->



# 马尔可夫决策过程（Markov Decision Process, MDP）
- 状态（State）是对当前环境的一个概括。在超级玛丽的例子中，可以把屏幕当前的画面（或者最近几帧画面）看做状态。状态是用来做决策的唯一依据。状态空间（State Space）是指所有可能存在的状态的集合，记作字母S。
- 动作（Action）是指做出的决策。在超级玛丽的例子中，假设玛丽奥只能向左走、向右走、向上跳，那么动作就是左、右、上三者中的一种。动作空间（Action Space）是指所有可能的动作的集合，记作字母A。
- 奖励（Reward）是在智能体执行一个动作之后，环境返回给智能体的一个数值。奖励函数往往由我们自己来定义，奖励定义得好坏非常影响强化学习的结果。
图示动作空间 $\mathcal A=\{\text{左、右、上}\}$。



<!-- page: 6 -->



# 马尔可夫决策过程（Markov Decision Process, MDP）
MDP的过程就是智能体与环境交互（Agent Environment Interaction）的过程。指智能体观测到环境的状态s，做出动作a，动作a会改变环境的状态，环境反馈给智能体奖励r以及新的状态s'。
图示：环境→智能体提供状态s与奖励r；智能体→环境执行动作a。
- 策略函数（Policy Function）的意思是根据观测到的状态做出决策、控制智能体运动。策略函数$\pi:S\times A\to[0,1]$是一个条件概率密度函数：
$$\pi(a\mid s)=P(A=a\mid S=s).$$
输入是状态s和动作a，输出是一个0到1之间的概率值。智能体动作的随机性来源于策略函数。



<!-- page: 7 -->



# 马尔可夫决策过程（Markov Decision Process, MDP）
MDP的过程就是智能体与环境交互（Agent Environment Interaction）的过程。指智能体观测到环境的状态s，做出动作a，动作a会改变环境的状态，环境反馈给智能体奖励r以及新的状态s'。
图示：环境→智能体提供状态s与奖励r；智能体→环境执行动作a。
- 状态转移函数（State-Transition Function）是环境用于生成新的状态s'时用到的函数。它可以是确定的，但大多数情况下是随机的。随机状态转移函数记作$p(s'\mid s,a)$，它是一个条件概率密度函数：
$$p(s'\mid s,a)=P(S'=s'\mid S=s,A=a).$$
意思是如果观测到当前状态s以及动作a，那么p函数输出状态变成s'的概率。状态的随机性来源于状态转移函数。考虑所有动作的情况，可以将$s\to s'$状态转移函数记作：
$$p_\pi(s'\mid s)=\sum_{a\in\mathcal A}\pi(a\mid s)p(s'\mid s,a).$$
这个公式实际上是马尔可夫奖励过程（Markov Reward Process, MRP）中的状态转移函数。



<!-- page: 8 -->



# 马尔可夫决策过程（Markov Decision Process, MDP）
MDP的过程就是智能体与环境交互（Agent Environment Interaction）的过程。指智能体观测到环境的状态s，做出动作a，动作a会改变环境的状态，环境反馈给智能体奖励r以及新的状态s'。
图示：环境→智能体提供状态s与奖励r；智能体→环境执行动作a。
- 轨迹（Trajectory）是指一回合（Episode）游戏中，智能体观测到的所有的状态、动作、奖励：
$$s_1,a_1,r_1,s_2,a_2,r_2,s_3,a_3,r_3,\cdots$$
Rollout指从当前策略采样动作产生轨迹的过程。
图示$s_t\xrightarrow{a_t}s_{t+1}\xrightarrow{a_{t+1}}s_{t+2}\xrightarrow{a_{t+2}}s_{t+3}$，分别获得$r_t,r_{t+1},r_{t+2}$。



<!-- page: 9 -->



# 马尔可夫决策过程（Markov Decision Process, MDP）
MDP的过程就是智能体与环境交互（Agent Environment Interaction）的过程。指智能体观测到环境的状态s，做出动作a，动作a会改变环境的状态，环境反馈给智能体奖励r以及新的状态s'。
图示：环境→智能体提供状态s与奖励r；智能体→环境执行动作a。
- 回报（Return）是从当前时刻开始到一回合结束的所有奖励的总和，所以回报也叫做累计奖励（Cumulative Future Reward）。把t时刻的回报记作随机变量$U_t$，定义是这样的：
$$U_t=R_t+R_{t+1}+R_{t+2}+R_{t+3}+\cdots$$
在强化学习中，通常使用折扣回报（Discounted Return），给未来的奖励做折扣。
$$U_t=R_t+\gamma\cdot R_{t+1}+\gamma^2\cdot R_{t+2}+\gamma^3\cdot R_{t+3}+\cdots$$
这里的$\gamma\in[0,1]$叫做折扣率，是个超参数，需要手动调。



<!-- page: 10 -->



马尔可夫决策过程（Markov Decision Process, MDP）
强化学习的目标就是寻找一个策略，使得回报的期望最大化。
下棋的时候，你的目标是赢得一局比赛（回报），而非吃掉对方一个棋子（奖励）。



<!-- page: 11 -->



# 各类价值函数的定义
在线动作价值函数（On-Policy Action-Value Function）或称为动作价值函数、动作-状态价值函数：假设我们已经观测到状态$s_t$，而且做完决策选中动作$a_t$。对$U_t$关于变量$S_{t+1},A_{t+1},\cdots,S_n,A_n$求条件期望，得到
$$Q_\pi(s_t,a_t)=E_\pi[U_t\mid S_t=s_t,A_t=a_t].$$
第t时刻的动作价值函数$Q_\pi(s_t,a_t)$依赖于以下三个因素：
- 当前状态$s_t$。在超级玛丽的游戏中，如果玛丽奥当前已经接近终点，马上就能赢一局游戏，那么$Q_\pi(s_t,a_t)$就非常大。
- 当前动作$a_t$。如果玛丽奥做正确的动作，那么$Q_\pi(s_t,a_t)$就比较正常；如果玛丽奥的动作是跳下悬崖，那么$Q_\pi(s_t,a_t)$就会非常小。
- 策略函数$\pi$。策略决定未来$S_{t+1},A_{t+1},\cdots,S_n,A_n$的好坏。举个例子，顶级玩家相当于好的策略$\pi$，新手就相当于差的策略。让顶级玩家操作游戏，回报的期望非常高；换新手操作游戏，从相同的状态出发，回报的期望会很低。



<!-- page: 12 -->



# 各类价值函数的定义
- 在线动作价值函数（On-Policy Action-Value Function）或称为动作价值函数、动作-状态价值函数：假设我们已经观测到状态$s_t$，而且做完决策选中动作$a_t$。对$U_t$关于变量$S_{t+1},A_{t+1},\cdots,S_n,A_n$求条件期望，得到：
$$Q_\pi(s_t,a_t)=E_\pi[U_t\mid S_t=s_t,A_t=a_t].$$
- 在线状态价值函数（On-Policy State-Value Function）或直接称为状态价值函数：只依赖于策略$\pi$与当前状态$s_t$，用来衡量这两者的好坏。
$$V_\pi(s_t)=E_\pi[U_t\mid S_t=s_t].$$
$$V_\pi(s)=\sum_{a\in\mathcal A}\pi(a\mid s)\cdot Q_\pi(s,a)$$
$$Q_\pi(s,a)=R(s,a)+\gamma\sum_{s'\in\mathcal S}p(s'\mid s,a)V_\pi(s').$$



<!-- page: 13 -->



# 各类价值函数的定义
- 最优动作价值函数（Optimal Action-Value Function）用来排除掉策略$\pi$对动作价值的影响：
$$Q^*(s_t,a_t)=\max_\pi Q_\pi(s_t,a_t),\quad\forall s_t\in\mathcal S,a_t\in\mathcal A.$$
- 最优状态价值函数（Optimal State-Value Function）用来排除掉策略$\pi$对状态价值的影响：
$$V^*(s_t)=\max_\pi V_\pi(s_t),\quad\forall s_t\in\mathcal S.$$
$$V^*(s)=\max_aQ^*(s,a)$$
$$Q^*(s,a)=\max_\pi\left\{R(s,a)+\gamma\sum_{s'\in\mathcal S}p(s'\mid s,a)V_\pi(s')\right\}$$
$$=R(s,a)+\gamma\sum_{s'\in\mathcal S}p(s'\mid s,a)V^*(s').$$



<!-- page: 14 -->



# 贝尔曼方程
强化学习中的各类价值函数都可以借助贝尔曼方程（Bellman Equation），也称为贝尔曼期望方程（Bellman Expectation Equation），写成当前价值与未来价值的迭代形式。
- 我们以在线状态价值函数为例，推导过程如下：
$$V_\pi(s)=E_\pi[U_t\mid S_t=s]$$
$$=E_\pi[R_t+\gamma R_{t+1}+\gamma^2R_{t+2}+\cdots\mid S_t=s]$$
$$=E_\pi[R_t+\gamma U_{t+1}\mid S_t=s]$$
$$=E_\pi[R_t+\gamma V_\pi(S_{t+1})\mid S_t=s].$$
最后两行用到$E_\pi[U_{t+1}\mid S_t=s]=E_\pi[V_\pi(S_{t+1})\mid S_t=s]$，本质上是全期望定律$E[X]=E[E[X\mid Y]]$。
- 同理，在线动作价值函数的贝尔曼方程可推导为：
$$Q_\pi(s,a)=E_\pi[R_t+\gamma Q_\pi(S_{t+1},A_{t+1})\mid S_t=s,A_t=a].$$



<!-- page: 15 -->



# 贝尔曼方程
$$V(s)=\underbrace{R(s)}_{\text{immediate reward}}+\underbrace{\gamma\sum_{s'\in\mathcal S}p(s'\mid s)V(s')}_{\text{Discounted sum of future reward}}.$$
$$\begin{bmatrix}V(s_1)\\V(s_2)\\\vdots\\V(s_N)\end{bmatrix}=\begin{bmatrix}R(s_1)\\R(s_2)\\\vdots\\R(s_N)\end{bmatrix}+\gamma\begin{bmatrix}p(s_1\mid s_1)&p(s_2\mid s_1)&\cdots&p(s_N\mid s_1)\\p(s_1\mid s_2)&p(s_2\mid s_2)&\cdots&p(s_N\mid s_2)\\\vdots&\vdots&\ddots&\vdots\\p(s_1\mid s_N)&p(s_2\mid s_N)&\cdots&p(s_N\mid s_N)\end{bmatrix}\begin{bmatrix}V(s_1)\\V(s_2)\\\vdots\\V(s_N)\end{bmatrix}.$$
- 解析法：Bellman方程是一个线性方程组，理论上解可以直接求得解析解：
$$\mathbf V=\mathbf R+\gamma\mathbf P\mathbf V\Rightarrow\mathbf V=(\mathbf I-\gamma\mathbf P)^{-1}\mathbf R.$$
但因为矩阵求逆的计算复杂度为$O(N^3)$，当状态空间比较大时非常耗时。
- 迭代法：常用的迭代方法有：动态规划、蒙特卡洛评估、时序差分学习三类，后面我们会详细介绍。



<!-- page: 16 -->



## 贝尔曼方程
### 贝尔曼最优方程（Bellman Optimality Equation）
首先，回顾一下两个最优价值函数之间的关系：
$$V^*(s)=\max_a Q^*(s,a),\quad Q^*(s,a)=R(s,a)+\gamma\sum_{s'\in S}p(s'\mid s,a)V^*(s').$$
将第二个式子代入第一个即推导得到最优状态价值函数的贝尔曼方程；将第一个式子代入第二个即推导得到最优动作价值函数的贝尔曼方程。
- 状态价值函数的最优贝尔曼方程：
$$V^*(s)=\max_a\{R(s,a)+\gamma\sum_{s'\in S}p(s'\mid s,a)V^*(s')\}.$$
也可以写成期望的形式：
$$V^*(s)=\max_a\mathbb E_{s'\sim p(\cdot\mid s,a)}[R(s,a)+\gamma V^*(s')].$$
- 动作价值函数的最优贝尔曼方程：
$$Q^*(s,a)=R(s,a)+\gamma\sum_{s'\in S}p(s'\mid s,a)\max_{a'}Q^*(s',a').$$
也可以写成期望的形式：
$$Q^*(s,a)=\mathbb E_{s'\sim p(\cdot\mid s,a)}[R(s,a)+\gamma\max_{a'}Q^*(s',a')].$$



<!-- page: 17 -->



## 有模型（model-based）vs 无模型（model-free）
在马尔可夫决策过程（MDP）中，有五个关键元素：$S,A,P,R,\gamma$。
- S和A表示环境的状态空间和动作空间；
- P表示状态转移函数，$p(s'\mid s,a)$ 给出了智能体在状态s下执行动作a并转移到状态s'的概率；
- R代表奖励函数，$R(s,a)$ 给出了智能体在状态s执行动作a时环境返回的奖励值；
- $\gamma$ 表示奖励的折扣因子，用来给不同时刻的奖励赋予权重。
基于模型和无模型的区别在于，智能体是否利用环境模型（或称为环境的动力学模型），例如状态转移函数P和奖励函数R。



<!-- page: 18 -->



## 有模型（model-based）vs 无模型（model-free）
有模型方法可以进一步分为两类：
- 给定环境模型（Given the Model）的方法：智能体可以直接利用环境模型的奖励函数和状态转移函数。例如，在AlphaGo算法（Silver et al., 2016）中，围棋规则固定且容易用计算机语言进行描述，因此智能体可以直接利用已知的状态转移函数和奖励函数进行策略的评估和提升。
- 学习环境模型（Learn the Model）的方法：由于环境的复杂性或不可知性，我们很难描述整个动力系统的规律。此时智能体无法直接获取模型，可行的替代方式是先通过与环境交互学习环境模型，然后将模型应用到策略评估和提升的过程中。
  - 典型算法如Dyna（Sutton, 1991; Silver et al., 2008）在下面两步之间迭代：用当前的策略与环境交互收集数据，用数据来训练转移概率模型；利用学习到的模型生成虚拟数据，在虚拟环境上改进策略。
图示：智能体 → 决策行为 → 环境 → 模型学习 → 模型 → 通过模型规划进行策略学习 → 智能体。



<!-- page: 19 -->



## 有模型（model-based）vs 无模型（model-free）
无模型方法可以进一步分如下分类：
- 基于价值（Value-Based）的方法：这类方法都是要估计一个价值函数，然后根据价值函数选取最优策略。与前述动态规划方法不同的是，在使用贝尔曼方程时不能直接使用环境的状态转移函数，而是改为使用如下两类近似方法：
  - 蒙特卡洛（Monte Carlo, MC）方法：在环境中进行采样，将多次采样的平均结果作为价值函数的期望。
  - 时序差分（Temporal Difference, TD）方法：结合了蒙特卡洛的采样和动态规划的自举（bootstrapping），迭代地估计价值函数。
- 基于策略（Policy-Based）的方法：用一个参数化的方法来表示策略π，通过对策略进行迭代（优化参数），实现累积回报的最大化。



<!-- page: 20 -->



## 有模型（model-based）vs 无模型（model-free）
|方法|优点|缺点|
|---|---|---|
|有模型|交互更少；样本有效性高|依赖转移模型的建立；转移模型的准确度影响很大|
|无模型|无须环境先验知识；容易实现|样本利用率低；收敛速度慢|
目前，无模型方法是深度强化学习领域的主流方法，受到了广泛关注，也是我们接下来主要讨论的方法。



<!-- page: 21 -->



## 价值学习（Value-Based Learning）vs 策略学习（Policy-Based Learning）
价值学习通常是指学习最优价值函数 $Q^*(s_t,a_t)$。假如我们有了 $Q^*(s_t,a_t)$，智能体就可以根据 $Q^*(s_t,a_t)$ 来做决策，选出最好的动作。智能体的决策可以用这个公式表示：
$$a_t=\arg\max_{a\in A}Q^*(s_t,a).$$
如何去学习 $Q^*$ 函数呢？我们需要用智能体收集到的状态、动作、奖励，用它们作为训练数据，学习一个表格或一个神经网络，用于近似 $Q^*$。最有名的价值学习方法是Q-Learning和深度Q网络（DQN）。
策略学习（Policy-Based Learning）指的是学习策略函数 $\pi(a\mid s)$。假如我们有了策略函数，每次观测到一个状态 $s_t$，把它输入π函数，让π对所有动作做评价，得到概率值。智能体做随机抽样，然后执行选中的动作。如何去学习策略π呢？我们后面介绍策略梯度等方法。



<!-- page: 22 -->



## 价值学习（Value-Based Learning）vs 策略学习（Policy-Based Learning）
基于价值的方法通常意味着对动作价值函数 $Q_\pi(s,a)$ 的估计。最优策略通过选取最大值函数对应的动作得到，即 $\pi(s)=\arg\max_{a\in A} Q_\pi(s,a)$。
注意到我们一般选择估计Q函数而非V函数，因为我们的目标是选动作使得期望回报最大，所以使用Q函数会更直观一些。反之，如果使用V函数，我们的策略将会定义为：
$$\pi(s)=\arg\max_{a\in A}\{R(s,a)+\gamma\sum_{s'\in S}p(s'\mid s,a)V_\pi(s')\}.$$
但在无模型的情况下，$p(s'\mid s,a)$ 是不可知的。
基于价值的方法的优点在于采样效率相对较高，值函数估计方差小，不易陷入局部最优；缺点是它通常不能处理连续动作空间问题，且最终的策略通常为确定性策略而不是概率分布的形式。此外，深度Q网络等算法中的ε-贪心策略（ε-greedy）和max算子容易导致过估计的问题。常见的基于价值的算法包括Q-learning（Watkins et al., 1992）、深度Q网络（Deep Q-Network, DQN）（Mnihetal.,2015）及其变体。



<!-- page: 23 -->



## 价值学习（Value-Based Learning）vs 策略学习（Policy-Based Learning）
策略搜索方法通常直接用一个参数化的函数来表示策略 $\pi(a\mid s;\theta)$，然后寻找最优的参数θ，使得该策略的累积回报的期望最大。
$$\max J(\theta)=\mathbb E_S[V_\pi(S)]=\sum_{s\in S}\rho_\pi(s)\sum_{a\in A}\pi(a\mid s;\theta)Q_\pi(s,a).$$
其中 $\rho_\pi(s)$ 是策略π的状态密度函数，表示在策略π下出现状态s的概率。通常我们会采用策略梯度（policy gradient）类方法来求解最优的参数θ。
与基于价值的方法相比，基于策略的方法具有策略参数化简单、收敛速度快的优点，且适用于连续或高维的动作空间。一些常见的基于策略的算法包括策略梯度算法（Policy Gradient, PG）（Sutton et al., 2000）、信赖域策略优化算法（Trust Region Policy Optimization, TRPO）（Schulman et al., 2015）、近端策略优化算法（Proximal Policy Optimization, PPO）（Heess et al., 2017; Schulman et al., 2017）等。



<!-- page: 24 -->



## 价值学习（Value-Based Learning）vs 策略学习（Policy-Based Learning）
从上面可以看到在策略搜索方法中也涉及到Q值的估计，如果用时序差分来估计这一部分，就得到了另一类应用得很广泛的强化学习算法——演员评论家（Actor-Critic）算法（Konda et al., 2000; Sutton et al., 2000）。Actor-Critic方法结合了两种方法的优点，利用基于价值的方法学习Q值函数或状态价值函数V来提高采样效率（Critic），并利用基于策略的方法学习策略函数（Actor），从而适用于连续或高维的动作空间。
图示：System 向 Critic 传递 Reward 和 State，同时将 State 传给 Actor；Critic 向 Actor 提供 Value；Actor 产生 Action 返回 System。
Actor-Critic方法可以看作是基于价值的方法在连续动作空间中的扩展，也可以看作是基于策略的方法在减少样本方差和提升采样效率方面的改进。
但其本质上仍属于策略学习方法，why？



<!-- page: 25 -->



## 蒙特卡洛（Monte Carlo, MC）vs 时间差分（Temporal Difference, TD）
对于蒙特卡洛法来说，如果要求某一个状态的价值，只需要求出所有的完整序列中该状态出现时候的回报再取平均值即可。
$$V_\pi(s)=\mathbb E_\pi[U_t\mid S_t=s]\approx\operatorname{average}(U_t),\ \text{s.t. }S_t=s.$$



<!-- page: 26 -->



## 蒙特卡洛（Monte Carlo, MC）vs 时间差分（Temporal Difference, TD）
渐进式更新平均值（incremental mean）：在上面预测问题的求解公式里，我们有一个average的公式，意味着要保存所有该状态的收获值之和最后取平均。这样浪费了太多的存储空间。一个较好的方法是在迭代计算收获均值，即每次保存上一轮迭代得到的收获均值与次数，当计算得到当前轮的收获时，即可计算当前轮收获均值和次数，具体公式为：
$$V_\pi(s)\leftarrow V_\pi(s)+\frac1{N(s)}(U_t-V_\pi(s)).$$
其中N(s)为当前状态s出现的次数。
通过下面的公式就很容易理解推导过程：
$$\mu_k=\frac1k\sum_{j=1}^kx_j=\frac1k\left(x_k+\sum_{j=1}^{k-1}x_j\right)=\frac1k(x_k+(k-1)\mu_{k-1})=\mu_{k-1}+\frac1k(x_k-\mu_{k-1}).$$



<!-- page: 27 -->



## 蒙特卡洛（Monte Carlo, MC）vs 时间差分（Temporal Difference, TD）
有时候，尤其是海量数据做分布式迭代的时候，我们可能无法准确计算当前的次数N(s)，这时我们可以用一个系数α来代替，即
$$V_\pi(s)\leftarrow V_\pi(s)+\alpha(U_t-V_\pi(s)).$$
对应的，MC对动作价值函数的更新如下：
$$Q_\pi(s,a)\leftarrow Q_\pi(s,a)+\alpha(U_t-Q_\pi(s,a)).$$
其中α是控制更新速度的一个参数。



<!-- page: 28 -->



## 蒙特卡洛（Monte Carlo, MC）vs 时间差分（Temporal Difference, TD）
回顾蒙特卡洛方法中对价值函数的渐进式更新方法，我们可以归纳出一个更通用的公式：
$$\mathrm{newValue}\leftarrow\mathrm{oldValue}+\alpha(\mathrm{target}-\mathrm{oldValue}).$$
在蒙特卡洛方法中，上式的target为累积回报 $U_t$，需要玩完一整局游戏才能获得。
时序差分方法结合了蒙特卡洛的采样和动态规划中的自举，更快地产生预测。具体地，它将target设置为 $R(s,a)+\gamma V_\pi(S_{t+1})$，其中 $R(s,a)$ 采样得到，$V_\pi(S_{t+1})$ 依赖于价值函数估计本身，因此总体上target可以在单步时间内算出。
理解了以上内容，就很容易理解时序差分的价值函数迭代式子：
$$V_\pi(s)\leftarrow V_\pi(s)+\alpha(R(s,a)+\gamma V_\pi(S_{t+1})-V_\pi(s))$$
$$Q_\pi(s,a)\leftarrow Q_\pi(s,a)+\alpha(R(s,a)+\gamma Q_\pi(S_{t+1},A_{t+1})-Q_\pi(s,a)).$$
这个方法也被叫作TD(0)，或者是单步TD，因为它只对环境进行了单步的采样。



<!-- page: 29 -->



## 蒙特卡洛（Monte Carlo, MC）vs 时间差分（Temporal Difference, TD）
也可以通过将目标值改为在m步未来中的折扣回报和m步过后的估计状态价值来实现多步TD。一个有关单步TD、多步TD、蒙特卡洛之间的关系示意图如下：
- 单步TD目标（自举）：$\hat y_t=r_t+\gamma\hat q_{t+1}$。
- m步TD目标：$\hat y_t=\sum_{i=0}^{m-1}\gamma^ir_{t+i}+\gamma^m\hat q_{t+m}$。
- 观测到的回报（蒙特卡洛）：$u_t=\sum_{i=0}^{n-t}\gamma^ir_{t+i}$。
当m=1时，多步TD化为单步TD；当m=n−t+1时，化为蒙特卡洛。



<!-- page: 30 -->



## 蒙特卡洛（Monte Carlo, MC）vs 时间差分（Temporal Difference, TD）
|指标|蒙特卡洛|时间差分|
|---|---|---|
|偏差|0|>0|
|方差|高|低|
偏差与方差示意：Low Bias / High Bias 表示样本点簇中心是否偏离真值；Low Variance / High Variance 表示点簇紧密或分散。四种组合：低偏差低方差（紧密围绕中心），低偏差高方差（围绕中心分散），高偏差低方差（偏离中心且紧密），高偏差高方差（偏离中心且分散）。
蒙特卡洛方法：
- 好处是无偏性：直接估算到一个回合结束累计的回报，这也正是状态值的定义，它是没有偏差的。
- 坏处是方差大：由于不同回合的经过和结果都不同，不同回合中积累到最后的回报会有较大的方差。
时间差分方法（自举）：
- 好处是方差小：单步TD的随机性只来自于 $S_{t+1}$ 和 $A_{t+1}$，而回报 $U_t$ 的随机性来自于 $S_{t+1},A_{t+1},\cdots,S_n,A_n$。很显然，单步TD的随机性较小，因此方差较小。用自举的训练价值网络，收敛比较快。
- 坏处是有偏差：它的目标值是由自举法估计得到的，误差会在迭代时间步之间向后传递。例如，如果是估计最优价值函数，由于最大化操作的存在，容易导致高估问题。



<!-- page: 31 -->



## 在线策略（On-Policy）vs 离线策略（Off-Policy）
- 在强化学习中，我们让智能体与环境交互，记录下观测到的状态、动作、奖励，用这些经验来学习一个策略函数。在这一过程中，控制智能体与环境交互的策略被称作行为策略。行为策略的作用是收集经验（Experience），即观测的环境、动作、奖励。
- 用来评估和提升的策略叫做目标策略。在结束训练之后，用这个目标策略来控制智能体。
在线策略是指用相同的行为策略和目标策略，常见的方法是Sarsa算法。
Sarsa算法是一种同策略的时序差分类型算法，这个名字是 State-Action-Reward-State-Action 的缩写，它根据当前策略选择一个动作a并执行，然后使用环境反馈的数据更新当前策略。Sarsa优化的是动作价值函数，迭代更新公式如下：
$$Q(S_t,A_t)\leftarrow Q(S_t,A_t)+\alpha[R_t+\gamma Q(S_{t+1},A_{t+1})-Q(S_t,A_t)].$$
此处的 $A_t$ 和 $A_{t+1}$ 动作都是通过基于Q值的ε-greedy方法来选择的。
$$a_t=\begin{cases}\arg\max_aQ(s_t,a),&\text{以概率 }1-\varepsilon;\\\text{均匀抽取A中的一个动作},&\text{以概率 }\varepsilon.\end{cases}$$



<!-- page: 32 -->



## 在线策略（On-Policy）vs 离线策略（Off-Policy）
- 在强化学习中，我们让智能体与环境交互，记录下观测到的状态、动作、奖励，用这些经验来学习一个策略函数。在这一过程中，控制智能体与环境交互的策略被称作行为策略。行为策略的作用是收集经验（Experience），即观测的环境、动作、奖励。
- 用来评估和提升的策略叫做目标策略。在结束训练之后，用这个目标策略来控制智能体。
离线策略是指用不同的行为策略和目标策略，常见的方法比如Q-Learning算法。
Q-Learning优化的是最优动作价值函数，遵循如下更新规则：
$$Q(S_t,A_t)\leftarrow Q(S_t,A_t)+\alpha[R_t+\gamma\max_{A_{t+1}}Q(S_{t+1},A_{t+1})-Q(S_t,A_t)].$$
此处的 $A_t$ 是通过基于Q的ε-greedy方法来采样得到的。注意 $A_{t+1}$ 是通过greedy方式选择的，此处与Sarsa不同，相当于无需最后一个“a”-action。也就是说，Q-Learning中的行为策略也是ε-greedy，但是目标策略是greedy策略。



<!-- page: 33 -->



## 在线策略（On-Policy）vs 离线策略（Off-Policy）
离线策略的好处是可以用行为策略收集经验，把 $(s_t,a_t,r_t,s_{t+1})$ 这样的四元组记录到一个数组里，在事后反复利用这些经验去更新目标策略。这个数组被称作经验回放数组（Replay Buffer），这种训练方式被称作经验回放（Experience Replay）。
注意，经验回放只适用于离线策略，不适用于在线策略，其原因是收集经验时用的行为策略不同于想要训练出的目标策略。
|算法|价值函数|策略（原表）|经验回放|
|---|---|---|---|
|Q学习|近似 $Q^*$|在线策略|可以使用经验回放|
|SARSA|近似 $Q_\pi$|离线策略|不能使用经验回放|
图示：行为策略与环境相互传递动作 $a_t$ 和状态/奖励 $s_t,r_t$，收集经验 $(s_1,a_1,r_1,s_2),(s_2,a_2,r_2,s_3),\ldots$，进入经验回放数组，再训练目标策略。
注：原表中Q学习、SARSA的在线/离线标签与前文定义相反，疑为笔误。


