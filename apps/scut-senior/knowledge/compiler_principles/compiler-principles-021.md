---
source_id: compiler-principles-021
course_id: compiler_principles
title: "FIRST集"
original_file: "学科资料/编译原理/复习ppt和知识点/FIRST集.png"
document_role: note
year: 
locator_type: none
---

# FIRST集



## 2 开始符号集 FIRST(α) 的定义

定义：设 $G=(V_N,V_T,P,S)$ 是上下文无关文法，$\beta\in(V_N\cup V_T)^*$，则 $$FIRST(\beta)=\{a\in V_T\mid\beta\Rightarrow^* a\ldots\}$$ 若 $\beta\Rightarrow^*\varepsilon$，则规定 $\varepsilon\in FIRST(\beta)$。

直观上说，文法符号串β的开始符号集是由β推导出的开头的终结符（包括ε）组成。


