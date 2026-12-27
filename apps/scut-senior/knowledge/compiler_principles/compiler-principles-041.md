---
source_id: compiler-principles-041
course_id: compiler_principles
title: "改进的SLR"
original_file: "学科资料/编译原理/复习ppt和知识点/改进的SLR(1).png"
document_role: note
year: 
locator_type: none
---

# 改进的SLR



文法G'：(0) S'→S；(1) S→rD；(2) D→D,i；(3) D→i。

| 项目集 | 项目 |
|---|---|
| I0 | S'→·S；S→·rD |
| I1 | S'→S· |
| I2 | S→r·D；D→·D,i；D→·i |
| I3 | S→rD·；D→D·,i |
| I4 | D→i· |
| I5 | D→D,·i |
| I6 | D→D,i· |

识别活前缀的DFA转换：I0 —r→ I2，—S→ I1；I2 —D→ I3，—i→ I4；I3 —,→ I5；I5 —i→ I6。
FOLLOW(S')={#}；FOLLOW(S)={#}；FOLLOW(D)={#, ','}。

| 状态 | ACTION r | , | i | # | GOTO S | D |
|---|---|---|---|---|---|---|
|0|S2||||1||
|1||||acc|||
|2|||S4|||3|
|3||S5||r1|||
|4||r3||r3|||
|5|||S6||||
|6||r2||r2|||


