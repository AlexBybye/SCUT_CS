---
source_id: artificial-intelligence-intro-030
course_id: artificial_intelligence_intro
title: "微信图片_20260709114949_34"
original_file: "学科资料/人工智能导论/押押押/微信图片_20260709114949_34_328.png"
document_role: note
year: 2026
locator_type: none
---

# 微信图片_20260709114949_34



|点|FPR|TPR|
|---|---|---|
|5|0.5|1.0|
|6|1.0|1.0|

**第三步：用梯形公式计算 AUC**
$$ AUC=\sum \frac12(TPR_i+TPR_{i-1})\times(FPR_i-FPR_{i-1}) $$
逐段计算（注意：只有 FPR 变化的那几段才有面积贡献，FPR不变的段宽度为0，面积为0）：
- 点1→2：FPR不变(0→0)，宽度=0，面积=0
- 点2→3：FPR不变(0→0)，宽度=0，面积=0
- 点3→4：FPR从0→0.5，宽度=0.5；TPR从0.67→0.67。面积 = 1/2(0.67+0.67)×0.5=0.67×0.5=0.335
- 点4→5：FPR不变(0.5→0.5)，宽度=0，面积=0
- 点5→6：FPR从0.5→1.0，宽度=0.5；TPR从1.0→1.0。面积=1/2(1.0+1.0)×0.5=1.0×0.5=0.5
$$AUC=0.335+0.5=0.835\approx\frac56$$


