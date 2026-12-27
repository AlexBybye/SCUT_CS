---
source_id: artificial-intelligence-intro-034
course_id: artificial_intelligence_intro
title: "微信图片_20260709125457_40"
original_file: "学科资料/人工智能导论/押押押/微信图片_20260709125457_40_328.png"
document_role: note
year: 2026
locator_type: none
---

# 微信图片_20260709125457_40



前提：
F1: $\exists x\,P(x)$ 存在某个具有性质 P 的东西
F2: $\forall x\,(P(x)\to Q(x))$ 凡是 P 的都是 Q
结论 G: $\exists x\,Q(x)$

第1步 子句化
F1: $\exists x$ 前面没有任何 $\forall$ → 用 Skolem 常量 c
C1: $P(c)$
F2: 消蕴含、去全称量词
C2: $\neg P(x)\lor Q(x)$
第2步 结论取否
$\neg G:\neg\exists x\,Q(x)\equiv\forall x\,\neg Q(x)$
C3: $\neg Q(y)$（y 全称变量）
第3步 归结
① C1 + C2 合一{x/c} 消去 P → R1: Q(c)
② R1 + C3 合一{y/c} 消去 Q → □（空子句）
第4步 结论 得空子句，故 G: $\exists x\,Q(x)$ 得证。


