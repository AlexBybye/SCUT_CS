---
source_id: algorithm-design-and-analysis-007
course_id: algorithm_design_and_analysis
title: 11-tutorial
original_file: "学科资料/算法设计与分析/PPT-英文版/11-tutorial.pdf"
document_role: note
year: 
locator_type: page
---

# 11-tutorial

<!-- page: 1 -->

![必要图示](../_visuals/ed5b06467d4045ab2f5adf48e1169a0769969e9a528e8ed9d990bd44d7a7d71b.png)

1. 根据 List-Scheduling 算法求解如下负载平衡问题。

**List-Scheduling $(m,n,t_1,\ldots,t_n)$**

```text
For i = 1 to m
    L[i] = 0.
    S[i] ← ∅.
For j = 1 to n
    i ← argmin_k L[k].
    S[i] ← S[i] ∪ {j}.
    L[i] ← L[i] + t_j.
Return S[1], S[2], ..., S[m].
```

图中有 A、B、C、D、E、F、G、H、I、J 共十项任务；横条长度表示各任务时长，三个初始为空的机器（machine 1、machine 2、machine 3），时间轴（time）从 0 向右延伸。图中任务时长未给出数值。



<!-- page: 2 -->

List-Scheduling：分配任务 A 至 machine 1，三个机器的队列（从时间 0 开始依次执行）为：machine 1：A；machine 2：空；machine 3：空。剩余任务：B、C、D、E、F、G、H、I、J。

<!-- page: 3 -->

List-Scheduling：分配 B 至 machine 2。当前队列：machine 1：A；machine 2：B；machine 3：空。剩余任务：C、D、E、F、G、H、I、J。

<!-- page: 4 -->

List-Scheduling：分配 C 至 machine 3。当前队列：machine 1：A；machine 2：B；machine 3：C。剩余任务：D、E、F、G、H、I、J。

<!-- page: 5 -->

List-Scheduling：分配 D 至 machine 2，在 B 之后。当前队列：machine 1：A；machine 2：B → D；machine 3：C。剩余任务：E、F、G、H、I、J。

<!-- page: 6 -->

List-Scheduling：分配 E 至 machine 1，在 A 之后。当前队列：machine 1：A → E；machine 2：B → D；machine 3：C。剩余任务：F、G、H、I、J。

<!-- page: 7 -->

List-Scheduling：分配 F 至 machine 3，在 C 之后。当前队列：machine 1：A → E；machine 2：B → D；machine 3：C → F。剩余任务：G、H、I、J。

<!-- page: 8 -->

List-Scheduling：分配 G 至 machine 2，在 D 之后。当前队列：machine 1：A → E；machine 2：B → D → G；machine 3：C → F。剩余任务：H、I、J。

<!-- page: 9 -->

List-Scheduling：分配 H 至 machine 1，在 E 之后。当前队列：machine 1：A → E → H；machine 2：B → D → G；machine 3：C → F。剩余任务：I、J。

<!-- page: 10 -->

List-Scheduling：分配 I 至 machine 1，在 H 之后。当前队列：machine 1：A → E → H → I；machine 2：B → D → G；machine 3：C → F。剩余任务：J。

<!-- page: 11 -->



List-Scheduling：分配 J 至 machine 3，在 F 之后，十项任务全部分配完成。最终队列：

| 机器 | 从时间 0 起顺序执行 |
|---|---|
| machine 1 | A → E → H → I |
| machine 2 | B → D → G |
| machine 3 | C → F → J |

图示 machine 1 最早完成，machine 3 其次，machine 2 最后完成。



<!-- page: 12 -->



**Optimal schedule（上图）与 List-Scheduling（下图）比较**

| 机器 | Optimal schedule：从 0 顺序执行 | List-Scheduling：从 0 顺序执行 |
|---|---|---|
| machine 1（第一行） | D → E → H → C → B | A → E → H → I |
| machine 2（第二行） | A → G | B → D → G |
| machine 3（第三行） | I → F → J | C → F → J |

同一时间尺度下，上图三行均在相同位置结束；下图完成时间不一致，machine 2 最长。上图的最长完成时间短于下图。



<!-- page: 13 -->



2. 根据 VCOVER-APPROX 算法找出下图的一个顶点覆盖。

无向图 $G=(V,E)$：
- $V=\{a,b,c,d,e,f,g\}$
- $E=\{(a,b),(b,c),(c,d),(c,e),(d,e),(d,f),(d,g),(e,f)\}$

**VCOVER-APPROX 算法**

输入：无向图 $G=(V,E)$

输出：$G$ 的一个顶点覆盖 $C$

1. $C\leftarrow\{\}$
2. while $E\ne\{\}$
3. 设 $e=(u,v)$ 为 $E$ 中的任意边
4. $C\leftarrow C\cup\{u,v\}$
5. 删除 $e$ 和 $E$ 中所有与 $u$ 和 $v$ 相关联的边
6. end while



<!-- page: 14 -->

选择 $(b,c)$ 边，并删去 b、c 所连接的边。当前覆盖集合 $C=\{b,c\}$，删除关联边后剩余待处理的边 $(d,e),(d,f),(d,g),(e,f)$。

<!-- page: 15 -->

选择 $(e,f)$ 边，并删去 e、f 所连接的边。当前覆盖集合 $C=\{b,c,e,f\}$，删除关联边后剩余待处理的边 $(d,g)$。

<!-- page: 16 -->

选择 $(d,g)$ 边。图中选中的三条边为 $(b,c),(e,f),(d,g)$；顶点覆盖集合为 $\{b,c,d,e,f,g\}$。

<!-- page: 17 -->

产生一个覆盖：b, c, d, e, f, g。即 $C=\{b,c,d,e,f,g\}$，图中只有 a 未被选入；原图边为 $(a,b),(b,c),(c,d),(c,e),(d,e),(d,f),(d,g),(e,f)$。

<!-- page: 18 -->

最小覆盖为 b, d, e，即 $C_{\min}=\{b,d,e\}$。图中 a、c、f、g 不在该覆盖中。
