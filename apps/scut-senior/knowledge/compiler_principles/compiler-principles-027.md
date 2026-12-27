---
source_id: compiler-principles-027
course_id: compiler_principles
title: "LR分析表"
original_file: "学科资料/编译原理/复习ppt和知识点/LR分析表.png"
document_role: note
year: 
locator_type: none
---

# LR分析表



## 3 LR分析表
行标题为状态，列标题为文法符号。

| 状态 | ACTION a | c | e | b | d | # | GOTO a | c | e | b | d | # | S | A | B |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0 | S | | | | | | 2 | | | | | | 1 | | |
| 1 | | | | | | acc | | | | | | | | | |
| 2 | | S | | S | | | | 1 | | 3 | | | | | |
| 3 | r2 | r2 | r2 | r2 | r2 | r2 | | | | | | | | | |

GOTO表示当前状态面临文法符号时应转向的下一个状态。
ACTION表示当前状态面临输入符号时应采取的动作。


