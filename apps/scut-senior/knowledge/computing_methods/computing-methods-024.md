---
source_id: computing-methods-024
course_id: computing_methods
title: "Pasted image 20260416132007"
original_file: "学科资料/计算方法/书后作业题目及其解答：老粉福利，作业开源啦！/Pasted image 20260416132007.png"
document_role: note
year: 2026
locator_type: none
---

# Pasted image 20260416132007



## 表2-21 函数表
| x | 1.74 | 1.76 | 1.78 |
|---|---:|---:|---:|
| $y=\sin x$ | 0.9857 | 0.9822 | 0.9782 |

2. 由线性插值的误差估计式（2.3），进一步证明：
$$|R(x)|\leq\frac{(x_1-x_0)^2}{8}\max_{x_0\leq x\leq x_1}|f''(x)|.$$
3. 给定函数$y=f(x)$的函数表如表2-22所示，分别用Lagrange插值和Newton插值构造三次插值多项式，并写出插值余项。
### 表2-22 函数表
| x | 1 | 2 | 4 | 6 |
|---|---:|---:|---:|---:|
| $y=f(x)$ | 4 | 1 | 0 | 1 |

4. 假设$x_0,x_1,\cdots,x_n$是互不相等的插值节点，$l_i(x)$（$i=0,1,\cdots,n$）为Lagrange插值基函数，证明：
(1) $$\sum_{i=0}^n x_i^kl_i(x)=x^k\quad(k=0,1,\cdots,n);$$
(2) $$\sum_{i=0}^n(x_i-x)^kl_i(x)=0\quad(k=1,2,\cdots,n).$$

5. 证明n阶差商具有如下性质：
(1) 若$F(x)=cf(x)$，则
$$F(x_0,x_1,\cdots,x_n)=cf(x_0,x_1,\cdots,x_n);$$
(2) 若$F(x)=f(x)+g(x)$，则
$$F(x_0,x_1,\cdots,x_n)=f(x_0,x_1,\cdots,x_n)+g(x_0,x_1,\cdots,x_n).$$
6. 给定函数表如表2-23所示，求分段线性插值函数$p(x)$，并求$f(2.5)$的近似值。
### 表2-23 函数表
| x | 0 | 1 | 3 | 5 |
|---|---:|---:|---:|---:|
| $y=f(x)$ | 2 | 3 | 5 | 2 |


