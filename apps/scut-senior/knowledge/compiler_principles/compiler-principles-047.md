---
source_id: compiler-principles-047
course_id: compiler_principles
title: "解决冲突的SLR(0)方法"
original_file: "学科资料/编译原理/复习ppt和知识点/解决冲突的SLR(0)方法.png"
document_role: note
year: 
locator_type: none
---

# 解决冲突的SLR(0)方法



## SLR(1)的处理方法
例：一个LR(0)规范族中项目集I含有冲突项目 $I=\{X\to\alpha\cdot b\beta,A\to r\cdot,B\to\delta\cdot\}$，其中 $b\in V_T$。如果FOLLOW(A)和FOLLOW(B)互不相交，且不含b，则当状态I面临某输入符a时，可采用下列动作：
- 若a=b，则移进；
- 若 $a\in\operatorname{FOLLOW}(A)$，则用产生式 $A\to r$ 归约；
- 若 $a\in\operatorname{FOLLOW}(B)$，则用产生式 $B\to\delta$ 归约；
- 此外，报错。


