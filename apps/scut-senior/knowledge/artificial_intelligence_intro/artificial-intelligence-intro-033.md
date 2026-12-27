---
source_id: artificial-intelligence-intro-033
course_id: artificial_intelligence_intro
title: "微信图片_20260709125303_37"
original_file: "学科资料/人工智能导论/押押押/微信图片_20260709125303_37_328.png"
document_role: note
year: 2026
locator_type: none
---

# 微信图片_20260709125303_37



**第1步 前提子句化（重点在 F1 的 Skolem 化）**
F1: $\forall x\,(P(x)\to \exists y\, Q(x,y))$
消蕴含：
$\forall x\,(\neg P(x)\lor\exists y\,Q(x,y))$
Skolem 化消去 $\exists y$。因为 y 在 $\forall x$ 的辖域内，y 依赖于 x，所以用 Skolem 函数 f(x) 而不是常量：
$\forall x\,(\neg P(x)\lor Q(x,f(x)))$
去全称量词：
C1: $\neg P(x)\lor Q(x,f(x))$


