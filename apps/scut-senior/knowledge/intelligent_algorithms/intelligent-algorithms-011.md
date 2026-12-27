---
source_id: intelligent-algorithms-011
course_id: intelligent_algorithms
title: "14. 多目标优化pr"
original_file: "学科资料/智能算法/智能算法PPT与笔记（开源）/14. 多目标优化pr.pdf"
document_role: note
year: 
locator_type: page
---

# 14. 多目标优化pr

<!-- page: 1 -->



# 智能算法及应用
## 14. 多目标优化
华南理工大学2025。



<!-- page: 2 -->



## 多目标优化提出的背景、定义与相关概念
### 多目标优化问题
- 国际上通常认为多目标优化问题（Multi-objective Optimization Problem，MOP）最早是由1896年政治经济学家Pareto针对社会资源分配提出的最优概念：用来描述一种理想的经济状态，其中不可能在不损害至少一个体的情况下改善任何个体的福利。
- 在多目标优化问题中，这一概念被用来描述一种情况，即在多个目标之间无法进行改进而不牺牲至少一个其他目标的情况。



<!-- page: 3 -->



多目标优化问题：MOP要求对多个目标同时优化，而往往优化的多个目标之间是相互冲突的。
例子：质量 vs 成本；价格 vs 时间；收益 vs 风险；模型效果 vs 模型训练代价；资源使用效率 vs 可持续发展。



<!-- page: 4 -->



## 多目标优化问题
问题示例：某工厂生产两种产品A和B，每件产品A需制造和装配工时1时和1.25时，每件产品B需制造和装配工时1时和0.75时，每月制造和装配车间分别能提供最多200工时；另外，每月市场对产品A需求量很大（无限大），而对产品B的最大需求量为150件，产品A和B的售价分别为4元和5元。
问：如何安排生产，最大限度满足市场需求，并产值最大？
设计变量：产品A件数 $x_1$，产品B件数 $x_2$。
目标函数：$\max F(X)=[f_1(X),f_2(X)]^T=[x_1,4x_1+5x_2]^T$。
约束条件：
$$\begin{aligned}
g_1(X)&=200-x_1-x_2\ge0;\\
g_2(X)&=200-1.25x_1-0.75x_2\ge0;\\
g_3(X)&=150-x_2\ge0;\\
g_4(X)&=x_1\ge0;\\
g_5(X)&=x_2\ge0.
\end{aligned}$$



<!-- page: 5 -->



多目标优化问题是一种典型的偏序问题，其优化目标由多个相互冲突的目标组成，任意目标之间不一定能比较出优劣。

如何选择购买车辆？纵轴Maximize comfort（最大化舒适度），横轴Minimize cost（最小化成本）。
- 车辆1：成本最小，舒适度最差。
- 车辆7：成本最高，舒适度最好。
- 不考虑单个目标上的最优，我们有了“折衷”选择，即车辆2、3、4、5、6。
- 但一般没有人会选择车辆8。

图中红色Pareto-optimal front依次通过车辆1、2、3、4、5、6、7，从左下延伸至右上；车辆8处于前沿曲线右下方的可行区域中，成本较高但舒适度较低，因而被支配。



<!-- page: 6 -->



## 多目标优化问题
一般数学表示：给定一个包含 $m$ 个优化目标的多目标优化问题（不失一般性，这里以最小化作为优化目标），
$$\min_{\mathbf x\in D}\mathbf f(\mathbf x)=\min\{f_1(\mathbf x),f_2(\mathbf x),\ldots,f_m(\mathbf x)\},$$
$$\text{s.t.}\quad \mathbf x=\{x_1,x_2,\ldots,x_n\}\in\mathbb R^n.$$
$D$ 为 $n$ 维决策空间中的可行域，$\mathbf x$ 为 $D$ 中的一个决策向量，$\mathbf f(\cdot)$ 为决策向量到 $m$ 维目标空间的映射关系表达式，$f_1(\mathbf x),f_2(\mathbf x),\ldots,f_m(\mathbf x)$ 为相互冲突的目标函数。



<!-- page: 7 -->



## 多目标优化
- 方式一：由人来判断（非Pareto机制）。
  - 加权：决策者决定每个目标函数不同的权重因子，将所有的目标函数整合为一个目标函数；决策者需要根据每个目标的相对重要性来设定权重。
  - 优点：简单；缺点：主观有偏差。
- 方式二：不由人来判断（Pareto机制）。
  - 使用Pareto提出的Pareto最优（Pareto optimality）作为求解MOPs的基本准则；在不影响其他目标的情况下，无法改善任何一个目标的解被认为是帕累托最优解。
  - 优点：全面客观；缺点：计算复杂度相对较高。



<!-- page: 8 -->



## Pareto最优概念
Pareto支配（Pareto dominate）：假设在可行域 $D$ 中，给定任意两个决策向量 $\mathbf u=\{u_1,u_2,\ldots,u_n\}^T$ 和 $\mathbf v=\{v_1,v_2,\ldots,v_n\}^T$，我们称向量 $\mathbf u$ 支配向量 $\mathbf v$（$\mathbf u\succ\mathbf v$），需要满足如下条件：
$$\forall i\in\{1,2,\ldots,m\},\,f_i(\mathbf u)\le f_i(\mathbf v)$$
$$\exists j\in\{1,2,\ldots,m\},\,f_j(\mathbf u)< f_j(\mathbf v).$$
图例：蓝色非支配解（Non-dominated solution）构成从左上到右下的Pareto前沿；灰色被支配解（Dominated solution）位于前沿右上方；左下红圈点为两个目标同时最优所对应但不可达到的解（Unattainable solution corresponding to the optimum of both objectives）。



<!-- page: 9 -->



## Pareto最优概念
- Pareto最优解（Pareto optimal solution）：在可行域 $D$ 中，当且仅当没有其他决策向量 $\mathbf u$ 支配 $\mathbf u^*$ 时，$\mathbf u^*$ 为Pareto最优解，也可称为非劣解（non-inferior solution）或非支配解（non-dominated solution）。
- 弱Pareto最优解（Weakly Pareto optimal solution）：一个 $n$ 维决策向量 $\mathbf u=\{u_1,u_2,\ldots,u_n\}^T$ 被称为弱Pareto最优解，当且仅当不存在一个 $n$ 维决策向量 $\mathbf v=\{v_1,v_2,\ldots,v_n\}^T$ 满足：
$$\forall j\in\{1,2,\ldots,m\},\ f_j(\mathbf v)<f_j(\mathbf u).$$
所有的Pareto最优解都是弱Pareto最优解，而弱Pareto最优解不一定是Pareto最优解。



<!-- page: 10 -->



## Pareto最优概念
- Pareto最优解集（Pareto optimal set）：所有Pareto最优解组成的集合称为一个Pareto解集，记作PS。
- Pareto最优前沿（Pareto optimal front）：Pareto解集映射到目标空间组成的集合称为Pareto前沿，记作PF。
- 近似解集（Approximation Set）：一般来说，准确的Pareto最优解集是很难获取的，其近似集相对来说更容易得到，因此一般使用一定数量的近似集来表示Pareto最优解集。
- 近似前沿（Approximation front）：近似集映射到目标空间组成的集合称为近似前沿。



<!-- page: 11 -->



## 其他特殊解概念
其他特殊解（理想点、最差点和乌托邦点）在多目标优化算法中经常被用来归一化不同量纲的目标函数。
- 理想点（Ideal objective vector）：对于每个 $i=\{1,2,\ldots,m\}$，可行域 $D$ 中的所有决策向量 $\mathbf{x}$ 映射到目标空间对应的目标函数 $f_i(\mathbf{x})$ 的下确界 $z_i^*$ 组成的向量称为理想点 $\mathbf z^*$，记作 $\mathbf z^*=\{z_1^*,z_2^*,\ldots,z_m^*\}$。
- 最差点（Nadir objective vector）：对于每个 $i=\{1,2,\ldots,m\}$，可行域 $D$ 中所有决策向量 $\mathbf{x}$ 映射到目标空间对应的目标函数 $f_i(\mathbf{x})$ 的上确界 $z_i^{nad}$ 组成的向量记作 $\mathbf z^{nad}=\{z_1^{nad},z_2^{nad},\ldots,z_m^{nad}\}$。（课件此处误称为“理想点”。）
注：一般采用理想点和最差点对目标函数进行归一化处理：
$$f_i^{norm}(\mathbf x)=\frac{f_i(\mathbf x)-z_i^*}{z_i^{nad}-z_i^*}.$$



<!-- page: 12 -->



1 多目标优化提出的背景、定义与相关概念
# 其他特殊解概念
- 乌托邦点（Utopian objective vector）：
  - 某些算法需要借助一个在每个目标维度$i=\{1,2,\ldots,m\}$都优于理想点的特殊点来指导其优化过程，因而引入了乌托邦点。
  - 对于每个$i=\{1,2,\ldots,m\}$，由$\mathbf{z}^*$每个元素$z_i^*$减去一个足够小的值$\tau_i$，称为乌托邦点，记作$z_i^u=z_i^*-\tau_i$；
  - 乌托邦点是不可达的，仅作为性能评估的基准，帮助评价其他解的接近度。



<!-- page: 13 -->

![page-013.jpg](../_visuals/8e232d0a1e0184ce23c89a4e17a70db6ea1dd6a05c1b3915d89e16f84d50de28.jpg)

# Pareto最优概念示意图
在决策空间中，决策向量$\{\mathbf{x}_a,\mathbf{x}_1,\mathbf{x}_2,\mathbf{x}_b\}$组成一个Pareto最优解集PS；在目标空间中，对应在目标空间组成Pareto最优前沿$\{\mathbf{z}_a,\mathbf{z}_1,\mathbf{z}_2,\mathbf{z}_b\}$。
图中决策空间$x_1,x_2,x_3$，可行域D内PS；通过目标函数$f(\cdot)$映射至目标空间，两目标$f_1,f_2$均最小化，标出PF、$\mathbf z^*$（理想点）、$\mathbf z^u$（乌托邦点）、$\mathbf z^{nad}$及$\tau_1,\tau_2$。



<!-- page: 14 -->



Pareto最优解集的性能评价
- MOP的求解本质上是获得一组能够代表真实Pareto最优解集的近似优化解集。
- 如何评价近似解集的优劣：
  - 收敛性：评价近似前沿与真实Pareto前沿之间的逼近程度，用于评定所得解集是否为真实Pareto最优解；
  - 多样性：评价近似解集在真实Pareto前沿上的分布情况，用于评定解集能否从多样性（diversity）和均匀性（uniformity）上近似代表真实Pareto前沿。
图示近似解到真实前沿的距离以及沿前沿的分布。



<!-- page: 15 -->



# Pareto最优解集的性能评价
世代距离（Generational Distance, GD）：
$$\mathrm{GD}(X^*,PF)=\frac1{|X^*|}\sum_{x\in X^*}\left(\min_{p\in PF}\|f(x)-p\|\right).$$
- $X^*$：算法生成的解集
- PF：真实的帕累托前沿（Pareto Front）
- $f(x)$：解x的目标函数值向量
- $\|\cdot\|$：通常为欧氏距离（也可用其他范数）
图中绿线Approximate Pareto Front中的每个点到蓝线True Pareto Front的最近距离$d_i$。



<!-- page: 16 -->



# Pareto最优解集的性能评价
世代距离（Generational Distance, GD）：
$$\mathrm{GD}(X^*,PF)=\frac1{|X^*|}\sum_{x\in X^*}\left(\min_{p\in PF}\|f(x)-p\|\right).$$
|优点|缺点|
|---|---|
|计算简单、直观；可用于初步优化方向判断。|依赖已知完整真实PF；仅评估收敛性，忽略多样性；对前沿覆盖率不敏感（解集覆盖不完整时，GD依然可以很小）。|



<!-- page: 17 -->



# Pareto最优解集的性能评价
反世代距离（Inverted Generational Distance, IGD）：
$$\mathrm{IGD}(X^*,PF)=\frac1{|PF|}\sum_{p\in PF}\left(\min_{x\in X^*}\|p-f(x)\|\right).$$
与GD相同，但方向相反（从真实前沿PF向生成的解集$X^*$测量）。
图中蓝色True Pareto Front每点到绿色Approximate Pareto Front的最近距离$d_i$。



<!-- page: 18 -->



# Pareto最优解集的性能评价
反世代距离（Inverted Generational Distance, IGD）：
$$\mathrm{IGD}(X^*,PF)=\frac1{|PF|}\sum_{p\in PF}\left(\min_{x\in X^*}\|p-f(x)\|\right).$$
|优点|缺点|
|---|---|
|同时反映收敛性和多样性；对前沿覆盖率敏感（解集覆盖越完整，IGD越小）。|依赖已知完整真实PF；鲁棒性不及IGD+。|



<!-- page: 19 -->



# Pareto最优解集的性能评价
反世代距离+（Inverted Generational Distance Plus, IGD+）：
$$\mathrm{IGD}(X^*,PF)=\frac1{|PF|}\sum_{p\in PF}\left(\min_{x\in X^*}\|p-f(x)\|\right)$$
$$\mathrm{IGD}^+(X^*,PF)=\frac1{|PF|}\sum_{p\in PF}\left(\min_{x\in X^*}\sqrt{\sum_{k=1}^m(\max(f_k(x)-p_k,0))^2}\right).$$
使用修正距离，仅惩罚生成解比真实前沿差的维度。
解决传统IGD无法处理生成解超越真实前沿的问题（如真实前沿未完全发现时），更严格反映解的支配关系。



<!-- page: 20 -->



# Pareto最优解集的性能评价
超体积（Hypervolume, HV）：
$$HV(X^*)=\mathrm{Volume}\left(\bigcup_{x\in X^*}[f_1(x),z_1^r]\times\cdots\times[f_m(x),z_m^r]\right).$$
测量由算法生成的近似帕累托前沿与一个参考点（通常是一个“反乌托邦点”）之间形成的区域的体积（或面积，在二维情况下）。
图中绿色Approximate Pareto Front、蓝色True Pareto Front、黑色Reference Point，蓝色阶梯阴影区即Hypervolume，表示各个解与参考点构成的轴对齐矩形并集。



<!-- page: 21 -->



# Pareto最优解集的性能评价
超体积（Hypervolume, HV）：
$$HV(X^*)=\mathrm{Volume}\left(\bigcup_{x\in X^*}[f_1(x),z_1^r]\times\cdots\times[f_m(x),z_m^r]\right).$$
|优点|缺点|
|---|---|
|同时反映收敛性和多样性；不依赖真实PF。|计算复杂度随着目标数量的增加而指数性增长。当目标数超过三个时，计算HV变得非常耗时；结果对参考点的选择非常敏感。参考点需要足够差，但这有时难以准确设定。|



<!-- page: 22 -->



进化多目标优化算法的发展
- 进化多目标优化算法主要分为以下三类：
  - 基于Pareto支配关系的方法：以NSGA-II为例
  - 基于分解的方法：以MOEA/D为例
  - 基于指标的方法：通过性能指标来指导种群的进化



<!-- page: 23 -->



2 多目标优化的典型算法（一）——NSGA-II
# 基于Pareto支配关系的方法——NSGA-II
- NSGA-II（Non-dominated Sorting Genetic Algorithm-II）算法在2002年由Deb等人提出，“A fast and elitist multi-objective genetic algorithm: NSGA-II”；
- NSGA-II在NSGA的基础上，通过快速非支配排序提升了算法效率；引入拥挤度排序，提升了算法在多样性上的表现；同时通过父代与子代共同对比的方式实现了精英保留策略。
- NSGA-II算法的三大特征：
  - 它使用精英保留策略（elitism）
  - 它强调非支配解（non-dominated solutions）
  - 它使用一个显式的多样性保留机制（diversity-preserving mechanism）



<!-- page: 24 -->



# NSGA-II的总体流程
- 步骤1：随机产生一个规模为N的初始种群$P_t$，进化代数$t=0$；
- 步骤2：对$P_t$执行选择、交叉、变异等进化操作生成新的种群$Q_t$；
- 步骤3：组合父代$P_t$和子代$Q_t$，得到$R_t=P_t\cup Q_t$；
- 步骤4：对$R_t$执行快速非支配排序，得到分等级的非支配集（$F=F_1,F_2,F_3,\cdots$）；
- 步骤5：按非支配集等级依次填充下一代种群$P_{t+1}$，直至$P_{t+1}$满足规模：
  - 当满足$|F_i|+|P_{t+1}|\le N$，直接将非支配集$F_i$填充到$P_{t+1}$中；
  - 当满足$|F_i|+|P_{t+1}|>N$，将$P_{t+1}$中不足N的剩余部分按照拥挤距离排序填满；
- 步骤6：如果满足结束条件，算法结束；否则，返回步骤2进行下一次迭代。



<!-- page: 25 -->

NSGA-II的总体流程：开始→初始化算法参数→生成父代种群P；P经过交叉、变异生成子代种群Q；合并种群R=P∪Q→快速非支配排序→计算种群个体的拥挤度→选择合适个体进入下一代→满足终止条件？是则结束，否则返回生成父代种群P。

<!-- page: 26 -->



NSGA-II的总体流程：
父代$P_t$与子代$Q_t$合并成$R_t=P_t\cup Q_t$；通过非支配排序（non-dominated sorting），形成$F_1,F_2,F_3,\ldots$各级前沿。依次放入下一代（next generation）$P_{t+1}$；最后一层不足以全部容纳时，用拥挤距离排序（crowding distance sorting）选择所需个体，其余层或剩余个体淘汰（rejected）。



<!-- page: 27 -->



精英策略
- NSGA-II算法引入精英策略（Elitism），扩大采样空间；
- 将父代种群与其产生的子代种群组合，共同竞争产生下一代种群；
- 有利于保持父代中的优良个体，并通过对种群中所有个体的分层存放，使得最佳个体不会丢失，迅速提高种群水平；



<!-- page: 28 -->



快速非支配排序
- 快速非支配排序将种群分成多个不同水平的Pareto前沿，位于不同前沿中的个体拥有不同的非支配等级；
- 图中F1、F2为两目标坐标轴，红色Rank1最靠近左下方，绿色Rank2位于其外侧，蓝色Rank3位于更外侧。



<!-- page: 29 -->



# 快速非支配排序
- 步骤1：遍历种群中所有个体，对于每个个体p，计算两个变量值：
  - 被支配数$n_p$：支配个体p的个体数量；
  - 支配集合$S_p$：个体p支配的个体集合；
- 步骤2：找到第一层非支配前沿$F_1$，即此时所有满足$n_p=0$的个体；
- 步骤3：更新$n_p$，找到第二层非支配前沿$F_2$：
  - 对于所有$n_p=0$的个体p，遍历其$S_p$中的所有个体q，令$n_q=n_q-1$；
  - 如果此时$n_q=0$，将个体q加入$F_2$中；
- 步骤4：更新$n_p$，找到第三层非支配前沿$F_3,\ldots$，直至种群中的所有个体完成排序。



<!-- page: 30 -->



拥挤距离排序
- 同一层非支配个体集合中，为了保证解的个体能均匀分布在Pareto前沿，就需要使同一层中的非支配个体具有多样性；否则，个体都在某一处“扎堆”，无法得到Pareto最优解集；
- NSGA-II算法采用拥挤度策略，即计算同一非支配层级中某给定个体周围其他个体的密度。



<!-- page: 31 -->



# 拥挤距离排序
- NSGA-II算法定义拥挤距离（crowding distance）来估计个体密度；
- 某个体的拥挤距离越小，这个个体被其他个体拥挤的程度越高；
  - 第i个个体的拥挤距离$d_i$：
  $$d_i=\sum_{j=1}^m|f_j^{i+1}-f_j^{i-1}|$$
  - i−1和i+1表示个体i沿着其所在的Pareto前沿两边邻近的个体；
  - $f_j^{i-1}$和$f_j^{i+1}$分别表示个体i−1和i+1的第j个目标值（左图中，j=1和2）。
图中$(f_1,f_2)$坐标系中以i−1和i+1为对角顶点的虚线矩形（Cuboid）包围个体i。



<!-- page: 32 -->



# 拥挤度比较算子
- 拥挤度比较算子（crowded-comparison operator）结合非支配等级和拥挤距离来选择个体，以实现更广的Pareto最优解分布。
- 种群中的每个个体都具有两个属性：
  - 非支配等级$i_{rank}$：1为最高等级；
  - 拥挤距离$i_{distance}$；
- 拥挤度排序：
  - 对于不同非支配等级的两个个体，选择$i_{rank}$值更低的个体；
  - 如果两个个体的等级相同，选择$i_{distance}$更大的个体；
crowded comparison operator (i,j):
$$i<_{n}j\quad\text{if }(i_{rank}<j_{rank})\text{ or }((i_{rank}=j_{rank})\text{ and }(i_{distance}>j_{distance})).$$



<!-- page: 33 -->



基于Pareto支配关系的多目标优化算法
- 基于Pareto支配关系的多目标进化优化方法利用支配关系将种群中的个体分为不同的层级
  - 越靠近底部层级的个体，适应度值越高，被选择概率越大；
  - 同一层级中的个体互非支配，需通过拥挤距离或小生境机制来选择个体；
- 在目标个数为2–3时有比较好的性能；
- 当目标数量增加时，任两解相互非支配的概率增加，导致非支配前沿变得更加密集和广泛，这使得算法难以区分解的优劣，因为更多的解彼此之间无法明确区分优先级；同时，目标空间增大，计算解的拥挤程度计算开销较大。



<!-- page: 34 -->



3 多目标优化的典型算法（二）——MOEA/D
# 基于分解的多目标算法——MOEA/D
- MOEA/D（Multi-objective Evolutionary Algorithm based on Decomposition）算法在2007年第一次系统地被Qingfu Zhang等人提出；
- 通过将多目标优化问题分解成若干个单目标优化子问题来解决。这些子问题同时被进化算法优化，每个子问题都关注于Pareto前沿的一个区域。



<!-- page: 35 -->



# 基于分解的多目标算法——MOEA/D
- MOEA/D方法的特点：
  - 生成一组权重向量将多目标优化问题转化成一系列子问题，得到一组最优解：
  $$\min g^{ws}(\mathbf{x}\mid\boldsymbol\lambda)=\sum_{i=1}^m\lambda_i f_i(\mathbf{x})$$
  - 采用子问题的邻域关系，以协作的方式同时优化所有子问题。
Schematic of MOEA/D：Object space坐标$f_1,f_2$均最小化（minimization），Ideal point为左下角红点；从Ideal point射出多个不同权重方向虚线，与Pareto front曲线相交得到分布于不同位置的解；曲线上方为Feasible region。



<!-- page: 36 -->



## 3 多目标优化的典型算法（二）—— MOEA/D
### MOEA/D的总体流程
- 步骤1：生产$N$个均匀分布的权重向量，$\lambda_1,\lambda_2,\cdots,\lambda_N$（$N$为种群大小）；
- 步骤2：初始化种群$P_0$，理想点$z^*$，每个权重向量的邻居个数$T$，第$i$个权重向量的$T$个邻居的编号$B(i)=(i_1,i_2,\cdots,i_T)$；
- 步骤3：对于每个个体$x^i$（$i=1,2,\cdots,N$），
  - 构造新解：从$B(i)$中随机选择两个索引$k,l$，再基于$x^k$和$x^l$生成新解$y$；
  - 更新$z^*$：对于$j=1,2,\cdots,m$，如果$f_j(y)<z_j^*$，则用$f_j(y)$取代$z_j^*$；
  - 更新近邻解：对于每一个$j\in B(i)$，如果$g(y\mid\lambda_j,z^*)\le g(x^j\mid\lambda_j,z^*)$，则用解$y$取代$x^j$；
- 步骤4：如果满足结束条件，算法结束；否则，返回步骤3进行下一次迭代。



<!-- page: 37 -->



## MOEA/D的总体流程
开始 → 初始化算法参数（含权重向量等）→ 产生初始群体 → 满足终止条件？
- 是：结束。
- 否：每个子问题在邻域内交叉变异 → 根据聚合函数值更新父代种群 → 返回终止条件判断。



<!-- page: 38 -->



## 聚合方法
- MOEA/D通过聚合函数将多目标优化问题转化成一系列子问题，需要生成一组在目标空间均匀分布的参考权重向量来指导选择；
- MOEA/D中聚合方法有如下三种方式：
  - 加权和方法（weighted sum approach）
  - 切比雪夫方法（Tchebycheff approach）
  - 基于惩罚的边界交叉方法（penalty-based boundary intersection approach, PBI）



<!-- page: 39 -->



## 加权和方法
- 直接给每一个目标赋一个权重来衡量该目标的重要程度；
- 假设$\lambda=(\lambda_1,\lambda_2,\cdots,\lambda_m)^T$是一个权重向量且满足权重之和为1，那么一个多目标优化问题可以转化为，
$$\min g^{ws}(\mathbf x\mid\boldsymbol\lambda)=\sum_{i=1}^m\lambda_i f_i(\mathbf x).$$
- 使用不同的权重向量，可以得到一组不同的子问题。



<!-- page: 40 -->



## 加权和方法
- 权重聚合方法的等高线为一族与方向向量垂直的平行直线。当Pareto前沿是凸的，通过调整权重可以有效地探索整个前沿。

在加权和方法里，标量化函数是
$$g(x)=\lambda_1f_1(x)+\lambda_2f_2(x).$$
把$g(x)$固定成某个常数$c$时，你得到的是方程
$$\lambda_1f_1+\lambda_2f_2=c,$$
它在$f_1-f_2$平面上对应一条直线；直线的法向量就是$\boldsymbol\lambda=(\lambda_1,\lambda_2)$。
法向量垂直于直线，所以所有等高线都与$\boldsymbol\lambda$垂直，而当$c$改变时，这些直线只是平移，因而彼此平行。
图示：$f_1,f_2$平面中的灰色Attained Objective Set、红色PF曲线；不同方向权重$\lambda,\lambda'$沿各自垂直的平行等高线向前沿推进。



<!-- page: 41 -->



## 加权和方法
- 权重聚合方法的等高线为一族与方向向量垂直的平行直线。当Pareto前沿是凸的，通过调整权重可以有效地探索整个前沿。
- 权重聚合方法不能很好地处理真实Pareto面为凹状的问题。当最小化问题的真实Pareto面为凹状时，所有的权重聚合函数的最优解位于Pareto面的边缘区域。（位于Pareto面的中间部分的解具有较差的适应度值。）



<!-- page: 42 -->



## 切比雪夫方法
- 该方法构造的优化子问题定义如下：
$$\min g^{tche}(\mathbf x\mid\boldsymbol\lambda,\mathbf z^*)=\max_{1\le i\le m}\{\lambda_i|f_i(\mathbf x)-z_i^*|\}.$$
$\mathbf z^*=(z_1^*,\cdots,z_m^*)$是理想点且$z_i^*=\min\{f_i(\mathbf x)\mid\mathbf x\in\Omega\},i\in\{1,2,\cdots,m\}$。
- 上述子问题的每一个最优解都对应MOP中的一个Pareto最优解；
通过改变权重向量，可以得到不同的Pareto最优解；



<!-- page: 43 -->



## 切比雪夫方法
- 切比雪夫方法子问题的等值线沿方向向量呈直角锯齿状，具有“更窄”的收敛接收区域，既可以处理Pareto面为凸状的问题，也可以处理Pareto面为非凸形状的问题。
在Tchebycheff标量化里：
$$g(x)=\max\{\lambda_1|f_1-z_1^*|,\lambda_2|f_2-z_2^*|\}.$$
把$g(x)=c$固定，就要求两项里“较大的那一个”恰好等于$c$。
于是等值线由两段水平+垂直线段组成，拐成90°，看上去像沿着权向量$\lambda$“台阶式”向外扩展的直角锯齿。
图示：灰色Attained Objective Set、红色PF、理想点$z^*$；绿色水平和竖直等值线相交于直角，随着权重方向调整与前沿相交于A等点。



<!-- page: 44 -->



## 基于惩罚的边界交叉方法
- PBI方法构造的优化子问题定义如下，
$$\min g^{pbi}(\mathbf x\mid\boldsymbol\lambda,\mathbf z^*)=d_1+\theta d_2$$
$$d_1=\frac{\|(F(\mathbf x)-\mathbf z^*)^T\boldsymbol\lambda\|}{\|\boldsymbol\lambda\|},\quad d_2=\left\|(F(\mathbf x)-\mathbf z^*)-d_1\frac{\boldsymbol\lambda}{\|\boldsymbol\lambda\|}\right\|.$$
$\theta>0$为预设的惩罚参数，控制$d_1$和$d_2$的平衡；
$d_1$控制解的收敛性，$d_2$控制解的分布性。



<!-- page: 45 -->

![必要图示](../_visuals/3c05420c62959d2fc661ea531d56ba6bd1c6fc81f16aee6480f1c5d843b94539.png)

## 基于惩罚的边界交叉方法
- 权重向量指导进化的直线就是权重向量所在的直线；
图左：$f_1,f_2$平面、Attained Objective Set、PF曲线、理想点$z^*$、权重向量$w=(0.5,0.5)^T$，$F(x)$到权重向量直线投影；$d_1$为沿权重向量的距离，$d_2$为垂直距离。右侧三图对应$\theta=0,1,2$的等高线，水平位置从0.35、0.7、1.05至1.4等。



<!-- page: 46 -->



## 基于指标的多目标优化算法
- 核心思想：以质量指标（如Hypervolume, IGD）直接衡量解集优劣，并用于个体选择。
- 代表算法：
  - IBEA (2005)：通用框架，使用加性$\epsilon$指标($I_{\epsilon+}$)
  - SMS-EMOA (2008)：使用子集贡献的超体积(HV)作为选择准则
  - HypE (2014)：利用采样近似HV，降低计算复杂度
- 优势：与最终评估一致，直接优化用户关心的指标
- 局限：
  - HV计算复杂度随目标数指数增长
  - 指标选择影响算法行为，需要谨慎匹配应用场景



<!-- page: 47 -->



## 4 多目标优化的应用：“以图搜图”
用户随手拍一张照片即可精准检索，省去了繁琐的文字描述，简化了用户的购物流程，提高了电商购物体验。
示例：用户拍摄红裙，通过电商应用检索相似的红裙商品。
流程：特定实例 → 检索 → 数据库中的相似实例 → 特定场景的多样化推荐。
- 完成精准检索需要许多算法技术支撑。
- 图像数据库庞大，查询效率也是核心问题之一。



<!-- page: 48 -->

![必要图示](../_visuals/7e67ec9671b4c47a469eca0bb863051073c36cfda677a93e4927c137462b462d.png)

## 多样化搜图优化场景
- 多目标图像排序优化场景：“相关性” VS “多样性”
旅游场景“金字塔”：原结果几乎都是埃及金字塔近似照片，重排后出现不同地点、拍摄视角、金字塔模型与图示。
物品搜索“苹果”：原结果包含水果、苹果公司标志及手机等重复类别，重排后水果、品牌标志、手机、电脑和其他产品交错呈现。



<!-- page: 49 -->



## 多样化搜图优化
- 多目标优化的主要技术实现在于查询过程中的图像排序（精排）阶段完成。
流程：几万/亿图片 → 粗排（召回） → 几千图片 → 精排 → 图片1、图片2、…、图片k。
量化多目标优化指标：“相关性”和“多样性”。
精排采用基于Pareto支配关系的图像多目标重排优化。
- Pareto多目标优化保证原有目标效果不降低的情况下，提升最终的图片展示效果。


