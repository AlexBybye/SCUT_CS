---
source_id: compiler-principles-054
course_id: compiler_principles
title: "项目的CLOSURE和GO"
original_file: "学科资料/编译原理/复习ppt和知识点/项目的CLOSURE和GO.png"
document_role: note
year: 
locator_type: none
---

# 项目的CLOSURE和GO



## 2. 状态转换函数 GO(I, X)

- 由 DFA 的一个状态求其他状态通过状态转换函数。
- 设 $I$ 为文法 $G$ 的某一项目集（状态），$X\in V_N\cup V_T$，则：
$$GO(I,X)=CLOSURE(J).$$
其中 $J=\{\text{任何形如 }A\to\alpha X\bullet\beta\text{ 的项目}\mid A\to\alpha\bullet X\beta\in I\}$，称 $J$ 为“核”。

例：$S'\to E$，$E\to aA\mid bB$，$A\to cA\mid d$，$B\to cB\mid d$。

$I=\{S'\to\bullet E,\ E\to\bullet aA,\ E\to\bullet bB\}$，则

$$
\begin{aligned}
GO(I,E)&=CLOSURE(\{S'\to E\bullet\})=\{S'\to E\bullet\}\\
GO(I,a)&=CLOSURE(\{E\to a\bullet A\})=\{E\to a\bullet A,A\to\bullet cA,A\to\bullet d\}\\
GO(I,b)&=CLOSURE(\{E\to b\bullet B\})=\{E\to b\bullet B,B\to\bullet cB,B\to\bullet d\}
\end{aligned}
$$


