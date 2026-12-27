---
source_id: compiler-principles-051
course_id: compiler_principles
title: "语法制导翻译总结"
original_file: "学科资料/编译原理/复习ppt和知识点/语法制导翻译总结.png"
document_role: note
year: 
locator_type: none
---

# 语法制导翻译总结



## 语法制导翻译总结

- 简单说明语句的翻译：不生成中间代码，只实现填表动作；
- 简单赋值语句的翻译：生成一个赋值四元式；
- 控制语句的翻译：`if 条件表达式 then S`、`while 条件表达式 do S`。不要忘记对语句的出口赋值：`S.Chain`。
- 条件表达式的翻译：
  - 计算逻辑值：`a<b`（固定产生四个四元式）：

```text
(1) (j<,a,b,(4))
(2) (:=,'0',-,t1)
(3) (jump,-,-,(5))
(4) (:=,'1',-,t1)
(5)
```

  - 作为控制语句的条件表达式：翻译成条件转和无条件转四元式序列。
    - E 为 a rop b：

```text
(jrop,a,b,E.True)
(jump,-,-,E.False)
```

    - E 为 E1 or E2：处理好出入口（三个属性：`E.Codebegin`、`E.True`、`E.False`）。


