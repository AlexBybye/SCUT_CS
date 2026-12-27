---
source_id: intelligent-algorithms-016
course_id: intelligent_algorithms
title: "5. 蚁群优化pr"
original_file: "学科资料/智能算法/智能算法PPT与笔记（开源）/5. 蚁群优化pr(1).pdf"
document_role: note
year: 
locator_type: page
---

# 5. 蚁群优化pr

<!-- page: 1 -->



# 智能算法及应用
5. 群体搜索——蚁群优化算法



<!-- page: 2 -->



## 组合最优化（Combinatorial Optimization, COP）
哪类更难？
- 连续优化问题：决策变量连续取值，因此决策空间是无穷大的。
- 组合优化问题：决策变量离散取值，因此可能的组合是有穷的。
图例：连续目标函数曲面；Solution of a travelling salesman problem: the black line shows the shortest possible loop that connects every red dot.



<!-- page: 3 -->



### 1 基本原理
双桥实验：https://www.bilibili.com/video/BV1vh4y1f7eB/?spm_id_from=333.337.search-card.all.click
Nest—Food：起初沿直线往返；出现 Obstacle 后分别从两侧绕过；最后集中到较短的一侧。蚂蚁总能找到蚁穴与食物之间的最短路径。



<!-- page: 4 -->



### 1 基本原理
自然界蚂蚁群体在寻找食物过程中，通过一种被称为信息素(Pheromone)的物质实现相互的间接通信，从而能够合作发现从蚁穴到食物源的最短路径。通过对这种群体智能行为的抽象建模，研究者提出了蚁群优化算法(Ant Colony Optimization, ACO)，为最优化问题、尤其是组合优化问题的求解提供了一种有力的手段。



<!-- page: 5 -->



### 1 基本原理
- 随机搜索：蚂蚁在寻找食物的过程中往往是随机选择路径的，但它们能感知当前地面上的信息素浓度，并倾向于往信息素浓度高的方向行进。
- 信息素累积：信息素由蚂蚁自身释放，是实现蚁群内间接通信的物质。较短路径上蚂蚁的往返时间比较短，单位时间内经过该路径的蚂蚁多，信息素的积累速度比较长路径快。
- 路径强化：当后续蚂蚁在路口时，就能感知先前蚂蚁留下的信息，并倾向于选择一条较短的路径前行。这种正反馈机制使得越来越多的蚂蚁在巢穴与食物之间的最短路径上行进。
- 全局收敛：由于路径上的信息素会随着时间挥发，最终所有的蚂蚁都在最优路径上行进。



<!-- page: 6 -->



### 1 基本原理
|自然界蚂蚁觅食行为|蚁群优化算法|
|---|---|
|觅食空间|问题的搜索空间|
|蚁巢到食物的一条路径|一个有效解|
|蚁群|搜索有效解的群体|
|找到的最短路径|问题的最优解|
|信息素|信息素矩阵|



<!-- page: 7 -->



### 2 算法流程
蚂蚁系统(Ant System, AS)由 Marco Dorigo 在1992年作为他博士论文的一部分首次提出，并1996年补充细节后正式发表。此后在国际上受到了广泛关注。AS是最基本的ACO算法，是以TSP作为应用实例提出的。
参考书：Ant Colony Optimization, Marco Dorigo and Thomas Stützle.



<!-- page: 8 -->



### 2 算法流程：ACO基本要素
- 路径构建：每只蚂蚁都随机选择一个城市作为其出发城市，并维护一个路径记忆向量。蚂蚁在构建路径的每一步中，按照一个随机比例规则选择下一个要到达的城市。
- 信息素更新：当所有蚂蚁构建完路径后，算法将会对所有的路径进行全局信息素的更新。信息素的浓度变化与蚂蚁在这一轮中构建的路径长度相关。



<!-- page: 9 -->



### 2 算法流程
路径构建 → 信息素更新。示意图中六个城市形成一条闭合访问路径（左上→右上→中左→中右→右下→左下→左上）。



<!-- page: 10 -->



### 2 算法流程
路径构建：随机比例选择规则（random proportional）
$$p_k(i,j)=\begin{cases}\frac{[\tau(i,j)]^\alpha[\eta(i,j)]^\beta}{\sum_{u\in J_k(i)}[\tau(i,u)]^\alpha[\eta(i,u)]^\beta}, & j\in J_k(i)\\0,&\text{otherwise}\end{cases}$$
- $J_k(i)$ 表示从城市 i 可以直接到达的、且又不在蚂蚁访问过的城市序列 $R^k$ 中的城市集合。
- $\eta(i,j)$ 是启发式信息，通常由 $\eta(i,j)=1/d_{ij}$ 直接计算。（先验知识）
- $\tau(i,j)$ 表示边 $(i,j)$ 上的信息素量。（集体经验）



<!-- page: 11 -->



### 2 算法流程
路径构建：随机比例选择规则（random proportional）
$$p_k(i,j)=\begin{cases}\frac{[\tau(i,j)]^\alpha[\eta(i,j)]^\beta}{\sum_{u\in J_k(i)}[\tau(i,u)]^\alpha[\eta(i,u)]^\beta}, & j\in J_k(i)\\0,&\text{otherwise}\end{cases}$$
长度越短、信息素浓度越大的路径被蚂蚁选择的概率越大。$\alpha$ 和 $\beta$ 是两个预置参数，用来控制启发式信息与信息素浓度作用的权重关系。
- 当 $\alpha=0$ 时，算法演变成传统的随机贪心算法，最邻近城市被选中的概率最大。
- 当 $\beta=0$ 时，蚂蚁完全只根据信息素浓度确定路径，算法将快速收敛（马太效应的迅速叠加），这样构建出的最优路径往往与实际目标有着较大的差异，算法的性能比较糟糕。



<!-- page: 12 -->



### 2 算法流程：信息素更新
1. 在算法初始化时，问题空间中所有的边上的信息素都被初始化为 $\tau_0$。对于 AS，通常设置 $\tau_0=m/C^{nn}$。
2. 算法迭代每一轮，问题空间中的所有路径上的信息素都会发生挥发，我们为所有边上的信息素乘上一个小于1的常数 $\rho$。信息素挥发是自然界本身固有的特征，在算法中能够帮助避免信息素的无限积累，使得算法可以快速丢弃之前构建过的较差的路径。
3. 蚂蚁根据自己构建的路径长度在它们本轮经过的边上释放信息素。蚂蚁构建的路径越短、释放的信息素就越多。一条边被蚂蚁爬过的次数越多、它所获得的信息素也越多。（正反馈）



<!-- page: 13 -->



### 2 算法流程：信息素更新
$$\tau(i,j)=(1-\rho)\cdot\tau(i,j)+\sum_{k=1}^m\Delta\tau_k(i,j),$$
$$\Delta\tau_k(i,j)=\begin{cases}(C_k)^{-1},& (i,j)\in R^k\\0,&\text{otherwise}\end{cases}$$
- m 是蚂蚁个数；
- $\rho$ 是信息素挥发率，规定 $0<\rho\le1$。
- $\Delta\tau_k(i,j)$ 是第 k 只蚂蚁在它经过的边上释放的信息素量，它等于蚂蚁 k 本轮构建路径长度的倒数。
- $C_k$ 表示路径长度，它是 $R^k$ 中所有边的长度和。



<!-- page: 14 -->



### 2 算法流程
1. 初始化：设定参数，如信息素的初始浓度，蚂蚁的数量等。
2. 放置蚂蚁：在不同的城市随机放置蚂蚁。
3. 路径构建：每只蚂蚁根据当前位置的信息素浓度和城市间的距离决定其下一步的行动，逐步构建完整路径。
4. 信息素更新：所有蚂蚁完成一次路径后，根据路径长度更新信息素，同时进行信息素的自然挥发，较短路径上的信息素增加，较长路径上的信息素减少。
5. 终止条件判断：重复上述过程直到达到终止条件，如迭代次数或解的质量。
流程：开始 → 初始化每条边上的信息素量 $\tau_0$ → 满足结束条件？是：结束；否：对每只蚂蚁，随机选择一个出发城市 → $i=1$ → $i<n$（城市数）？是：对每只蚂蚁根据启发式信息和信息素浓度选择下一个访问城市 → $i=i+1$，返回 $i<n$；否：计算每只蚂蚁构建的路径长度，更新每条边上的信息素量 → 返回结束条件判断。



<!-- page: 15 -->



### 3 应用实例
给出用蚁群算法求解一个四城市的TSP问题的执行步骤，四个城市 A、B、C、D 之间的距离矩阵如下：
$$W=d_{ij}=\begin{bmatrix}\infty&3&1&2\\3&\infty&5&4\\1&5&\infty&2\\2&4&2&\infty\end{bmatrix}$$
假设蚂蚁种群的规模 $m=3$，参数 $\alpha=1,\ \beta=2,\ \rho=0.5$。



<!-- page: 16 -->



### 3 应用实例
给出用蚁群算法求解一个四城市的TSP问题的执行步骤，四个城市 A、B、C、D 之间的距离矩阵如下：
$$W=d_{ij}=\begin{bmatrix}\infty&3&1&2\\3&\infty&5&4\\1&5&\infty&2\\2&4&2&\infty\end{bmatrix}$$
假设蚂蚁种群的规模 $m=3$，参数 $\alpha=1,\ \beta=2,\ \rho=0.5$。
步骤1：初始化。首先使用贪心算法得到路径 (ACDBA)，则 $C^{nn}=f(ACDBA)=1+2+4+3=10$。求得 $\tau_0=m/C^{nn}=3/10=0.3$。初始化所有边上的信息素 $\tau_{ij}=\tau_0$。



<!-- page: 17 -->



### 3 应用实例
解：
$$\eta=\begin{pmatrix}0&1/3&1&1/2\\1/3&0&1/5&1/4\\1&1/5&0&1/2\\1/2&1/4&1/2&0\end{pmatrix},\quad \tau^{(0)}=\begin{pmatrix}0&0.3&0.3&0.3\\0.3&0&0.3&0.3\\0.3&0.3&0&0.3\\0.3&0.3&0.3&0\end{pmatrix}.$$
步骤2.1：为每只蚂蚁随机选择出发城市，假设蚂蚁1选择城市A，蚂蚁2选择城市B，蚂蚁3选择城市D。



<!-- page: 18 -->



### 3 应用实例
解：
步骤2.2：为每只蚂蚁选择下城市。我们仅以蚂蚁1为例，当前城市 $i=A$，可访问城市集合 $J_1(i)=\{B,C,D\}$。计算蚂蚁1选择 B,C,D 作为下一访问城市的概率：
$$A\Rightarrow\begin{cases}B:\tau_{AB}^\alpha\times\eta_{AB}^\beta=0.3^1\times(1/3)^2=0.033,\quad p(B)=0.033/(0.033+0.3+0.075)=0.081\\C:\tau_{AC}^\alpha\times\eta_{AC}^\beta=0.3^1\times(1/1)^2=0.3,\quad p(C)=0.3/(0.033+0.3+0.075)=0.74\\D:\tau_{AD}^\alpha\times\eta_{AD}^\beta=0.3^1\times(1/2)^2=0.075,\quad p(D)=0.075/(0.033+0.3+0.075)=0.18\end{cases}$$
用轮盘赌法则选择下城市。假设产生的随机数 $q=\mathrm{random}(0,1)=0.05$，则蚂蚁1将会选择城市B。
用同样的方法为蚂蚁2和3选择下一访问城市，假设蚂蚁2选择城市D，蚂蚁3选择城市A。



<!-- page: 19 -->



## 3 应用实例

解：步骤2.3：当前蚂蚁1所在城市 $i=B$，路径记忆向量 $R^1=(AB)$，可访问城市集合 $J_1(i)=\{C,D\}$。计算蚂蚁1选择C,D作为下一城市的概率：

$$B\Rightarrow\begin{cases}C:\tau_{BC}^{\alpha}\times\eta_{BC}^{\beta}=0.3^1\times(1/5)^2=0.012\\D:\tau_{BD}^{C}\times\eta_{BD}^{B}=0.3^1\times(1/4)^2=0.019\end{cases}$$
$$p(C)=0.012/(0.012+0.019)=0.39$$
$$p(D)=0.019/(0.012+0.019)=0.61$$

用轮盘赌法则选择下城市。假设产生的随机数 $q=\operatorname{random}(0,1)=0.67$，则蚂蚁1将会选择城市D。

用同样的方法为蚂蚁2和3选择下一访问城市，假设蚂蚁2选择城市C，蚂蚁3选择城市C。



<!-- page: 20 -->



## 3 应用实例

步骤2.4：实际上此时路径已经构造完毕，蚂蚁1构建的路径为(ABDCA)。蚂蚁2构建的路径为(BDCAB)。蚂蚁3构建的路径为(DACBD)。



<!-- page: 21 -->



## 3 应用实例

步骤3：信息素更新。

|蚂蚁编号|起点城市|完整路径示例|总路径长度|
|---|---|---|---|
|1|A|A→B→D→C→A|10|
|2|B|B→D→C→A→B|10|
|3|D|D→A→C→B→D|12|

计算每只蚂蚁构建的路径长度：$C_1=3+4+2+1=10$，$C_2=4+2+1+3=10$，$C_3=2+1+5+4=12$。更新每条边上的信息素：
$$\tau_{AB}=(1-\rho)\times\tau_{AB}+\sum_{k=1}^{3}\Delta\tau^k_{AB}=0.5\times0.3+(1/10+1/10)=0.35>0.3$$
$$\tau_{AC}=(1-\rho)\times\tau_{AC}+\sum_{k=1}^{3}\Delta\tau^k_{AC}=0.5\times0.3+(1/12)=0.23<0.3$$
……

如此，依次计算出问题空间内所有边更新后的信息素量。



<!-- page: 22 -->



## 3 应用实例

步骤4：如果满足结束条件，则输出全局最优结果并结束程序，否则，转向步骤2.1继续执行。



<!-- page: 23 -->



## 4 改进版本
精华蚂蚁系统（Elitist Ant System，EAS）是对基础AS的第一次改进，它在原AS信息素更新原则的基础上增加了一个对至今最优路径的强化手段。
$$\tau(i,j)=(1-\rho)\cdot\tau(i,j)+\sum_{k=1}^{m}\Delta\tau_k(i,j)+e\Delta_b(i,j)$$
$$\Delta\tau_k(i,j)=\begin{cases}(C_k)^{-1},&\text{if }(i,j)\in R^k\\0,&\text{otherwise}\end{cases},\quad\Delta\tau_b(i,j)=\begin{cases}(C_b)^{-1},&\text{if }(i,j)\text{在路径 }T_b\text{ 上}\\0,&\text{otherwise}\end{cases}$$
引入这种额外的信息素强化手段有助于更好地引导蚂蚁搜索的偏向，使算法更快收敛。



<!-- page: 24 -->



## 4 改进版本
基于排列的蚂蚁系统（rank-based Ant System，$AS_{\mathrm{rank}}$）在AS的基础上给蚂蚁要释放的信息素大小加上一个权值，进一步加大各边信息素量的差异，以指导搜索。在每一轮所有蚂蚁构建完路径后，它们将按照所得路径的长短进行排名，只有生成了至今最优路径的蚂蚁和排名在前($\omega-1$)的蚂蚁才被允许释放信息素，蚂蚁在边$(i,j)$上释放的信息素的权值由蚂蚁的排名决定。
$$\tau(i,j)=(1-\rho)\cdot\tau(i,j)+\sum_{k=1}^{\omega-1}(\omega-k)\Delta\tau_k(i,j)+\omega\Delta_b(i,j)$$
$$\Delta\tau_k(i,j)=\begin{cases}(C_k)^{-1},&\text{if }(i,j)\in R^k\\0,&\text{otherwise}\end{cases},\quad\Delta\tau_b(i,j)=\begin{cases}(C_b)^{-1},&\text{if }(i,j)\text{在路径 }T_b\text{ 上}\\0,&\text{otherwise}\end{cases}$$
权值$(w-k)$对不同路径的信息素浓度差异起到了一个放大的作用，$AS_{\rm rank}$能更有力度地指导蚂蚁搜索。



<!-- page: 25 -->



## 4 改进版本
最大最小蚂蚁系统（MAX-MIN Ant System，MMAS）在基本AS算法的基础上进行了四项改进：
1. 只允许迭代最优蚂蚁（在本次迭代构建出最短路径的蚂蚁），或者至今最优蚂蚁释放信息素。
2. 信息素量大小的取值范围被限制在一个区间内。
3. 信息素初始值为信息素取值区间的上限，并伴随一个较小的信息素挥发速率。
4. 每当系统进入停滞状态，问题空间内所有边上的信息素量都会被重新初始化。



<!-- page: 26 -->



## 4 改进版本
(1)只允许迭代最优蚂蚁（在本次迭代构建出最短路径的蚂蚁），或者至今最优蚂蚁释放信息素。（迭代最优更新规则和至今最优更新规则在MMAS中会被交替使用。）
- 如果只使用至今最优更新规则进行信息素的更新，搜索的导向性很强，算法会很快收敛到$T_b$附近；反之，如果只使用迭代最优更新规则，则算法的探索能力会得到增强，但收敛速度会下降。
- 实验结果表明，对于小规模的TSP问题，仅仅使用迭代最优信息素更新方式即可。随着问题规模的增大，至今最优信息素规则的使用变得越来越重要。



<!-- page: 27 -->



## 4 改进版本
最大最小蚂蚁系统（MAX-MIN Ant System，MMAS）在基本AS算法的基础上进行了四项改进：

(2)信息素量大小的取值范围被限制在一个区间$[\tau_{\min},\tau_{\max}]$内。
- 当信息素浓度也被限制在一个范围内以后，位于城市i的蚂蚁k选择城市j作为下一城市的概率也将被限制在一个区间内。算法有效避免了陷入停滞状态（所有蚂蚁不断重复搜索同一条路径）的可能性。



<!-- page: 28 -->



## 4 改进版本
最大最小蚂蚁系统（MAX-MIN Ant System，MMAS）在基本AS算法的基础上进行了四项改进：

(3)信息素初始值为信息素取值区间的上限，并伴随一个较小的信息素挥发速率。
- 以防蚂蚁很快地聚集在少数几条初步显示出较好结果的路径上，这可能导致算法过早地收敛到局部最优解。随着时间的推移和信息素的缓慢挥发，只有那些持续被蚂蚁选中并显示出优良表现的路径上的信息素才能保持在高水平或接近上界，而其他路径的信息素则会下降，从而有助于强化对有效路径的开发。



<!-- page: 29 -->



## 4 改进版本
最大最小蚂蚁系统（MAX-MIN Ant System，MMAS）在基本AS算法的基础上进行了四项改进：

(4)每当系统进入停滞状态，问题空间内所有边上的信息素量都会被重新初始化。（我们通常通过对各条边上信息素量大小的统计或是观察算法在指定次数的迭代内至今最优路径有无被更新来判断算法是否停滞。）
- 有效地利用系统进入停滞状态后的迭代周期继续进行搜索，使算法具有更强的全局寻优能力。



<!-- page: 30 -->



## 4 改进版本
蚁群系统（Ant Colony System，ACS）是蚁群算法发展史上的一个里程碑式的作品，在基本AS算法上有三项改进：
(1) 引入了一种伪随机比例规则（pseudo-random proportional rule）。蚂蚁有一定的概率选择信息素强度和启发式信息乘积最高的路径（贪婪选择），其余情况则按概率分布进行选择。这种方法既保留了探索新路径的能力，又加强了对当前已知最优路径的开发。

流程图：开始→初始化每条边上的信息素量$\tau_0$→满足结束条件？若是→结束；若否→对每只蚂蚁，随机选择一个出发城市→$i=1$→$i<n$（城市数）？若是→状态转移规则→信息素局部更新规则→$i=i+1$→回到$i<n$判断；若否→信息素全局更新规则→返回满足结束条件判断。



<!-- page: 31 -->



## 4 改进版本
蚁群系统（Ant Colony System，ACS）是蚁群算法发展史上的一个里程碑式的作品，在基本AS算法上有三项改进：
（2）局部信息素更新：在蚂蚁行走过程中，每走过一条边就立即进行局部信息素更新，有助于降低其他蚂蚁再次选择此径的概率，从而鼓励探索未被选择的路径。
（3）修改了全局信息素更新规则：只有构建出全局最佳路径的蚂蚁才能更新其路径上的信息素。

流程图：开始→初始化每条边上的信息素量$\tau_0$→满足结束条件？若是→结束；若否→对每只蚂蚁，随机选择一个出发城市→$i=1$→$i<n$（城市数）？若是→状态转移规则→信息素局部更新规则→$i=i+1$→回到$i<n$判断；若否→信息素全局更新规则→返回满足结束条件判断。



<!-- page: 32 -->



## 4 改进版本
（1）使用一种伪随机比例规则（pseudo-random proportional rule）选择下城市节点，建立开发当前路径与探索新路径之间的平衡。
$$j=\begin{cases}\arg\max_{j\in J_k(i)}\{[\tau(i,j)]^\alpha\times[\eta(i,j)]^\beta\},&\text{if }q\le q_0\\S,&\text{otherwise}\end{cases}$$
q0是一个[0,1]区间内的参数：
当产生的随机数q≤q0时，蚂蚁直接选择使启发式信息与信息素量的指数乘积最大的下城市节点，通常称之为开发（exploitation）；
反之，当产生的随机数q>q0时ACS将和各种AS算法一样使用轮盘赌选择策略，称之为偏向探索（bias exploration）。



<!-- page: 33 -->



## 4 改进版本
（1）使用一种伪随机比例规则（pseudo-random proportional rule）选择下城市节点，建立开发当前路径与探索新路径之间的平衡。
$$j=\begin{cases}\arg\max_{j\in J_k(i)}\{[\tau(i,j)]^\alpha\times[\eta(i,j)]^\beta\},&\text{if }q\le q_0\\S,&\text{otherwise}\end{cases}$$
- 通过调整q0，能有效调节“开发”与“探索”之间的平衡，以决定算法是集中开发最优路径附近的区域，还是探索其它的区域。
插画标语：我在q0里，开发去！！我在(1-q0)里，探索去！！



<!-- page: 34 -->



## 4 改进版本
（2）引入信息素局部更新规则，在路径构建过程中，对每一只蚂蚁，每当其经过一条边$(i,j)$时，它将立刻对这条边进行信息素的更新。
$$\tau(i,j)=(1-\xi)\cdot\tau(i,j)+\xi\cdot\tau_0$$
（ACS中，初始信息素通常设置为$\tau_0=1/nC^{nn}$，是一个比较小的值）
- 信息素局部更新规则作用于某条边上会使得这条边被其他蚂蚁选中的概率减少。这种机制大大增加了算法的探索能力，后续蚂蚁倾向于探索未被使用过的边，有效地避免了算法进入停滞状态。



<!-- page: 35 -->



## 4 改进版本
（3）使用信息素全局更新规则，每轮迭代中所有蚂蚁都已构建完路径后，在属于至今最优路径的边上挥发和释放信息素。
$$\tau(i,j)=(1-\rho)\cdot\tau(i,j)+\rho\cdot\Delta\tau_b(i,j),\quad\forall(i,j)\in T_b$$
$$\Delta\tau_b(i,j)=1/C_b$$
- 不论是信息素的挥发还是释放，都只在属于至今最优路径的边上进行，这里与AS有很大的区别。因为AS算法将信息素的更新应用到了系统的所有边上，信息素更新的计算复杂度为$O(n^2)$，而ACS算法的信息素更新计算复杂度降低为$O(n)$。
- 参数ρ代表信息素挥发的速率，新增加的信息素被乘上系数ρ后，更新后的信息素浓度被控制在旧信息素量与新释放的信息素量之间，用一种隐含的又更简单的方式实现了MMAS算法中对信息素量取值范围的限制。



<!-- page: 36 -->



## 4 改进版本
图示：顺序构建（起点城市、路径；一只蚂蚁在路径上，其余在起点等待）与并行构建（所有蚂蚁同时在路径上）。

顺序构建和并行构建。顺序构建是指当一只蚂蚁完成一轮完整的构建并返回到初始城市之后，下一只蚂蚁才开始构建；并行构建是指所有蚂蚁同时开始构建，每次所有蚂蚁各走一步（从当前城市移动到下一个城市）。对于ACS，要注意到两种路径构建方式会造成算法行为的区别。在ACS中通常我们选择让所有蚂蚁并行地工作。



<!-- page: 37 -->



## 4 改进版本

|算法|信息素更新规则|信息素限制|精英策略|排名机制|局部更新|
|---|---|---|---|---|---|
|经典AS|所有蚂蚁均更新路径，信息素增量与各蚂蚁路径长度成反比|无|×|×|×|
|EAS|所有蚂蚁 + 全局最优蚂蚁额外增强更新|无|✓（精英双倍）|×|×|
|ASrank|仅前k名蚂蚁（按长度排名）更新，最短路径权重大（衰减式权重：$k-1,k-2,\ldots$）|无|×|✓|×|
|MMAS|仅全局最优或迭代最优蚂蚁更新，严格限制信息素范围，更新后立即截断|$[\tau_{\min},\tau_{\max}]$|✓（全局最优或迭代最优更新）|×|×|
|ACS|双重更新：1. 全局仅最优蚂蚁更新；2. 每一步移动后立即进行局部信息素挥发|无显式限制（通过挥发率间接约束）|✓（全局更新选择最优）|×|✓|



<!-- page: 38 -->



## 4 改进版本

|参数|参考设置|
|---|---|
|蚂蚁数目m|在用AS、EAS、ASrank和MMAS求解TSP问题时，m取值等于城市数目n算法有较好性能；而对于ACS，m=10比较合适。|
|信息素权重α与启发式信息权重β|在各类ACO算法中设置α=1，β=2~5比较合适。|
|信息素挥发因子ρ|对于AS和EAS，ρ=0.5；对于ASrank，ρ=0.1；对于MMAS，ρ=0.02；对于ACS，ρ=0.1，算法的综合性能较高。|
|初始信息素量$\tau_0$|对于AS，$\tau_0=m/C^{nn}$；对于EAS，$\tau_0=(e+m)/\rho C^{nn}$；对于ASrank，$\tau_0=0.5\rho(\rho-1)/\rho C^{nn}$；对于MMAS，$\tau_0=1/\rho C^{nn}$；对于ACS，$\tau_0=1/nC^{nn}$。|
|释放信息素的蚂蚁个数ω|在ASrank中，参数w设置为ω=6。|
|进化停滞判定代数rs|在MMAS中，参数rs设置为rs=25。|
|信息素局部挥发因子ξ|在ACS中，参数ξ设置为ξ=0.1。|
|伪随机因子$q_0$|在ACS中，参数$q_0$设置为$q_0=0.1$。|



<!-- page: 39 -->



## 组合优化应用——TSP问题及变种
重点：TSP。
分类树：
- TSP → Multi-TSP (More than one vehicle) → CVRP (Vehicle Capacity constraints)
- CVRP → Network features：MD-VRP (Multiple Depot)；VRP-SF (Intermediary refurnishment points)
- CVRP → Route limitations：D-VRP (Distance)；T-VRP (Travel time)
- CVRP → Service features：VRP-TW (Time constraints)；VRP-PD (Freight can be collected and/or delivered)
- VRP-PD → VRP-B (Delivery first pickup second)；VRP-MPD (Mixed Pickups and deliveries)；VRP-SPD (Simultaneous Pickups and deliveries)



<!-- page: 40 -->

![page-040.jpg](../_visuals/4906c2c8ee28d7aff12ef768958da5c2de16d51293082bcda92e15ae038444e6.jpg)

## 组合优化应用——TSP问题及变种
重点：CVRP。
分类树：
- TSP → Multi-TSP (More than one vehicle) → CVRP (Vehicle Capacity constraints)
- CVRP → Network features：MD-VRP (Multiple Depot)；VRP-SF (Intermediary refurnishment points)
- CVRP → Route limitations：D-VRP (Distance)；T-VRP (Travel time)
- CVRP → Service features：VRP-TW (Time constraints)；VRP-PD (Freight can be collected and/or delivered)
- VRP-PD → VRP-B (Delivery first pickup second)；VRP-MPD (Mixed Pickups and deliveries)；VRP-SPD (Simultaneous Pickups and deliveries)

经典车辆路径规划问题：通常指具有承载量约束的车辆路径规划问题（Capacitated Vehicle Routing Problem, CVRP），即考虑车辆对货物的承载能力有限。设有一场站（depot），共有$M$辆货车，车辆容量为$Q$，有$N$位顾客（customer），每位顾客有其需求量$q_i$。车辆从场站出发对客户进行配送服务最后返回场站，要求所有顾客都被配送，每位顾客一次配送完成，且不能违反车辆容量的限制，目的是所有车辆路径规划的总距离最小。

图：左为Customer/Depot网络，右为VRP优化后的多条不同颜色的车辆路径。



<!-- page: 41 -->



## 组合优化应用——TSP问题及变种
重点：MD-VRP。
分类树：
- TSP → Multi-TSP (More than one vehicle) → CVRP (Vehicle Capacity constraints)
- CVRP → Network features：MD-VRP (Multiple Depot)；VRP-SF (Intermediary refurnishment points)
- CVRP → Route limitations：D-VRP (Distance)；T-VRP (Travel time)
- CVRP → Service features：VRP-TW (Time constraints)；VRP-PD (Freight can be collected and/or delivered)
- VRP-PD → VRP-B (Delivery first pickup second)；VRP-MPD (Mixed Pickups and deliveries)；VRP-SPD (Simultaneous Pickups and deliveries)

经典车辆路径规划问题：通常指具有承载量约束的车辆路径规划问题（Capacitated Vehicle Routing Problem, CVRP），即考虑车辆对货物的承载能力有限。设有一场站（depot），共有$M$辆货车，车辆容量为$Q$，有$N$位顾客（customer），每位顾客有其需求量$q_i$。车辆从场站出发对客户进行配送服务最后返回场站，要求所有顾客都被配送，每位顾客一次配送完成，且不能违反车辆容量的限制，目的是所有车辆路径规划的总距离最小。

多站点车辆路由问题（Multi-Depot Vehicle Routing Problem, MDVRP）[1]：存在多个站点，车辆可以从这些站点开始和结束。



<!-- page: 42 -->



## 组合优化应用——TSP问题及变种
重点：VRP-TW。
分类树：
- TSP → Multi-TSP (More than one vehicle) → CVRP (Vehicle Capacity constraints)
- CVRP → Network features：MD-VRP (Multiple Depot)；VRP-SF (Intermediary refurnishment points)
- CVRP → Route limitations：D-VRP (Distance)；T-VRP (Travel time)
- CVRP → Service features：VRP-TW (Time constraints)；VRP-PD (Freight can be collected and/or delivered)
- VRP-PD → VRP-B (Delivery first pickup second)；VRP-MPD (Mixed Pickups and deliveries)；VRP-SPD (Simultaneous Pickups and deliveries)

具有时间窗的车辆路径规划问题（Vehicle Routing Problem with Time Windows, VRPTW）：在CVRP的基础上附加客户对货物的送达的时间窗口$[b_i,e_i]$要求。具体地：
- 如果在其时间窗口的上限$e_i$之后提供服务，则解决方案将变得不可行（也有部分工作采用'软时间窗口'约束，在这种情况下，延迟的服务不会影响方案的可行性，但是会通过在目标函数上增加一个值而从而添加负向影响。）
- 在时间窗下限$b_i$之前到达的车辆会在路线上增加等待开始服务的时间。
- 每条路线必须在与该仓库关联的时间窗口内开始和结束。
- VRPTW的目标是最大程度地减少车辆数量，以及在所有需要的时间内为所有客户提供所需的行驶时间和等待时间的总和。



<!-- page: 43 -->



# 组合优化应用——TSP问题及变种
取货和送货的车辆路径规划问题（Vehicle Routing Problem with Pickup and Delivery, VRPPD）：许多货物需要从某些取货地点转移到其他交货地点，目标是为车队找到前往接送地点的最佳路线。该问题在外卖场景中很常见。
VRPPD也有很多的变种，比如同时取送货的车辆路径规划问题（Vehicle Routing Problem with Simultaneous Pickup and Delivery, VRPSPD），每个客户的节点可以同时是收货方和发货方。
有时需要为货物的装载增加后进先出（last-in-first-out, LIFO）约束，即每次都只能在车箱的最末尾增加或卸载货物。该方案减少了交货地点的装卸时间，因为除了应该放下的物品之外，不需要临时卸载物品。也非常符合实际场景的需求。

分类图：
- TSP → More than one vehicle → Multi-TSP → Vehicle Capacity constraints → CVRP
- CVRP → Network features → Multiple Depot → MD-VRP；Intermediary refurnisment points → VRP-SF
- CVRP → Route limitations → Distance / Travel time（右侧节点被遮挡）。
- CVRP → Service features → Time constraints → VRP-TW；Freight can be collected and/or delivered → VRP-PD
- VRP-PD → Delivery first pickup second → VRP-B；Mixed Pickups and deliveries → VRP-MPD；Simultaneous Pickups and deliveries → VRP-SPD



<!-- page: 44 -->



# ACO vs GA
|维度|蚁群优化（ACO）|遗传算法（GA）|
|---|---|---|
|灵感来源|蚂蚁群体觅食行为，通过信息素引导协作|生物进化理论，通过基因交叉、变异、选择实现种群迭代优化|
|解生成方式|逐步构解法：蚂蚁“行走”过程中逐节点选择路径，逐步构建完整解（自回归）|全局重构法：直接对完整解进行交叉和变异，生成新解（非自回归）|
|约束处理逐样|预防式：解生成过程直接规避约束，局部逐步校验|修复式：生成解后检查违规，依赖惩罚函数或修复算法|
|信息共享机制|间接共享：通过环境中的信息素传递经验，蚂蚁间无直接交互（类似“黑板模型”）|直接混合：通过交叉操作直接合并两个父代解的基因|
|环境适应性|适应动态环境：信息素可实时更新，适合问题参数变化（如交通流量变动时的路径规划）|静态优化为主：新种群完全替代旧种群，对问题参数变化的响应延迟较大。|



<!-- page: 45 -->



# ACO vs Q-Learning
|维度|信息素矩阵（ACO）|Q-Table（Q-learning）|
|---|---|---|
|主体性质|群体经验的分布式存储|单智能体的价值函数建模|
|更新触发|一轮迭代后（如所有蚂蚁完成路径）全局|单步动作后立即更新|
|核心数学|正反馈（马太效应）+挥发衰减|贝尔曼方程+动态规划|
|环境适应性|静态或缓慢变化环境（依赖信息素积累）|动态环境（Q值实时调整）|
|决策依据|物理启发式（$\eta$）+群体经验（$\tau$）|纯价值函数（Q）（无物理意义，仅反映策略的预期收益）|
|探索控制|双层级控制：1. 全局探索：挥发率$\rho$衰减旧路径浓度；2. 局部探索：伪随机比例规则（q0参数，概率选择未最优路径）|ε-greedy或Boltzmann策略（温度softmax），直接控制局部动作随机性|


