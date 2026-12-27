---
source_id: artificial-intelligence-intro-025
course_id: artificial_intelligence_intro
title: "微信图片_20260709113658_29"
original_file: "学科资料/人工智能导论/押押押/微信图片_20260709113658_29_328.png"
document_role: note
year: 2026
locator_type: none
---

# 微信图片_20260709113658_29



## 15. 马尔科夫决策过程有哪些元素？
六要素：$\langle S,A,P,R,\gamma,\pi\rangle$。

| 元素 | 符号 | 含义 |
|---|---|---|
| 状态 | $S$ | 环境的所有可能状态 |
| 动作 | $A$ | 智能体可执行的所有动作 |
| 状态转移概率 | $P(s'\mid s,a)$ | 执行 a 后从 s 转移到 s' 的概率 |
| 奖励 | $R$ | 环境反馈的即时奖励信号 |
| 折扣因子 | $\gamma$ | $0<\gamma\le1$，平衡即时奖励与长期回报 |
| 策略 | $\pi(a\mid s)$ | 在状态 s 下选择动作 a 的概率 |

马尔科夫性：下一状态仅取决于当前状态和动作，与历史无关（$P(s'\mid s,a)$ 不依赖过去的状态序列）。
三大特点：基于评估、交互性、序列决策过程。

- 靠近0（$\gamma\to0$）：更喜欢即时奖励（“近视”，Myopic）。
- 靠近1（$\gamma\to1$）：更喜欢长期回报（“有远见”，Far-sighted）。

数学公式上的直观解释：强化学习中智能体追求“累计折扣回报 $G_t$”的最大化。
$$G_t=R_{t+1}+\gamma R_{t+2}+\gamma^2R_{t+3}+\gamma^3R_{t+4}+\cdots.$$
$R_{t+1}$ 是下一步能拿到的即时奖励，$R_{t+2},R_{t+3}$ 是未来的奖励。
1. 当 $\gamma\to0$ 时（比如 $\gamma=0$），代入：
$$G_t=R_{t+1}+0\times R_{t+2}+0\times R_{t+3}+\cdots=R_{t+1}.$$


