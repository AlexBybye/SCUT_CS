---
source_id: intelligent-algorithms-010
course_id: intelligent_algorithms
title: "13. 基于学习的优化pr"
original_file: "学科资料/智能算法/智能算法PPT与笔记（开源）/13. 基于学习的优化pr.pdf"
document_role: note
year: 
locator_type: page
---

# 13. 基于学习的优化pr

<!-- page: 1 -->

智能算法及应用

13. 基于学习的优化

































































































[标题残片，原图上下裁断，完整标题不可辨认]。水印：智能算法及应用@华南理工大学2025。























<!-- page: 2 -->

算法设计
算法运行
优化结果
实际问题
问题建模

1.

2.



计算机（显示器、主机和键盘）图标，代表自动算法设计或执行的计算机。

人工操作计算机的图标，代表人工设计或调试算法。

人工操作计算机的图标标有红色叉号，表示不依赖人工设计/操作。

计算机图标（上边缘为前一幅图的残片）。

人工操作计算机的图标。

人工操作计算机的图标标有红色叉号。

计算机图标（上边缘为前一幅图的残片）。

数据库/数据存储图标。

<!-- page: 3 -->

没有免费的午餐定理（No Free Lunch Theorem）

我们前面已经学习了非常多的优化
算法和变种……

但No Free Lunch 定理告诉我们，对
于任何优化算法，在所有可能的问
题上进行平均，其性能是一样的。
这意味着没有一个万能的优化算法
（参数）可以在所有问题上都表现
得最好。因此，为了在特定问题上
取得最优的优化效果，我们需要根
据问题的特性设计合适的算法（参
数）。

3

No Free Lunch 示意图：纵轴Performance（性能），横轴Type of Problem（问题类型）。Method A在一类问题上有局部性能高峰，Method B在另一类问题上具有更高且更窄的性能峰值，二者在其余问题上的性能较低；Method C性能为一条恒定水平线。用于说明不同算法擅长不同类型的问题，没有算法在所有问题上普遍占优。



<!-- page: 4 -->

设计算法的方法

1.
Rule-based Approaches

经验法则方法基于领域专家的经验和知识，设计优化算法的规则。例如，对于某
些类型的问题，经验告诉我们某些算法设计策略通常表现较好。

简单直接；易于理解和实现
依赖于专家的经验，可能存在主观性；难以适应复杂和多变的问题

2.
Meta-learning

元学习利用机器学习方法，根据以往问题和算法的表现，设计新的优化算法。这
个过程包括特征提取、数据获取、模型训练和预测等步骤。

能够自动化设计算法，适应性强；不依赖于专家的经验
需要大量的历史数据和计算资源；模型的准确性和可靠性取决于数据质量
和模型的选择

4



<!-- page: 5 -->

基于学习的优化（Learning to optimize, L2O）

Neural Combinatorial Optimization
利用神经网络/
深度学习直接产生组合优化问题的候选解，在近年来得到了广泛关注，
并取得了长足进步。

5

Neural Combinatorial Optimization策略网络自回归生成过程：输入<START>送入第一policy network，输出动作a₁；同一policy network在后续各步基于前一步传递的信息及已生成动作，依次生成a₂、a₃、…、a_M，组成轨迹τ=(a₁,a₂,…,a_M)。图用虚线表示连续策略网络步骤，用弧形反馈表示前一步生成结果传给下一步。



<!-- page: 6 -->

基于学习的优化（Learning to optimize, L2O）

但当我们面对的是连续空间的优化问题、尤其是复杂的黑箱优化问题时：

•
泛化性能（任务、
维度）有局限性
•
优化步长受限

Y. Chen et al. Learning to Learn without Gradient Descent by Gradient Descent, ICML 2017.

6

RNN学习优化示意：连续时刻的RNN串联，以前一时刻隐藏状态h及输入x、y为输入，输出当前隐藏状态；每步隐藏状态经函数f产生该步输出，并将该步x、y一同反馈作为下一时刻输入。图中第一步输入h_(t−2)、x_(t−2)、y_(t−2)，输出h_(t−1)，函数f产生y_(t−1)；第二步产生h_t、x_t、y_t，第三步产生h_(t+1)、y_(t+1)。各时刻f输出另外连向共同Loss节点。虚线为时间步边界。



<!-- page: 7 -->

基于学习的优化（Learning to optimize, L2O）

OPRO: Optimization by Prompting

C. Yang, X. Wang, Y. Lu, H. Liu, Q. V. Le, D. Zhou, and X. Chen,
Large language models as optimizers, arXiv preprint arXiv:2309.03409, 2023.

7

OPRO（Optimization by Prompting）迭代优化框图：meta-prompt包含solution-score pairs（解与分数配对）和task description（任务描述），输入LLM as optimizer（大语言模型优化器）；优化器产生generated solutions（生成的候选解），候选解一方面送objective function evaluator（目标函数评估器），生成scores（分数）反馈到meta-prompt；另一方面候选解自身也反馈到meta-prompt，构成迭代。结束后return top solutions when finish（返回最佳解）。



<!-- page: 8 -->

基于学习的优化（Learning to optimize, L2O）

LMEA: LLM-Driven Evolutionary Algorithm

S. Liu, C. Chen, X. Qu, K. Tang, and Y.-S. Ong, Large language models as evolutionary
optimizers, arXiv preprint arXiv:2310.19046, 2023.

8



流程：Initialization → LLM〔Selection→Crossover→Selection〕→Termination，LLM步骤循环并与Prompt for LLM相互关联。

## Prompt for LLM
### Description of problem and solution properties
You are given a list of points with coordinates: {points}. Your task is to find a trace, with the shortest possible length, that traverses each point exactly once.

### In-context examples (population)
Below are some previous traces and their lengths. The traces are arranged in descending order based on their lengths, where lower values are better.

{trace 1} {Length of trace 1}
{trace 2} {Length of trace 2}
{trace 3} {Length of trace 3}
…
{trace N} {Length of trace N}

### Task instructions
Please follow the instruction step-by-step to generate new traces:
1. Select two traces from the above traces.
2. Crossover the two traces chosen in Step 1 and generate a new trace
3. Mutate the trace generated in Step 2 and generate a new trace
4. Keep the trace generated in Step 3, repeat Step 1, 2, 3, until you have {N} generated traces.
Directly give me all the chosen traces at step 1, bracketed them with <selection> and </selection>, and all the generated traces at step 3, bracketed them with <res> and </res>. Not any explanation needed.





<!-- page: 9 -->

元黑箱优化（Meta-Black-Box Optimization, MetaBBO）

Mathematically:

/generation

ܦ: optimization task distribution
ߨఏ: meta level control policyܴ

௧: performance gain at lower level

9

Meta Training（外层）：Meta-Level Optimizer 向 Inner Optimization 下发 Configuration，接收 Meta obj。Inner Optimization（内层）：Low-Level Optimizer 向 Optimization Problem 输出 Solution，接收 Target obj。

原裁切仅可见 `…eration`、`D: optimization task distribu…`，其余为水印及不完整箭头。

<!-- page: 10 -->

元黑箱优化（Meta-Black-Box Optimization, MetaBBO）

从学习方式上来划分：

•
强化学习（Reinforcement Learning）

•
神经进化（Neuroevolution）

/generation

•
监督学习（Supervised Learning）

•
上下文学习（In-Context Learning）

10

Meta Training（外层）：Meta-Level Optimizer 向 Inner Optimization 下发 Configuration，接收 Meta obj。Inner Optimization（内层）：Low-Level Optimizer 向 Optimization Problem 输出 Solution，接收 Target obj。

原裁切仅见 `…eration`、`监督学习（Supervis…`，其余为水印与不完整图形。

<!-- page: 11 -->

元黑箱优化（Meta-Black-Box Optimization, MetaBBO）

从功能角度来划分：

•
算法选择（Algorithm Selection）

•
算法配置（Algorithm Configuration）

/generation

•
算法组装(Algorithm Composition)

•
算法生成(Algorithm Generation)

11

Meta Training（外层）：Meta-Level Optimizer 向 Inner Optimization 下发 Configuration，接收 Meta obj。Inner Optimization（内层）：Low-Level Optimizer 向 Optimization Problem 输出 Solution，接收 Target obj。

原裁切仅见 `…eration`、`算法组装（Algorithm…`，其余为水印与不完整箭头。

<!-- page: 12 -->

算法选择（Algorithm Selection）

RL-DAS: Reinforcement Learning based Dynamic Algorithm Selection

H. Guo (学生), Y. Ma, Z. Ma, J. Chen, X. Zhang, Z. Cao, J. Zhang, and Y.-J. Gong . Deep Reinforcement Learning for
Dynamic Algorithm Selection: A Proof-of-Principle Study on Differential Evolution, IEEE TSMC-Systems, 2024.

12



## RL-DAS
Evolution / Optimization Time Horizon：在t=0，Problem及Population 0→Extract→State Feature→Input→RL-DAS→Select→Algorithm Pool（Algorithm 1…Algorithm L）→Output→Algorithm i（Mutation、Crossover、Evaluation、…）。Algorithm i同时接收Problem/Population 0，产出Problem/Population 1（t=1）。重复迭代，在t=T−1，Problem/Population T−1提取状态特征供RL-DAS选择Algorithm j（Mutation、Crossover、Evaluation、…），结合原种群产生Problem/Population T（t=T）。





<!-- page: 13 -->

算法选择（Algorithm Selection）

13



|维度|案例|RL-DAS Descent|RL-DAS FEs|AS* Descent|AS* FEs|
|---|---|---|---|---|---|
|10D|C1|1.000|1.127e5|1.000 ≈|1.139e5 −|
|10D|C2|0.860|2.000e5|0.856 −|2.000e5 ≈|
|10D|C3|0.956|2.000e5|0.954 −|2.000e5 ≈|
|10D|C4|1.000|2.000e5|1.000 ≈|2.000e5 ≈|
|10D|C5|1.000|1.996e5|1.000 ≈|1.945e5 +|
|10D|C6|0.994|2.000e5|0.993 ≈|2.000e5 ≈|
|10D|C7|1.000|2.000e5|1.000 ≈|2.000e5 ≈|
|10D|C8|0.805|1.821e5|0.799 −|1.865e5 −|
|10D|C9|0.902|1.882e5|0.899 −|1.884e5 ≈|
|10D|C10|0.888|1.914e5|0.886 −|1.917e5 ≈|
|10D|C11|0.939|1.903e5|0.937 −|1.870e5 +|
|20D|C1|1.000|3.547e5|1.000 ≈|3.635e5 −|
|20D|C2|0.765|1.000e6|0.757 −|1.000e6 ≈|
|20D|C3|0.969|1.000e6|0.965 −|1.000e6 ≈|
|20D|C4|1.000|1.000e6|1.000 ≈|1.000e6 ≈|
|20D|C5|1.000|1.000e6|1.000 ≈|1.000e6 ≈|
|20D|C6|0.979|1.000e6|0.976 −|1.000e6 ≈|
|20D|C7|1.000|1.000e6|1.000 ≈|1.000e6 ≈|
|20D|C8|0.796|8.489e5|0.789 −|8.763e5 −|
|20D|C9|0.875|1.000e6|0.871 −|1.000e6 ≈|
|20D|C10|0.897|1.000e6|0.894 −|1.000e6 ≈|
|20D|C11|0.929|9.231e5|0.926 −|8.973e5 +|

末行 RL-DAS：-/-/-；AS*：15/6/1。





<!-- page: 14 -->

算法配置（Algorithm Configuration）

GLEET: Generalizable Learning-based Exploration-Exploitation Tradeoff

State：Optimization status

Test data

Train
data

Environment

BBO problem

Reward
Problem

DRL agent

Optimize

PBO pardigm

Action：EET configuration

基于问题集合进行训练

联合控制种群中个体
（网络每步输出NxM个参数）

Z. Ma (学生), J. Chen, H. Guo, Y. Ma, Y.-J. Gong, “Auto-configuring Exploration-Exploitation Tradeoff in
Evolutionary Computation via Deep Reinforcement Learning,” GECCO 2024.

14

原裁切可见 `data`、`BBO problem`，从蓝色数据方块向问题的箭头；其余被截断与水印覆盖。

<!-- page: 15 -->

算法配置（Algorithm Configuration）

15

![image](../_visuals/a0a448ed69f6e4af91233209fd7a758197dc6288f39d207c2607c9778de8dde6.jpg)

(b) Difficult problem。三维柱图：Frequency（0~30）、Optimization Step（1,10,100,500,1400,1800）、Exploitation ↔ Exploration。多组彩色频数柱及橙色演化方向箭头。



![image](../_visuals/59b0c111af143b2bb5112896766d7ea356b0e5d1751b735ce087ca5c4acec584.jpg)

(a) Simple problem。三维柱图：Frequency（0~40）、Optimization Step（1,10,100,500,1400,1800）、Exploitation ↔ Exploration。彩色频数柱及橙色路径。





<!-- page: 16 -->

算法组装(Algorithm Composition)

ALDe: Autoregressive Learning-based Designer

Q. Zhao, T. Liu, B. Yan, Q. Duan, J. Yang, Y. Shi. Automated Metaheuristic Algorithm Design with Autoregressive
Learning. arXiv preprint arXiv:2405.03419, 2024.

16



算法序列生成框架：target problem→Problem Embedding；algorithm's sequence representation→Sequence Embedding；二者Concat并叠加Positional Encoding，输入Transformer（Multi-Head Attention→Add & Norm→Feed-Forward→Add & Norm→Linear，两个Add & Norm均有跳接）；再经过Masked Sampling输出下一个序列元素，反馈至algorithm's sequence representation。



$$
A=(S_1,S_2,\dots),\quad
S_l=(a^{\mathrm{comp}},a^{\mathrm{param}_1},\dots,a^{\mathrm{param}_C},a^{\mathrm{ptr}},a^{\mathrm{cond}}),\quad
l=1,2,\dots.
$$



<!-- page: 17 -->

算法组装(Algorithm Composition)

17



|函数|ILS|SA|TS|GA|Alg*|
|---|---|---|---|---|---|
|F1|609.40 ± 2.87E+00|371.90 ± 3.24E+01|394.30 ± 1.75E+02|452.63 ± 7.96E+00|625.00 ± 0.00E+00|
|F2|93.67 ± 8.97E+01|15.60 ± 8.94E+00|161.90 ± 2.66E+01|54.40 ± 3.14E+00|158.67 ± 2.29E+01|
|F3|192550.47 ± 1.13E+05|119547.47 ± 4.26E+06|142345.33 ± 1.77E+07|146910.90 ± 1.27E+06|195625.00 ± 0.00E+00|
|F4|312.00 ± 0.00E+00|201.60 ± 1.87E+01|236.47 ± 6.59E+01|250.83 ± 3.80E+00|312.00 ± 0.00E+00|
|F5|555.37 ± 1.96E+00|337.10 ± 1.60E+01|361.43 ± 9.59E+01|413.83 ± 1.17E+01|562.00 ± 0.00E+00|
|F6|203.80 ± 5.34E+00|143.67 ± 7.82E+00|181.13 ± 1.66E+01|170.33 ± 2.30E+00|207.90 ± 9.31E-02|
|F7|504.17 ± 3.35E+01|380.50 ± 1.87E+01|488.50 ± 5.93E+01|386.30 ± 2.01E+01|510.57 ± 2.29E+01|
|F8|303.40 ± 1.28E+00|186.43 ± 8.81E+00|156.80 ± 3.49E+01|227.47 ± 1.77E+00|314.00 ± 0.00E+00|
|F9|591.40 ± 1.26E+02|368.67 ± 2.91E+01|314.93 ± 1.38E+02|452.23 ± 8.81E+00|625.00 ± 0.00E+00|
|F10|367.00 ± 3.72E+01|368.33 ± 2.71E+01|316.67 ± 1.26E+02|450.87 ± 1.06E+01|598.50 ± 5.58E+01|
|F11|92.67 ± 3.05E+02|14.63 ± 1.20E+01|160.40 ± 1.91E+02|54.20 ± 6.58E+00|161.87 ± 5.10E+01|

灰底标记：F1 Alg*，F2 TS，F3 Alg*，F4 ILS和Alg*，F5–F10 Alg*，F11 TS和Alg*。





|函数|ILS|SA|TS|GA|Alg*|
|---|---|---|---|---|---|
|F12|93.90 ± 1.20E+02|14.03 ± 1.43E+01|163.23 ± 1.96E+02|55.10 ± 6.30E+00|164.20 ± 3.95E+01|
|F13|23.57 ± 9.61E+01|17.37 ± 9.83E+00|7.20 ± 4.06E+01|44.07 ± 3.58E+00|89.63 ± 9.07E+00|
|F14|17.30 ± 2.04E+01|11.97 ± 1.30E+01|4.37 ± 8.90E+00|44.43 ± 4.74E+01|47.57 ± 4.19E+01|
|F15|12.17 ± 1.11E+01|8.93 ± 3.58E+00|4.60 ± 6.11E+00|28.30 ± 2.29E+00|35.20 ± 1.08E+01|
|F16|18.27 ± 3.99E+01|13.83 ± 5.87E+00|7.40 ± 2.94E+01|52.73 ± 6.55E+00|67.83 ± 1.08E+01|
|F17|16.00 ± 7.93E+00|12.87 ± 9.15E+00|5.33 ± 4.89E+00|42.27 ± 4.30E+01|44.27 ± 1.44E+02|
|F18|3.73 ± 1.30E-02|1.87 ± 2.18E-03|3.73 ± 1.27E-02|1.51 ± 1.32E-03|4.28 ± 1.43E-02|
|F19|542.60 ± 6.96E+01|376.20 ± 2.33E+01|474.13 ± 1.68E+02|401.13 ± 8.81E+00|593.00 ± 2.43E+01|
|F20|1052.33 ± 1.64E+02|708.13 ± 6.07E+01|866.53 ± 1.82E+02|762.00 ± 5.85E+01|1110.47 ± 5.18E+02|
|F21|1581.93 ± 5.57E+02|1039.20 ± 7.84E+01|1289.40 ± 4.46E+02|1129.07 ± 6.17E+01|1724.13 ± 4.42E+02|
|F22|247.50 ± 1.78E+01|-77674.60 ± 5.44E+07|-39790.03 ± 7.27E+07|-55636.10 ± 4.60E+06|273.67 ± 2.40E+01|
|F23|-216.90 ± 4.33E+03|-20644.67 ± 4.71E+05|-18885.37 ± 1.28E+06|-13670.17 ± 6.85E+04|23.47 ± 2.57E-01|

灰底标记：F12 TS及Alg*；F13–F23 Alg*。





<!-- page: 18 -->

算法生成(Algorithm Generation)

SYMBOL: Generating Symbolic Equations for Black-Box Optimizer Learning

Traditional BBO optimizer

General workflow

of BBO optimizer

Human-

ݔ௧ݔ௧ାଵ

crafted

rules

ݔ௧

动态
算法迭代公式：
•
不依赖专家先验
•
更好的灵活性和自适应性
•
更好的可解释性
•
更好的可扩展性

MetaBBO for Auto-Configuration

Human-

Config

Neural
Network

Update

ݔ௧ݔ௧ାଵ

crafted

rule

rules

MetaBBO for Candidate Solution Proposal

ݔ௧ାଵ

Neural
Network

ݔ௧ݔ௧ାଵ

No

Terminate?

SYMBOL

Yes

symbolic update rule

Neural
Network
x* - 0.18 xr

ݔ௧ݔ௧ାଵ

J. Chen (学生), Z. Ma, H. Guo, Y. Ma, J. Zhang,
and Y.-J. Gong, SYMBOL: Generating Flexible
Black-Box Optimizers through Symbolic
Equation Learning, ICLR 2024.

ݔ∗

⨁

18

残片可读：`MetaBBO for Auto Configuration`，`Human-`，其余图框和中文仅露出字的部分，无法辨全。

<!-- page: 19 -->

算法生成(Algorithm Generation)

19

原裁切图中可辨：`The generated symbolic tree of the pre-order`；编号1的加号根节点及蓝、橙节点部分，余内容未载于该残片。

原裁切可辨：`The Symbolic Equation Generator (SEG)`；`population`（其余截断）。



### The Symbolic Equation Generator (SEG)
架构图片段综合：基础符号集S包含运算符 $+,-,\times$ 与操作数 $x,x^*,x^-,x_i^*,c,\Delta x,x_r$。通过 Fitness Landscape Analysis（FLA）分析当前种群，将得到的状态和初始隐状态 $h_0$ 送入多个依次连接的 LSTM。生成过程中通过 Vectorized Tree Embedding（VTE）嵌入当前符号表达式树、以 Softmax 获得 token 分布并采样 token $\tau_i$；遇常数符号c时通过 FF layers 现场推断具体常数值，图示 $c=0.8\times10^0$（mantissa 0.8，exponent 0）。生成的树经前序遍历得到更新规则。例：根为+，左子节点 $x^*$，右子节点−（右分支示意），乘法节点连接0.8和 $x_r$，最终解释的更新规则为 $x^*-0.8x_r$。
The lower level update process：Population $(x,f(x))$ → FLA → The SEG → generate → 更新规则 → $x=x+(x^*-0.8\times x_r)$（Advance population），循环回到种群。



Sampled token $\tau_i$：图示抽取 +、$x^*$、c、…、$x_r$，右侧箭头指向生成的 symbolic tree 的 pre-order traversal；可见节点2=$x^*$、节点3=−。

多个蓝色 token 分布柱及向上箭头；on-the-fly（现场推断）；节点5的常数0.8。

VTE（重复嵌入）、两个 FF layer 及 VTE；右侧为 Population，种群个体 x 和适应度 f(x)。

Infer the concrete（续：constant value on-the-fly）；从 token distribution 向上进行采样，右侧为生成树局部。

FF layer 的下部和向上输入箭头；右侧 Population 向下连接 FLA。

Token distribution through（续：Softmax），蓝色柱状表示多个候选 token 的概率分布。constant value on-the-fly。右侧 The interpreted update rule $\tau$，生成树第4节点为乘法 $\times$。

Symbolic expression tree 的节点逐步生成、边框表示各阶段，右侧 FLA 向下连接后续模块。

Softmax；分布条及箭头；生成树第5节点0.8、第6节点 $x_r$，解释后的更新规则 $x^*-0.8\times x_r$。

Symbolic expression tree；null root；$c=0.8\times10^0$，mantissa、exponent。The SEG — generate（生成符号规则）。

Basis symbol set S: operators: $+,-,\times$; operands: $x,x^*,x^-,x_i^*,c,\Delta x,x_r$。右侧为生成的符号树（The generated symbolic tree，续后）。

$x=x+(x^*-0.8\times x_r)$，Advance population（推进种群）。左侧符号表达式树的各阶段边界。

初始隐状态 $h_0$ 传给 LSTM，再顺序连接多个 LSTM（中间省略若干层）；红虚线框表示常数推断阶段。

<!-- page: 20 -->

算法生成(Algorithm Generation)

Fitness Landscape Analysis

20



### Fitness Landscape Analysis
|Category|State|Formula|Notes|
|---|---|---|---|
|Population|$s_1$|$\operatorname{mean}_{i,j}\|x_i^{(t)}-x_j^{(t)}\|_2$|Average distance between any pair of individuals in current population.|
|Population|$s_2$|$\operatorname{mean}_i\|x_i^{(t)}-x^{*,(t)}\|_2$|Average distance between each individual and the best individual in $t$th generation.|
|Population|$s_3$|$\operatorname{mean}_i\|x_i^{(t)}-x^*\|_2$|Average distance between each individual and the best-so-far solution.|
|Objective|$s_4$|$\operatorname{mean}_i(f(x_i^{(t)})-f(x^*))$|Average objective value gap between each individual and the best-so-far solution.|
|Objective|$s_5$|$\operatorname{mean}_i(f(x_i^{(t)})-f(x^{*,(t)}))$|Average objective value gap between each individual and the best individual in $t$th generation.|





|Category|State|Formula|Notes|
|---|---|---|---|
|Objective|$s_6$|$\operatorname{std}_i(f(x_i^{(t)}))$|Standard deviation of the objective values of population in $t$th generation, a value equals 0 denotes converged.|
|Time Stamp|$s_7$|$(T-t)/T$|The potion of remaining generations, T denotes maximum generations for one run.|
|Time Stamp|$s_8$|$st/T$|st denotes how many generations the optimizer stagnates improving.|
|Time Stamp|$s_9$|$\begin{cases}1&\text{if } f(x^{*,(t)})<f(x^*)\\0&\text{otherwise}\end{cases}$|Whether the optimizer finds better individual than the best-so-far solution.|



$s_3=\operatorname{mean}_i\|x_i^{(t)}-x^*\|_2$；解释续句：and the best-so-far solution。完整行见Fitness Landscape Analysis表。

<!-- page: 21 -->

算法生成(Algorithm Generation)

Vectorized Tree Embedding
Symbol Set

operators:

＋
－
×

∗
c
∆ݔ
ݔ௥

ݔ
ݔ∗ݔ௜

operands:ݔି

The symbols are sufficient for deriving
many well-known optimizers such as

DE:

PSO:

21



|Tokens|Binary code|Tokens|Binary code|
|---|---|---|---|
|$+$|0001|$\times$|0010|
|$-$|0011|$c$|0100|
|$x$|0101|$x^*$|0110|
|$x_-$|0111|$\Delta x$|1000|
|$x_r$|1001|$x_i^*$|1010|





Vectorized Tree Embedding (VTE) 示例。根节点1为+，左子节点2为 $x^*$，右子节点3为$\times$；节点2的左右子节点4、5均为空；节点3的左子节点6为c，右子节点7为?（尚未生成）。按节点编号1～7编码为：
|1|2|3|4|5|6|7|
|---|---|---|---|---|---|---|
|0001|0110|0010|0000|0000|0100|0000|



$\Delta x$ 对应二进制1000；operands: $x,x^*,\ldots$。

<!-- page: 22 -->

算法生成(Algorithm Generation)

Masks for streamlined generation

Constance Inference

c

＋

Infer the concrete

5
2

constant value

on-the-fly

＋

LSTM

x
-

FF
layer

FF
layer

VTE

x

...

0.8
0ܿ
=
10
´

Set the violated tokens
with a sample probability of 0.

mantissaexponent

22

Masks for streamlined generation 片段：被排除的 token 用红色叉标记，右侧蓝色柱状为概率分布。违反约束的 token 的采样概率设为0。

<!-- page: 23 -->

算法生成(Algorithm Generation)

23

- SYMBOL-S: Synergized learning of the above two.

$$R_{\mathrm{explore}}(\tau^{(t)},f)=(-1)\cdot\frac{y^{*,(t)}-y^{\mathrm{opt}}}{y^{*,(0)}-y^{\mathrm{opt}}}.$$

$$R_{\mathrm{synergized}}(\cdot)=\hat R_{\mathrm{explore}}(\cdot)+\lambda R_{\mathrm{guided}}(\cdot).$$

探索奖励的分母为 $y^{*,(0)}-y^{\mathrm{opt}}$，完整式已见前面的 $R_{\mathrm{explore}}$。

![必要图示](../_visuals/41869fb002432657185239e404c0b392e75830af2919d3558cef55b8b3a20656.png)

Epoch vs Norm. Performance。横轴Epoch 0–100；纵轴Norm. Performance约0.88–0.96。SYMBOL-G（绿）、SYMBOL-E（橙）、SYMBOL-S（蓝）、Teacher（黑虚线约0.94）。蓝色和绿色训练后期普遍超过Teacher，其中蓝色最终约0.96，绿色约0.95，橙色约0.93。原图带阴影显示各训练曲线波动范围。



- **SYMBOL-G:** Guided learning from a teacher optimizer

$$J(\theta)=\mathbb E_{f\sim\mathbb D}\left[\sum_{t=1}^{T} R(\tau^{(t)},f)\mid\theta\right]$$

State: optimization status（状态：优化状态）。蓝色箭头从右侧Inner Optimization指向左侧RL Agent；框体完整标签见本组image-133.png。



SYMBOL-G引导奖励（本图为上半部分，image-134.png为同式下半部分，合并转录）：
$$R_{\rm guided}(\tau^{(t)},f)=\frac{-1}{x_{\max}-x_{\min}}\cdot\max\left\{\min\left\{\|x_i^{(t)}-x_{\kappa,j}^{(t)}\|_2\right\}_{j=1}^{|x_\kappa|}\right\}_{i=1}^{|x|}.$$



RL Agent ← Reward ← Inner Optimization。内部优化把奖励反馈给强化学习智能体。

接image-132.png的下半部分：奖励公式分母$x_{\max}-x_{\min}$，内层下标$j=1$，外层下标$i=1$。完整同式已在上半部分转录。

- **SYMBOL-E:** Exploration learning from scratch

Action: update rule（动作：更新规则）。箭头从RL Agent指向Inner Optimization。

图像残片可见“…late rule”，对应此前更新规则Action: update rule；其余为“智能算法及应用@华南理工大学2025”水印及裁断线条，无额外完整知识内容。

<!-- page: 24 -->

算法生成(Algorithm Generation)

24



## MetaBBO baselines comparison
Meta Test ($\mathbb D$): #Ps=100, #Dim=10, #FEs=50000.
Meta Generalization (HPO-B): #Ps=5, #Dim=2~16, #FEs=500.
Meta Generalization (Protein-docking): #Ps=10, #Dim=12, #FEs=1000.
Each setting reports Mean↑±(Std), Time, Rank.
|Type|Baselines|Meta Test Mean±Std|Time|Rank|HPO-B Mean±Std|Time|Rank|Protein-docking Mean±Std|Time|Rank|
|---|---|---|---|---|---|---|---|---|---|---|
|BBO|RS|0.932±(0.007)|-/0.03s|11|0.908±(0.004)|-/0.02s|8|0.996±(0.000)|-/0.003s|4|
|BBO|MadDE|0.940±(0.009)|-/0.8s|6|0.932±(0.004)|-/0.2s|6|0.991±(0.001)|-/0.4s|8|
|BBO|sep-CMA-ES|0.935±(0.017)|-/1.3s|9|0.870±(0.017)|-/0.1s|9|0.971±(0.000)|-/0.3s|10|
|BBO|ipop-CMA-ES|0.970±(0.012)|-/1.4s|3|0.938±(0.013)|-/0.1s|5|0.996±(0.003)|-/0.3s|5|
|BBO|SMAC|0.937±(0.019)|-/1.1m|7|0.979±(0.005)|-/0.7m|1|0.998±(0.000)|-/3.8m|2|
|MetaBBO|LDE|0.970±(0.006)|9h/0.9s|2|fail|||fail|||
|MetaBBO|DEDDQN|0.959±(0.007)|38m/1.1m|5|0.862±(0.026)|-/0.6s|10|0.993±(0.000)|-/1.3s|7|
|MetaBBO|Meta-ES|0.936±(0.012)|12h/0.4s|8|0.949±(0.002)|-/0.1s|3|0.984±(0.000)|-/0.3s|9|
|MetaBBO|MELBA|0.846±(0.012)|4h/2.6m|13|fail|||fail|||
|MetaBBO|RNN-Opt|0.923±(0.010)|11h/0.4m|12|fail|||fail|||
|MetaBBO|SYMBOL-E|0.934±(0.008)|6h/0.9s|10|0.920±(0.007)|-/0.5s|7|0.996±(0.000)|-/0.5s|3|
|MetaBBO|SYMBOL-G|0.964±(0.012)|10h/1.0s|4|0.940±(0.011)|-/0.5s|4|0.995±(0.000)|-/0.5s|6|
|MetaBBO|SYMBOL-S|0.972±(0.011)|10h/1.3s|1|0.963±(0.006)|-/0.7s|2|0.999±(0.000)|-/0.7s|1|

Note: For meta generalization, we test on HPO-B and protein-docking tasks featuring different task dimensions (#Dim), population sizes (#Ps), and optimization horizons (#FEs). Note that several MetaBBO methods fail to generalize to these two realistic tasks: RNN-Opt and MELBA are not generalizable across different task dimensions; LDE is not generalizable across different population sizes.



同image-138.png表格裁切重复部分，sep-CMA-ES与ipop-CMA-ES对应行；完整数值见前表。

<!-- page: 25 -->

算法生成(Algorithm Generation)

25

![image](../_visuals/5140f115488e551522af1530647e803c21e8811fadae5368f03584f0c2c4cc6e.png)

Searching process for SymBBO, DE, CMA-ES on Rastrigin generation=1。三幅Rastrigin等高线图上部，展示三个算法的搜索位置（红点）。



![image](../_visuals/4714c131d7cade5bb9a8647d3fd0e5a578072b3f57e37db210934a74b9a8cb47.png)

接上图三幅等高线图中央部分，坐标y约−2到2，原点附近有黄色标记及红色搜索点。



![image](../_visuals/67532b495c93252a21640d71b9d000f96ce6caaa899cacf36dc4eb386a982cbd.png)

接上图三幅等高线图下部，横坐标刻度−4、−2、0、2、4，纵轴可见−4。



![必要图示](../_visuals/a049855f64fa9d23c4588e99d957599da826f46aff5024568270bc00ca93166e.png)

Rastrigin函数三维曲面示意，呈总体碗形，含大量周期性峰谷和局部极值。



Searching process for SymBBO, DE, CMA-ES on Rastrigin generation=1（与image-140.png标题重复的水印裁片）。



|Update rule $(x+\underline\tau)$|Frequency|
|---|---|
|$x+0.18\times(x^*-x_r)+0.42\times(x_i^*-x_r)$|42.207%|
|$x+0.18\times(x^*-x)+0.42\times(x_i^*-x)$|39.448%|
|$x+0.18\times(x^*-x_i^*)$|7.448%|
|$x+0.6\times(x^*-x_r)+0.6\times(x_i^*-x)+0.18\times(x^*-x_i^*)$|2.601%|
|$x+0.78\times(x^*-x_r)+0.42\times(x_i^*-x_r)$|1.586%|



<!-- page: 26 -->

算法生成(Algorithm Generation)

26

![image](../_visuals/bd95b18ed811cb8cea73b0eff0d5548a38f06344f3d59343645e497057f8d2da.jpg)

三组实验：(d) SYMBOL-S on D；(e) SYMBOL-S on HPO-B；(f) SYMBOL-S on Protein-docking。每列三行分别为DE、PSO、CMA-ES；图例Teacher（橙色）、SYMBOL-S（蓝色虚线）。横轴FEs，分别以10^4、10^2、10^2为刻度倍率；纵轴Log Norm. Obj. value（D、Protein-docking为越低越好），HPO-B为Norm. Obj. value（越高越好）。真实曲线及误差棒见图。



image-146.jpeg的两段实验曲线局部裁切重复（水印覆盖），完整实验图已保留于前项。

<!-- page: 27 -->

如何给问题和优化状态自动提取特征？

NeurELA: Neural Exploratory Landscape Analysis

RL Agent (meta level)

state
(optimization state)

action
(algorithm settings)
reward
(feedback signal)

optimization

loop

BBO
Algorithm
BBO
Problem

Environment (lower level)

Z. Ma (学生), J. Chen, H. Guo, Y.-J. Gong, "Neural Exploratory Landscape Analysis for Meta-Black-
Box-Optimization," ICLR 2025.

局部裁片：state（向上箭头）、reward（向上箭头）、action（竖向箭头）。原图其余部分被裁掉，水印无额外信息。

<!-- page: 28 -->

如何给问题和优化状态自动提取特征？

NeurELA: Neural Exploratory Landscape Analysis

We adopt Fast-CMA-ES to evolve a population of NeurELA networks.

原图局部裁片为Relative Performance Metric及公式上沿，完整相对性能度量公式已由紧随其后的image-150.jpeg全文转录。



- **Multi-task Operating Space:** $\Omega=\{\mathbb T_k=(\mathbb A_k,\mathbb D_k)\mid k=1,2,\ldots,K\}$
For each MetaBBO task $T_k$, it comprises a MetaBBO method $A_k$ and dataset $D_k$ (BBO instance collection).
- **Relative Performance Metric:** $\Upsilon(\Lambda_\theta\mid\mathbb T_k)=\frac1{P\times Q}\sum_{p=1}^P\sum_{q=1}^Q Z_{p,q}$, where $Z_{p,q}=-\frac{f^*_{p,q}-\mu_p}{\sigma_p}$.
It measures the performance improvement when using NeurELA to replace the original feature [sentence continues in next image].





extraction design in $A_k$.
**Training Objective:** - **Not Differentiable.**
$$\max_\theta F_{\rm metaELA}=\mathbb E_{\mathbb T_k\sim\Omega}[\Upsilon(\Lambda_\theta\mid\mathbb T_k)]=\frac1K\sum_{k=1}^K\Upsilon(\Lambda_\theta\mid\mathbb T_k).\qquad(3)$$



<!-- page: 29 -->

如何给问题和优化状态自动提取特征？

NeurELA: Neural Exploratory Landscape Analysis

[流程图底部边框残片，无完整节点文字。] 水印：智能算法及应用@华南理工大学2025。

problems（四个重复节点，各有向下箭头）

Feature Extractor (FE 1)；Feature Extractor (FE N)。

Average Performance（四个重复节点，箭头从上方进入）。

plug in（两个相同分支：上方节点向下分为两条连接线）。

Initialize ES → Sample N FE → Evaluate FE's → Aggregate → Update ES（各节点下半部被截断）。

aggregate（两组相同结构，各自两条连线汇聚并向下连接汇总节点）。

MetaBBO（四个重复节点，从上方进入）。

Initialize ES params $\mu,\Sigma$ → Sample N FE individuals → Evaluate FE's low-level performance → Aggregate Fitness for each FE → Update ES params $\mu,\Sigma$。

Aggregated Fitness（两处）。

Approach 1 → solve；Approach K → solve；另一组相同的Approach 1、Approach K → solve。

[五个彩色流程节点的底部碎片，虚线框下缘；未出现完整标签。]

The Low-level: MetaBBO Tasks Evaluation（出现两次）。

Task → Optimization（多项并列，省略号…）。

[神经/特征提取流程图虚线框上缘，横向箭头分为两支，进入左右两个绿色节点。]

The Meta-level: Evolutionary Strategy Optimization Loop

<!-- page: 30 -->

如何给问题和优化状态自动提取特征？

NeurELA: Neural Exploratory Landscape Analysis

![image](../_visuals/e148d5b36da514e83615b6d0557480f30162521f466c43357f3249a8f5e36ff8.jpg)

雷达图比较Original（蓝）、ELA（绿）、NeurELA（红）在RL-DAS、RLEPSO、LDE、GLHF、MELBA、GLEET、DEDDQN、RLPSO上的表现。NeurELA整体较高，尤以DEDDQN、RL-DAS和MELBA明显。具体尺度及曲线保留原图。



Original：黑色虚线；Fine-tune：蓝色实线；Zero-shot：橙色实线。

![image](../_visuals/15c40445aa79f224009f4eb46b18621e417253687d5195e12b8b10a6698e6093.jpg)

LDE on BBOB：横坐标Epoch（0–100），纵坐标Performance。Original黑色虚线基线约1.0；Fine-tune蓝线逐渐升至约1.8；Zero-shot橙线逐渐增至约1.2–1.3；蓝紫和浅橙阴影为各曲线波动范围。



[雷达图及性能曲线的局部横条残片，Performance刻度1.5；课程水印：智能算法及应用@华南理工大学2025。]

<!-- page: 31 -->

如何用好大模型？

LLaMoCo: Large Language Models for optimization Code generation

•
LLaMoCo-S: CodeGen-Mono(350M)
•
LLaMoCo-M: Phi-2(2.7B)
•
LLaMoCo-L: CodeLlama(7B)

Z. Ma (学生), H. Guo, Ji. Chen, G. Peng, Z. Cao, Y.
Ma, Y.-J. Gong, LLaMoCo: Instruction Tuning of
Large Language Models for Optimization Code
Generation, arXiv preprint arXiv:2403.01131, 2024.

31



Instruction Tuning: Pre-trained LLM → Instruction-tuned LLM → output:
According to the provided problem, the best solver is:
```python
import scipy
config = .... # hyper-params
res = scipy.optimize.minimize(obj
fun, x0,method='SLSQP'...)
```
[原图下半部分裁断。]





Instruction Set：Problem Prompt、Code Demonstration。
Use python to solve the following problem:
Stipulated Prompts Protocol
- dimension: D
- maxFEs: K
- obj func: python/latex code
- constraints: (optional)
Our LLaMoCo



llama(7B)；[流程虚线边框残片及课程水印：智能算法及应用@华南理工大学2025]。

<!-- page: 32 -->

如何用好大模型？

32



~~~python
if __name__ == '__main__':
    llamoco = LLaMoCo()

    prompt = """
        Given an 34 dimensional optimization problem with Latex formulation:
        Minimize: f(\mathbf{x}) = \sum_{i=1}^{D-1}\left(100\left(z_i^2-z_{i+1}\right)^2+\left(z_i-1\right)^2\right) ,z = \mathbf{x}-\mathbf{o} , X\in R^{D} ,\mathbf{o}\in \mathbf{R}^{D}
        Generate a solver for it.
        Note that the feasible domain is:[[-30.0, 30.0], [-30.0, 30.0], [-20.0, 20.0], [-50.0, 50.0], [-20.0, 20.0], [-10.0, 10.0], [-10.0, 10.0], [-50.0, 50.0],
                                          [-20.0, 20.0], [-50.0, 50.0], [-60.0, 60.0], [-90.0, 90.0], [-40.0, 40.0], [-90.0, 90.0], [-60.0, 60.0], [-20.0, 20.0],
                                          [-90.0, 90.0], [-20.0, 20.0], [-80.0, 80.0], [-40.0, 40.0], [-30.0, 30.0], [-50.0, 50.0], [-50.0, 50.0], [-10.0, 10.0],
                                          [-60.0, 60.0], [-30.0, 30.0], [-80.0, 80.0], [-70.0, 70.0], [-30.0, 30.0], [-40.0, 40.0], [-50.0, 50.0], [-80.0, 80.0],
                                          [-80.0, 80.0], [-10.0, 10.0]].
        The problem should be solved within 22000 function evaluations.
        """

    llamoco.call(prompt)
~~~





<!-- page: 33 -->

如何用好大模型？

33



LLAMoCo实验对比表。Prompt for Solution：OPRO、LMEA；Prompt for Optimizer：GPT-4 Turbo、Code Llama-7B、Llama2-70B；Our LLaMoCo：LLaMoCo-S/M/L。↓越低越好，↑越高越好。

|Testset|Metrics|OPRO|LMEA|GPT-4 Turbo|Code Llama-7B|Llama2-70B|LLaMoCo-S|LLaMoCo-M|LLaMoCo-L|
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
|$\mathbb I_{\mathrm{eval}}/P_c$|Err. ↓|–|–|43.333%|98.184%|99.673%|5.437%|**4.414%**|4.697%|
|同上|Rec. ↓|–|–|9.942%|67.857%|62.232%|**9.684%**|10.101%|9.947%|
|同上|Perf. ↑|29.499%|20.350%|71.783%|14.089%|18.922%|85.360%|**86.412%**|85.810%|
|同上|Comp. ↓|115k|249k|3.4k|1.7k|**1.5k**|2.3k|2.3k|2.3k|
|$\mathbb I_{\mathrm{eval}}/P_{nc}$|Err. ↓|–|–|39.944%|90.474%|99.521%|**5.697%**|6.130%|5.977%|
|同上|Rec. ↓|–|–|16.463%|44.938%|49.202%|11.861%|**10.443%**|10.584%|
|同上|Perf. ↑|4.514%|7.541%|75.678%|46.968%|22.460%|77.576%|79.718%|**83.404%**|
|同上|Comp. ↓|115k|249k|3.5k|**2.0k**|**2.0k**|2.5k|2.5k|2.5k|
|$\mathbb I_{\mathrm{eval}}$|Err. ↓|–|–|41.667%|95.156%|99.617%|5.580%|**5.434%**|5.509%|
|同上|Rec. ↓|–|–|13.072%|57.001%|55.717%|10.826%|**10.349%**|10.461%|
|同上|Perf. ↑|17.821%|14.762%|74.248%|29.717%|20.579%|81.843%|83.369%|**83.451%**|
|同上|Comp. ↓|115k|249k|3.5k|1.9k|**1.7k**|2.4k|2.4k|2.4k|





<!-- page: 34 -->

MetaBox平台

Z. Ma (学生), H. Guo, J. Chen, Z. Li, G. Peng, Y.-J. Gong, Y. Ma, and Z. Cao, MetaBox: A Benchmark Platform for Meta-Black-Box
Optimization with Reinforcement Learning,  NeurIPS 2023.

34



MetaBox框架（上半部分）：
- Template含Meta-Level RL Agent（元层强化学习智能体）和Lower-Level Optimizer（底层优化器），分别实例化Trainer中的Agent和Environment/Optimizer。
- Trainer：Environment由Optimizer和Problem组成，Trainer对Trainset采样（sample）问题；Environment向Agent提供状态s_t，Agent向Environment反馈动作a_t。Trainset来自Testsuites（Synthetic等，后续图继续）。
- 完成训练（finish learning）后，训练日志送Logger。
- Logger：Standardized Metrics包括cal_AEI()、cal_MGD()、cal_MTE()；Visualization包括plot_costcurve()、plot_scorehist()、generate_table()。





MetaBox框架（下半部分）：
- Testsuites：Synthetic、Noisy-Synthetic、Protein-Docking；将测试集分割（split）为Testset。
- Baseline Library包含Classic Optimizers、MetaBBO-RL、MetaBBO-SL，指示（indicate）Tester中Baselines to Compare。
- Tester：Testset用于测试（test）Baselines to Compare，同时测试Trained Agent（来自Trainer）；两者生成Test statistics，记录（log）给Logger。
- Logger输出AEI scores、MGD、MTE等图表统计。





<!-- page: 35 -->

MetaBox平台

•
1.0版本Github地址：https://github.com/GMC-DRL/MetaBox
（请帮助点亮小星星）

•
QQ交流群：952185139

35

![image](../_visuals/96e4ad3be6c9403cae95431f11e9b71fcdd04d61665e37207953bc157b8f90bf.jpg)

MetaBBO-RL收敛曲线，横轴FEs（0到20000），纵轴Normalized Costs（0–1.0）。方法DE_DDQN、DEDQN、RL_HPSDE、LDE、QLPSO、RLEPSO、RL_PSO；阴影为波动区间。DEDQN下降较慢、最终约0.8；RL_PSO较早稳定约0.34；RL_HPSDE下降至约0.19；其余较低，LDE/RLEPSO最终约0.06–0.08。所有数值为读图近似值。



![image](../_visuals/b518615de072f785037f8876b80754ac194df0081130796cc2628d3af8a522c9.jpg)

Classic Optimizer收敛曲线，横轴FEs（0到20000），纵轴Normalized Costs（0–1.0）。方法DEAP_DE、JDE21、MadDE、NL_SHADE_LBC、DEAP_PSO、GL_PSO、sDMS_PSO、SAHLPSO、DEAP_CMAES、Random_search。阴影为波动区间。Random_search最终约0.42，DEAP_CMAES约0.02，其余约0.06至0.20（读图近似）。



MetaBBO交流群，群号952185139（原图二维码可由群号替代）。



<!-- page: 36 -->

相关综述

Z. Ma (学生), H. Guo, Y.-J. Gong, J. Zhang, K. C. Tan, "Toward Automated Algorithm Design: A Survey and Practical Guide to
Meta-Black-Box-Optimization," https://arxiv.org/abs/2411.00625

36



The content structure of this paper（论文内容结构）：
- Section 2: Formal Definition of MetaBBO（MetaBBO形式化定义）
- Section 3: Categorization of MetaBBO by Meta Tasks
  - MetaBBO for Algorithm Selection
  - MetaBBO for Algorithm Configuration
  - MetaBBO for Solution Manipulation
  - MetaBBO for Algorithm Generation
- Section 4: Different Meta-Level Learning Paradigms
  - MetaBBO via Reinforcement Learning
  - MetaBBO via Neuroevolution
  - MetaBBO via Supervised Learning
  - MetaBBO via In-Context Learning
- Section 5: Empirical Evaluation
  - Development in Benchmarks
  - Proof-of-Principle Evaluation by MetaBox
- Section 6: Key Design Strategies
  - Neural Network Design
  - State Feature Design
  - Training Distribution Design
  - Meta-Objective Design
- Section 7: Vision for the Field
  - Generalization Towards Task Mixtures
  - Fully End-to-End Autonomy
  - Smarter Integration of Large Language Models





<!-- page: 37 -->

论文阅读作业

单人作业，提交.zip压缩包，包含
1. 论文阅读笔记（Markdown格式，图文并茂，2500字以内），包含摘要、
研究背景与研究动机、方法、实验结果
2. 论文阅读笔记（PDF格式）
3. 相关源文件如图片的文件夹

选题来源：
https://github.com/GMC-DRL/Awesome-MetaBBO
https://github.com/LabGong/psc4ddea
（请顺手点亮小星星）

截止时间：2025-05-09 20:00
提交地址：https://send2me.cn/ZU1OPzvl/QoqtIeo5uUAITQ

37

图片的文件夹。
