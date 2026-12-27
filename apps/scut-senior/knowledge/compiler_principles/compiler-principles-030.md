---
source_id: compiler-principles-030
course_id: compiler_principles
title: SLR
original_file: "学科资料/编译原理/复习ppt和知识点/SLR(1).png"
document_role: note
year: 
locator_type: none
---

# SLR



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
对项目集I3，若当前输入符为“#”时，进行归约，若当前输入符为“,”，进行移进操作，冲突得以解决。


