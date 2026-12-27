---
source_id: swarm-intelligence-009
course_id: swarm_intelligence
title: "群体智能"
original_file: "学科资料/群体智能/PPT/群体智能 (1).png"
document_role: note
year: 
locator_type: none
---

# 群体智能



## 粒子群优化——更新公式
权重因子：惯性因子 $\omega$，学习因子 $c_1,c_2$。
$$v_{id}^k=w v_{id}^{k-1}+c_1r_1(pbest_{id}-x_{id}^{k-1})+c_2r_2(gbest_d-x_{id}^{k-1})$$
粒子的速度更新主要由三部分组成：
- 前次迭代中自身的速度 $\omega v_k$
- 自我认知部分 $c_1r_1(pbest_{id}-x_{id}^{k-1})$
- 社会经验部分 $c_2r_2(gbest_d-x_{id}^{k-1})$

学习因子 $c_1$，$c_1=0$：无私型粒子群算法，“只有社会，没有自我”，迅速丧失群体多样性，易陷入局优而无法跳出。


