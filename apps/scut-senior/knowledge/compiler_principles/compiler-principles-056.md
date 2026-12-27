---
source_id: compiler-principles-056
course_id: compiler_principles
title: "预测分析法的分析表"
original_file: "学科资料/编译原理/复习ppt和知识点/预测分析法的分析表.png"
document_role: note
year: 
locator_type: none
---

# 预测分析法的分析表



（2）求出每个产生式的 select 集，G’ 是 LL(1) 文法

| 产生式 | SELECT 集合 |
|---|---|
| E→TE' | {(, i} |
| E'→+TE' | {+} |
| E'→ε | {), #} |
| T→FT' | {(, i} |
| T'→*FT' | {*} |
| T'→ε | {+, ), #} |
| F→(E) | {(} |
| F→i | {i} |

（3）依照选择集合把产生式填入分析表

|  | i | + | * | ( | ) | # |
|---|---|---|---|---|---|---|
| E | E→TE' |  |  | E→TE' |  |  |
| E' |  | E'→+TE' |  |  | E'→ε | E'→ε |
| T | T→FT' |  |  | T→FT' |  |  |
| T' |  | T'→ε | T'→*FT' |  | T'→ε | T'→ε |
| F | F→i |  |  | F→(E) |  |  |

注：表中空白处为出错。


