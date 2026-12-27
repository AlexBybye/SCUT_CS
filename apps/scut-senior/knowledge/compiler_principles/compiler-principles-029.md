---
source_id: compiler-principles-029
course_id: compiler_principles
title: "SELECT集"
original_file: "学科资料/编译原理/复习ppt和知识点/SELECT集.png"
document_role: note
year: 
locator_type: none
---

# SELECT集



## 4 选择集合 SELECT(A→α) 的定义
对给定的上下文无关文法的产生式 $A\to\alpha$，$A\in V_N$，$\alpha\in V^*$，
- 若 $\alpha\not\Rightarrow^*\varepsilon$，则 $\operatorname{SELECT}(A\to\alpha)=\operatorname{FIRST}(\alpha)$。
- 若 $\alpha\Rightarrow^*\varepsilon$，则 $\operatorname{SELECT}(A\to\alpha)=(\operatorname{FIRST}(\alpha)-\{\varepsilon\})\cup\operatorname{FOLLOW}(A)$。


