---
source_id: compiler-principles-055
course_id: compiler_principles
title: "预测分析法"
original_file: "学科资料/编译原理/复习ppt和知识点/预测分析法.png"
document_role: note
year: 
locator_type: none
---

# 预测分析法



一个预测分析器由三个部分组成：

- 预测分析程序：控制分析过程的进行。
- 分析栈：存放从文法开始符号出发的自顶向下推导过程中等待匹配的文法符号。开始时放入“#”和文法开始符，结束时栈应是空的。
- 预测分析表：是一张二维表，元素 M[A,a] 的内容是当非终结符 A 面临输入符号 a（终结符或句子括号 #）时应选取的产生式，当无产生式时，元素内容为转向出错处理。


