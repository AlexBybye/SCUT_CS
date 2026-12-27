---
source_id: compiler-principles-026
course_id: compiler_principles
title: "LR(1)新增内容"
original_file: "学科资料/编译原理/复习ppt和知识点/LR(1)新增内容.png"
document_role: note
year: 
locator_type: none
---

# LR(1)新增内容



## LR(1)项目集和转换函数
文法G'：(0) S'→S；(1) B→aB；(2) S→BB；(3) B→b。

| 项目集 | 项目及向前搜索符 |
|---|---|
| I0 | S'→·S,#；S→·BB,#；B→·aB,a/b；B→·b,a/b |
| I1 | S'→S·,# |
| I2 | S→B·B,#；B→·aB,#；B→·b,# |
| I3 | B→a·B,a/b；B→·aB,a/b；B→·b,a/b |
| I4 | B→b·,a/b |
| I5 | S→BB·,# |
| I6 | B→a·B,#；B→·aB,#；B→·b,# |
| I7 | B→b·,# |
| I8 | B→aB·,a/b |
| I9 | B→aB·,# |

转换：I0 —S→ I1，—B→ I2，—a→ I3，—b→ I4；I3 —a→ I3，—b→ I4，—B→ I8；I2 —B→ I5，—a→ I6，—b→ I7；I6 —a→ I6，—b→ I7，—B→ I9。
图中箭头标注“心”为项目主体，“向前搜索符集合”为项目逗号后的集合。


