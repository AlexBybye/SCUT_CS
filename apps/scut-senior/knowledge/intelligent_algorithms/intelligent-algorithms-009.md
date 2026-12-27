---
source_id: intelligent-algorithms-009
course_id: intelligent_algorithms
title: "12. 代理模型辅助的优化pr"
original_file: "学科资料/智能算法/智能算法PPT与笔记（开源）/12. 代理模型辅助的优化pr.pdf"
document_role: note
year: 
locator_type: page
---

# 12. 代理模型辅助的优化pr

<!-- page: 1 -->



# 智能算法及应用
## 12. 代理模型辅助的优化



<!-- page: 2 -->

实际问题→问题建模→算法设计→算法运行→优化结果。图中问题建模、算法设计由人工完成，算法运行由计算机完成。

<!-- page: 3 -->



实际问题→问题建模→算法设计→算法运行→优化结果。问题建模和算法设计由计算机及数据替代传统人工。
1. 数据驱动的问题建模。
2. 数据驱动的算法设计。



<!-- page: 4 -->



## 引子
- 大多数的优化算法都基于一个假设，即评估目标的获取和计算成本应该是较低的。
- 然而，有些优化问题的评估代价是很高的：
  - 比如风洞实验评估一次就需要好几个小时。
  - 又比如制药工程，一次试药过程需要花费昂贵的代价。
- 对于进化算法所需的大量评估（一般10000次以上），优化过程所需开销是无法承受的。
- 这种情况下，学者们就想出了利用优化问题的历史数据来辅助优化过程，以减少优化问题的评估次数，从而降低优化问题评估的代价。



<!-- page: 5 -->

![必要图示](../_visuals/2eceb88676566d5a04fe3cadba3543939243a5ba48fc3304da52651a138d4af4.png)

## 案例1：飞机翼型设计优化
- 问题：飞行器气动外形设计需要大量CFD（计算流体力学）仿真，单次仿真耗时数小时甚至数天。
- 方法：采用高斯过程回归（GPR）替代CFD仿真，输入翼型曲率、攻角，输出升阻比。结合遗传算法优化翼型参数（如翼型曲率、攻角）。
- 效果：波音公司曾将优化时间从数月缩短至数周，升阻比提升5%~10%。
图：横轴x/c（0~1），纵轴y/c（-0.1~0.2），黑线基准翼型、蓝色虚线翼型上界、红色虚线翼型下界。



<!-- page: 6 -->

![必要图示](../_visuals/0cc88bbff99a1a678940b53416c3cfc2340ff11257d588b63abf1782e92f73e8.png)

## 案例2：汽车碰撞安全性优化
- 问题：汽车设计阶段需要通过大量的碰撞仿真试验来优化车身结构，每次仿真试验的计算成本高昂，且耗时极长，导致设计周期严重延长。
- 方法：采用基于径向基函数网络（RBFN）的代理模型预测碰撞过程中车身关键点的变形和应力响应，结合进化算法快速搜索结构优化空间，有效降低仿真次数。
- 效果：代理模型辅助优化后，汽车结构设计的总体仿真次数减少了约80%，设计周期缩短了数倍，并成功提高了车辆碰撞的安全性指标。



<!-- page: 7 -->



## 案例3：钢铁冶炼高炉优化
- 问题：钢铁生产过程中，高炉运行状况优化需要实时控制炉内温度、压力、炉料配比等参数，每次调整参数后需经过复杂的热力学模拟或实际试验验证，成本巨大，风险高昂，且耗时较长。
- 方法：利用人工神经网络（ANN）的代理模型，对不同工艺参数组合下的高炉运行状况进行快速预测，将代理模型与进化算法结合，实时高效地搜索最佳运行参数组合。
- 效果：采用代理模型辅助优化后，平均每次优化周期由原本数天减少至数小时甚至更短。
示意图涉及 Sinter Plant、ESP、Baghouse、Blast furnace 及编号1–11。



<!-- page: 8 -->



## 案例4：芯片布局设计优化
- 问题：芯片设计中电路元件的布局直接影响芯片的性能、功耗与散热能力，但每种布局方案的准确性能评估需要进行耗时长的电路仿真与热分析，严重拖慢设计进度。
- 方法：利用基于卷积神经网络（CNN）或图神经网络（GNN）的代理模型，快速预测芯片不同布局下的信号延迟、功耗和温度分布，将其与进化算法相结合，快速搜索出更优的芯片布局方案。
- 效果：通过代理模型辅助优化，芯片布局设计周期从数月缩短到数周甚至数天。
图示流程：Canvas→Macro Placement→Macro Placement Result→Standard Cell Placement→Full Placement Result→Cell Routing→Cell Routing Result。前三阶段合称Cell Placement。图例Macros、Standard Cells。



<!-- page: 9 -->



## 案例5：疫苗生产工艺参数优化
- 问题：疫苗的生产过程通常涉及多个关键工艺步骤（如细胞培养、生物反应器条件控制、纯化过程），每次试验验证生产工艺参数的优化结果都需要昂贵且耗时的实验验证，严重延长疫苗生产工艺开发和优化周期。
- 方法：利用代理模型例如人工神经网络或高斯过程回归对疫苗生产工艺参数（如培养温度、pH、营养物质浓度等）与疫苗产量及质量之间的关系进行快速预测，并将代理模型嵌入进化算法中，快速搜索最优工艺参数组合。
- 效果：代理模型辅助优化后，疫苗生产工艺参数优化的实验次数减少约70%-80%，生产效率显著提升。
图示：Helper lipid (e.g., DOPE, DSPC)，Ionizable lipid (e.g., C12-200, MC3)，Cholesterol，Lipid-anchored PEG，Targeting moiety (e.g., monoclonal antibody, peptide)，mRNA→Chaotic mixing via Microfluidic device→Lipid nanoparticle (LNP) ≤100 nm。



<!-- page: 10 -->



## 代理模型辅助的进化算法
代理模型辅助的进化算法（Surrogate-Assisted Evolutionary Algorithms, SAEAs）：在进化优化过程中，通过代理模型或数据驱动模型，对候选解的适应度进行快速预测，又称为数据驱动的进化算法（data-driven evolutionary algorithms, DDEAs）。
流程：
1. Data Preparation：Sampling Plan、Analysis Code (e.g. FEM, CFD)→Database Repository。
2. Surrogate Modeling：Database Repository→Model Training（Input Layer、Hidden Layers Layer1、Layer2…、Layer L、Output Layer，neuron，输入x1…xN、输出y1…yM）。
3. Surrogate Assisted Optimization：Initialize Designs→Optimizer (e.g., GA, PSO)→Surrogate for Evaluation（使用Model Training结果）→Converge? 若Yes则Approximate Optimal Design，若No则回到Optimizer。



<!-- page: 11 -->



## 代理模型（Surrogate）
### 代理模型的本质：一个回归问题
在许多现实优化问题中，目标函数 $f(x)$ 并没有明确的解析形式，而是通过昂贵的仿真、物理实验或第三方软件获得。例如：
- 结构设计中的有限元仿真（FEM）；
- 流体力学问题中的计算流体力学模拟（CFD）；
- 工艺参数优化中的实验测量。
由于这些评估过程代价高昂，我们希望用一个可学习的近似模型：
给定数据集 $\mathcal D=\{(x_1,y_1),(x_2,y_2),\dots,(x_n,y_n)\}$，其中 $y_i=f(x_i)$，学习一个函数 $\hat f(x;\theta)\approx f(x)$，使得预测误差最小。
从本质上看，这是一个监督学习中的回归问题。



<!-- page: 12 -->



## 代理模型（Surrogate）
选择合适的代理模型是成功的关键：
- 高斯过程回归（Gaussian Process Regression, GPR）
- 径向基函数网络（Radial Basis Function Network, RBFN）
- 多层感知机（Multilayer Perceptron, MLP）
- 支持向量机（Support Vector Machines, SVM）
- 随机森林（Random Forest, RF）
- CNN，RNN，LSTM，Transformer……
- GP符号回归？
- KAN？
KAN: Kolmogorov–Arnold Networks；Ziming Liu, Yixuan Wang, Sachin Vaidya, Fabian Ruehle, James Halverson, Marin Soljačić, Thomas Y. Hou, Max Tegmark。Massachusetts Institute of Technology；California Institute of Technology；Northeastern University；The NSF Institute for Artificial Intelligence and Fundamental Interactions。



<!-- page: 13 -->



## 径向基函数网络（Radial Basis Function Network, RBFN）
径向基函数（Radial Basis Function, RBF）是一类以输入向量与特定点（称为中心点）之间的距离为自变量的函数。
### 高斯径向基函数的数学表达式
最常用的RBF是高斯函数，其数学表达式为：
$$\phi(\mathbf{x})=\exp\left(-\frac{\|\mathbf{x}-\mathbf c\|^2}{2\sigma^2}\right).$$
其中：
- $\mathbf x$ 是输入向量。
- $\mathbf c$ 是中心点。
- $\sigma$ 是宽度参数，控制函数的扩展范围。
- $\|\mathbf x-\mathbf c\|$ 是输入向量与中心点之间的欧几里得距离。
对输入数据的响应会随着输入数据与中心点之间的距离的变化而变化。具体来说，离中心点越近，径向基函数的输出值越大；而离中心点越远，输出值越小。



<!-- page: 14 -->



## 径向基函数网络（Radial Basis Function Network, RBFN）
径向基函数网络（Radial Basis Function Network, RBFN）是一种使用径向基函数作为激活函数的人工神经网络。RBFN广泛应用于函数逼近、分类和回归任务。
RBFN通常由三层组成：
1. 输入层：直接传递输入特征到隐藏层。
2. 隐藏层：包含多个节点，每个节点使用一个径向基函数来计算输入向量与中心点之间的距离。常用的径向基函数是高斯函数。
3. 输出层：执行线性组合，将隐藏层的输出加权求和，生成最终的预测结果。
图：Input Vector→RBF Neurons μ1、μ2、…、μk（μ is the prototype to compare against）→Weighted Sums（Cat.1 Weights…Cat.c Weights）→Category 1 Score…Category c Score。



<!-- page: 15 -->



## 径向基函数网络（Radial Basis Function Network, RBFN）
RBFN的完整数学形式可以表示为：
$$\hat y=\sum_{i=1}^M w_i\exp\left(-\frac{\|\mathbf x-\mathbf c_i\|^2}{2\sigma_i^2}\right)+b.$$
RBFN的训练过程包括以下几个步骤：
1. 确定中心点 $c_i$：通常通过k-means聚类算法从训练数据中选取。
2. 确定宽度参数 $\sigma_i$：可以根据训练数据的分布确定或通过交叉验证调参。
3. 计算权重 $w_i$ 和偏置项 $b$：使用线性回归或最小二乘法计算隐藏层输出到目标输出之间的权重。



<!-- page: 16 -->



## 径向基函数网络（Radial Basis Function Network, RBFN）
RBFN的完整数学形式可以表示为：
$$\hat y=\sum_{i=1}^M w_i\exp\left(-\frac{\|\mathbf x-\mathbf c_i\|^2}{2\sigma_i^2}\right)+b.$$
RBFN的训练过程包括以下几个步骤：
1. 确定中心点 $c_i$：通常通过k-means聚类算法从训练数据中选取。
2. 确定宽度参数 $\sigma_i$：可以根据训练数据的分布确定或通过交叉验证调参。
3. 计算权重 $w_i$ 和偏置项 $b$：使用线性回归或最小二乘法计算隐藏层输出到目标输出之间的权重。
### K-means（对应步骤1）
K-means是一种经典的无监督聚类算法，用于将数据划分为 $K$ 个簇（即隐藏层中心数 $M$），包括：
1. 初始化：随机选取 $K$ 个初始中心 $\mathbf c_1,\mathbf c_2,\dots,\mathbf c_K$。
2. 分配数据点：将每个样本 $\mathbf x$ 分配到距离最近的簇中心。
3. 更新中心：重新计算每个簇的均值作为新中心。
4. 迭代：重复分配和更新，直到中心不再变化或达到最大迭代次数。



<!-- page: 17 -->



## 径向基函数网络（Radial Basis Function Network, RBFN）
RBFN的完整数学形式可以表示为：
$$\hat y=\sum_{i=1}^M w_i\exp\left(-\frac{\|\mathbf x-\mathbf c_i\|^2}{2\sigma_i^2}\right)+b.$$
RBFN的训练过程包括以下几个步骤：
1. 确定中心点 $c_i$：通常通过k-means聚类算法从训练数据中选取。
2. 确定宽度参数 $\sigma_i$：可以根据训练数据的分布确定或通过交叉验证调参。
3. 计算权重 $w_i$ 和偏置项 $b$：使用线性回归或最小二乘法计算隐藏层输出到目标输出之间的权重。
### 宽度参数（步骤2）
对于高斯函数 $\phi(\mathbf x)=e^{-\|\mathbf x-\mathbf c_i\|^2/(2\sigma_i^2)}$，其宽度 $\sigma_i$ 决定了函数的局部响应范围。
$$\sigma_i=\frac{d_{\max}}{\sqrt{2M}}.$$
$d_{\max}$：所有隐藏层中心（通过K-means得到）之间的最大两两欧氏距离；
$M$：隐藏层神经元数量（即K-means的聚类数K）。
- $d_{\max}$ 越大，数据分布越广，$\sigma_i$ 相应增大，确保基函数能覆盖更广区域。
- $M$ 增多时，$\sigma_i$ 减小，使每个基函数的响应更局部化，提升模型分辨率。



<!-- page: 18 -->



## 径向基函数网络（Radial Basis Function Network, RBFN）
RBFN的完整数学形式可以表示为：
$$\hat y=\sum_{i=1}^M w_i\exp\left(-\frac{\|\mathbf x-\mathbf c_i\|^2}{2\sigma_i^2}\right)+b.$$
RBFN的训练过程包括以下几个步骤：
1. 确定中心点 $c_i$：通常通过k-means聚类算法从训练数据中选取。
2. 确定宽度参数 $\sigma_i$：可以根据训练数据的分布确定或通过交叉验证调参。
3. 计算权重 $w_i$ 和偏置项 $b$：使用线性回归或最小二乘法计算隐藏层输出到目标输出之间的权重。
### 权重求解（步骤3）
每层有 $M+1$ 个基函数 $\varphi_0(x),\varphi_1(x),\dots,\varphi_M(x)$，其中：
- $\varphi_0(x)=1$（偏置项，固定为常数1）。
- $\varphi_1(x),\dots,\varphi_M(x)$ 为高斯函数（参数 $\mu_i,\sigma_i$ 已确定）。
对 $N$ 个样本 $\{x_1,x_2,\dots,x_N\}$ 和 $M+1$ 个基函数：
1. 每个样本的隐层输出：
$$\Phi(x_j)=[1\quad\varphi_1(x_j)\quad\varphi_2(x_j)\quad\cdots\quad\varphi_M(x_j)]\in\mathbb R^{1\times(M+1)}.$$
2. 全局设计矩阵 $\Phi$：
$$\Phi=\begin{bmatrix}\Phi(x_1)\\\Phi(x_2)\\\vdots\\\Phi(x_N)\end{bmatrix}
=\begin{bmatrix}1&\varphi_1(x_1)&\cdots&\varphi_M(x_1)\\
1&\varphi_1(x_2)&\cdots&\varphi_M(x_2)\\\vdots&\vdots&\ddots&\vdots\\
1&\varphi_1(x_N)&\cdots&\varphi_M(x_N)\end{bmatrix}\in\mathbb R^{N\times(M+1)}.$$
学习权重向量 $\mathbf w=[w_0,w_1,\dots,w_M]^\top$，使得网络输出 $\Phi\mathbf w$ 逼近观测目标值 $\mathbf y$。
$$\Phi\mathbf w=\mathbf y\Longrightarrow\mathbf w^*=(\Phi^\top\Phi)^{-1}\Phi^\top\mathbf y.$$
通过矩阵求逆或伪逆（避免奇异矩阵）直接计算。



<!-- page: 19 -->



## 径向基函数网络（Radial Basis Function Network, RBFN）
RBFN的优势：用RBF作为隐单元的“基”构成隐含层空间，这样就可以将输入矢量直接映射到隐空间，而不需要通过权连接。当RBF的中心点确定以后，这种映射关系也就确定了。而隐含层空间到输出空间的映射是线性的，即网络的输出是隐单元输出的线性加权和，此处的权即为网络可调参数。其中，
- 隐含层的作用是把向量从低维度映射到高维度，这样低维度线性不可分的情况到高维度就可以变得线性可分了，主要就是核函数的思想。（示意：二维中圆形边界分隔的两类点映射至高维空间，可用分离超平面分割。）
- 这样，网络由输入到输出的映射是非线性的，而网络输出对可调参数而言却又是线性的。网络的权就可由线性方程组直接解出，从而大大加快学习速度并避免局部极小问题。



<!-- page: 20 -->



## 径向基函数网络（Radial Basis Function Network, RBFN）
|对比维度|RBFN|ANN|
|--|--|--|
|核心思想|局部逼近（基于样本距离的径向基函数）|全局逼近（非线性全局特征组合）|
|激活函数类型|径向基函数（如高斯核函数，基于距离的“窗口”）|Sigmoid、ReLU等非线性函数（全局响应特性）|
|网络结构|单隐层（浅层）|多层堆叠（支持深度架构）|
|训练方式|两阶段（固定基函数→线性解权重）|端到端反向传播（联合优化所有权重）|
|训练速度|✓快（闭式解，无迭代）|×慢（需大量梯度计算）|
|小样本适用性|✓友好|×容易过拟合|
|高维数据表现|×差（维数灾难）|✓优（深度特征组合）|
|适用场景|工业控制、物理系统建模等函数拟合|图像、语音等高维非结构化数据处理|



<!-- page: 21 -->



## 在线 vs 离线
数据驱动进化算法可以分为两大类：在线的数据驱动进化算法（Online DDEAs）和离线的数据驱动进化算法（Offline DDEAs）。
- 在线数据驱动进化算法的特点是在优化过程中，依然能够获取一些增量数据以更新代理模型。
图示：Off-line Data→Model Management→Surrogate Model→Fitness；Model Management与On-line Data双向交互。



<!-- page: 22 -->



# 在线 vs 离线
数据驱动进化算法可以分为两大类：在线的数据驱动进化算法(Online DDEAs)和离线的数据驱动进化算法(Offline DDEAs)。
- 离线数据驱动进化算法的特点是在优化过程中，只有历史数据而不能主动生成新数据。换句话说，Offline DDEAs在Evaluation流程中只能使用代理模型来评估。
流程：Off-line Data → Model Management → Surrogate Model → Fitness。
第22页。



<!-- page: 23 -->



## 在线数据驱动进化算法(Online DDEAs)
对于在线数据驱动的优化算法，填充准则（Infill Criterion），即选择新个体进行真实评估的准则，是其中最核心的部分之一：
- 决定着代理模型的性能：填充准则通过选择新数据点来微调代理模型，使其逐步提升预测精度和泛化能力。代理模型的性能在很大程度上依赖于所采样的新数据点的质量和分布。合适的填充准则能够选择具有高信息量的数据点，从而有效地提升模型性能。
- 决定着算法输出最优解的性能：填充准则通过部分真实评估来弥补模型预测误差，确保算法能够在实际环境中找到性能更优的解。虽然代理模型可以提供快速的近似评估，但其预测能力有限。通过真实评估新个体，算法能够识别和修正模型误差，提升最终优化结果的质量。
第23页。



<!-- page: 24 -->



## 在线数据驱动进化算法(Online DDEAs)
常用填充准则（Infill Criterion）：
- 预测适应度高的候选解：利于开发（Exploitation）
- 预测值不确定性高的候选解：利于探索（Exploration）和提高模型准确性

不确定性的度量方法：
- 代理模型自带
- 模型预测值的差异
- 距离已有样本的距离
第24页。



<!-- page: 25 -->



## 在线数据驱动进化算法(Online DDEAs)
常用填充准则（Infill Criterion）：
Upper Confidence Bound (UCB)是一种用于平衡探索（exploration）和利用（exploitation）的填充准则。UCB通过一个调整参数$\lambda$来直观地控制对这两者的权衡。

**数学公式**
对于一个给定的样本点$x$，UCB的计算公式为：
$$UCB(x;\lambda)=\mu(x)+\lambda\sigma(x)$$
其中：
- $\mu(x)$是代理模型对点$x$的预测均值。
- $\sigma(x)$是代理模型对点$x$的预测标准差。
- $\lambda$是一个权衡参数，用于调节对$\mu(x)$和$\sigma(x)$的平衡。
第25页。



<!-- page: 26 -->



## 离线数据驱动进化算法(Offline DDEAs)
对于离线数据驱动的优化算法，如何更有效地利用历史数据来管理和更新模型，是其中最核心的部分之一。以下是几种常用的方法和策略：
- 动态调整样本权重
- 模型集成
- 生成伪标签数据
- 对比学习
第26页。



<!-- page: 27 -->



## 离线数据驱动进化算法(Offline DDEAs)
- 动态调整样本权重
  - 加权回归：
    - 给每个样本赋予权重，根据样本的重要性调整它们对模型的影响。
    - 常见的加权方式包括样本的置信度、样本的预测误差等。
    - 公式：$$L(\theta)=\sum_{i=1}^{n}w_i\cdot\mathcal L(y_i,f(x_i;\theta))$$
其中，$w_i$是样本$i$的权重，$\mathcal L$是损失函数。
  - 加权样本选择：
    - 在训练过程中，有选择地使用权重较高的样本进行训练，以提高模型对重要数据的关注度。
    - 可以根据历史数据的质量、稀缺性和代表性来调整样本的权重。
第27页。



<!-- page: 28 -->



## 离线数据驱动进化算法(Offline DDEAs)
- 模型集成：生成多个子模型，然后将这些子模型的预测结果进行平均或投票，以提高整体模型的准确性和稳定性。

图示流程：
1. Original Training Data（原始训练数据）进行Bootstrap Sampling（自举采样），得到样本集$S_1,S_2,\ldots,S_T$。
2. Model Training：分别训练$Model_1,Model_2,\ldots,Model_T$。
3. Model Selection：选取模型（图中$Model_2$被标记排除，$Model_1$和$Model_T$被保留）。
4. Model Combining：Averaging（平均）→ Prediction。
第28页。



<!-- page: 29 -->



## 离线数据驱动进化算法(Offline DDEAs)
- 模型集成：生成多个子模型，然后将这些子模型的预测结果进行平均或投票，以提高整体模型的准确性和稳定性。

例如，DDEA-SE算法根据历史数据采用Bagging方法训练了$T=2000$个代理模型。在每次迭代中，根据种群分布的变化动态选择其中$Q=100$个代理模型作为一个集合来预测解决方案的适应度。

Using $(M_1,M_2,\ldots,M_T)$ to predict $\mathbf x_b$.
Sort $T$ RBF models based on their predictions on $\mathbf x_b$.
Equally divide $T$ sorted RBF models into $Q$ groups.
**for each group do**
  One random model is selected to construct the ensemble.
**end for**
第29页。



<!-- page: 30 -->



## 离线数据驱动进化算法(Offline DDEAs)
- 生成伪标签数据（图示由4个原始数据点增加2个伪标签点）

1. 基于模型预测的准确性
- 方法：利用训练好的模型对未标记数据进行预测，筛选出模型预测准确度较高的样本，将这些样本作为伪标签数据。
- 优点：简单直接，可以利用已有模型对数据进行有效的标记。
- 缺点：可能会受到模型自身的局限性和误差的影响。
2. 基于与真实数据点的距离进行插值
- 方法：对于未标记数据，通过计算其与已标记数据点的距离，并结合距离信息进行插值，生成伪标签数据。
- 优点：考虑了数据点之间的相似性，生成的伪标签数据更贴近真实数据分布。
- 缺点：计算复杂度较高，需要谨慎处理距离度量的选择和权衡。
3. 使用生成对抗网络（GAN）
- 方法：利用生成对抗网络（GAN）生成逼真的合成数据，作为伪标签数据。
- 优点：生成的数据可以迎合原始数据的分布特征，有助于提升模型的泛化能力。
- 缺点：GAN的训练和生成过程较为复杂，需要更多的计算资源和技术支持。
第30页。



<!-- page: 31 -->



## 基于对比学习的离线数据驱动进化算法(CL-DDEA)
主要贡献点：
1. 从“支配”的角度出发，提出了基于对比学习的代理模型
2. 基于拓扑排序集成对比学习和回归模型的方法

CL-DDEA架构：
- Offline Data → construct → Pairwise Data → build → Contrastive Model → generate → 有向图$G(V,E)$。
- Offline Data → enhance → Sample-enhanced Dataset → build → Ensembled RBFNs → fix → $G(V,E)$。
- Traditional EAs：Initialization → Stop?；Yes → Optimum；No → Crossover → Mutation → Selection → 返回Stop?。
- Mutation提供数据回到Offline Data；$G(V,E)$引导Selection。

H.-G. Huang (学生), Y.-J. Gong, “Contrastive Learning: An Alternative Surrogate for Offline Data-Driven Evolutionary Computation”, IEEE Transactions on Evolutionary Computation, 2023.
第31页。



<!-- page: 32 -->



## 基于对比学习的离线数据驱动进化算法(CL-DDEA)
**现有问题：**
在现有数据驱动群体智能算法文献中，代理主要采用回归模型来预测连续的适应值。然而，基于小样本数据训练一个细粒度的回归模型非常具有挑战性。

**解决思路：**
实际上，群体演化并不需要一个细粒度的代理模型来预测适应度，只需要能够比较个体的优劣。基于此，本项目提出了一种基于对比学习的代理模型，用于1v1地预测个体适应度的优劣关系。

图示：
- Individuals → Fitness Values → Selection
- Individual$_i$和Individual$_j$ → Dominance Relationship → Selection
第32页。



<!-- page: 33 -->



## 基于对比学习的离线数据驱动进化算法(CL-DDEA)
1. **生成增广数据集：**
从原始数据集$\mathbb D=\{(\mathbf x_1,y_1),\ldots,(\mathbf x_m,y_m)\}$生成增广数据集$\mathbb D_{cl}$：
$$\mathbb D_{cl}=\{((\mathbf x_i,\mathbf x_j),y_{ij})\mid \mathbf x_i,\mathbf x_j\in\mathbb D\}$$
其中，
$$y_{ij}=\begin{cases}1&\text{若 }y_i<y_j\\0&\text{若 }y_i\ge y_j\end{cases}.$$
孪生径向基函数网络（Siamese RBFN）：输入两个个体$\mathbf x_j,\mathbf x_i$，各为$n$维；分别连至Feature Network的RBF节点$c_1,c_2,\ldots,c_k$，两侧share weight（共享权重）；经Comparison Network进行对比，输出$y_{ij}$。
第33页。



<!-- page: 34 -->



## 基于对比学习的离线数据驱动进化算法(CL-DDEA)
2. **特征提取与差分计算：**
通过RBF特征提取层$f(\cdot)$，得到$f(\mathbf x_i)$和$f(\mathbf x_j)$，并计算差值：
$$\mathbf x_{\rm diff}=f(\mathbf x_i)-f(\mathbf x_j).$$
3. **预测与分类：**
将差分特征$\mathbf x_{\rm diff}$传入对比层$g(\cdot)$，得到预测值：
$$\hat y_{ij}=g(\mathbf x_{\rm diff}).$$
孪生径向基函数网络（Siamese RBFN）：两侧输入$\mathbf x_j,\mathbf x_i$各连接特征网络$c_1,c_2,\ldots,c_k$（share weight），然后连接Comparison Network输出$y_{ij}$。
第34页。



<!-- page: 35 -->



## 基于对比学习的离线数据驱动进化算法(CL-DDEA)
**新方法的优势：**
- 通过执行二分类来比较两个候选解的优劣，降低了任务复杂性。
- 孪生神经网络的使用有助于保持小规模网络参数
- 训练数据量是原数据集的平方倍，以内在的方式执行了数据增强的效果。

对比模型和回归模型中参数空间大小和数据集大小的比较：
|Dimension|$N_{cl}$|$\lvert\mathbb D_{cl}\rvert$|$N_{reg}$|$\lvert\mathbb D\rvert$|
|---|---|---|---|---|
|10|161|12100|201|110|
|30|721|108900|1026|330|
|50|1426|302500|2145|550|
|100|3861|1210000|6063|1100|
|200|10305|4840000|16887|2200|
$$N_{cl}=d\times k_{\rm rbf\_c}+k_{\rm rbf\_c}\times k_{\rm hidden}+k_{\rm hidden}+1$$
$$N_{reg}=3\times(d\times k_{\rm rbf\_r}+k_{\rm rbf\_r}+1)$$
$$|\mathbb D_{cl}|=|\mathbb D|^2.$$
两类模型具有相似的参数数量，而对比模型的训练数据量为回归模型的平方倍。
第35页。



<!-- page: 36 -->



## 基于对比学习的离线数据驱动进化算法(CL-DDEA)
**现有问题：**
现有数据驱动群体智能算法在统一的代理评估模型下进行演化，难以适应不同优化环境的需求。现有模型集成方法也不适合于直接对分类和回归两类异构的模型进行融合。

**解决思路：**
基于对比模型提供的偏序关系将群体构建为有向图，随后执行拓扑排序，并在拓扑排序过程中融合回归模型结果作为第二指标。

图示：对比模型→构建群体支配关系有向图→执行拓扑排序算法；回归模型作为低置信度的第二指标输入排序算法。有向图节点i,j,k,l,m，边j→i、k→j、i→k、i→l、i→m、j→l、j→m、k→l、k→m、m→l。
第36页。



<!-- page: 37 -->



## 基于对比学习的离线数据驱动进化算法(CL-DDEA)
1. **构建有向图**
- 将种群中的每个个体视为一个顶点。
- 如果个体$\mathbf x_i$优于$\mathbf x_j$，添加一条从$i$到$j$的边$e_{ij}$。
- 形成一个有向图，表示个体间的优劣关系。
2. **拓扑排序**
- 对构建的有向图进行拓扑排序，以获得种群的排名$[\mathbf x_{i1},\ldots,\mathbf x_{in}]$。
- 初始化时，所有入度为零的顶点进入队列。
- 每次选择入度最小的顶点$v$，然后删除所有以$v$为终点的边。
入度表示一个节点被多少个其他节点支配。入度越小，该个体越优秀。
注：原幻灯片写“终点”；标准拓扑排序删除所选节点及其出边。
第37页。



<!-- page: 38 -->



## 基于对比学习的离线数据驱动进化算法(CL-DDEA)
拓扑排序示例（依图）：
- 初始$L=[]$。顶点$v_0,v_1,v_2,v_3,v_4$；边$v_2\to v_0,v_2\to v_3,v_2\to v_1,v_3\to v_0,v_3\to v_1,v_3\to v_4,v_4\to v_0,v_4\to v_1,v_0\to v_1$。
- 移除$v_2$及其出边，$L=[v_2]$。
- 移除$v_3$及其出边，$L=[v_2,v_3]$。剩下$v_4\to v_0,v_4\to v_1,v_0\to v_1$。
- 移除$v_4$，$L=[v_2,v_3,v_4]$，只剩$v_0\to v_1$。
- 移除$v_0$，$L=[v_2,v_3,v_4,v_0]$。
- 最后移除$v_1$，$L=[v_2,v_3,v_4,v_0,v_1]$。
第38页。



<!-- page: 39 -->



## 基于对比学习的离线数据驱动进化算法(CL-DDEA)
上述基于最小入度的拓扑排序仍然可能面临一些矛盾或置信度比较低的情况，为此我们使用回归模型来辅助决策。

图示三类：双节点互相指向$i\leftrightarrow j$；三节点循环$i\to j\to k\to i$；多节点支配有向图（节点$i,j,k,l,m$）。

**回归模型在拓扑排序中的作用**
- 解决直接冲突：当对比模型对$(\mathbf x_i,\mathbf x_j)$和其逆序对$(\mathbf x_j,\mathbf x_i)$的预测相同时，使用回归模型的预测结果删除冲突边。
- 辅助选择顶点：当有多个入度最小的顶点时，回归模型作为第二指示器选择最优顶点。
- 处理高入度顶点：当当前入度最小顶点的入度大于阈值$thr$时，说明对比模型的辨别能力较低，此时使用回归模型选择个体。
第39页。



<!-- page: 40 -->

![必要图示](../_visuals/e169b1465de8c0c140c5a786b59145b450a8a2a5b84b9115e939e5c95642eec1.png)

## 基于对比学习的离线数据驱动进化算法(CL-DDEA)
**新方法的优势：**
- 基于对比学习的代理模型为群体搜索提供全局、大方向的引导；
- 基于回归的代理模型为群体搜索提供局部、细粒度的引导；
- 融合两者有助于增强数据驱动群体智能算法在不同问题环境、不同优化阶段的效果。

所提出方法在部分数据集上的测试效果：
(a) Ellipsoid 100d；(b) Griewank 100d；(c) Rastrigin 100d。
横轴Generation（10–100）；纵轴Average fitness value。图例CL-DDEA、SRK-DDEA、DDEA-SE、BDDEA-LDG、TT-DDEA。CL-DDEA蓝色方块曲线三张图最后均达到最低平均适应度。
第40页。


