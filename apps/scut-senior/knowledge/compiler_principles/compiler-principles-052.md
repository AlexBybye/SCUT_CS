---
source_id: compiler-principles-052
course_id: compiler_principles
title: "运行时的存储空间结构"
original_file: "学科资料/编译原理/复习ppt和知识点/运行时的存储空间结构.png"
document_role: note
year: 
locator_type: none
---

# 运行时的存储空间结构



运行时的存储空间结构如下：

从上到下：目标代码区 → 静态数据区 → 栈区（向下增长） → 自由空间 ← 堆区（向上增长）。

- 目标代码区（code）；
- 静态数据区（static data）：用于存放编译时能确定所占用空间的数据，如全局变量和静态变量、常量（字符串常量）；（bss）
- 堆栈区（stack and heap）：用于存放编译时不能确定所占用空间的数据，如可变数据以及管理过程活动的控制信息。


