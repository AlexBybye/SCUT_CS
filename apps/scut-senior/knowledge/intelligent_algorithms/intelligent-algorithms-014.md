---
source_id: intelligent-algorithms-014
course_id: intelligent_algorithms
title: "3. 差分进化pr"
original_file: "学科资料/智能算法/智能算法PPT与笔记（开源）/3. 差分进化pr(1).pdf"
document_role: note
year: 
locator_type: page
---

# 3. 差分进化pr

<!-- page: 1 -->



智能算法及应用
3. 群体搜索——差分进化算法



<!-- page: 2 -->



Exploitation vs Exploration：开采（Exploitation）表示在临近区域搜索好的候选结果；探测（Exploration）表示搜索整个区域。
图示：initial situation: good candidate solution found；exploitation: search close proximity of the good candidate；exploration: search also the distant area.



<!-- page: 3 -->

崎岖性（Ruggedness）。Landscape difficulty increases（地形难度增加）：unimodal（单峰平滑曲线）→multimodal（多峰）→somewhat rugged（较崎岖，多个密集波动）→very rugged（非常崎岖，高频剧烈波动）。

<!-- page: 4 -->

迷惑性（Deceptiveness）。Landscape difficulty increases：unimodal（单峰）→unimodal with neutrality（带中性平坦区域的单峰）→multimodal (center and limits) deceptive（带有中心及边界的多峰迷惑地形）→very deceptive（非常迷惑；整体曲线下的狭窄深谷）。

<!-- page: 5 -->

没有免费的午餐定理（No Free Lunch Theorem）。图示横轴Type of Problem，纵轴Performance；Method A和Method B各自在不同问题类型有性能峰值，其余类型较低；Method C在所有问题类型上表现平稳。

<!-- page: 6 -->



1 DE算法提出的背景
差分进化算法的起源
- 计算智能算法根据其思想来源的不同，大致可分为两类：
  - 进化算法/Evolutionary Algorithms (EAs)，如：GA
  - 群体智能/Swarm Intelligence (SI)，如：PSO
- 差分进化算法，Differential Evolution (DE) Algorithms，是Price和Storn在1995年提出的一种进化算法，其基本思想与GA同源。
- DE算法是目前求解函数优化问题的最优算法之一。



<!-- page: 7 -->



2 DE的流程、关键问题与特点
DE算法的基本流程
- 与GA类似，DE算法将待优化问题的解编码为一个个体，通过选择、交叉和变异算子的多次迭代，使种群收敛至全局最优解：
1) 产生一个初始种群（population）；
2) 种群中的个体进行变异；
3) 种群中的个体进行交叉；
4) 对种群中的个体进行选择；
5) 检查算法是否满足结束条件：如果是，返回种群中的最优个体作为最终解；否则，返回步骤2)，开始下一轮迭代。
以函数优化问题为例，介绍变异、交叉和选择三种算子。



<!-- page: 8 -->



# 变异算子
- DE变异算子的原理是运用个体间的差异来产生新个体，这也是其算法名称中“差分”二字的由来。
- 常用的DE变异算子：DE/rand/1
在第G代，每个变异个体$V_{i,G}$的产生基于种群中随机选取的3个不同个体：
$$V_{i,G}=X_{r_1^i,G}+F\cdot(X_{r_2^i,G}-X_{r_3^i,G}).$$
其中：
  - $r_1^i,r_2^i,r_3^i\in[1,N]$表示为第i个新个体产生的3个不同的随机整数；
  - $X_{i,G}$表示第G代种群中的第i个个体；
  - F称为变异系数（Scaling Factor），是DE算法的一个参数。



<!-- page: 9 -->



# 变异算子
- 常用的DE变异算子：DE/best/1
在第G代，每个变异个体$V_{i,G}$的产生基于种群中最好个体$X_{best,G}$和随机选取的2个不同个体间的差异：
$$V_{i,G}=X_{best,G}+F\cdot(X_{r_1^i,G}-X_{r_2^i,G}).$$
- 常用的DE变异算子：DE/rand/2
在第G代，每个变异个体$V_{i,G}$的产生基于种群中随机选取的5个不同个体：
$$V_{i,G}=X_{r_1^i,G}+F\cdot(X_{r_2^i,G}-X_{r_3^i,G})+F\cdot(X_{r_4^i,G}-X_{r_5^i,G}).$$



<!-- page: 10 -->



# 变异算子
- 常用的DE变异算子：DE/best/2
在第G代，每个变异个体$V_{i,G}$的产生基于种群中的最好个体$X_{best,G}$和随机选取的4个不同个体间的两两差异：
$$V_{i,G}=X_{best,G}+F\cdot(X_{r_1^i,G}-X_{r_2^i,G})+F\cdot(X_{r_3^i,G}-X_{r_4^i,G}).$$
- 常用的DE变异算子：DE/current-to-best/1
在第G代，每个变异个体$V_{i,G}$的产生基于$X_{best,G}$与$X_{i,G}$的差异及随机选取的2个不同个体间的差异：
$$V_{i,G}=X_{i,G}+F\cdot(X_{best,G}-X_{i,G})+F\cdot(X_{r_1^i,G}-X_{r_2^i,G}).$$



<!-- page: 11 -->



# 变异算子
Contour Matching（等高线匹配）
差分向量带来的最大优势之一，是变异步长的大小和方向都能够根据目标函数的形态特征自动进行调整。
图中$x_1,x_2$平面上多层嵌套不规则等高线，中心标记Minimum。选择三个个体$\mathbf{x}_{a_j}^g,\mathbf{x}_{b_j}^g,\mathbf{x}_{c_j}^g$，从$c_j$指向$b_j$的向量差经F缩放，平移到$a_j$处，得到变异个体（红点）：
$$\mathbf{v}_j^{g+1}=\mathbf{x}_{a_j}^g+F\cdot(\mathbf{x}_{b_j}^g-\mathbf{x}_{c_j}^g).$$



<!-- page: 12 -->



# 交叉算子
- 交叉算子作用于每个个体及对应的变异个体，产生一个新个体。
- 常用交叉算子：二项交叉（Bionomial Crossover）
在第G代，每个新个体$U_{i,G}$的第j维变量值来源于种群中的第i个个体$X_{i,G}$或其对应变异个体$V_{i,G}$的第j维，$j=1,2,\ldots,D$：
$$u_{i,G}^j=\begin{cases}v_{i,G}^j,&\text{if }rand_j[0,1)\le CR\text{ or }j=j_{rand}\\x_{i,G}^j,&\text{otherwise}\end{cases}$$
其中：
- $CR\in(0,1)$称为交叉概率，是DE算法的一个控制参数；
- $rand_j[0,1)$是为第j维变量产生的一个[0,1)间的随机数；
- $j_{rand}$是为第i个个体产生的一个[1,D]中的随机整数，保证$U_{i,G}$中至少有一维来源于变异个体$V_{i,G}$。



<!-- page: 13 -->



# 交叉算子
- 常用交叉算子：指数交叉（Exponential Crossover）
在第G代，每个新个体$U_{i,G}$中的连续若干维变量来源于种群中的第i个个体$X_{i,G}$的变异个体$V_{i,G}$，其余维来源于$X_{i,G}$本身：
1. 随机选择[1,D]中的一个随机整数$j_{rand}$；
2. 从$j=j_{rand}$维开始，将$v_{i,G}^j$拷贝到$u_{i,G}^j$直到$rand_j[0,1)>CR$；
3. 将其余维从$X_{i,G}$拷贝到$U_{i,G}$。
- 指数交叉的效果相当于遗传算法中的双点交叉。



<!-- page: 14 -->

交叉算子：binomial crossover与exponential crossover。各图包含Base vector（白格）、Mutant vector（深灰格）以及Trial vector：二项交叉从两向量选择非连续分量，示意灰格分散；指数交叉选择变异向量内连续分量，示意一组连续灰格，其余来自基础向量。

<!-- page: 15 -->



# 选择算子
- 完成变异与交叉后，DE算法评价所产生的新个体的适应值，在此基础上执行选择算子，形成一个新种群。
- 常用的选择算子：
  - 对于每一对的$(X_{i,G},U_{i,G})$，比较其适应值$f(X_{i,G})$和$f(U_{i,G})$：
    - 如果$f(U_{i,G})$优于$f(X_{i,G})$，$U_{i,G}$将替代$X_{i,G}$出现在新种群中；
    - 如果$f(U_{i,G})$差于或等同于$f(X_{i,G})$，$X_{i,G}$将保留在新种群中。



<!-- page: 16 -->



## 参数设置（DE的流程、关键问题与特点）
DE算法的主要参数包括种群大小（N）、变异缩放因子（F）和交叉概率（CR）：
- N：[3D,10D]。如果希望加快收敛，应选择一个较小的N；如果希望避免早熟，应选择一个较大的N。
- F：[0.4,0.95]。F的大小决定了变异的程度，F越大，变异程度越高。
- CR：[0,1]，一个比较中庸取值是0.5。CR的大小决定了新个体相对于原个体的变化比例，CR越大，变化比例越高。



<!-- page: 17 -->



## DE算法的流程图
开始→G=1，设置F和CR→产生初始群体→满足终止条件？是：结束；否：变异算子→交叉算子→修正新个体并进行适应值评价→选择算子→更新至今最优解→返回终止条件判断。循环的五个操作为进化一代（evolution of one generation）。



<!-- page: 18 -->



## DE算法的特点
优点：参数少：N,F,CR；能够在求解精度和收敛速度间取得较佳平衡。
不足：算法对参数敏感；变异和交叉操作乃基于加、减、乘的算术运算，因此经典DE算法不适用于离散优化问题。



<!-- page: 19 -->



## 参数的自适应研究（DE算法的改进研究）
- 在DE算法的三个参数中，N通常根据问题的复杂度进行设置；CR和F的设置与问题相关，并且DE算法的表现与CR和F的取值是否合适非常敏感。
- 研究者们通过大量的实验统计出CR和F的一些设置规律，但结论并不一致。此外，实际问题的特征常常未知，这些设置规律难以应用。
- 目前，关于DE算法控制参数的研究集中在自适应领域。期望自适应政策能够从历史数据中学习到适合当前问题和搜索阶段的参数取值。



<!-- page: 20 -->



## 参数的自适应研究：SaDE
- 同样为每个个体分配一个变异系数（F）和一个交叉概率（CR）。
- 变异系数的自适应：$F_i=N(0.5,0.3),\ i=1,2,\dots,N$。
- 交叉概率的自适应：$CR_i=N(CRm,0.1),\ i=1,2,\dots,N$。
  - CRm在第1～LP代被初始化为0.5，自第(LP+1)代起，CRm是前LP代中存活的新个体所持有的交叉概率的中位数。
  - 注意如果产生的随机值超过[0,1]范围，将重新生成一个 $CR_i$ 的值。



<!-- page: 21 -->



## 参数的自适应研究：JADE
- 同样为每个个体分配一个变异系数（F）和一个交叉概率（CR）。
- 引入两个新参数 $\mu_F$ 和 $\mu_{CR}$，均初始化为0.5。
- 在每一代开始前，根据下述公式为每个个体重新计算F和CR的值：
$$CR_i=\operatorname{randn}_i(\mu_{CR},0.1),\quad F_i=\operatorname{randc}_i(\mu_F,0.1).$$
- 在每一代结束前，根据下述公式调整 $\mu_F$ 和 $\mu_{CR}$ 的值：
$$\mu_{CR}=(1-c)\times\mu_{CR}+c\times\operatorname{mean}_A(S_{CR}),\quad
\mu_F=(1-c)\times\mu_F+c\times\operatorname{mean}_L(S_F).$$
其中，c是一个[0,1]间的常数，$S_{CR}$ 和 $S_F$ 分别表示本次迭代中成功存活至下一代的所有个体的CR值和F值。$\operatorname{mean}_A$ 表示算术平均值，$\operatorname{mean}_L$ 表示Lehmer平均值。
$$\operatorname{mean}_L(S_F)=\frac{\sum_{F\in S_F}F^2}{\sum_{F\in S_F}F}.$$



<!-- page: 22 -->



## 参数的自适应研究：SHADE（Success-History Adaptive Differential Evolution）
在JADE的基础上引入历史记忆库（Memory）。
- 存储内容：维护两个历史数组 $M_F$ 和 $M_{CR}$，分别保存历史上成功生成优质个体的F和CR值。
- 记忆大小（H）：通常设置为5-10个条目。初始时所有条目填充默认值（如 $M_F[i]=0.5,M_{CR}[i]=0.9$）。
- 更新规则：每代结束时，将成功个体的F和CR按权重更新到记忆库中，替代旧的条目（如循环覆盖）。
|Index|1|2|…|H−1|H|
|---|---|---|---|---|---|
|$M_{CR}$|$M_{CR,1}$|$M_{CR,2}$|…|$M_{CR,H-1}$|$M_{CR,H}$|
|$M_F$|$M_{F,1}$|$M_{F,2}$|…|$M_{F,H-1}$|$M_{F,H}$|

Fig. 1: The historical memory $M_{CR},M_F$.
根据记忆库中内容生成参数 $r_i\in[1,H]$：
$$CR_i=\operatorname{randn}_i(M_{CR,r_i},0.1),\quad F_i=\operatorname{randc}_i(M_{F,r_i},0.1).$$
优点：参数从多个历史条目随机抽取生成，避免陷入局部依赖。



<!-- page: 23 -->



## 参数的自适应研究：L-SHADE
在SHADE的基础上进一步引入了线性种群规模规约机制（Linear Population Size Reduction, LPSR）。
每一代的种群规模 $N_{g+1}$（第g代）通过线性递减调整：
$$N_{g+1}=\operatorname{round}\left(N_{\mathrm{init}}-(N_{\mathrm{init}}-N_{\min})\cdot\frac gG\right).$$
- G为总进化代数。
- $\frac gG$ 代表当前进化的相对进度，从0到1逐步递增。
- round：对计算结果取整以确保种群规模为整数。



<!-- page: 24 -->



## 变异策略的改进研究
常用变异算子的总结：
- 差异向量的数目：单个：实现简单，如DE/rand/1、DE/best/1。多个：施加更多扰动，在统计角度上能取得更好的扰动模式，如DE/rand/2、DE/best/2。
- 是否包含当代最优解的信息：否：收敛稍慢，但全局搜索能力强，如DE/rand/1、DE/rand/2。是：能够加快收敛速度，但难以保障全局收敛，如DE/best/1、DE/best/2、DE/current-to-best/1。



<!-- page: 25 -->



## 变异策略的改进研究
提出新型的变异算子：从差异向量的形成方式和数量上对变异算子进行改造。
- DE/current-to-rand/1
$$V_{i,G}=X_{i,G}+K\cdot(X_{r_1^i,G}-X_{i,G})+F\cdot(X_{r_2^i,G}-X_{r_3^i,G}).$$
- DE/rand-to-best/2
$$V_{i,G}=X_{i,G}+F\cdot(X_{\mathrm{best}}-X_{i,G})+F\cdot(X_{r_1^i,G}-X_{r_2^i,G})+F\cdot(X_{r_3^i,G}-X_{r_4^i,G}).$$
- DE/current-to-pbest/1
$$V_{i,G}=X_{i,G}+F\cdot(X^p_{\mathrm{best},G}-X_{i,G})+F\cdot(X_{r_2^i,G}-X_{r_3^i,G}).$$
其中，$X^p_{\mathrm{best},G}$ 是第G代种群中最好的100p%个个体中的任意一个。
JADE和SHADE中都用的DE/current-to-pbest/1，SHADE中进一步自适应调节了p。



<!-- page: 26 -->



## 变异策略的改进研究
设计多种变异算子的自适应选择策略：
- 不同的变异算子具有不同的优缺点，适用于不同类型的问题和不同的搜索阶段。
- 自适应策略能够根据当前算法的执行状态自动选择适合当前问题和搜索阶段的变异算子。



<!-- page: 27 -->



## 变异策略的改进研究：SaDE
- 选择4种变异算子结合交叉算子作为产生新个体的候选策略：DE/rand/1/bin，DE/rand-to-best/2/bin，DE/rand/2/bin，DE/current-to-rand/1/bin。
- 开始时，每个个体随机选择一种策略，即每种策略的选择概率为1/4；从第LP代开始，每次迭代都基于前LP代的信息更新策略的选择概率，个体根据新的概率分布重新选择产生新个体的策略。
- 把每个策略在前LP代中产生的新个体的存活比例作为衡量该策略效果的标尺，每次迭代按比例增加效果较好的策略被选中的概率。



<!-- page: 28 -->



## 变异策略的改进研究：SaDE
把每个策略在前LP代中产生的新个体的存活比例作为衡量该策略效果的标尺，每次迭代按比例增加效果较好的策略被选中的概率。
$$p_{k,G}=\frac{S_{k,G}}{\sum_{k=1}^K S_{k,G}},$$
$$S_{k,G}=\frac{\sum_{g=G-LP}^{G-1}ns_{k,g}}{\sum_{g=G-LP}^{G-1}ns_{k,g}+\sum_{g=G-LP}^{G-1}nf_{k,g}}+\varepsilon,\quad (k=1,2,\dots,K;G>LP).$$
$ns_{k,G}$ 表示第k种策略在第G代产生的新个体存活至第k+1代的数目（按原文，k+1），$nf_{k,G}$ 表示无法存活的个体数目。$\varepsilon$ 取0.01，是为了避免让 $S_{k,G}$ 为零。



<!-- page: 29 -->



## 基于相对学习的DE算法改进研究
- 相对学习：每个个体 $X_{i,G}$ 都存在一个相对个体 $OX_{i,G}$：
$$OX_{i,G}=L+U-X_{i,G}.$$
图示：在区间[a,b]上，中点为(a+b)/2；current solution在左，opposite solution在右，与中点对称；optimal solution在中点右侧。
- 相对学习在种群初始化中的应用：随机生成一个种群P，为P中的每个个体生成一个相对个体，形成一个相对种群OP，初始种群是从P和OP中择优选取N个个体形成的。
- 相对学习作为一种种群增强策略：在每次迭代中按概率为当前种群生成一个相对种群，从两个种群的合集中择优录取N个体作为下一代的种群。


