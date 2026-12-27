---
source_id: compiler-principles-036
course_id: compiler_principles
title: "基本块代码生成算法生成目标代码"
original_file: "学科资料/编译原理/复习ppt和知识点/基本块代码生成算法生成目标代码.png"
document_role: note
year: 
locator_type: none
---

# 基本块代码生成算法生成目标代码



例：假设只有R1和R2两个寄存器，利用基本块代码生成算法生成目标代码。

| 四元式 | 选取R | 目标代码 | RVALUE | AVALUE |
|---|---|---|---|---|
| (1) T:=A−B | 空闲的R1 | LD R1,A；SUB R1,B | R1含有T | T在R1中 |
| (2) U:=A−C | 空闲的R2 | LD R2,A；SUB R2,C | R1含有T；R2含有U | T在R1中；U在R2中 |
| (3) V:=T+U | T独占的R1 | ADD R1,R2 | R1含有V；R2含有U | V在R1中；U在R2中 |
| (4) D:=V+U | V独占的R1 | ADD R1,R2 | R1含有D | D在R1中 |
| | | ST R1,D | | |

在基本块出口处，D占用R1，且D值不在内存，因此生成ST R1,D指令保存D值，然后释放R1。


