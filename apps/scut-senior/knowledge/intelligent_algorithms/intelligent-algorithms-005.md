---
source_id: intelligent-algorithms-005
course_id: intelligent_algorithms
title: "0. 绪论pr"
original_file: "学科资料/智能算法/智能算法PPT与笔记（开源）/0. 绪论pr(1).pdf"
document_role: note
year: 
locator_type: page
---

# 0. 绪论pr

<!-- page: 1 -->



# 智能算法及应用
## 0. 绪论
华南理工大学，2025。



<!-- page: 2 -->



## 什么是优化问题？
优化问题是在给定一定的限制条件下，寻找能够使目标函数取得最大值或最小值的解的问题。优化问题的一般形式可以表示为：

$$\begin{aligned}
&\operatorname{minimize}\ f(\mathbf{x})\\
&\text{subject to}\ g_i(\mathbf{x})\le0,\ i=1,2,\ldots,m\\
&\phantom{\text{subject to}}\ h_j(\mathbf{x})=0,\ j=1,2,\ldots,p.
\end{aligned}$$

其中，$f(\mathbf{x})$ 是目标函数，$\mathbf{x}$ 是待优化的变量向量，$g_i(\mathbf{x})$ 是不等式约束函数，$h_j(\mathbf{x})$ 是等式约束函数，$m$ 是不等式约束的数量，$p$ 是等式约束的数量。



<!-- page: 3 -->

优化问题无处不在！Stock Market（股票市场）：Portfolio investment（投资组合）→ Maximize Returns（最大化收益）。

<!-- page: 4 -->

优化问题无处不在！Strategy Games（策略游戏）：Build Order（建造顺序）→ Maximize Army Strength（最大化虚拟军队战力）。

<!-- page: 5 -->

优化问题无处不在！Logistics（物流）：Vehicle Routing（车辆路径规划）→ Minimize Delivery Time（最小化配送时间）。

<!-- page: 6 -->

优化问题无处不在！Aircraft Design（飞机设计）：Wing Design（机翼设计）→ Minimize Aerodynamic Drag（最小化空气动力阻力）。

<!-- page: 7 -->

优化问题无处不在！Chemical Reaction（化学反应）：Reactor Temperature（反应器温度）→ Maximize Product Purity（最大化产品纯度）。

<!-- page: 8 -->

优化问题无处不在！Machine Learning（机器学习）：Weights & biases（权重与偏置）→ Minimize Prediction Loss（最小化预测损失）。

<!-- page: 9 -->



## 什么是智能优化算法？
智能优化算法是一类通过模拟生物学或物理学中的自然现象，如生物进化、群体行为等来解决优化问题的算法。



<!-- page: 10 -->



为什么需要智能优化算法？如何求解这个问题？
$$\operatorname{minimize}\ f(x)=2x^2+x+1.$$



<!-- page: 11 -->



$$f(x)=2x^2+x+1.$$
首先，我们对函数 $f(x)$ 求导数，然后令导数等于零，求得 $x$ 的值，即顶点的横坐标。
$$f'(x)=4x+1.$$
令 $f'(x)=0$，解得：
$$4x+1=0,\quad x=-\frac14.$$



<!-- page: 12 -->



## 为什么需要智能优化算法？那么这个呢？
$$f(\mathbf{x})=\frac\pi D\left\{10\sin^2(\pi y_1)+\sum_{i=1}^{D-1}(y_i-1)^2[1+10\sin^2(\pi y_{i+1})]+(y_D-1)^2\right\}+\sum_{i=1}^D u(x_i,a,k,m),$$
$$y_i=1+\frac14(x_i+1),\qquad
u(x_i,a,k,m)=\begin{cases}k(x_i-a)^m,&x_i>a,\\0,&-a\le x_i\le a,\\k(-x_i-a)^m,&x_i<-a,\end{cases}\quad a=10,k=100,m=4.$$
- 非线性（Nonlinear）
- 不可导（Nondifferentiable）
- 巨大的空间（Huge Space）
- 非凸、大量的局部最优解（Numerous local optima）
- ……



<!-- page: 13 -->

![page-013.jpg](../_visuals/86861e7d4ed6c482a5f4c88207de9c73c25946a0c3bbb9ba209fc8b19232ef51.jpg)

单峰函数 vs 多峰函数。
- 单峰函数：$f_1=\sum_{i=1}^n x_i^2$，范围 $[-100,100]$。图为单一盆地与同心等值线，minx=0，miny=0。
- 多峰函数：$f_8=\sum_{i=1}^n -x_i\sin(\sqrt{|x_i|})$，范围 $[-500,500]$。图为多重峰谷、多个局部极值与重复等值线环；原图标注 minx maybe = 4.209687e+002，miny = −12569.5/30*n。



<!-- page: 14 -->

![page-014.jpg](../_visuals/5298a037d1ea7e5de7b795721d0aa9dd78cea7ed9dce4e6bb22332280a3ca62d.jpg)

为什么需要智能优化算法？还有这个呢？Optimal Control of Traffic Signals（交通信号优化控制）。环岛图有四向Approach 0、1、2、3，入口车道a、b、c及出口车道、Stop Line（停止线）和Circulatory Lanes（环形车道）。难以建立精确数学模型……



<!-- page: 15 -->



## 黑箱优化（Black-Box Optimization, BBO）
未知黑箱接受输入x，输出y，内部模型未知。课件以传统优化算法（数学规划、梯度下降）和智能优化算法（进化计算、贝叶斯优化）对比，前者打叉、后者打勾。



<!-- page: 16 -->



## 课程内容
0. 绪论
1. 单点搜索算法：模拟退火（SA）
2. 群体搜索算法：
   - 遗传算法（GA）
   - 差分进化（DE）
   - 粒子群优化（PSO）
   - 蚁群优化（ACO）
   - 进化策略（ES）
   - 遗传编程（GP）
3. 算法竞赛
4. 进阶：数据驱动的优化
   - 神经网络基础、强化学习基础、价值学习方法、策略梯度方法（上述四项为补充知识）
   - 代理模型辅助的优化
   - 基于学习的优化
5. 进阶：面向更加复杂的优化任务类型
   - 多目标优化
   - 多样性优化
   - 多任务优化

x. 论文讨论。



<!-- page: 17 -->



## 课程任务与评分标准
出勤10%；算法竞赛20%；论文阅读20%；期末论文50%。



<!-- page: 18 -->



## 课程任务与评分标准：算法竞赛
五人一组，提交.zip压缩包，包含：
1. 1–2页文档（PDF格式、不要超页），包含两部分：
   a) 小组成员介绍，包括姓名、学号、分工和小组自评分（要求组内平均分为90，且最高分−最低分不小于8分）。
   b) 算法介绍，应包括算法流程、伪代码、参数设置等。
2. 按模板填写的实验结果数据（Excel格式）。
3. 相关代码文件夹。



<!-- page: 19 -->



# 课程任务与评分标准
论文阅读：
单人作业，提交.zip压缩包，包含：
1. 论文阅读笔记（Markdown格式，图文并茂，2500字以内），包含摘要、研究背景与研究动机、方法、实验结果
2. 论文阅读笔记（PDF格式）
3. 相关源文件如图片的文件夹
部分同学会被选中上台报告



<!-- page: 20 -->



# 课程任务与评分标准
期末论文：
单人作业，提交.zip压缩包，包含：
1. 按模版撰写的论文（PDF格式）
2. 相关代码的文件夹



<!-- page: 21 -->

参考资料：《进化优化算法：基于仿生和种群的计算机智能方法》，[美]丹·西蒙著，陈曦译，清华大学出版社，Wiley。英文原版：Dan Simon, Evolutionary Optimization Algorithms: Biologically Inspired and Population-Based Approaches to Computer Intelligence, Wiley。原图另附两份课程共享资料访问链接（不复制访问码）。
