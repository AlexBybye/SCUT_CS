---
source_id: intelligent-algorithms-008
course_id: intelligent_algorithms
title: "11. 策略学习方法pr"
original_file: "学科资料/智能算法/智能算法PPT与笔记（开源）/11. 策略学习方法pr.pdf"
document_role: note
year: 
locator_type: page
---

# 11. 策略学习方法pr

<!-- page: 1 -->

智能算法及应用

11. 策略学习方法
智能算法及应用@华南理工大学2025

<!-- page: 2 -->

策略学习

智能算法及应用@华南理工大学2025

不同于值学习方法，策略梯度方法通常用某种方式来直接表示策略$\pi$。考虑在某个特定的策略下，如果能够通过随机采样无数个Trajectories：$(\tau_1,\tau_2,\tau_3,\ldots)$，那我们就可以估计这个策略带来的回报水平，可以将其表示为：

其中$\tau$是采样的轨迹，$R(\tau)=\sum_{t=1}^{T}R_t$是有限步（适用于多数情形）的奖励。在这样的思考角度下，不难发现我们其实可以通过在所有可行策略组成的空间$\Pi$中去进行搜索，找到可以使上述期望最大的$\pi^*$。这种思路就是策略梯度方法和值学习方法的本质区别。

<!-- page: 3 -->

策略学习

智能算法及应用@华南理工大学2025

我们巧妙地将在$\Pi$空间的搜索任务转换到了一个连续的实数线性空间$\Theta$（神经网络参数的空间）中的搜索任务，在这个空间我们可以用的手段很多，比如在这里我们是神经网络，就可以使用梯度下降/上升和反向传播。



那么怎么通过学习的方式去搜索$\pi^*$呢？最直接的办法就是参数化$\pi$，如我们可以使用一个神经网络来参数化策略$\pi_\theta(a\mid s)$，然后寻找一个最优的参数$\theta^*$，使基于该策略的累计回报的期望最大。

策略网络：输入$s$ → 卷积网络 → 特征向量 → 全连接网络 → Softmax激活函数 → $f=\pi(\cdot\mid s;\theta)$，输出示例为0.2、0.1、0.7。



<!-- page: 4 -->

策略梯度的推导

智能算法及应用@华南理工大学2025

直接代入存在两个问题：

1. 乘积的导数计算十分复杂！

2. 在Model-Free方法中状态转移函数不可知！

$$\max J(\theta)=\mathbb E_{\tau\sim p_\theta(\tau)}[R(\tau)]=\int p_\theta(\tau)R(\tau)d\tau,\quad\text{s.t. }\theta\in\Theta.$$

<!-- page: 5 -->

策略梯度的推导

1.
智能算法及应用@华南理工大学2025



- 第1个等式成立是因为求导对象与积分对象不同
- 第2个等式利用了对数-导数技巧（Log-Derivative Trick）：
$$\nabla_\theta p_\theta(\tau)=p_\theta(\tau)\nabla_\theta\log p_\theta(\tau).$$



$$\nabla_\theta J(\theta)=\int\nabla_\theta p_\theta(\tau)R(\tau)d\tau=\int p_\theta(\tau)\{\nabla_\theta\log p_\theta(\tau)R(\tau)\}d\tau.$$

$$\max J(\theta)=\mathbb E_{\tau\sim p_\theta(\tau)}[R(\tau)]=\int p_\theta(\tau)R(\tau)d\tau,\quad\text{s.t. }\theta\in\Theta.$$

<!-- page: 6 -->

策略梯度的推导

1.

智能算法及应用@华南理工大学2025

2.

$$\nabla_\theta J(\theta)=\int\nabla_\theta p_\theta(\tau)R(\tau)d\tau=\int p_\theta(\tau)\{\nabla_\theta\log p_\theta(\tau)R(\tau)\}d\tau.$$

将上式最后括号括起来的部分看作一个统计变量，那么我们可以将梯度又写回期望的形式：

$$\max J(\theta)=\mathbb E_{\tau\sim p_\theta(\tau)}[R(\tau)]=\int p_\theta(\tau)R(\tau)d\tau,\quad\text{s.t. }\theta\in\Theta.$$

<!-- page: 7 -->

策略梯度的推导

智能算法及应用@华南理工大学2025

代入2.

$$\nabla_\theta\log p_\theta(\tau)=\nabla_\theta\log\left[p(s_1)\prod_{t=1}^T\pi_\theta(a_t\mid s_t)p(s_{t+1}\mid s_t,a_t)\right]=\sum_{t=1}^T\nabla_\theta\log\pi_\theta(a_t\mid s_t).$$

<!-- page: 8 -->

策略梯度的推导

3.

智能算法及应用@华南理工大学2025

4.



最终得到简化后的梯度形式为：
$$\nabla_\theta J(\theta)=\mathbb E_{\tau\sim p_\theta(\tau)}\left[\left(\sum_{t=1}^T\nabla_\theta\log\pi_\theta(a_t\mid s_t)\right)\left(\sum_{t=1}^Tr(s_t,a_t)\right)\right].$$





对$\tau$进行采样，以蒙特卡洛的方式来近似期望：
$$\nabla_\theta J(\theta)\approx\frac1N\sum_{i=1}^N\left[\left(\sum_{t=1}^T\nabla_\theta\log\pi_\theta(a_t^i\mid s_t^i)\right)\left(\sum_{t=1}^Tr(s_t^i,a_t^i)\right)\right].$$



<!-- page: 9 -->

策略梯度的推导

智能算法及应用@华南理工大学2025

<!-- page: 10 -->

REINFORCE算法

智能算法及应用@华南理工大学2025



REINFORCE algorithm:
1. sample $\{\tau^i\}$ from $\pi_\theta(\mathbf{a}_t\mid\mathbf{s}_t)$ (run the policy)
2. $\nabla_\theta J(\theta)\approx\sum_i(\sum_t\nabla_\theta\log\pi_\theta(\mathbf{a}_t^i\mid\mathbf{s}_t^i))(\sum_t r(\mathbf{s}_t^i,\mathbf{a}_t^i))$
3. $\theta\leftarrow\theta+\alpha\nabla_\theta J(\theta)$
Repeat steps 1–3.



<!-- page: 11 -->

改进一：修正回报

智能算法及应用@华南理工大学2025

$$\nabla_\theta J(\theta)\approx\frac1N\sum_{i=1}^N\left[\left(\sum_{t=1}^T\nabla_\theta\log\pi_\theta(a_t^i\mid s_t^i)\right)\left(\sum_{t=1}^T r(s_t^i,a_t^i)\right)\right].$$



- 可以把第i条序列的累积奖励$\sum_{t=1}^T r(s_t^i,a_t^i)$项看作对数概率$\sum_{t=1}^T\nabla_\theta\log\pi_\theta(a_t^i\mid s_t^i)$的权重。
- 对于序列中的每一个时间段的元组$(s_t^i,a_t^i)$的权重都是总回报值，理论上这是不合理的，t时刻所做的动作只能影响该时刻之后的回报，而不应该影响该时刻之前的。



<!-- page: 12 -->

改进一：修正回报

智能算法及应用@华南理工大学2025

$$\nabla_\theta J(\theta)\approx\frac1N\sum_{i=1}^N\left[\left(\sum_{t=1}^T\nabla_\theta\log\pi_\theta(a_t^i\mid s_t^i)\right)\left(\sum_{t=1}^T r(s_t^i,a_t^i)\right)\right].$$

因此，通常将权重项变为$\sum_{t'=t}^T\gamma^{t'-t}r(s_t^i,a_t^i)$，该式表示只计算时刻t之后的奖励，并且引入衰减系数$\gamma$。于是可将梯度公式写为：

$$\nabla_\theta J(\theta)\approx\frac1N\sum_{i=1}^N\sum_{t=1}^T\left[\nabla_\theta\log\pi_\theta(a_t^i\mid s_t^i)\sum_{t'=t}^T\gamma^{t'-t}r(s_t^i,a_t^i)\right].$$

<!-- page: 13 -->

改进二：引入基线

智能算法及应用@华南理工大学2025

最简单的解决方式叫做“Baseline”。其基本
想法是采样到的累积奖励减去一个基线值，
作为“Advantage”



- 奖励的随机性可能随着序列的长度呈指数级增长，导致训练时有较大的方差，效果不稳定。
- $\sum_{t'=t}^T\gamma^{t'-t}r(s_t^i,a_t^i)$可能始终为正，也就是说会导致所有策略都会增强。而我们的初衷是降低表现差的动作的概率，提升表现好的动作的概率。



$$\nabla_\theta J(\theta)\approx\frac1N\sum_{i=1}^N\sum_{t=1}^T\left[\nabla_\theta\log\pi_\theta(a_t^i\mid s_t^i)\sum_{t'=t}^T\gamma^{t'-t}r(s_t^i,a_t^i)\right].$$

<!-- page: 14 -->

改进二：引入基线

智能算法及应用@华南理工大学2025

$$\nabla_\theta J(\theta)\approx\frac1N\sum_{i=1}^N\sum_{t=1}^T[\nabla_\theta\log\pi_\theta(a_t^i\mid s_t^i)\cdot(R(\tau^i)-b)].$$

$$\nabla_\theta J(\theta)\approx\frac1N\sum_{i=1}^N\sum_{t=1}^T\left[\nabla_\theta\log\pi_\theta(a_t^i\mid s_t^i)\sum_{t'=t}^T\gamma^{t'-t}r(s_t^i,a_t^i)\right].$$

<!-- page: 15 -->

改进二：引入基线

智能算法及应用@华南理工大学2025

我们通过证明来说明 Baseline 这种做法不会对于期望的估计产生影响，可以看到不论 Baseline取什么值，下式都成立。



$$\mathbb E[\nabla_\theta\log p_\theta(\tau)b]=\int p_\theta(\tau)\nabla_\theta\log p_\theta(\tau)b\,d\tau$$
$$=\int\nabla_\theta p_\theta(\tau)b\,d\tau=b\nabla_\theta\int p_\theta(\tau)d\tau=b\nabla_\theta1=0.$$
这意味着：
$$\mathbb E[\nabla_\theta\log p_\theta(\tau)(R(\tau)-b)]=\mathbb E[\nabla_\theta\log_\theta(\tau)R(\tau)].$$



<!-- page: 16 -->

Actor-Critic

引入值函数Q

智能算法及应用@华南理工大学2025

$$\nabla_\theta J(\theta)\approx\frac1N\sum_{i=1}^N\sum_{t=1}^T[\nabla_\theta\log\pi_\theta(a_t^i\mid s_t^i)Q_\pi(s_t^i,a_t^i)].$$



- 前述REINFORCE方法即用蒙特卡洛的方式对状态动作价值函数进行了估计。优点是无偏性，缺点是方差大。尽管采用Baseline方法能从一定程度上减小方差，但因为每次采样的数据有限，方差依然很大，训练过程依然不稳定。
- 我们自然而然地想到另一类方法来估计Q值，即时间差分类(TD)方法。



$$\nabla_\theta J(\theta)\approx\frac1N\sum_{i=1}^N\sum_{t=1}^T\left[\nabla_\theta\log\pi_\theta(a_t^i\mid s_t^i)\sum_{t'=t}^T\gamma^{t'-t}r(s_t^i,a_t^i)\right].$$

<!-- page: 17 -->

Actor-Critic

智能算法及应用@华南理工大学2025



- 策略网络$\pi_\theta(a\mid s)$相当于演员，它基于状态s做出动作a。
- 价值网络$Q_w(s,a)$相当于评委，它给演员的表现打分，量化在状态s的情况下做出动作a的好坏程度。



策略网络（演员）输出动作a，同时送给价值网络（评委）和环境；环境输出奖励r，送给价值网络；环境输出状态s，同时送给策略网络与价值网络；价值网络输出价值q，反馈给策略网络。

<!-- page: 18 -->

Actor-Critic

智能算法及应用@华南理工大学2025



Initialize parameters $s,\theta,w$ and learning rates $\alpha_\theta,\alpha_w$; sample $a\sim\pi_\theta(a\mid s)$.

**for** $t=1\ldots T$: **do**
- Sample reward $r_t\sim R(s,a)$ and next state $s'\sim P(s'\mid s,a)$
- Then sample the next action $a'\sim\pi_\theta(a'\mid s')$
- Update the policy parameters: $\theta\leftarrow\theta+\alpha_\theta Q_w(s,a)\nabla_\theta\log\pi_\theta(a\mid s)$; Compute the correction (TD error) for action-value at time t:
  $$\delta_t=r_t+\gamma Q_w(s',a')-Q_w(s,a)$$
  and use it to update the parameters of Q function:
  $$w\leftarrow w+\alpha_w\delta_t\nabla_wQ_w(s,a)$$
- Move to $a\leftarrow a'$ and $s\leftarrow s'$

**end for**



<!-- page: 19 -->

Actor-Critic

智能算法及应用@华南理工大学2025



我们可以借用DQN中的很多方式来改进Critic的训练，比如用目标网络缓解自举造成的偏差等。但要注意到Critic网络和DQN中的网络存在一定的差异性（尽管从表面上看它们的网络结构相同）：
- Critic网络是对动作价值函数$Q_\pi(s,a)$的近似。而DQN网络则是对最优动作价值函数$Q^*(s,a)$的近似。
- 对Critic网络网络的训练使用的是SARSA算法，它属于On-Policy，不能用经验回放。对DQN的训练使用的是Q学习算法，它属于Off-Policy，可以用经验回放。



<!-- page: 20 -->

同步优势 Actor-Critic（Synchronous Advantage Actor-Critic, A2C）

智能算法及应用@华南理工大学2025



A2C算法在Actor-Critic算法的基础上做了一些改进，归纳如下：
（1）A2C算法采用优势函数（Advantage）作为策略梯度公式中的后一项，也就是说A2C算法采用了Baseline标准化操作：
$$A(s_t,a_t)=Q_\mu(s_t,a_t)-V_w(s_t).$$



<!-- page: 21 -->

同步优势 Actor-Critic（Synchronous Advantage Actor-Critic, A2C）

智能算法及应用@华南理工大学2025



实际上，我们并不需要两个单独的网络，因为Q网络和V网络接收的参数都是状态s，再加上我们知道Q值和V值存在以下关系：
$$Q(s_t,a_t)=\mathbb E_{s_{t+1}\sim p(\cdot\mid s_t,a_t)}[r_t+\gamma V(s_{t+1})]$$
用单步采样近似估计有
$$Q(s_t,a_t)\approx r_t+\gamma V(s_{t+1})$$
所以我们可以使用和对应的V值来计算优势函数，即：
$$A(s_t,a_t)=r_t+\gamma V_w(s_{t+1})-V_w(s_t)$$
其中$V_w$为critic网络。



<!-- page: 22 -->

同步优势 Actor-Critic（Synchronous Advantage Actor-Critic, A2C）

智能算法及应用@华南理工大学2025



（2）A2C算法采用了Actor和Critic共享网络参数的方式，减少了需要学习的网络参数，同时使得训练更稳定。具体的做法是使用同一个网络接收状态，再经过不同的出口同时输出π和V。
（3）在Actor-Critic算法的基础上增加了并行计算的设计。



Input(s) → Network → 两个输出分支：Policy $\pi(s)$ 和 $V(s)$。

<!-- page: 23 -->

异步优势 Actor-Critic（Asynchronous Advantage Actor-Critic, A3C）

智能算法及应用@华南理工大学2025

- A3C同时运行多个worker节点，每一个worker工作前都会把global network的参数复制过来。然后worker跟环境做互动，每一个actor去跟环境做互动的时候，收集到比较多样性的数据。互动完之后，就会计算出梯度，回传梯度给master上的global network。然后master就会拿这个梯度去更新原来的参数。

A3C有一个master节点部署global network，它包含 policy的部分和value的部分。

Global Network：Input(s)→Network→Policy π(s) 和 V(s)。全局网络与Worker 1、Worker 2、Worker 3、…、Worker n双向通信，各Worker具有同样的局部网络结构，并分别与Environment 1、Environment 2、Environment 3、…、Environment n双向交互。

<!-- page: 24 -->

异步优势 Actor-Critic（Asynchronous Advantage Actor-Critic, A3C）

智能算法及应用@华南理工大学2025

注意到所有的actor都是并行跑的，每一个actor各做各的，不管彼此。所以当一个worker做完想要把参数传回去的时候，本来它本来复制的global network参数是θ₁，等它要把梯度传回去的时候。可能别人已经把原来的参数更新为θ₂了。但是没有关系，它一样会把这个梯度更新回去。这个就是A3C中的“Asynchronous”。

Global Network：Input(s)→Network→Policy π(s) 和 V(s)。全局网络与Worker 1、Worker 2、Worker 3、…、Worker n双向通信，各Worker具有同样的局部网络结构，并分别与Environment 1、Environment 2、Environment 3、…、Environment n双向交互。
