---
source_id: compiler-principles-048
course_id: compiler_principles
title: "识别活前缀的NFA"
original_file: "学科资料/编译原理/复习ppt和知识点/识别活前缀的NFA.png"
document_role: note
year: 
locator_type: none
---

# 识别活前缀的NFA



输入串abbcde的可归前缀有：S[0]、ab[2]、aAb[3]、aAcd[4]、aAcBe[1]。
识别活前缀和可归前缀的NFA：
- 初态X经ε分别到达0、2、5、9、14。
- 0 —S→ 1*；
- 2 —a→ 3 —b→ 4；
- 5 —a→ 6 —A→ 7 —b→ 8；
- 9 —a→ 10 —A→ 11 —c→ 12 —d→ 13；
- 14 —a→ 15 —A→ 16 —c→ 17 —B→ 18 —e→ 19。
双圈终态：1、4、8、13、19。所有状态均为活前缀识别状态；终态为可归前缀识别状态；*号同时识别可归前缀和句子，只有一个句子识别状态。


