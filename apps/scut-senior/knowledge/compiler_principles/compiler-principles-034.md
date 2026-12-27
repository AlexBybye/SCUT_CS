---
source_id: compiler-principles-034
course_id: compiler_principles
title: "化成正规式"
original_file: "学科资料/编译原理/复习ppt和知识点/化成正规式.png"
document_role: note
year: 
locator_type: none
---

# 化成正规式



求解过程：
1. 将文法中的规则写成关于每个非终结符的正规式方程，得到一个方程组。
2. 依照求解规则：若 $A=\alpha A\mid\beta$，则解为 $A=\alpha^*\beta$；若 $A=A\alpha\mid\beta$，则解为 $A=\beta\alpha^*$。


