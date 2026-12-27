---
source_id: swarm-intelligence-002
course_id: swarm_intelligence
title: "关于群体智能中强化学习的研究结果"
original_file: "学科资料/群体智能/群体智能第二次作业 （开源）/研究结果&文献研读&实验数据处理/关于群体智能中强化学习的研究结果.docx"
document_role: note
year: 
locator_type: none
---

# 关于群体智能中强化学习的研究结果

一、算法小实践

我选择的是DQN（Deep Q-Network）算法进行编程实现玩2048的训练，并基于GYM平台进行实验。以下是实验报告的概要：

1. 算法复述

DQN是一种结合了深度学习和强化学习的算法，用于解决具有高维观测空间的强化学习问题。DQN通过使用深度神经网络来近似Q函数，从而避免了传统Q-learning算法中的维度灾难。DQN算法的核心是利用经验回放和目标网络来提高学习的稳定性和效率。
1. 关键代码截图

①：引入相关软件包及相关参数解析（1-30 lines）



```python
import sys
import time
import logging
import argparse
import itertools
from six import StringIO
from random import sample, randint

import gymnasium as gym
from gymnasium import spaces
from gymnasium.utils import seeding
import numpy as np
import torch
import torch.nn as nn
from PIL import Image, ImageDraw, ImageFont
from IPython import display
import matplotlib
import matplotlib.pyplot as plt

parser = argparse.ArgumentParser()
parser.add_argument("--learning_rate", type=float, default=0.001) # 学习率
parser.add_argument("--gamma", type=float, default=0.99) # 经验折扣率
parser.add_argument("--epochs", type=int, default=3000) # 迭代多少局数
parser.add_argument("--buffer_size", type=int, default=10000) # replaybuffer大小
parser.add_argument("--batch_size", type=int, default=128) # batchsize大小
parser.add_argument("--pre_train_model", type=str, default=None) # 是否加载预训练模型
parser.add_argument("--use_nature_dqn", type=bool, default=True) # 是否采用nature dqn
parser.add_argument("--target_update_freq", type=int, default=250) # 如果采用nature dqn, target模型更新频率
parser.add_argument("--epsilon", type=float, default=0.9) # 探索epsilon取值
args, _ = parser.parse_known_args()
```



②：2048游戏环境逻辑搭建（59-192lines）



```python
class Game2048Env(gym.Env):
    def render(self, mode='human'):
        # [截图滚动，省去146–163行]
            grid_size = self.grid_size
            # Render with Pillow
            pil_board = Image.new("RGB", (grid_size * 4, grid_size * 4))
            draw = ImageDraw.Draw(pil_board)
            draw.rectangle([0, 0, 4 * grid_size, 4 * grid_size], grey)
            fnt = ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.  # [右侧截断]
            for y in range(4):
                for x in range(4):
                    o = self.get(y, x)
                    if o:
                        draw.rectangle([x * grid_size, y * grid_size, (x + 1) * grid_size  # [右侧截断]
                                       tile_colour_map[o])
                        (text_x_size, text_y_size) = draw.textsize(str(o), font=fnt)
                        draw.text((x * grid_size + (grid_size - text_x_size) // 2,
                                   y * grid_size + (grid_size - text_y_size) // 2), str(o),  # [右侧截断]
                        assert text_x_size < grid_size
                        assert text_y_size < grid_size
            return np.asarray(pil_board)
        outfile = StringIO() if mode == 'ansi' else sys.stdout
        s = 'Score: {}\n'.format(self.score)
        s += 'Highest: {}\n'.format(self.highest())
        npa = np.array(self.Matrix)
        grid = npa.reshape((self.size, self.size))
        s += "{}\n".format(grid)
        outfile.write(s)
        return outfile
```



③：神经网络模型搭建（346-362lines）【卷积神经网络】



```python
class Net(nn.Module):
    # obs是状态空间输入，available_actions_count为动作输出维度
    def __init__(self, obs, available_actions_count):
        super(Net, self).__init__()
        self.conv1 = nn.Conv2d(obs, 128, kernel_size=2, stride=1)
        self.conv2 = nn.Conv2d(128, 64, kernel_size=2, stride=1)
        self.conv3 = nn.Conv2d(64, 16, kernel_size=2, stride=1)
        self.fc1 = nn.Linear(16, available_actions_count)
        self.relu = nn.ReLU(inplace=True)
    def forward(self, x):
        x = x.permute(0, 3, 1, 2)
        x = self.relu(self.conv1(x))
        x = self.relu(self.conv2(x))
        x = self.relu(self.conv3(x))
        x = self.fc1(x.view(x.shape[0], -1))
        return x
```



④：DQN智能体搭建（365-429lines)



```python
class DQN:
    def learn(self, buffer):
        # [截图滚动省略386–399行]
        if args.use_nature_dqn:
            q = self.target_model(s2).detach()
        else:
            q = self.behaviour_model(s2)
        # 每个动作的q值=r+gamma*(1-0或1)*q_max
        target_q = r + torch.FloatTensor(args.gamma * (1 - done)).to(device) * q.max(1)[0]
        target_q = target_q.view(args.batch_size, 1)
        eval_q = self.behaviour_model(s1).gather(1, torch.reshape(a, shape=(a.size()[0], -1)))
        # 计算损失函数
        loss = self.criterion(eval_q, target_q)
        self.optimizer.zero_grad()
        loss.backward()
        self.optimizer.step()
    def get_action(self, state, explore=True):
        # 判断是否探索，如果探索，则采用贪婪探索策略决定行为
        if explore:
            if np.random.uniform() >= args.epsilon:
                action = randint(0, self.action_dim - 1)
            else:
                # Choose the best action according to the network.
                q = self.behaviour_model(torch.FloatTensor(state).to(device))
                m, index = torch.max(q, 1)
                action = index.data.cpu().numpy()[0]
        else:
            q = self.behaviour_model(torch.FloatTensor(state).to(device))
            m, index = torch.max(q, 1)
            action = index.data.cpu().numpy()[0]
        return action
```



⑤经验回放缓冲区（432-460lines）



```python
class ReplayBuffer:
    def __init__(self, buffer_size, obs_space):
        self.s1 = np.zeros(obs_space, dtype=np.float32)
        self.s2 = np.zeros(obs_space, dtype=np.float32)
        self.a = np.zeros(buffer_size, dtype=np.int32)
        self.r = np.zeros(buffer_size, dtype=np.float32)
        self.done = np.zeros(buffer_size, dtype=np.float32)
        # replaybuffer大小
        self.buffer_size = buffer_size
        self.size = 0
        self.pos = 0
    # 不断将数据存入buffer
    def add_transition(self, s1, action, s2, done, reward):
        self.s1[self.pos] = s1
        self.a[self.pos] = action
        if not done:
            self.s2[self.pos] = s2
        self.done[self.pos] = done
        self.r[self.pos] = reward
        self.pos = (self.pos + 1) % self.buffer_size
        self.size = min(self.size + 1, self.buffer_size)
    # 随机采样一个batchsize
    def get_sample(self, sample_size):
        i = sample(range(0, self.size), sample_size)
        return self.s1[i], self.a[i], self.s2[i], self.done[i], self.r[i]
```



⑥输出数据录入文件方便后续excel统计（471-511lines)



```python
print('\ntraining...')
begin_t = time.time()
for i_episode in range(args.epochs):
    # 每局开始，重置环境
    s = env.reset()
    # 累计奖励值
    ep_r = 0
    while True:
        # 计算动作
        a = dqn.get_action(np.expand_dims(s, axis=0))
        # 执行动作
        s_, r, done, info = env.step(a)
        # 存储信息
        memory.add_transition(s, a, s_, done, r)
        ep_r += r
        # 学习优化过程
        dqn.learn(memory)
        if done:
            # 检查是否更新了最大奖励
            if ep_r > max_reward:
                max_reward = ep_r
                # 将更新后的最大奖励和回合编号写入文件
                with open('rewards.txt', 'a') as file: # 使用'a'模式追加内容
                    file.write(f'Episode: {i_episode}, Current Max Reward: {max_reward}\n')
                print(f'Ep: {i_episode}, Current Max Reward: {max_reward}')
            # 重置最大奖励更新标志
            max_reward = max(ep_r, max_reward)
            break
        s = s_
print("finish! time cost is {}s".format(time.time() - begin_t))
```



3. 实验分析

在实验中，我们使用GYM平台的Game2048Env环境来测试DQN算法。通过多次运行实验，我们观察到智能体通过调整参数和网络结构，可以优化智能体的性能，使其在游戏中获得更高的分数。实验结果表明，随着训练的进行，智能体的奖励逐渐增加，表明其学习效果在提升。



machine study；training...
|Ep|Current Max Reward|
|---:|---:|
|8|40.0|
|40|84.0|
|41|104.0|
|75|112.0|
|80|208.0|
|96|388.0|
|158|400.0|
|159|536.0|
|181|560.0|
|224|776.0|
|251|928.0|
|279|940.0|
|381|1144.0|
|537|1236.0|
|594|1280.0|
|621|1384.0|
|777|1856.0|
|872|1876.0|
|1060|2000.0|
|1172|2056.0|
|1858|2456.0|
|2304|2632.0|
finish! time cost is 860.2513554096222s
进程已结束，退出代码为0。



全程860s

我将关键处绘制excel图表如下：
1. 个人见解

本人也是第一次接触anaconda3 pytorch等，导致在最终实现这个代码前出现了许多小插曲。

首先是gymnasium不支持python现在的3.12，需要回溯版本3.10，但是官网并没有给出3.10的旧版本直接下载途径。

其次是本代码大部分为现有开源代码，小部分为自己改造，在经过大量学习之后才能修改，让我一开始极其头疼。

最后是有时传值一直在报错，软件包我也不太清楚在anaconda下载、在终端pip install和在python软件包搜寻下载到底有什么区别......

但总而总之这个项目虽然过程很苦，在梳理掉所有的error终于跑得动的时候成就感溢出了。

言归正传，根据上面的excel图表我们可以看出训练初期依旧和大多数一样，总可以很快的找到更高的奖赏，但是在后面我们可以看出应该是接近真实最大奖赏，趋于平缓，耗时更多。

二、文献研读

多智能体强化学习与大语言模型Agent的探讨

引言：

在人工智能的快速发展中，多智能体强化学习和大语言模型Agent成为了研究的热点。本文通过文献阅读，对这两个领域的挑战等进行综述。

1、多智能体强化学习（MARL）中针对训练效率、不稳定性以及信用分配三个主要挑战的详细解决方案：

训练效率问题

多智能体强化学习（MARL）中的训练效率问题主要源于**智能体之间的相互作用和学习过程中的复杂性。**在文献中提到，**集中式方法和分散式方法**是解决这一问题的两种主要途径。集中式方法通过一个全局控制中心来承担学习任务，可以利用全部状态信息进行训练，学习最优的协作机制。然而，这种方法在实际应用中可能面临通信和计算的挑战。分散式方法则允许智能体仅根据局部信息进行学习和决策，这可以提高训练效率，但可能难以捕捉全局最优解。[1]

环境非平稳性问题：

想象一下，你和朋友们在玩一个游戏，游戏规则会随着你们怎么玩而变化。这就是所谓的“环境非平稳性”。为了不让这种变化搞得大家手忙脚乱，我们可以调整学习的速度，就像是调整游戏难度，让每个人都能跟上节奏。或者，我们可以用一些高级的控制技巧，**比如模型预测控制，来预测接下来的变化，并提前做好准备。**

非完全观测问题：

在多智能体学习中，每个智能体就像是一个玩家，只能看到自己周围的一小部分地图。这就像是在玩一个迷宫游戏，你只能看到眼前的几步路。为了解决这个问题，我们可以用一些数学模型，**比如部分可观测马尔可夫决策过程**，来帮助我们猜测那些看不见的地方可能有什么。再加上深度学习，就像是用一个超级强大的地图，来帮助我们更好地理解整个迷宫。[5]

多智能体环境训练模式问题：

这个就像是团队合作时，大家先一起讨论过去的经验，然后再各自去执行任务。这种**集中式训练分散式执行的模式**，就像是大家一起看过去的录像，学习怎么合作得更好，然后再各自去实践。这样，我们既能从过去的经验中学到东西，又能保持每个人行动的灵活性。

不稳定性问题

MARL中的不稳定性问题通常与智能体间的信用分配和策略更新有关。(这里有些难，我主要选择的是论文内容)

Reinforced Inter-Agent Learning 和 Differentiable Inter-Agent Learning算法：

Reinforced Inter-Agent Learning

独立Q学习：在这种变体中，每个智能体学习自己的神经网络，将其他智能体视为环境的一部分。这种方法允许智能体独立地学习，但在执行时仍然是分散的，每个智能体根据自己的观测选择行动。

参数共享：另一种变体中，所有智能体共享一个全局的神经网络。尽管如此，由于每个智能体接收到的观测不同，它们的行为也会有所不同。这种方法减少了需要学习的参数数量，从而加快了学习速度。

RIAL 的关键特点是在执行时智能体是分散的，但在学习时可以共享参数，这有助于智能体学习共同的策略，同时也允许它们根据各自的观测进行特殊化。

Differentiable Inter-Agent Learning

DIAL 方法基于一个洞见：集中式学习提供了比仅仅参数共享更多的机会来改善学习。DIAL 允许在集中式学习期间，智能体之间传递实数值消息，从而将通信行为视为网络之间的瓶颈连接。这样，梯度可以穿过通信通道，使得系统即使在智能体之间也是端到端可训练的。

DIAL 的工作原理如下：

在集中式学习期间，通信动作被一个智能体网络的输出直接连接到另一个智能体网络的输入所取代。这意味着，尽管任务将通信限制为离散消息，但在学习期间，智能体可以自由地向彼此发送实数值消息。由于这些消息像任何其他网络激活一样，梯度可以沿着通道回传，允许跨智能体的端到端反向传播。

DIAL 通过允许梯度从一个智能体流向另一个智能体，为智能体提供了更丰富的反馈，减少了通过试错学习所需的量，并简化了有效协议的发现。在分散执行期间，实数值消息被离散化并映射到任务允许的离散通信动作集。[6]

DIAL 的一个关键优势是它可以自然地处理连续的通信协议，因为它们在集中式学习期间已经被使用。此外，DIAL 可以扩展到大的离散消息空间，因为它学习的是二进制编码而不是RIAL中的一位有效编码。

信用分配问题

在MARL中，智能体需要学会如何将全局奖励分配给各自的行动。以下是几种解决信用分配问题的方法：[4]

显式方法：

这就像是在团队项目中，我们用一些特定的方法来明确每个人的贡献。比如，我们可以采用一些数学工具，比如**反事实推理**，就像是说“如果没有你，我们会怎样”，或者用沙普利值来衡量每个人的“公平”贡献。这些方法本来是其他领域用的，但现在我们把它们用在多智能体学习（MARL）里，来解决谁该得多少“功劳”的问题。

隐式方法：

还有一种方法，就像是我们不用去算每个人具体做了多少，而是**让机器自己通过神经网络去学习**。这在一些特别复杂，用数学方法算不出来的情况下特别有用。就像有时候，团队里的人太多，或者任务太复杂，我们没法一一算清楚每个人的贡献，就让机器自己去“感觉”谁做得多。

基于奖励滤波的信用分配算法：

这个就更有意思了，我们可以把其他智能体的影响看作是噪音，然后在训练过程中，我们把全局的奖励信号过滤一下，分给每个智能体。这样，每个智能体都能得到自己的“小奖励”，帮助他们更好地协作，一起把任务完成得更好。

2. 大语言模型Agent的定义与协作需求

大语言模型Agent的定义：

大语言模型Agent是指基于大型语言模型（LLM）构建的智能代理，它们能够理解和生成自然语言，进行决策制定，并与环境交互。根据文献，大模型Agent的**架构包括Profile模块、Memory模块、Planning模块和Action模块**[2]，这些模块共同定义了Agent的角色、目标、能力、知识和行为方式。

大语言模型Agent之间的协作需求：

其需求主要源于以下几个方面：

提升决策水平：

就像团队项目一样，不同的成员各抒己见，分享自己的见解和知识，这样大家一起讨论，就能做出更周全、更靠谱的决策。

增强适应性：

合作能帮我们突破个人能力的局限。就像在新学期开始时，面对不熟悉的课程，和同学一起学习，就能更快地适应新环境和新挑战。

提高效率：

在面对复杂的大项目时，如果大家分工合作，各司其职，就能更快地把事情搞定。这就像是团队作业，每个人都负责一部分，最后整合起来，效率自然高。

应对复杂挑战：

面对那些需要跨学科知识和技能的大难题，一个人的力量可能不够。这时候，团队合作就能集合大家的智慧和能力，一起攻克难关。[3]

总的来说，多智能体强化学习的问题和解决方案，以及大语言模型智能体的定义和合作需求，都是AI领域里的热门话题。深入研究这些，能推动智能技术的进步，让它们在更多领域大展身手。

相关文献引用：(已经做了超链接处理)

[1]多智能体系统深度强化学习：挑战、解决方案和应用的回顾《CSDN博客》

[2]7000长文：一文读懂Agent，大模型的下一站《知乎专栏》

[3]AI Agent框架（LLM Agent）：LLM驱动的智能体如何引领行业变革，应用探索与未来展望《SegmentFault 思否》

[4]多智能体强化学习（五）MARL的挑战_不考虑其他智能体策略-CSDN博客

[5]多智能体深度强化学习综述笔记_多智能体深度强化学习最新研究进展-CSDN

[6]Learning to Communicate with Deep Multi-Agent Reinforcement Learning《ar5iv》
