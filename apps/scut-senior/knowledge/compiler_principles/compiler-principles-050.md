---
source_id: compiler-principles-050
course_id: compiler_principles
title: "语义栈"
original_file: "学科资料/编译原理/复习ppt和知识点/语义栈.png"
document_role: note
year: 
locator_type: none
---

# 语义栈



## 2. 语法制导翻译的实现途径

以自下而上（LR分析）的语法制导翻译来说明

- 将 LR 分析器能力扩大，增加在归约后调用语义规则的功能。
- 增加语义栈，语义值放到与符号栈同步操作的语义栈中，多项语义值可设多个语义栈，栈结构为：

| 状态栈 | 符号栈 | 语义栈 |
|---|---|---|
| $S_m$ | $X_m$ | $X_m.\mathrm{val}$ |
| … | … | … |
| $S_1$ | $X_1$ | $X_1.\mathrm{val}$ |
| $S_0$ | # | - |


