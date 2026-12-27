---
source_id: intelligent-algorithms-028
course_id: intelligent_algorithms
title: "进化策略ES"
original_file: "学科资料/智能算法/智能算法PPT与笔记（开源）/进化策略ES.md"
document_role: note
year: 
locator_type: heading
---

# 进化策略ES

## ES基本理念：

## 简单高斯进化策略（ES）
1. 初始化参数：设定计数器 $t=0$ 和参数集 $\theta^{(0)}$，包括初始均值 $\mu^{(0)}$ 和标准差 $\sigma^{(0)}$。
2. 采样后代种群：从高斯分布采样 $\Lambda$ 个后代，表示为：
$$D^{(t+1)}=\{x_i^{(t+1)}\mid x_i^{(t+1)}=\mu^{(t)}+\sigma^{(t)}y_i^{(t+1)},\quad y_i^{(t+1)}\sim\mathcal N(0,I),\ i=1,\ldots,\Lambda\}$$
3. 选择「精英集」：从 $D^{(t+1)}$ 选择 $\lambda$ 个适应度最高的样本构成精英集：
$$D_{\mathrm{elite}}^{(t+1)}=\{x_i^{(t+1)}\mid x_i^{(t+1)}\in D^{(t+1)},\ i=1,\ldots,\lambda\},\quad\lambda<\Lambda$$
即从子代选择亲代。
4. 更新参数集：基于精英集更新参数集 $\theta^{(t+1)}$，包括均值和标准差：
$$\mu^{(t+1)}=\mathrm{avg}(D_{\mathrm{elite}}^{(t+1)})=\frac1\lambda\sum_{i=1}^\lambda x_i^{(t+1)}$$
$$\sigma^{(t+1)}=\sqrt{\mathrm{var}(D_{\mathrm{elite}}^{(t+1)})}=\sqrt{\frac1\lambda\sum_{i=1}^\lambda(x_i^{(t+1)}-\mu^{(t)})^2}$$
5. 重复迭代：继续步骤2到4，直至达到优化目标或其他终止条件。



## CMA-ES（协方差矩阵自适应演化）


## 协方差矩阵自适应演化策略（Covariance Matrix Adaptation Evolution Strategy, CMA-ES）
CMA-ES的伪代码如下，其中假设每个优秀的样本对于权重的贡献是相等的，即 $w_i=1/\lambda,i=1\ldots\lambda$。该过程可以很容易地被扩展至根据具体表现为抽样得到的样本赋予不同权重的情况。

Algorithm 1 CMA-ES: Covariance Matrix Adaptation Evolution Strategies

Require: $\alpha_\mu,\alpha_\sigma,\alpha_{cp},\alpha_{c1},\alpha_{c\lambda}$（Learning rates）；$d_\sigma$（Damping factor）；$t=0$（Generation counter）；$\mu^{(0)}\in\mathbb R^n,\sigma\in\mathbb R$（initial mean vectors and step size）；$C^{(0)}=I,p_\sigma^{(0)}=0,p_c^{(0)}=0$（Initialize covariance matrix and evolution paths）。

repeat:
- Sample $x_i^{(t+1)}=\mu^{(t)}+[\text{系数缺损}]^{(t)}y_i$, where $y_i\sim\mathcal N(0,C^{(t)}),i=1,\ldots,\Lambda$。（原课件加号后可辨上标(t)，系数本身未显示，不猜补。）
- Select top $\lambda$ samples with the best performance $x_i^{(t+1)},i=1,\ldots,\lambda$。
$$\mu^{(t+1)}\leftarrow\mu^{(t)}+\alpha_\mu\frac1\lambda\sum_{i=1}^\lambda(x_i^{(t+1)}-\mu^{(t)})$$
$$p_\sigma^{(t+1)}\leftarrow(1-\alpha_\sigma)p_\sigma^{(t)}+\sqrt{\alpha_\sigma(2-\alpha_\sigma)\lambda}\,C^{(t)-1/2}\frac{\mu^{(t+1)}-\mu^{(t)}}{\sigma^{(t)}}$$
$$p_c^{(t+1)}\leftarrow(1-\alpha_{cp})p_c^{(t)}+\sqrt{\alpha_{cp}(2-\alpha_{cp})\lambda}\,\frac{\mu^{(t+1)}-\mu^{(t)}}{\sigma^{(t)}}$$
$$\sigma^{(t+1)}\leftarrow\sigma^{(t)}\exp\left(\frac{\alpha_\sigma}{d_\sigma}\left(\frac{\lVert p_\sigma^{(t+1)}\rVert}{\mathbb E\lVert\mathcal N(0,I)\rVert}-1\right)\right)$$
$$C^{(t+1)}\leftarrow(1-\alpha_{c\lambda}-\alpha_{c1})C^{(t)}+\alpha_{c1}p_c^{(t+1)}(p_c^{(t+1)})^\top+\alpha_{c\lambda}\frac1\lambda\sum_{i=1}^\lambda y_i^{(t+1)}(y_i^{(t+1)})^\top$$
$t\leftarrow t+1$。

until hit stopping criteria; return $\mu^{(t)},\sigma^{(t)},C^{(t)}$。


# 我们学这两个东西用处是什么？
这其实是一种普适性的进化优化，故而叫做策略，后续我们在神经网络甚至是大模型中都可以用到这个策略用来优化参数

神经进化（Neuroevolution）是一种结合了神经网络和进化算法的机器学习方法。不仅能够调整神经网络中的权重，还可以改变网络的结构，例如增加或删除节点（神经元）和连接。


当然，神经进化NES替代方案有SGD（梯度下降），ES优于SGD于
1：非连续非微分函数；
2：复杂神经网络；
3：并行化（计算资源充足时）
4：多模态的优化！
5：需要鲁棒性和泛化能力；
下面是代码示例
## 使用遗传算法来优化一个简单的神经网络，解决XOR问题
``` python
import numpy as np

# 初始化神经网络参数
input_size = 2
hidden_size = 4
output_size = 1

np.random.seed(0)
weights_ih = np.random.rand(hidden_size, input_size)
weights_ho = np.random.rand(output_size, hidden_size)

# 定义适应度函数
def fitness(y_true, y_pred):
    return 1 / (1 + np.sum((y_true - y_pred) ** 2))

# 定义评估函数
def evaluate(individual):
    y_pred = sigmoid(np.dot(weights_ih, individual[:hidden_size]) + np.dot(weights_ho, individual[hidden_size:]))
    return fitness(y_true, y_pred)

# 定义交叉操作
def crossover(parent1, parent2):
    crossover_point = np.random.randint(0, hidden_size)
    child1 = np.concatenate((parent1[:crossover_point], parent2[crossover_point:]))
    child2 = np.concatenate((parent2[:crossover_point], parent1[crossover_point:]))
    return child1, child2

# 定义变异操作
def mutation(individual, mutation_rate):
    for i in range(len(individual)):
        if np.random.rand() < mutation_rate:
            individual[i] += np.random.randn()
    return individual

# 初始化个体群体
population_size = 10
population = np.random.rand(population_size, hidden_size)

# 训练神经进化算法
generations = 100
for generation in range(generations):
    # 评估个体群体的适应度
    fitness_values = np.array([evaluate(individual) for individual in population])

    # 选择、交叉和变异操作
    sorted_indices = np.argsort(fitness_values)[::-1]
    parents = population[sorted_indices[:2]]
    children = []
    for i in range(0, population_size, 2):
        child1, child2 = crossover(parents[i], parents[i+1])
        child1 = mutation(child1, mutation_rate)
        child2 = mutation(child2, mutation_rate)
        children.append(child1)
        children.append(child2)
    population = np.vstack(children)

# 输出最佳个体
best_individual = population[np.argmax(fitness_values)]
print("Best individual:", best_individual)
```
