---
source_id: compiler-principles-039
course_id: compiler_principles
title: "循环优化流图的例子"
original_file: "学科资料/编译原理/复习ppt和知识点/循环优化流图的例子.png"
document_role: note
year: 
locator_type: none
---

# 循环优化流图的例子



## 基本块和控制流图
(1) read X
(2) read Y
(3) R:=X mod Y
(4) if R=0 goto (8)
(5) X:=Y
(6) Y:=R
(7) goto (3)
(8) write Y
(9) halt

基本块：
- B1：(1)、(2)。B1→B2。
- B2：(3)、(4)。R=0时B2→B4，否则B2→B3。
- B3：(5)、(6)、(7)。B3→B2。
- B4：(8)、(9)。


