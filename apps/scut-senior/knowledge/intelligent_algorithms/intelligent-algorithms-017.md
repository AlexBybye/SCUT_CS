---
source_id: intelligent-algorithms-017
course_id: intelligent_algorithms
title: "6. 进化策略pr"
original_file: "学科资料/智能算法/智能算法PPT与笔记（开源）/6. 进化策略pr(1).pdf"
document_role: note
year: 
locator_type: page
---

# 6. 进化策略pr

<!-- page: 1 -->



智能算法及应用
6. 群体搜索——进化策略



<!-- page: 2 -->



# 随机搜索的一种归纳格式
A black box search template to minimize $f:\mathbb R^n\to\mathbb R$
Initialize distribution parameters $\theta$, set population size $\lambda\in\mathbb N$.
While not terminate:
1. Sample distribution $P(x\mid\theta)\to x_1,\ldots,x_\lambda\in\mathbb R^n$
2. Evaluate $x_1,\ldots,x_\lambda$ on f
3. Update parameters $\theta\leftarrow F_\theta(\theta,x_1,\ldots,x_\lambda,f(x_1),\ldots,f(x_\lambda))$



<!-- page: 3 -->



# 进化策略
A black box search template to minimize $f:\mathbb R^n\to\mathbb R$
Initialize distribution parameters $\theta$, set population size $\lambda\in\mathbb N$.
While not terminate:
1. Sample distribution $P(x\mid\theta)\to x_1,\ldots,x_\lambda\in\mathbb R^n$（标注：高斯分布）
2. Evaluate $x_1,\ldots,x_\lambda$ on f
3. Update parameters $\theta\leftarrow F_\theta(\theta,x_1,\ldots,x_\lambda,f(x_1),\ldots,f(x_\lambda))$



<!-- page: 4 -->



# 高斯分布
高斯分布的概率密度函数：
$$p(x\mid\mu,\sigma)=\frac1{\sqrt{2\pi\sigma^2}}e^{-\frac{(x-\mu)^2}{2\sigma^2}}.$$
- $\mu$：分布的均值（中心位置）。
- $\sigma^2$：分布的方差，度量数据的离散程度。
- $\mathcal N(\mu,\sigma^2)$：高斯分布的标准表示法，参数为均值和方差。
特点：
1. 对称性：高斯分布是关于其均值$\mu$对称的，呈现出著名的钟形曲线。
2. 均值和标准差：高斯分布的均值$\mu$描述了曲线的中心位置；标准差$\sigma$描述了数据的分散程度，标准差越大，分布越宽。
3. 68-95-99.7规则：在高斯分布中，约有68%的数据落在$\mu-\sigma$和$\mu+\sigma$之间；95%的数据落在$\mu-2\sigma$和$\mu+2\sigma$之间；近似99.7%的数据落在$\mu-3\sigma$和$\mu+3\sigma$之间。
图示Gaussian Distribution N(0,1)，横轴x、纵轴Probability Density，阴影区域对应68%、95%、99.7%。



<!-- page: 5 -->



# 为什么选择高斯分布？
1. 数学便利性：高斯分布具有良好的数学性质，其概率密度函数具有简单的形式，便于计算和分析。这使得在实践中使用高斯分布进行变异操作更加方便。
$$\mathcal N(x,A)+\mathcal N(y,B)\sim\mathcal N(x+y,A+B)$$
2. 中心极限定理：中心极限定理指出，独立同分布的随机变量之和在足够大的样本数量下近似服从高斯分布。因此，对于复杂的优化问题，通过将多个小幅度的变异操作叠加在一起，可以近似得到高斯分布的变异效果，从而更好地探索解空间。
3. 变异性平滑性：高斯分布具有平滑的性质，即其随机变量在分布范围内的变化相对均匀且连续。这种平滑性有助于保持个体之间的多样性，并且不容易造成过大的变异幅度。
4. 参数控制灵活性：高斯分布具有两个参数，即均值和标准差，可以通过调整这两个参数来控制变异操作的幅度和方向。这种灵活性使得高斯分布能够适应不同问题的优化需求，可以通过调整参数来平衡探索和利用的权衡。



<!-- page: 6 -->



# 简单高斯进化策略（ES）
1. 初始化参数：设定计数器$t=0$和参数集$\theta^{(0)}$，包括初始均值$\mu^{(0)}$和标准差$\sigma^{(0)}$。
2. 采样后代种群：从高斯分布采样$\Lambda$个后代，表示为：
$$D^{(t+1)}=\{x_i^{(t+1)}\mid x_i^{(t+1)}=\mu^{(t)}+\sigma^{(t)}y_i^{(t+1)},\text{ where }y_i^{(t+1)}\sim\mathcal N(0,I),i=1,\ldots,\Lambda\}.$$
3. 选择「精英集」：从$D^{(t+1)}$选择$\lambda$个适应度最高的样本构成「精英集」：
$$D_{\rm elite}^{(t+1)}=\{x_i^{(t+1)}\mid x_i^{(t+1)}\in D^{(t+1)},i=1,\ldots,\lambda\},\quad\lambda<\Lambda.$$
4. 更新参数集：基于「精英集」更新参数集$\theta^{(t+1)}$，包括均值和标准差：
$$\mu^{(t+1)}=\operatorname{avg}(D_{\rm elite}^{(t+1)})=\frac1\lambda\sum_{i=1}^\lambda x_i^{(t+1)}$$
$$\sigma^{(t+1)}=\sqrt{\operatorname{var}(D_{\rm elite}^{(t+1)})}=\sqrt{\frac1\lambda\sum_{i=1}^\lambda(x_i^{(t+1)}-\mu^{(t)})^2}.$$
5. 重复迭代：继续步骤2到4，直至达到优化目标或其他终止条件。



<!-- page: 7 -->



# 简单高斯进化策略（ES）
1. 初始化参数：设定计数器$t=0$和参数集$\theta^{(0)}$，包括初始均值$\mu^{(0)}$和标准差$\sigma^{(0)}$。
2. 采样后代种群：从高斯分布采样$\Lambda$个后代，表示为：
$$D^{(t+1)}=\{x_i^{(t+1)}\mid x_i^{(t+1)}=\mu^{(t)}+\sigma^{(t)}y_i^{(t+1)},\text{ where }y_i^{(t+1)}\sim\mathcal N(0,I),i=1,\ldots,\Lambda\}.$$
3. 选择「精英集」：从$D^{(t+1)}$选择$\lambda$个适应度最高的样本构成「精英集」：
$$D_{\rm elite}^{(t+1)}=\{x_i^{(t+1)}\mid x_i^{(t+1)}\in D^{(t+1)},i=1,\ldots,\lambda\},\quad\lambda<\Lambda.$$
4. 更新参数集：基于「精英集」更新参数集$\theta^{(t+1)}$，包括均值和标准差：
$$\mu^{(t+1)}=\operatorname{avg}(D_{\rm elite}^{(t+1)})=\frac1\lambda\sum_{i=1}^\lambda x_i^{(t+1)}$$
$$\sigma^{(t+1)}=\sqrt{\operatorname{var}(D_{\rm elite}^{(t+1)})}=\sqrt{\frac1\lambda\sum_{i=1}^\lambda(x_i^{(t+1)}-\mu^{(t)})^2}.$$
5. 重复迭代：继续步骤2到4，直至达到优化目标或其他终止条件。
图中标注：采样后代种群为子代，从子代经过选择得到精英集（亲代）。



<!-- page: 8 -->



# 简单高斯进化策略（ES）
算法涉及两个控制参数，亲代规模和子代规模，由此产生了不同的版本设定：
1. (1+1) ES：这是最简单的ES版本，其中每一代只包含一个亲代和一个子代个体。每一代中，亲代通过变异产生一个子代，然后根据适应度选择更好的个体作为下一代的亲代。这种方法适合于基础研究和理解进化算法的基本机制。
2. $(\mu+\lambda)$ ES：在这个版本中，$\mu$代表亲代的数量，而$\lambda$代表子代的数量。每一代中，从亲代和子代中总共$\mu+\lambda$个个体中选择最好的$\mu$个个体作为下一代的亲代。这种策略允许现有的优秀个体保留到下一代，增加了算法的局部搜索能力。
3. $(\mu,\lambda)$ ES：与$(\mu+\lambda)$ ES相比，$(\mu,\lambda)$ ES更注重探索。在这个版本中，亲代大小仍然是$\mu$，但每一代都只从$\lambda$个子代中选择最好的$\mu$个个体成为新的亲代。这意味着旧的亲代个体不会被直接传递到下一代，强制算法更多地探索新的区域。



<!-- page: 9 -->



# 简单高斯进化策略（ES）
使用了一个各向同性（isotropic）的高斯分布！
$$\theta=(\mu,\sigma),\quad P(x\mid\theta)\sim\mathcal N(\mu,\sigma^2 I)=\mu+\sigma\mathcal N(0,I).$$
Probability density of a 2-D normal distribution：二维正态分布概率密度呈钟形曲面，等高线为同心圆。



<!-- page: 10 -->



# 协方差矩阵自适应演化策略（Covariance Matrix Adaptation Evolution Strategy, CMA-ES）
使用了一个~~各向同性（isotropic）~~的高斯分布！
$$\theta=(\mu,\sigma,C),\quad P(x\mid\theta)\sim\mathcal N(\mu,\sigma^2C)=\mu+\sigma\mathcal N(0,C).$$



<!-- page: 11 -->



# 协方差矩阵自适应演化策略（Covariance Matrix Adaptation Evolution Strategy, CMA-ES）
使用了一个~~各向同性（isotropic）~~的高斯分布！
$$\theta=(\mu,\sigma,C),\quad P(x\mid\theta)\sim\mathcal N(\mu,\sigma^2C)=\mu+\sigma\mathcal N(0,C).$$
其中C为协方差矩阵。



<!-- page: 12 -->



协方差：计算两个维度之间的相关程度
$$\operatorname{cov}(X,Y)=E[(x_i-\mu_i)(x_j-\mu_j)]=\frac1m\sum_{k=1}^m(x_i^{(k)}-\mu_i)(x_j^{(k)}-\mu_j).$$
- 如果两个随机变量之间的协方差为正值，说明它们之间呈正相关关系，即一个随机变量增加时另一个随机变量也会增加；
- 如果协方差为负值，说明它们之间呈负相关关系，一个随机变量增加时另一个随机变量会减少；
- 如果协方差接近于零，说明它们之间不存在强线性相关性。

协方差矩阵：描述n维随机变量各个分量之间的方差和协方差关系：
$$\Sigma=\begin{bmatrix}\operatorname{cov}(x_1,x_1)&\operatorname{cov}(x_1,x_2)&\cdots&\operatorname{cov}(x_1,x_n)\\\operatorname{cov}(x_2,x_1)&\operatorname{cov}(x_2,x_2)&\cdots&\operatorname{cov}(x_2,x_n)\\\vdots&\vdots&\ddots&\vdots\\\operatorname{cov}(x_n,x_1)&\operatorname{cov}(x_n,x_2)&\cdots&\operatorname{cov}(x_n,x_n)\end{bmatrix}.$$



<!-- page: 13 -->



多元高斯分布：单变量高斯分布在多维空间的推广，用于描述多维随机变量的联合分布。其概率密度函数（PDF）为：
$$p(x;\mu,\Sigma)=\frac{1}{(2\pi)^{n/2}|\Sigma|^{1/2}}\exp\left(-\frac12(x-\mu)^T\Sigma^{-1}(x-\mu)\right).$$
- $x\in\mathbb R^n$：随机向量
- $\mu\in\mathbb R^n$：均值向量（分布的中心位置）
- $\Sigma\in\mathbb R^{n\times n}$：协方差矩阵（控制分布的“形状”）
- $|\Sigma|$：协方差矩阵的行列式



<!-- page: 14 -->



二维高斯分布示意：
- $\Sigma=\begin{bmatrix}1&0\\0&1\end{bmatrix}$：钟形曲面等高线为圆，两个变量不相关。
- $\Sigma=\begin{bmatrix}1&0.5\\0.5&1\end{bmatrix}$：概率密度等高线沿正对角方向拉伸为椭圆，正相关。
- $\Sigma=\begin{bmatrix}1&0.8\\0.8&1\end{bmatrix}$：概率密度峰更尖，沿正对角方向形成更细长椭圆，正相关更强。
原图上行是三维概率密度曲面，下行是$x_1,x_2$的热力图。



<!-- page: 15 -->



多元高斯分布：单变量高斯分布在多维空间的推广，用于描述多维随机变量的联合分布。其概率密度函数（PDF）为：
$$p(x;\mu,\Sigma)=\frac{1}{(2\pi)^{n/2}|\Sigma|^{1/2}}\exp\left(-\frac12(x-\mu)^T\Sigma^{-1}(x-\mu)\right).$$
- $x\in\mathbb R^n$：随机向量
- $\mu\in\mathbb R^n$：均值向量（分布的中心位置）
- $\Sigma\in\mathbb R^{n\times n}$：协方差矩阵（控制分布的“形状”）
- $|\Sigma|$：协方差矩阵的行列式

可将原始协方差矩阵设定为$\Sigma=\sigma^2 C$。
|参数化|形式|说明|
|---|---|---|
|原始参数化(Σ)|Σ|直接表示协方差矩阵，无约束|
|分解参数化(C,σ)|σ²C|C控制相关结构，σ控制全局离散度|



<!-- page: 16 -->



# 协方差矩阵自适应演化策略（Covariance Matrix Adaptation Evolution Strategy, CMA-ES）
使用了一个~~各向同性（isotropic）~~的高斯分布！
$$\theta=(\mu,\sigma,C),\quad P(x\mid\theta)\sim\mathcal N(\mu,\sigma^2C)=\mu+\sigma\mathcal N(0,C).$$
C为协方差矩阵。
算法的基本思路与传统ES类似，大致为：
- 采样产生新解；
- 计算目标函数值；
- 更新分布参数μ,σ,C。
算法设计的核心就是如何对这些参数进行调整，尤其是步长参数和协方差矩阵的调整。
CMA-ES调整参数的基本思路是，调整参数使得产生好解的概率逐渐增大（沿好的搜索方向进行搜索的概率增大）。



<!-- page: 17 -->



# 均值更新
CMA-ES使用$\alpha_\mu\le1$的学习率控制均值$\mu$更新的速度。通常情况下，该学习率被设置为1，从而与简单高斯演化策略中的均值更新方法相同。
$$\mu^{(t+1)}=\mu^{(t)}+\alpha_\mu\sum_{i=1}^\lambda w_i(x_i^{(t+1)}-\mu^{(t)}).\tag{8}$$
此式表明，均值沿着平均搜索方向移动一步。
- 这里通过组合所选择的部分解得到下一代的均值的做法称为multi-recombination，类似于其他进化算法中的交叉（crossover operation），即不同的解之间进行交换信息。
- 如果权重系数取相同的$w_i=\frac1\lambda$那么此式就是使用所选择的解的最大似然估计。在实际算法中，通常取$w_1\ge\cdots w_\lambda>0$以强调排在最前面的那些解。



<!-- page: 18 -->



# 步长更新
CMA-ES默认使用累积式步长调整（Cumulative step size adaptation, CSA）。
路径图：左侧相互抵消、折返明显的短净位移路径→decrease σ；中间路径近似不偏向；右侧同向、净位移较长的路径→increase σ。
- 如果相继的搜索方向之间正相关，那么表明步长太小，应该增大；
- 如果相继搜索方向之间是负相关的，那么表明步长太大，应该减小。



<!-- page: 19 -->



# 步长更新
进化路径（Evolution Path）
$$p_\sigma^{(t+1)}=(1-\alpha_\sigma)p_\sigma^{(t)}+\sqrt{1-(1-\alpha_\sigma)^2}\sqrt{\mu_w}(C^{(t)})^{-1/2}\left(\frac{\mu^{(t+1)}-\mu^{(t)}}{\sigma^{(t)}}\right).$$



<!-- page: 20 -->



# 步长更新
进化路径（Evolution Path）
$$p_\sigma^{(t+1)}=(1-\alpha_\sigma)p_\sigma^{(t)}+\sqrt{1-(1-\alpha_\sigma)^2}\sqrt{\mu_w}(C^{(t)})^{-1/2}\left(\frac{\mu^{(t+1)}-\mu^{(t)}}{\sigma^{(t)}}\right).$$
其中$p_\sigma^{(t)}$为历史路径；$\mu^{(t+1)}=\mu^{(t)}+\sigma^{(t)}\Delta^{(t)}$；$(\mu^{(t+1)}-\mu^{(t)})/\sigma^{(t)}$即更新步的变化方向$\Delta^{(t)}$。



<!-- page: 21 -->



# 步长更新
进化路径（Evolution Path）
$$p_\sigma^{(t+1)}=(1-\alpha_\sigma)p_\sigma^{(t)}+\sqrt{1-(1-\alpha_\sigma)^2}\sqrt{\mu_w}(C^{(t)})^{-1/2}\left(\frac{\mu^{(t+1)}-\mu^{(t)}}{\sigma^{(t)}}\right).$$
- $(1-\alpha_\sigma)$：decay factor；
- $p_\sigma^{(t)}$：历史路径；
- $\sqrt{1-(1-\alpha_\sigma)^2}\sqrt{\mu_w}(C^{(t)})^{-1/2}$：normalization factor（修正项，使路径满足$p_\sigma^{(t+1)}\sim\mathcal N(0,I)$，given $p_\sigma^{(0)}\sim\mathcal N(0,I)$）。
- $\mu_w=1/\sum w_i^2$。
- $\mu^{(t+1)}=\mu^{(t)}+\sigma^{(t)}\Delta^{(t)}$；更新步的变化方向$\Delta^{(t)}=(\mu^{(t+1)}-\mu^{(t)})/\sigma^{(t)}$。



<!-- page: 22 -->



## 步长更新
关于修正项的进一步解释：
(1) 归一化系数 $\sqrt{1-(1-\alpha_\sigma)^2}$
- 数学目的：确保整个进化路径的方差保持恒定（避免权重改变导致路径长度不稳定）。
- 旧路径的权重是 $1-\alpha_\sigma$。
- 新方向的权重是 $\sqrt{1-(1-\alpha_\sigma)^2}$，两者的平方和为：
$$ (1-\alpha_\sigma)^2+\left(\sqrt{1-(1-\alpha_\sigma)^2}\right)^2=1.$$
这类似于单位圆上的向量分解，确保总“能量”（方差）不变。具体而言：
- 记忆衰减 $(1-\alpha_\sigma)$ 减小旧路径的影响。
- 新方向的权重被动态放大/缩小，以补偿旧路径的衰减，保持整体方差恒定。



<!-- page: 23 -->



## 步长更新
关于修正项的进一步解释：
(2) 权重缩放因子 $\sqrt{\mu_w}$
- 来源：均值更新的权重 $\mu_w=\frac1{\sum_{i=1}^{\mu}w_i^2}$（与选择的父代解数量有关）。
- 作用：调整当前方向幅值，补偿多父代合并（multi-recombination）带来的信息稀释。
(3) 协方差白化变换 $C^{(t)-\frac12}$
- 物理意义：将搜索方向转换为在各向同性坐标系下的表达，消除当前协方差矩阵 $C^{(t)}$ 的形状影响。
- 对于任意协方差矩阵C，其逆平方根 $C^{-1/2}$ 的作用是将原始空间变换到一个“圆球”空间，使得各方向标准差均为1。



<!-- page: 24 -->



## 步长更新
$$\sigma^{(t+1)}=\sigma^{(t)}\exp\left(\frac{\alpha_\sigma}{d_\sigma}\left(\frac{\|p_\sigma^{(t+1)}\|}{\mathbb E\|\mathcal N(0,I)\|}-1\right)\right).$$
其中比值 $\frac{\|p_\sigma^{(t+1)}\|}{\mathbb E\|\mathcal N(0,I)\|}>1$ 表示进化路径比它的期望要长。
- $\|p_\sigma^{(t+1)}\|$：这表示“进化路径”的欧几里得范数。
- $\mathbb E\|\mathcal N(0,I)\|$：这是标准多变量正态分布 $\mathcal N(0,I)$ 的随机向量的期望范数。



<!-- page: 25 -->



## 步长更新
$$\sigma^{(t+1)}=\sigma^{(t)}\exp\left(\frac{\alpha_\sigma}{d_\sigma}\left(\frac{\|p_\sigma^{(t+1)}\|}{\mathbb E\|\mathcal N(0,I)\|}-1\right)\right).$$
比值大于1表示进化路径比它的期望要长。$\alpha_\sigma$ 和 $d_\sigma$ 是参数，用于调节 $\sigma$ 被改变的速度，一般通过经验设置。
比如：$\alpha_\sigma\approx4/n,d_\sigma\approx1$。



<!-- page: 26 -->



## 步长更新
Exponential Function Curve with CMA-ES Adjustment。曲线为 $y=e^x$，红虚线标出 $x=0,y=1$。
$x$ 由 $\frac{\alpha_\sigma}{d_\sigma}\left(\frac{\|p_\sigma^{(t+1)}\|}{\mathbb E\|\mathcal N(0,I)\|}-1\right)$ 给出。
- 当x=0时，全局步长保持不变，此时 $e^x=1$。
- 当x值为正时，全局步长应增加，以便进行更广泛的搜索。
- 当x值为负时，全局步长应减小，以便进行更精确的局部搜索。



<!-- page: 27 -->



## 协方差更新
我们可以使用截断选择后精英样本的 $y_i$ 从头开始估计协方差矩阵
$$C_\lambda^{(t+1)}=\frac1\lambda\sum_{i=1}^\lambda y_i^{(t+1)}y_i^{(t+1)\top}.$$
其中 $y_i^{(t+1)}=\left(\frac{x_i^{(t+1)}-\mu^{(t)}}{\sigma^{(t)}}\right)\sim\mathcal N(0,C^{(t)})$。在考虑样本权重的情况下，上式应为：
$$C_\lambda^{(t+1)}=\sum_{i=1}^\lambda w_i y_i^{(t+1)}y_i^{(t+1)\top}.$$
但只有当我们选择出的种群足够大，上述估计才可靠。然而，在每一代中，我们确实希望使用较小的样本种群进行快速的迭代。CMA-ES采用了2种方式去弥补这一困境。



<!-- page: 28 -->



## 协方差更新
方式1. 考虑历史协方差
$$C^{(t+1)}=(1-\alpha_{c\lambda})C^{(t)}+\alpha_{c\lambda}C_\lambda^{(t+1)}=(1-\alpha_{c\lambda})C^{(t)}+\alpha_{c\lambda}\sum_{i=1}^{\lambda}w_i y_i^{(t+1)}y_i^{(t+1)\top}.$$



<!-- page: 29 -->



## 协方差更新
方式2. 根据历史叠加的演化路径
$$C^{(t+1)}=(1-\alpha_{c1})C^{(t)}+\alpha_{c1}C_p^{(t+1)}=(1-\alpha_{c1})C^{(t)}+\alpha_{c1}p_c^{(t+1)}p_c^{(t+1)\top}.$$



<!-- page: 30 -->



## 协方差更新
方式2. 根据历史叠加的演化路径
$$C^{(t+1)}=(1-\alpha_{c1})C^{(t)}+\alpha_{c1}C_p^{(t+1)}=(1-\alpha_{c1})C^{(t)}+\alpha_{c1}p_c^{(t+1)}p_c^{(t+1)\top}.$$
其中：
$$p_c^{(t+1)}=(1-\alpha_{cp})p_c^{(t)}+\sqrt{1-(1-\alpha_{cp})^2}\sqrt{\mu_w}\frac{\mu^{(t+1)}-\mu^{(t)}}{\sigma^{(t)}}.$$
$$p_c^{(t+1)}\sim\mathcal N(0,C^{(t)}).$$
未白化：直接使用实际位移，保留原始方向信息，指导协方差矩阵向有利方向拉伸。



<!-- page: 31 -->



## 协方差更新
结合后的更新公式：
$$C^{(t+1)}=(1-\alpha_{c\lambda}-\alpha_{c1})C^{(t)}+\alpha_{c\lambda}\sum_{i=1}^{\lambda}w_i y_i^{(t+1)}y_i^{(t+1)\top}+\alpha_{c1}p_c^{(t+1)}p_c^{(t+1)\top}.$$



<!-- page: 32 -->



# 协方差矩阵自适应演化策略（Covariance Matrix Adaptation Evolution Strategy, CMA-ES）
CMA-ES的伪代码如下，其中假设了每个优秀的样本对于权重的贡献是相等的，即 $w_i=1/\lambda,i=1\cdots\lambda$。该过程可以很容易地被扩展至根据具体表现为抽样得到的样本赋予不同权重的情况。

**Algorithm 1 CMA-ES: Covariance Matrix Adaptation Evolution Strategies**
- Require: $\alpha_\mu,\alpha_\sigma,\alpha_{cp},\alpha_{c1},\alpha_{c\lambda}$ — Learning rates.
- Require: $d_\sigma$ — Damping factor.
- Require: $t=0$ — Generation counter.
- Require: $\mu^{(0)}\in\mathbb R^n,\sigma\in\mathbb R$ — Inputs: initial mean vectors and step size.
- Require: $C^{(0)}=I,p_\sigma^{(0)}=0,p_c^{(0)}=0$ — Initialize covariance matrix and evolution paths.
- repeat:
  1. Sample $x_i^{(t+1)}=\mu^{(t)}+\sigma^{(t)}y_i$ where $y_i\sim\mathcal N(0,C^{(t)}),i=1,\ldots,\Lambda$.
  2. Select top $\lambda$ samples with the best performance $x_i^{(t+1)},i=1,\ldots,\lambda$.
  3. $$\mu^{(t+1)}\leftarrow\mu^{(t)}+\alpha_\mu\frac1\lambda\sum_{i=1}^\lambda(x_i^{(t+1)}-\mu^{(t)})$$
  4. $$p_\sigma^{(t+1)}\leftarrow(1-\alpha_\sigma)p_\sigma^{(t)}+\sqrt{\alpha_\sigma(2-\alpha_\sigma)\lambda}C^{(t)-1/2}\frac{\mu^{(t+1)}-\mu^{(t)}}{\sigma^{(t)}}$$
  5. $$p_c^{(t+1)}\leftarrow(1-\alpha_{cp})p_c^{(t)}+\sqrt{\alpha_{cp}(2-\alpha_{cp})\lambda}\frac{\mu^{(t+1)}-\mu^{(t)}}{\sigma^{(t)}}$$
  6. $$\sigma^{(t+1)}\leftarrow\sigma^{(t)}\exp\left(\frac{\alpha_\sigma}{d_\sigma}\left(\frac{\|p_\sigma^{(t+1)}\|}{\mathbb E\|\mathcal N(0,I)\|}-1\right)\right)$$
  7. $$C^{(t+1)}\leftarrow(1-\alpha_{c\lambda}-\alpha_{c1})C^{(t)}+\alpha_{c1}p_c^{(t+1)}p_c^{(t+1)\top}+\alpha_{c\lambda}\frac1\lambda\sum_{i=1}^{\lambda}y_i^{(t+1)}y_i^{(t+1)\top}$$
  8. $t\leftarrow t+1$
- until hit stopping criteria
- return $\mu^{(t)},\sigma^{(t)},C^{(t)}$.



<!-- page: 33 -->



# 协方差矩阵自适应演化策略（Covariance Matrix Adaptation Evolution Strategy, CMA-ES）
- related to selection and recombination:
  - $\Lambda$: offspring number, new solutions sampled
  - $\lambda$: parent number, solutions involved in the mean update
  - $w_i$: recombination weights
- related to $\mu$-update:
  - $\alpha_\mu$: learning rate of the mean
- related to $\sigma$-update:
  - $\alpha_\sigma$: learning rate of the evolution path
  - $d_\sigma$: damping factor for $\sigma$-change
- related to C-update:
  - $\alpha_{cp}$: learning rate for the evolution path
  - $\alpha_{c\lambda}$: learning rate for rank-$\lambda$ update of C
  - $\alpha_{c1}$: learning rate for rank-1 update of C



<!-- page: 34 -->

![必要图示](../_visuals/2dfe85bfd3fdaa1c3e2cb466b96450ff8c66acf8c0b591ad27307613f8663b7f.png)

## 协方差矩阵自适应演化策略（Covariance Matrix Adaptation Evolution Strategy, CMA-ES）
Generation 1、Generation 2、Generation 3、Generation 4、Generation 5、Generation 6。图中黑色采样点和橙色虚线椭圆展示分布中心、尺度及协方差方向逐代适应函数等高线，并最终收敛于高亮区域。



<!-- page: 35 -->



## 应用案例：神经进化（Neuroevolution）
神经进化（Neuroevolution）是一种结合了神经网络和进化算法的机器学习方法。不仅能够调整神经网络中的权重，还可以改变网络的结构，例如增加或删除节点（神经元）和连接。图中示意网络逐渐增大、连接增多。
- 在神经进化的过程中，每一个神经网络被视为一个个体，其性能好坏决定了其生存和繁衍的机会。通过进化操作，逐代产生表现更佳的网络。
- 神经进化广泛应用于各种复杂的优化问题，如自动驾驶、机器人控制和游戏AI等领域，特别适用于传统神经网络训练方法难以处理的大规模或非标准问题。
- 一个小例子：https://www.bilibili.com/video/BV15Z4y1W7V8/?spm_id_from=333.337.search-card.all.click



<!-- page: 36 -->



## 应用案例：神经进化（Neuroevolution）
选择使用神经进化（Neuroevolution）而不是梯度下降（SGD）的情况通常涉及以下几个方面：
1. 非微分问题：当问题的优化目标函数是不连续的、非微分的，或者对噪声极为敏感时，传统的基于梯度的方法（如SGD）可能无法有效工作。神经进化不依赖于梯度信息，因此能够在这类问题上进行有效优化。
2. 复杂的拓扑优化：如果任务需要发现复杂的神经网络结构，SGD主要关注调整网络的权重，而不会改变网络的结构。神经进化可以同时优化网络的权重、拓扑结构和甚至神经网络的激活函数，这在处理需要复杂网络结构的问题时特别有用。
3. 并行化和可扩展性：神经进化很容易并行化处理。每个个体（即神经网络）的评估可以独立进行，适合在高性能计算环境中进行大规模并行处理。这在大规模应用中提供了优势，特别是当计算资源充足时。
4. 多模态优化：在面对有多个局部最优解的问题时，单一的SGD可能会陷入局部最优。神经进化通过多样化的初始种群和进化过程中的探索能力，增加了发现全局最优解的概率。
5. 鲁棒性和泛化能力：通过进化出多样化的解决方案，神经进化可能在一些情况下提供比单一模型更强的鲁棒性和泛化能力。



<!-- page: 37 -->



## 拓展思考
如果我们使用更复杂的模型，比如一个神经网络呢？
A black box search template to minimize $f:\mathbb R^n\to\mathbb R$.
Initialize distribution parameters $\theta$, set population size $\lambda\in\mathbb N$.
While not terminate:
1. Sample distribution $P(x\mid\theta)\to x_1,\ldots,x_\lambda\in\mathbb R^n$.
2. Evaluate $x_1,\ldots,x_\lambda$ on $f$.
3. Update parameters $\theta\leftarrow F_\theta(\theta,x_1,\ldots,x_\lambda,f(x_1),\ldots,f(x_\lambda))$.



<!-- page: 38 -->



## 拓展思考
L2O-RNN: Learning to Optimize with Recurrent Neural Network.
每步 RNN 接收上一步隐状态及优化点/目标值，输出下一隐状态与优化点；优化点输入 f 得到 $y_t$，各步 f 的输出共同贡献 Loss。三段依次为 $t-1,t,t+1$。
$$\mathbf h_t,\mathbf x_t=\mathrm{RNN}_\theta(\mathbf h_{t-1},\mathbf x_{t-1},y_{t-1})$$
$$L_{\mathrm{sum}}(\theta)=\mathbb E_{f,y_{1:T-1}}\left[\sum_{t=1}^Tf(\mathbf x_t)\right].$$
- 泛化性能（任务、维度）有局限性。
- 优化步长受限。



<!-- page: 39 -->



## 拓展思考
继续上强度，比如大语言模型呢？
A black box search template to minimize $f:\mathbb R^n\to\mathbb R$.
Initialize distribution parameters $\theta$, set population size $\lambda\in\mathbb N$.
While not terminate:
1. Sample distribution $P(x\mid\theta)\to x_1,\ldots,x_\lambda\in\mathbb R^n$.
2. Evaluate $x_1,\ldots,x_\lambda$ on $f$.
3. Update parameters $\theta\leftarrow F_\theta(\theta,x_1,\ldots,x_\lambda,f(x_1),\ldots,f(x_\lambda))$.



<!-- page: 40 -->



## 拓展思考
**OPRO: Optimization by Prompting**
LLM as optimizer → generated solutions → objective function evaluator → scores；scores与generated solutions组成 meta-prompt（solution-score pairs、task description），再输入 LLM as optimizer。结束时 return top solutions when finish。
**LMEA: LLM-Driven Evolutionary Algorithm**
Initialization → LLM（Selection → Crossover → Selection）→ Termination；LLM与 Prompt for LLM 双向连接。
Prompt for LLM:
- Description of problem and solution properties: You are given a list of points with coordinates: {points}. Your task is to find a trace, with the shortest possible length, that traverses each point exactly once.
- In-context examples (population): Below are some previous traces and their lengths. The traces are arranged in descending order based on their lengths, where lower values are better.
  {trace 1} {Length of trace 1}
  {trace 2} {Length of trace 2}
  {trace 3} {Length of trace 3}
  ...
  {trace N} {Length of trace N}
- Task instructions: Please follow the instruction step-by-step to generate new traces:
  1. Select two traces from the above traces.
  2. Crossover the two traces chosen in Step 1 and generate a new trace.
  3. Mutate the trace generated in Step 2 and generate a new trace.
  4. Keep the trace generated in Step 3, repeat Step 1, 2, 3, until you have {N} generated traces.
  Directly give me all the chosen traces at step 1, bracketed them with <selection> and </selection>, and all the generated traces at step 3, bracketed them with <res> and </res>. Not any explanation needed.
- 目前没有显式调整模型参数的步骤。
- 但有论文证明了prompt engineering能取得微调参数类似效果。


