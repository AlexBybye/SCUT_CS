---
source_id: compiler-principles-053
course_id: compiler_principles
title: "递归下降方法的错误处理"
original_file: "学科资料/编译原理/复习ppt和知识点/递归下降方法的错误处理.png"
document_role: note
year: 
locator_type: none
---

# 递归下降方法的错误处理



## 错误恢复的主要思想：

1. 每个分析子程序的开头，检查当前输入符是否属于 ValidSet。
2. 如果不属于，则寻找第一个属于 ValidSet ∪ HeaderSet ∪ FollowSet 的符号，并从该符号开始继续分析。
3. 当子程序返回时保证输入流的头符为 FollowSet 中的符号。

每个分析子程序用到 ValidSet、HeadSet 和 FollowSet 集合，其中前两者对子程序来说时固定的，因此在调用时只需给出 FollowSet。


