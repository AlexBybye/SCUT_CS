---
source_id: intelligent-algorithms-012
course_id: intelligent_algorithms
title: "15. 多样性优化pr"
original_file: "学科资料/智能算法/智能算法PPT与笔记（开源）/15. 多样性优化pr.pdf"
document_role: note
year: 
locator_type: page
---

# 15. 多样性优化pr

<!-- page: 1 -->



# 智能算法及应用
## 15. 多样性优化



<!-- page: 2 -->



# 提纲
1. 研究背景
   - 什么是多样性优化？
   - 为什么要寻求多样性？
2. 典型算法
   - 进化多样性优化
   - 基于维诺邻域的进化多样性优化
   - 基于BSP树的进化多样性优化
3. 典型应用
   - 神经网络集成
   - 旅游行程推荐
   - 游戏阵容生成
4. 总结展望



<!-- page: 3 -->



# 提纲
1. 研究背景（本节重点）
   - 什么是多样性优化？
   - 为什么要寻求多样性？
2. 典型算法
   - 进化多样性优化
   - 基于维诺邻域的进化多样性优化
   - 基于BSP树的进化多样性优化
3. 典型应用
   - 神经网络集成
   - 旅游行程推荐
   - 游戏阵容生成
4. 总结展望



<!-- page: 4 -->



## 优化问题的类别
图中分类：Local、Global、Continuous、Discrete、Expensive、Multi-Task、Multi-Objective、Diversity (Multi-Solution)。
今天我们讨论多样性优化（Diversity Optimization）。



<!-- page: 5 -->



## 什么是多样性优化？
- 传统优化：找到问题的一个优解。
- 多样性优化：找到多个、“和而不同”的优解。
下方三个$f(x)$图示：
1. $K=1$，单峰函数，只有一个最优解。
2. $K=5$，区间[0,1]内约$x=0.1,0.3,0.5,0.7,0.9$有五个等高峰（最高值1）。
3. $K=1$，区间[0,1]内有五个高度不同的峰，只有最高峰是全局最优解。



<!-- page: 6 -->

![必要图示](../_visuals/4e96b381571aef841309e79934c61353b831555cc0b40b7a9624503fba7c942f.png)

## 什么是多样性优化？
- 典型的多样性优化空间（CEC’13）
  - Shubert 2D：$K=18$（9 pairs）
  - Vincent 2D：$K=36$
  - Composite 1：$K=6$
  - Composite 2：$K=8$
图示四种复杂多峰函数的三维地形及底部等高线。



<!-- page: 7 -->



## 为什么要寻求多样性？
1. 更多的解，更多的可能性
   - 在系统发生动态或紧急事件时提供替代方案
   - 方便引入后验的用户偏好：隐藏的目标、约束条件等
2. 一些实际应用本身就需要多样化的解
   - 例如，车辆路由、智能组卷、集成学习中基学习器的生成
3. 帮助深入分析问题
   - 最优解的个数、分布等提供问题分析中的关键信息，例如，有关核物理中的互作用玻色子模型（IBM-2）的分析
- ……



<!-- page: 8 -->



## 为什么要寻求多样性？
多样性，是大自然的答案。
图示各种动植物和自然场景的照片拼贴，作为生物多样性的直观例子。



<!-- page: 9 -->



## 多样性优化与多目标优化的区别
多目标优化 or 多样性优化？
都能够提供多个解给决策者选择，但工作场景高度不同。



<!-- page: 10 -->



## 多样性优化与多目标优化的区别
### 多目标优化
- 多个优化目标
  - 目标显示定义且相互冲突
  - 例如，投资组合优化
图示：横轴Risk、纵轴Profit，PF前沿上的A、B、C三个点分别代表不同风险/利润权衡。One point, one solution。

### 多样性优化
- 单个或多个优化目标
  - 帮助处理隐式目标
  - 例如，旅游行程规划
One objective value(s), multiple solutions。
Maximize visited POI ratings, minimize transit costs, and ... ???（最大化访问景点的评分、最小化交通成本，以及其他未显式定义的目标）。



<!-- page: 11 -->



## 多样性优化与多目标优化的区别
### 多目标优化
- 目标导向的决策
- 决策在目标空间进行
- 例如，投资组合优化
Provide diversity in the objective space
| |Profit|Risk|
|---|---|---|
|Policy 1|$1000|0.1|
|Policy 2|$2000|0.3|
|Policy 3|$3000|0.5|
|…|||
图中圈出Policy 2。
### 多样性优化
- 方案导向的决策
- 决策在解空间进行
- 例如，旅游行程规划



<!-- page: 12 -->



## 多样性优化与多目标优化的区别
### 多目标优化
- 目标导向的决策
- 决策在目标空间进行
- 例如，投资组合优化
Provide diversity in the objective space
| |Profit|Risk|
|---|---|---|
|Policy 1|$1000|0.1|
|Policy 2|$2000|0.3|
|Policy 3|$3000|0.5|
|…|||
图中圈出Policy 2。
### 多样性优化
- 方案导向的决策
- 决策在解空间进行
- 例如，旅游行程规划
If decision is made on the objective space…
| |POI Rating|Transit Cost|
|---|---|---|
|Plan 1|4.5|1.5|
|Plan 2|4.2|1.2|
|Plan 3|4.0|原图遮挡|
|…|||



<!-- page: 13 -->



## 多样性优化与多目标优化的区别
### 多目标优化
- 目标导向的决策
- 决策在目标空间进行
- 例如，投资组合优化
Provide diversity in the objective space
| |Profit|Risk|
|---|---|---|
|Policy 1|$1000|0.1|
|Policy 2|$2000|0.3|
|Policy 3|$3000|0.5|
|…|||
图中圈出Policy 2。
### 多样性优化
- 方案导向的决策
- 决策在解空间进行
- 例如，旅游行程规划
Provide diversity in the decision space
### Solution 1
|Day|Itinerary|
|---|---|
|1|hotel → Yuexiu Park; visiting Yuexiu Park; Yuexiu Park → Sun Yat-sen Memorial Hall; visiting Sun Yat-sen Memorial Hall; Sun Yat-sen Memorial Hall → hotel|
|2|hotel → Baiyun Mountain; visiting Baiyun Mountain; Baiyun Mountain → hotel|
（图片遮挡部分文字，已按可读名称转写，未补时间。）
### Solution 2
|Day|Itinerary|Time|
|---|---|---|
|1|hotel → the Museum of the Nanyue King Mausoleum|10:00-10:10|
|1|visiting the Museum of the Nanyue King Mausoleum|10:10-13:10|
|1|the Museum of the Nanyue King Mausoleum → Shishi Sacred Heart Cathedral|13:10-13:20|
|1|visiting Shishi Sacred Heart Cathedral|13:20-15:20|
|1|Shishi Sacred Heart Cathedral → hotel|15:20-15:30|
|2|hotel → South China Botanical Garden|10:00-10:20|
|2|visiting South China Botanical Garden|10:20-15:20|
|2|South China Botanical Garden → hotel|15:20-15:40|



<!-- page: 14 -->



## 提纲
1. 研究背景：什么是多样性优化？为什么要寻求多样性？
2. 典型算法：进化多样性优化；基于维诺邻域的进化多样性优化；基于BSP树的进化多样性优化。
3. 典型应用：神经网络集成、旅游行程推荐、游戏阵容生成。
4. 总结展望。



<!-- page: 15 -->



## 常用优化方法
- 进化计算（Evolutionary Computation, EC）
  - 进化算法：遗传算法（GA）、进化策略（ES）、遗传编程（GP）、差分进化（DE）、……
  - 群体智能优化：蚁群优化（ACO）、粒子群优化（PSO）、……
遗传算法简单流程：开始→种群初始化→计算适应值→满足终止条件？是：得出最佳个体→结束；否：父代选择→交叉操作→变异操作→返回计算适应值。



<!-- page: 16 -->



## 进化多样性优化
- 小生境进化计算（Niching Evolutionary Computation, NEC）
  - 在种群内形成小生境，使得：相同小生境内的个体相似度较高，不同小生境内的个体距离较远。
  - 鼓励与维持多样性。
- ‘Niching’指在种群中形成小生境的过程。
小生境（Niche）：来自于生物学的概念，是指特定环境下的一种生存环境。生物在其进化过程中，一般总是与自己相同的物种生活在一起，共同繁衍后代。图示三组不同颜色的点簇，各簇内部距离短。



<!-- page: 17 -->



## 进化多样性优化
代表性小生境进化计算方法：
- Crowding、Fitness Sharing：限制选择压力（selection pressure）。
- Speciation、Neighborhood Strategies：限制基因漂移（genetic drift）。



<!-- page: 18 -->



## 进化多样性优化：Crowding
Evaluating the children population → Replacement process：
判断 $d(\text{Father 1, Child 1})+d(\text{Father 2, Child 2})\le d(\text{Father 1, Child 2})+d(\text{Father 2, Child 1})$。
- No：如果 $f_{\text{Child 2}}>f_{\text{Father 1}}$，选择Child 2，否则Father 1；如果 $f_{\text{Child 1}}>f_{\text{Father 2}}$，选择Child 1，否则Father 2。
- Yes：如果 $f_{\text{Child 1}}>f_{\text{Father 1}}$，选择Child 1，否则Father 1；如果 $f_{\text{Child 2}}>f_{\text{Father 2}}$，选择Child 2，否则Father 2。



<!-- page: 19 -->



## 进化多样性优化：Fitness Sharing
1. The sharing function can be defined as
$$sh(d_{ij})=\begin{cases}1-\left(\frac{d_{ij}}{\sigma_{\mathrm{share}}}\right)^\alpha,&d_{ij}<\sigma_{\mathrm{share}},\\0,&\text{otherwise}.\end{cases}$$
where $d_{ij}$ is the distance between individuals $i$ and $j$. $\sigma_{\mathrm{share}}$: sharing radius.
2. The shared fitness of individual $i$ can be defined as
$$f_{\mathrm{share}}(i)=\frac{(f_{\mathrm{raw}}(i))^\beta}{\sum_{j=1}^{\mu}sh(d_{ij})},$$
where $\mu$ is the population size. $\beta$: scaling factor.



<!-- page: 20 -->



## 进化多样性优化：Speciation
input: L_sorted - a list of all individuals sorted in decreasing fitness values
output: S - a list of all dominating individuals identified as species seeds
```text
begin
    S = ∅;
    while not reaching the end of L_sorted do
        Get best unprocessed p ∈ L_sorted;
        found ← FALSE;
        for all s ∈ S do
            if d(s,p) ≤ r_s then
                found ← TRUE;
                break;
            end
        end
        if not found then
            let S ← S ∪ {p}
        end
    end
end
```
图示：Original beetle population → River arises, effectively splitting the population → After many generations, each population evolves genetic differences.



<!-- page: 21 -->

![必要图示](../_visuals/459dfcdd978f48bb1879c841d84854390ee368ec7e80bb29cdf2eb7406484704.png)

## 进化多样性优化：Neighborhood Strategies
Find K nearest neighbors。图中的个体A、B各向其K个最近邻居连边；下方示例为节点1至16的有向邻域图。



<!-- page: 22 -->



## 基于维诺邻域的进化多样性优化
一种自适应、无参的邻域策略：
- 通过构建维诺图，形成种群的邻域信息。
- 基于维诺邻域定义个体角色并设计多样性进化算子。
优势：自适应地形成种群邻域信息、自适应地识别个体状态信息、自适应地调节个体搜索方向，减少算法对先验参数设置的依赖。
图中A、B的维诺邻居示意详见后面的算法对比图。
Y.-H. Zhang（学生）, Y.-J. Gong, et al., “Parameter-Free Voronoi Neighborhood for Evolutionary Multimodal Optimization”, IEEE Transactions on Evolutionary Computation, 2020.



<!-- page: 23 -->

![必要图示](../_visuals/a8b32c01ef4e1941645ea29d4a5b70382b212dd3b9232af037706a1bfdf305fe.png)

## 基于维诺邻域的进化多样性优化
- 维诺图：一种空间分割技术。
- 维诺邻域：在维诺图上定义的个体邻接关系。
图示左侧分割区域及右侧个体x_a、x_b、…、x_j的邻接关系。



<!-- page: 24 -->

![必要图示](../_visuals/c8b002dadfa2078b45ad1d70e2f99da34056f64884a5a6e7d5b0a20127cf4c54.png)

## 基于维诺邻域的进化多样性优化
与现有邻域算法的对比：Nearest neighbors（最近邻域）；Index-based neighbors（基于索引邻域）；Voronoi neighbors（维诺邻域）；Fuzzy neighbors（模糊邻域）。图展示同一组二维个体在各邻域策略下不同连边。



<!-- page: 25 -->



## 基于维诺邻域的进化多样性优化
与现有邻域算法的对比。
|Type|PF|DIE|SIE|Symmetric|
|---|---|---|---|---|
|Index-based neighborhood|No①|No|No|Yes|
|Nearest neighborhood|No②|Yes|No|No|
|Fuzzy neighborhood|No③|Yes|No|No|
|Voronoi neighborhood|Yes|Yes|Yes|Yes|
PF: Parameter-free. DIE: Distance information embedded. SIE: Structure information embedded. ① Communication topology. ② Neighborhood size. ③ Probabilistic model.
下方图：Voronoi neighbors 与 Fuzzy neighbors（重复上一页对应示意）。



<!-- page: 26 -->



## 基于维诺邻域的进化多样性优化
基于维诺邻域识别个体进化状态，由此定义三类“角色”：
Type I: “Dominator” → 基于高斯扰动进行局部搜索
$$u_{i,j}=x_{i,j}+N(0,\sigma).$$
Type II: “Challenger” → 基于DE/current-to-nbest进行有向搜索
$$u_{i,j}=x_{i,j}+F\cdot(x_{nbest,j}-x_{i,j}).$$
Type III: “Explorer” → 基于DE/rand进行多样性探索
$$u_{i,j}=x_{r_1,j}+F\cdot(x_{r_2,j}-x_{r_3,j}).$$



<!-- page: 27 -->

![必要图示](../_visuals/f50d8139f5bc71b1a3356aaa684bdab3ae5d86462440d1c2596a12b961248581.png)

## 基于维诺邻域的进化多样性优化
基于维诺邻域识别个体进化状态，由此定义三类“角色”：
Type I: “Dominator” → 基于高斯扰动进行局部搜索
$$u_{i,j}=x_{i,j}+N(0,\sigma).$$
图示x_a为峰顶，邻域其他x_b…x_g箭头指向x_a，中心小圆为局部区域。



<!-- page: 28 -->

![必要图示](../_visuals/b40e23accf763967ec2cb2360247c6d742eebbf728cfcebe32cec2d15fb56c68.png)

## 基于维诺邻域的进化多样性优化
基于维诺邻域识别个体进化状态，由此定义三类“角色”：
Type II: “Challenger” → 基于DE/current-to-nbest进行有向搜索
$$u_{i,j}=x_{i,j}+F\cdot(x_{nbest,j}-x_{i,j}).$$
图示x_a在坡面，朝较优邻居x_b、x_c搜索，夹角为θ；其余邻居的箭头指向x_a。
$$\theta=\frac{\sum_{x_i,x_j\in V}\angle x_i x_a x_j}{(m-1)m/2},\quad
\angle x_i x_a x_j=\arccos\left(\frac{(x_i-x_a)(x_j-x_a)^T}{\|x_i-x_a\|\|x_j-x_a\|}\right).$$



<!-- page: 29 -->

![必要图示](../_visuals/e48a5b6e7cac52e0b33897b24ea8ae9de92354a61a25cfe3a6d32f2e4dee7335.png)

## 基于维诺邻域的进化多样性优化
基于维诺邻域识别个体进化状态，由此定义三类“角色”：
Type III: “Explorer” → 基于DE/rand进行多样性探索
$$u_{i,j}=x_{r_1,j}+F\cdot(x_{r_2,j}-x_{r_3,j}).$$
图示x_a位于两峰间，朝峰顶x_e、x_b形成两个搜索方向，邻域夹角θ。
$$\theta=\frac{\sum_{x_i,x_j\in V}\angle x_i x_a x_j}{(m-1)m/2},\quad
\angle x_i x_a x_j=\arccos\left(\frac{(x_i-x_a)(x_j-x_a)^T}{\|x_i-x_a\|\|x_j-x_a\|}\right).$$



<!-- page: 30 -->

![必要图示](../_visuals/d2a7addd1574384d313fbf342a2f64cc0bb7fc4fde693343cccb9638a2ba9310.png)

## 基于维诺邻域的进化多样性优化
实验效果：The 20th generation. The dominators, challengers, and explorers are represented by stars, circles, and triangles, respectively. 图为多峰适应度地形（三维）与对应等高线图，红色星、蓝色圆、品红三角表示三类个体，横纵坐标0至1。



<!-- page: 31 -->



## 基于维诺邻域的进化多样性优化
实验效果：
- 测试集：CEC13 niching test suite
- 提出的算法：VNCDE
- 对比算法：15 in total；5 using index-based neighborhoods；5 using nearest neighborhoods；5 using fuzzy neighborhoods。
Table: Rankings of the Algorithms by the Friedman’s Test
|Algorithm|Ranking|Algorithm|Ranking|
|---|---|---|---|
|VNCDE|3.15|PNPCDE|8|
|Fast-NCDE|4.475|LIPS|8.1|
|Fast-LIPS|5.1|LoISDE|9.525|
|dADE/nrand/1|6.225|NSDE|11.1|
|DE/nrand/1|7.75|r3pso-lhc|11.3|
|DE/inrand/1|7.775|r2pso-lhc|11.75|
|LoICDE|7.925|r3pso|12.525|
|NCDE|8|r2pso|13.3|



<!-- page: 32 -->

![必要图示](../_visuals/c6ef4880a166e73e23321ec74d57884b59cf7f2b0b848053c14fb3a35e86d9db.png)

## 基于BSP树的概率小生境方法
一种平衡全局探索与局部开发的新框架。
- 采用空间分割二叉树（BSP）结构化地存储问题空间的访问信息。
- 在BSP结构化信息的基础上，提出概率小生境框架（PNF）。
优势：自适应地调节用于探索和开发的计算资源；节约不必要的搜索开销，提高算法效率；通用的框架。
图中根节点(1,2)→左(1,1)、右(1,2)；左节点→(1,1)、(2,1)，节点填充颜色对应具体空间分割区域。
T. Huang（学生）, Y.-J. Gong, et al., “A Probabilistic Niching Evolutionary Computation Framework Based on Binary Space Partitioning”, IEEE Transactions on Cybernetics, 2020.



<!-- page: 33 -->

![必要图示](../_visuals/7ef9a7537de0da65f112b7b2f0e4fa9f2f177f6ec7cd736a04d92d98d52b8c4c.png)

## 基于BSP树的概率小生境方法
二元空间分割（Binary Space Partition, BSP）
- 一种通过使用超平面作为分割来将空间递归地二分的方法。
- 这种划分过程产生了一个树形数据结构的表示形式，称为BSP树（Binary Space Partitioning Tree）。
图示：1. 根区域A；2. A→B、C；3. B→D、E；4. D→F、G，空间形状划分与树同步变化。



<!-- page: 34 -->



## 基于BSP树的概率小生境方法
提出的增强型二元空间分割（E-BSP）用于在进化计算（EC）中存档历史信息。
每个节点包含四个属性：
1. 子空间区域信息
2. 访问次数
3. 最佳位置（解）
4. 最佳适应值
叶节点记录最基本子空间的数据。
内部节点汇总其子节点的空间信息，此外还包含一个指示分割信息的属性。
图示树：根x1→左x1、右x2；左x1→叶x1、x3；右x2→叶x2、x5。



<!-- page: 35 -->



## 基于BSP树的概率小生境方法
### 构建过程
每次生成新个体时，检查树中对应的子空间：
1. 如果是未充分探索的子空间，则将该子空间分为两部分，并插入包含所需信息的对应叶节点。
2. 如果是已充分探索的子空间，则根据该个体的信息更新叶节点。
### 最大分辨率
每个轴最多分为 $k$ 个分区，因此最多有 $k^D$ 个子空间。



<!-- page: 36 -->



## 基于BSP树的概率小生境方法
一个例子：二维矩形搜索空间中首先产生点x₁（靠近左上区域）。BSP树只有一个根节点/叶节点x₁；尚未划分空间。



<!-- page: 37 -->



## 基于BSP树的概率小生境方法
一个例子：新增点x₂，位于x₁的右下方；空间尚未划分，BSP树仍显示单个根节点x₁。



<!-- page: 38 -->



## 基于BSP树的概率小生境方法
一个例子：x₁与x₂的水平距离为d₁，竖直距离为d₂，图示d₁<d₂；BSP树仍只有x₁节点，据距离最大轴准备划分。



<!-- page: 39 -->



## 基于BSP树的概率小生境方法
一个例子：因d₁<d₂，沿水平方向作分割线，把初始空间分为上下两个子空间，上方包含x₁，下方包含x₂。BSP树根节点x₁，左叶x₁，右叶x₂。



<!-- page: 40 -->



## 基于BSP树的概率小生境方法
一个例子：在x₁所属的上方子空间中新生成点x₃，位置在x₁右上侧。现有水平分割线仍把x₂留在下方；树目前仍为根x₁及两个叶x₁、x₂。



<!-- page: 41 -->



## 基于BSP树的概率小生境方法
一个例子：对上方子空间继续竖直切分，得到上左x₁、上右x₃、下方x₂三个子空间；树为根x₁，其左子节点x₁再分为叶x₁和x₃，右子节点仍为叶x₂。



<!-- page: 42 -->



## 基于BSP树的概率小生境方法
基于E-BSP树的探索/利用问题空间：概率采样（Probabilistic Sampling, PS）框架。Complete Tree?（是否完整树）→ no：Exploring unvisited subspaces（探索未访问子空间）；yes：Biased exploitation（有偏利用）。两个分支汇合后进行E-BSP Update（更新E-BSP树）。



<!-- page: 43 -->



## 基于BSP树的概率小生境方法
基于E-BSP树的探索/利用问题空间：概率采样（Probabilistic Sampling, PS）框架。Complete Tree? → no：Exploring unvisited subspaces（红框强调探索未访问子空间）；yes：Biased exploitation（有偏利用）。最后进行E-BSP Update。



<!-- page: 44 -->



## 基于BSP树的概率小生境方法
一个例子：已有三块子空间，上左含x₁、上右含x₃、下方含x₂；树根x₁，左子树为x₁及其叶x₁、x₃，右叶x₂被红圈标出，表示当前待进一步探索的子空间。



<!-- page: 45 -->



## 基于BSP树的概率小生境方法
一个例子：在下方含x₂的子空间新生成x₄，位于x₂左下侧；BSP树形结构不变，右叶x₂仍为红圈。



<!-- page: 46 -->



## 基于BSP树的概率小生境方法
一个例子：在下方子空间的x₂与x₄之间，用红色水平虚线标示候选分割线；原有上方分区不变，树的右叶x₂仍红圈标出。



<!-- page: 47 -->



## 基于BSP树的概率小生境方法
一个例子：候选分割线不再显示，x₂和x₄仍同处下方；树中右叶x₂被红圈标示，绿色箭头x₄指向该节点，表示x₄的信息归入x₂所在叶。



<!-- page: 48 -->



## 基于BSP树的概率小生境方法
一个例子：在下方含x₂的子空间新生成x₄，位于x₂左下侧；BSP树形结构不变，右叶x₂仍为红圈。



<!-- page: 49 -->



## 基于BSP树的概率小生境方法
一个例子：在下方子空间的右侧新生成x₅。此时上左x₁、上右x₃，下区有x₂、x₄、x₅；树仍为x₁根节点、左节点x₁及其叶x₁/x₃、右叶x₂（红圈）。



<!-- page: 50 -->



## 基于BSP树的概率小生境方法
一个例子：下区被竖直分割为下左（x₂、x₄）与下右（x₅），与上方既有边界构成四块子空间。树根x₁，左子节点x₁有叶x₁和x₃，右子节点x₂有叶x₂和x₅；全部节点为绿色。



<!-- page: 51 -->



## 基于BSP树的概率小生境方法
基于E-BSP树的探索/利用问题空间：概率采样（Probabilistic Sampling, PS）框架。Complete Tree? → no：Exploring unvisited subspaces；yes：Biased exploitation（本页红框强调有偏利用）；PNF。两个分支汇合至E-BSP Update。
$$P_i=\frac{(f_i-f_{\min})/(N_i-N_{\min}+1)}{\sum_{j=1}^{L}((f_j-f_{\min})/(N_j-N_{\min}+1))}.$$



<!-- page: 52 -->



## 基于BSP树的概率小生境方法
基于E-BSP树的探索/利用问题空间：概率采样（Probabilistic Sampling, PS）框架。
完整树：根x₁；左子x₁、右子x₂；x₁的叶节点x₁、x₃；x₂的叶节点x₂、x₅。
|参数|x₁|x₃|x₂|x₅|
|---|---:|---:|---:|---:|
|f_i|0.1|0.6|0.5|0.9|
|N_i|2|2|1|1|
|P_i|0|0.17|0.28|0.55|
其中x₅列被黄色高亮，采样概率最高。



<!-- page: 53 -->

![page-053.jpg](../_visuals/38e878f14439f64af8e7a76a72504a8c80436f40483638aec0f4328b38159546.jpg)

## 基于BSP树的概率小生境方法：实验效果
Vincent 2D, K=36。Spatial Visiting Information Recorded in the E-BSP Tree（E-BSP树记录空间访问情况）。
Logarithmic visit times at 600, 10k, 20k, and 200k FEs（600、1万、2万、20万次函数评价时的对数访问次数）。四幅热图按左上、右上、左下、右下顺序展示；从初期稀疏访问逐渐形成多处高频访问峰及横纵向密集条带。



<!-- page: 54 -->



## 基于维诺邻域的进化多样性优化
实验效果：
- 测试集：CEC13 niching test suite
- 提出的算法：PNF-DE、PNF-PSO
- 对比算法：10 DE、3 PSO
Table: The Wilcoxon's Rank-Sum Test Results

|比较|Comparison algorithms|1.00E-01|1.00E-02|1.00E-03|1.00E-04|1.00E-05|
|---|---|---|---|---|---|---|
|PNF-DE vs.|CDE|12/8/0|15/5/0|14/6/0|15/5/0|15/5/0|
|PNF-DE vs.|SDE|15/5/0|14/6/0|12/8/0|11/9/0|11/9/0|
|PNF-DE vs.|LIPS|13/6/1|11/8/1|10/10/0|10/9/1|10/9/1|
|PNF-DE vs.|FERPS|13/7/0|11/8/1|9/10/1|9/10/1|9/10/1|
|PNF-DE vs.|DE_nrand_1|14/6/0|13/6/1|12/7/1|12/7/1|12/7/1|
|PNF-DE vs.|DE_inrand_1|14/6/0|13/6/1|12/7/1|13/6/1|13/6/1|
|PNF-DE vs.|NCDE|12/6/2|12/7/1|11/7/2|12/6/2|12/6/2|
|PNF-DE vs.|NSDE|14/5/1|14/6/0|12/8/0|12/8/0|12/8/0|
|PNF-DE vs.|dADE|10/8/2|9/8/3|8/10/2|8/10/2|9/10/1|
|PNF-DE vs.|EMO-MMO|14/5/1|13/6/1|11/8/1|11/8/1|11/8/1|
|PNF-PSO vs.|R2PSO_LHC|12/8/0|10/9/1|9/10/1|9/9/2|8/11/1|
|PNF-PSO vs.|R3PSO_LHC|11/9/0|7/11/2|7/11/2|7/11/2|6/13/1|
|PNF-PSO vs.|HTS|10/7/3|5/12/3|6/12/2|8/9/3|9/8/3|



<!-- page: 55 -->



## 提纲
1. 研究背景：什么是多样性优化？为什么要求多样性？
2. 典型算法：进化多样性优化；基于维诺邻域的进化多样性优化；基于BSP树的进化多样性优化。
3. 典型应用（当前章节）：神经网络集成、旅游行程推荐、游戏阵容生成。
4. 总结展望。



<!-- page: 56 -->



## 多样性优化在神经网络集成中的应用
集成学习（Ensemble Learning）：“三个臭皮匠，顶个诸葛亮”。Input同时进入Base Learner 1、Base Learner 2、…、Base Learner T（多个基学习器），各基学习器结果汇聚到Combiner（组合器），再产生Output。基学习器的多样性至关重要！



<!-- page: 57 -->

![page-057.jpg](../_visuals/00f6296fe427e401f199b609edbc2d97b5690de287bd4f84a86b980acedd6b04.jpg)

## 多样性优化在神经网络集成中的应用
在神经网络集成（NNE）中，每个基学习器是一个神经网络。神经网络的训练本身是一个优化问题。
一个简单的示例：输入经权重w₁、常数1.0经权重w₂，进入加和及激活单元；解地形（solution landscape）横轴w₁、w₂，纵轴为error (inverted)，出现两个局部峰。



<!-- page: 58 -->



## 多样性优化在神经网络集成中的应用
将多样性优化用于训练NNE的基学习器。
|研究动机|方法优势|
|---|---|
|The independent training cannot guarantee the diversity of NNs（独立训练不能保证神经网络多样性）|Explicitly maintain the diversity of multiple NNs（显式维持多个神经网络的多样性）|
|Commonly a relatively large number of NNs are trained (could be redundant and inefficient)（通常训练相对较多网络，可能冗余而低效）|Adapt the number of NNs according to the data（依据数据调整神经网络数量）|
|Traditional methods need to repeat the optimization algorithm for training each NN（传统方法必须重复优化算法来训练每个网络）|Optimize all components of the NNE in a single execution（一次执行优化NNE的所有组件）|

参考文献：
Y.-J. Gong, et al., “Learning Multimodal Parameters: A Bare-Bones Niching Differential Evolution Approach,” IEEE Transactions on Neural Network and Learning Systems, 2018.
T. Huang（学生）, D.-T. Duan, Y.-J. Gong, et al., “Concurrent Optimization of Multiple Base Learners in Neural Network Ensembles: An Adaptive Niching Differential Evolution Approach,” Neurocomputing, 2020.



<!-- page: 59 -->



## 多样性优化在神经网络集成中的应用
将多样性优化用于训练NNE的基学习器。
神经网络图：输入层 $x_1,x_2,+1$ → 隐藏层 $h_1,h_2,+1$ → 输出层 $y_1,y_2$。两层全连接，权重 $\omega^l_{j,i}$，偏置 $b_i^l$，参数编码：

|层|$\omega$|$b$|
|---|---|---|
|$l=1$|$\omega^1_{1,1},\omega^1_{2,1},\omega^1_{1,2},\omega^1_{2,2}$|$b^1_1,b^1_2$|
|$l=2$|$\omega^2_{1,1},\omega^2_{2,1},\omega^2_{1,2},\omega^2_{2,2}$|$b^2_1,b^2_2$|

流程：Begin → Population Initialization（种群初始化）→ Niching (Population Partition)（小生境/种群划分）→ 多个并行Niche Evolution（小生境进化）→ Stopping Criterion?（停止条件）→ yes: End；no: 返回Niching。



<!-- page: 60 -->



# 多样性优化在神经网络集成中的应用
实验结果：
- 数据库：UCI machine learning repository
- 测试手段：Tenfold cross-validation

|Datasets|BP-NN|BP-NNE|BNDE-NNE|
|---|---|---|---|
|Iris|90.67 (±10.52)|95.33 (±5.49)|96.67 (±4.71)|
|Wine|95.00 (±6.11)|98.33 (±2.68)|98.89 (±2.34)|
|Seeds|95.71 (±4.17)|96.67 (±3.21)|96.19 (±3.76)|
|Heart|80.37 (±7.42)|82.59 (±6.54)|85.19 (±7.20)|
|Parkinsons|81.50 (±9.14)|82.00 (±6.32)|86.50 (±5.80)|
|Fertility|91.00 (±7.38)|81.00 (±12.87)|85.00 (±8.50)|
|Climate|91.11 (±4.35)|90.74 (±4.00)|94.63 (±2.95)|
|Diabetes|75.97 (±3.01)|74.29 (±4.69)|80.39 (±4.76)|
|Balance|90.32 (±3.70)|92.86 (±3.98)|88.25 (±4.97)|
|Ionosphere|74.44 (±7.27)|88.06 (±6.01)|92.22 (±4.86)|
|Wisconsin|85.65 (±14.47)|93.62 (±11.19)|96.38 (±2.67)|
|Segmentation|79.39 (±3.97)|83.55 (±2.30)|81.52 (±5.70)|



<!-- page: 61 -->

![必要图示](../_visuals/354310063293aa27b09f2e31cbfb636eeae24c4d5a1728f44fc2116b9bc07d8b.png)

## 多样性优化在神经网络集成中的应用：实验结果
Average number of NNs produced by the algorithm (the horizontal axis indicates the different data sets). 横轴 Test Problems（1–12）；纵轴 Average Number of Networks（0–35）。
一些有趣的发现：1. Show the limitation of fixing the number of base learners for all data sets: incur redundant base learners, destroy the balance of different learners.



<!-- page: 62 -->



## 多样性优化在神经网络集成中的应用：实验结果
Average number of NNs produced by the algorithm (the horizontal axis indicates the different data sets). 同一柱状实验结果见上一页。
一些有趣的发现：2. Show a new direction of using diversity optimization to assist the machine learning paradigms: as a preprocessing step to reveal hidden properties of data sets, so as to guide the design or control of the machine learning algorithms.



<!-- page: 63 -->



## 多样性优化在旅游行程规划中的应用
行程规划（Itinerary Planning）。
- T. Huang（学生）, Y.-J. Gong, et al., “Automatic Planning of Multiple Itineraries: A Niching Genetic Evolution Approach”, IEEE Intelligent Transportation Systems Transactions, 2020.
- T. Huang（学生）, Y.-J. Gong, et al., “A Niching Memetic Algorithm for Multi-Solution Traveling Salesman Problem”, IEEE Transactions on Evolutionary Computation, 2020.



<!-- page: 64 -->



## 多样性优化在旅游行程规划中的应用
多样性旅游行程推荐。输入：
- POI information: visit duration, rating score, category。
- Maps: transit time。
- User input: hotel, daily traveling time, departure time, return time。
以上输入进入 Optimization algorithm，Output solutions：multiple itineraries。
优势：自动化、个性化、多样化。
目标函数：
$$\max Q_{\mathrm{transit}}(S)=-\frac1D\times\sum_{d=1}^D Ttransit(s^d)$$
$$\max Q_{\mathrm{rating}}(S)=\frac1{|visit(S)|}\times\sum_{poi\in visit(S)}score'(poi)$$
$$\max Q_{\mathrm{diversity}}(S)=\frac1{|visit(S)|-1}\times\sum_{c\in C}\left((1-\frac{P_c}{N})\times p_c-\varepsilon_c\right).$$
图示两条不同颜色路线，从同一位置出发，分别到访 A、B、C。



<!-- page: 65 -->



## 多样性优化在旅游行程规划中的应用
多样性旅游行程推荐。
|Solution No.|Day|Itinerary|Time|
|---|---|---|---|
|1|1|hotel → Yuexiu Park|10:00–10:30|
|1|1|visiting Yuexiu Park|10:30–11:30|
|1|1|Yuexiu Park → Sun Yat-sen Memorial Hall|11:30–11:45|
|1|1|visiting Sun Yat-sen Memorial Hall|11:45–15:15|
|1|1|Sun Yat-sen Memorial Hall → hotel|15:15–15:30|
|1|2|hotel → Baiyun Mountain|10:00–10:15|
|1|2|visiting Baiyun Mountain|10:15–15:45|
|1|2|Baiyun Mountain → hotel|15:45–16:00|
|2|1|hotel → the Museum of the Nanyue King Mausoleum|10:00–10:10|
|2|1|visiting the Museum of the Nanyue King Mausoleum|10:10–13:10|
|2|1|the Museum of the Nanyue King Mausoleum → Shishi Sacred Heart Cathedral|13:10–13:20|
|2|1|visiting Shishi Sacred Heart Cathedral|13:20–15:20|
|2|1|Shishi Sacred Heart Cathedral → hotel|15:20–15:30|
|2|2|hotel → South China Botanical Garden|10:00–10:20|
|2|2|visiting South China Botanical Garden|10:20–15:20|
|2|2|South China Botanical Garden → hotel|15:20–15:40|



<!-- page: 66 -->

![必要图示](../_visuals/785f53636cd893e3bfdc922e961b8b9a765a5894e26224da246ef8ad1bd2fa2a.png)

![必要图示](../_visuals/a52192626c2ce1a5985478215a0fec38c5581cb22d5c5a70b0179e093ec1f622.png)

![必要图示](../_visuals/a338d1e93233b5d52085a19397c46adf8da1d31bcf47f7879de0044b6c1aa40a.png)

## 多样性优化在旅游行程规划中的应用：实验效果
Footprints of 3-day itineraries in Guangzhou：5种广州三天行程轨迹；Frequency graph of POI scores：横轴score、纵轴count，图例1st solution、2nd solution、3rd solution、4th solution、5th solution、data set；Diversity of POI categories：五组方案(a)–(e)类别构成与原类别比例，图(f)为%c1～%c8及%C1～%C8图例。



<!-- page: 67 -->



## 多样性优化在旅游行程规划中的应用：实验效果
Table: The Wilcoxon's Rank-Sum Test Results Between NGA-MIP and the Others
|Problem size|TS|VNS|Two-stage|TripPlanner|
|---|---|---|---|---|
|50|5/0/4|5/0/4|6/1/2|6/2/1|
|100|5/0/4|5/0/4|7/2/0|7/2/0|
|200|5/0/4|5/0/4|6/0/3|6/1/2|
|300|7/2/0|9/0/0|9/0/0|9/0/0|
|400|7/2/0|9/0/0|9/0/0|9/0/0|
|500|7/2/0|9/0/0|9/0/0|9/0/0|
|Overall|38/4/12|42/0/12|46/3/5|46/5/3|



<!-- page: 68 -->



## 多样性优化在游戏阵容生成中的应用
游戏阵容生成。阵容搭配——策略/回合制/卡牌类游戏的关键问题。
Y.-J. Gong, et al., “Automated Team Assembly in Mobile Games: A Data-Driven Evolutionary Approach using a Deep Learning Surrogate,” IEEE Transactions on Games, 2023.



<!-- page: 69 -->

![必要图示](../_visuals/b5209626ac5d29e75aa6833eeea50c8ba4ade23ab58d8b1b93669069861c7ec1.png)

![必要图示](../_visuals/65c19061e9af7bb61ca0e94a48bcd112e3ee6a9413bbd581f14736433c2c036e.png)

## 多样性优化在游戏阵容生成中的应用
基于深度神经网络进行阵容强度预测。
输入包含 Army type、Heroes、Inherent Skills、Appended Skills；Hero's fitting level to the army type；Attributes：force、charm、politics、speed、command、brains。
Feature Embedding Layer：Ambient features（hero1–3、skill1–6），Embedding Network 1（heroes），Embedding Network 2（skills）；Embedded features 分组（hero1、skill1、skill2；hero2、skill3、skill4；hero3、skill5、skill6）。
Sequential Relation Layer：每组经过 LSTM 得到 combinatorial feature vector1/2/3。
Compact Representation：army type、combinatorial feature vector1、attributes1、combinatorial feature vector2、attributes2、combinatorial feature vector3、attributes3，输入 Regression Layer 的 Fully-Connected Network，输出 Predicted fitness。
$$f(X)=\mathbb E_{Y\in C_v,\theta\sim p(\cdot)}[g(X\mid Y,\theta)]=\frac1{|C_v|}\sum_{Y\in C_v}\left(\int_{\Omega}p(\theta)\cdot g(X\mid Y,\theta)d\theta\right).$$



<!-- page: 70 -->

![必要图示](../_visuals/90b374ffaca008b3d20b8e4014740b07ee95ad80db65dd3ecfac861f5c5b26ea.png)

## 多样性优化在游戏阵容生成中的应用
基于进化多样性优化进行游戏阵容自动生成。示例：P1（h58,h12,h10；s11,s55,s2,s88,s7,s67），P2（h11,h9,h23；s2,s47,s90,s7,s55,s5）。Random point 位于第二技能之后，Target section 为技能位置；交换目标段后解决重复项，Mapping：s55↔s7↔s88，s2↔s90。生成 O1（h58,h12,h10；s11,s88,s90,s7,s55,s5）、O2（h11,h9,h23；s90,s47,s2,s88,s7,s67）。



<!-- page: 71 -->

![必要图示](../_visuals/d69b99245b4219971f0c139f6fc85e53b3b48b18b39d2586b780b88a9b3bbab8.png)

![必要图示](../_visuals/93fc3c3cf8e6147636862fc083675c85b95fde70ad45684f341e0807ad2ecac1.png)

## 多样性优化在游戏阵容生成中的应用：实验效果
对比1：vs同行算法产生的阵容。DS1、DS2、DS3 三组散点图，横轴 win rate，纵轴 team retention ratio；图例 GA-Tencent、DDEA-SE-extend、DDEA-DLS(offline)、DDEA-DLS(online)。
对比2：vs人类TOP阵容。Histogram of baseline teams 与 Histogram of teams produced by DDEA-DLS；横轴 win rate，纵轴 number of teams。



<!-- page: 72 -->



## 总结与展望
现存挑战：
- “维数灾难”
- 全局探索与局部开发的平衡性问题
- 参数敏感性问题
未来发展方向：
- 更先进的算法
- 更广泛的应用


