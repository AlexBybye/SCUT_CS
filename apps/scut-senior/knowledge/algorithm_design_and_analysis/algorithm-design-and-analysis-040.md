---
source_id: algorithm-design-and-analysis-040
course_id: algorithm_design_and_analysis
title: "第八次课板书"
original_file: "学科资料/算法设计与分析/PPT-老师手书版/第八次课板书2.pdf"
document_role: note
year: 
locator_type: page
---

# 第八次课板书

<!-- page: 1 -->



## Knapsack Problem（背包问题）
2025年4月25日 星期五 14:03
Bag: 10 kg；三件物品：
| i | 1 | 2 | 3 |
|---|---:|---:|---:|
| $w_i$（kg） | 3 | 4 | 5 |
| $v_i$ | 5 | 7 | 8 |

### 0-1 knapsack
Brute Force: $n$ items, $2^n$ 种选择，$\Theta(2^n)$。
$W=(w_i), V=(v_i), i=1,\ldots,n$；$x_i\in\{0,1\}$，$C$：capacity of the bag。
$$\arg\max\sum_i x_iv_i,\quad\text{s.t. }\sum_i x_iw_i\le C.$$
$dp(i,w)$ 中 $w$ 为 residual capacity。
$$dp(i,w)=\max\{dp(i-1,w),dp(i-1,w-w_i)+v_i\},\quad dp(0,w)=0,\quad dp(i,0)=0.$$
示例 $C=10$，表内连线表示由上一行同容量状态或减少当前物品重量的状态转移：
| i / w | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 5 | 5 | 5 | 5 | 5 | 5 | 5 | 5 |
| 2 | 0 | 0 | 0 | 5 | 7 | 7 | 7 | 12 | 12 | 12 | 12 |
| 3 | 0 | 0 | 0 | 5 | 7 | 8 | 8 | 12 | 13 | 15 | 15 |
表规模为 $(n+1)(C+1)$。

### Memory Optimization
~~~text
dp[0..C] = 0
for i <- 1 to n
    for w <- C to w_i
        dp[w] = max{dp[w], dp[w-w_i] + v_i}
~~~
一维数组下标 0 至 C，从右向左更新。
等价写法：$dp(i,w)=\max\{dp(i-1,w-k_iw_i)+k_iv_i\}$，$k_i\in\{0,1\}$。

### Complete Knapsack Problem（完全背包）
$$dp(i,w)=\max\{dp(i-1,w-k_iw_i)+k_iv_i\},\quad 0\le k_i\le w/w_i.$$

### Multi-Knapsack Problem（多重背包）
第 $i$ 类物品最多 $M_i$ 件。
$$dp(i,w)=\max\{dp(i-1,w-k_iw_i)+k_iv_i\},\quad 0\le k_i\le\min\{M_i,w/w_i\}.$$

### Two Dimension Knapsack（二维背包）
$$dp(i,w,u)=\max\{dp(i-1,w-k_iw_i,u-k_iu_i)+k_iv_i\},\quad 0\le k_i\le\min\{M_i,w/w_i,u/u_i\}.$$
末尾参考：《背包九讲》（2014年，崔添翼）。


