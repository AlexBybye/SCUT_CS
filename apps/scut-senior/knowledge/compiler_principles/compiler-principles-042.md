---
source_id: compiler-principles-042
course_id: compiler_principles
title: "最左归约得到可归前缀的过程"
original_file: "学科资料/编译原理/复习ppt和知识点/最左归约得到可归前缀的过程.png"
document_role: note
year: 
locator_type: none
---

# 最左归约得到可归前缀的过程



例：文法G[S]，其中产生式后[i]是其编号。
S→aAcBe[1]；A→b[2]；A→Ab[3]；B→d[4]。

输入串abbcde的最右推导（规范推导）过程：
S ⇒ aAcBe[1] ⇒ aAcd[4]e[1] ⇒ aAb[3]cd[4]e[1] ⇒ ab[2]b[3]cd[4]e[1]。

最左归约（规范归约）过程：
- ab[2]b[3]cd[4]e[1] 用产生式[2]归约；
- ⊢ aAb[3]cd[4]e[1] 用[3]；
- ⊢ aAcd[4]e[1] 用[4]；
- ⊢ aAcBe[1] 用[1]；
- ⊢ S。

可归前缀有：ab[2]，aAb[3]，aAcd[4]，aAcBe[1]。


