---
source_id: compiler-principles-038
course_id: compiler_principles
title: "存储空间分配大致示意图"
original_file: "学科资料/编译原理/复习ppt和知识点/存储空间分配大致示意图.png"
document_role: note
year: 
locator_type: none
---

# 存储空间分配大致示意图



内存布局（由高地址至低地址）：
- 内核空间
- 环境变量
- 栈（向低地址增长）
- 空闲区
- 堆（向高地址增长）
- 静态数据：BSS段、Data段
- 代码段
内核空间下方为用户空间。


