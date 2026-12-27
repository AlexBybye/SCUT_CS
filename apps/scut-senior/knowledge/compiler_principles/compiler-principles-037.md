---
source_id: compiler-principles-037
course_id: compiler_principles
title: "基本块的DAG表示"
original_file: "学科资料/编译原理/复习ppt和知识点/基本块的DAG表示.png"
document_role: note
year: 
locator_type: none
---

# 基本块的DAG表示



## 10.2.2 基本块的DAG表示
DAG(Directed Acyclic Graph)是无环路有向图的简称。
1. 基本块的DAG是一种其结点带有标记或附加信息的DAG：
   1. 叶结点（无后继的结点）以一标识符或常数作标记，表示该结点代表该变量或常数的值；
   2. 内部结点（有后继的结点）以一运算符作标记，表示该结点代表用该运算符对其后继结点所代表的值进行运算的结果；
   3. 各结点都可以附加上一个或多个标识符，表示这些变量具有该结点所代表的值。


