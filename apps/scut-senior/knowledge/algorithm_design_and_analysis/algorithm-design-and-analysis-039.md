---
source_id: algorithm-design-and-analysis-039
course_id: algorithm_design_and_analysis
title: "第八次课板书"
original_file: "学科资料/算法设计与分析/PPT-老师手书版/第八次课板书1.pdf"
document_role: note
year: 
locator_type: page
---

# 第八次课板书

<!-- page: 1 -->



## Greedy Algorithm（贪心算法）
### Activity Selection
$n$ activities require exclusive use of a common resource.
$S=\{a_1,a_2,\ldots,a_n\}$；开始时刻 $s_1,\ldots,s_n$，结束时刻 $f_1,\ldots,f_n$，并且 $f_1\le f_2\le\cdots\le f_n$。
Goal: Select the largest possible set of nonoverlapping activities.

例：
| i | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $s_i$ | 1 | 2 | 4 | 1 | 5 | 8 | 9 | 11 | 13 |
| $f_i$ | 3 | 5 | 7 | 8 | 9 | 10 | 11 | 14 | 16 |
各活动的时间线为上述闭区间端点；图中列出三组不重叠选择：$\{a_1,a_3,a_6,a_8\}$（贪心选中后 $k=1,3,6,8$）、$\{a_1,a_5,a_7,a_9\}$、$\{a_1,a_3,a_7,a_8\}$。

动态规划：
$$S_{ij}=\{a_k\in S:f_i\le s_k<f_k\le s_j\}.$$
图示 $a_i$ 结束后至 $a_j$ 开始前的候选活动 $a_k$；选择后左右空隙分别对应 $S_{ik},S_{kj}$。图中先写 $dp(i,j)=|S_{ij}|$，要求 $dp(0,n+1)$，随后给出最优递推：
$$dp(i,j)=\begin{cases}0&S_{ij}=\varnothing\\\max_{a_k\in S_{ij}}\{dp(i,k)+dp(k,j)+1\}&\text{otherwise.}\end{cases}$$

~~~text
Greedy_Activity_Selector(s,f,n)
    A = {a1}
    k = 1
    for m <- 2 to n
        if s[m] >= f[k]
            A = A union {a_m}
            k = m
    return A
~~~


