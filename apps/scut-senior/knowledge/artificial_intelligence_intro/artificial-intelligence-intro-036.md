---
source_id: artificial-intelligence-intro-036
course_id: artificial_intelligence_intro
title: "微信图片_20260709135033_42"
original_file: "学科资料/人工智能导论/押押押/微信图片_20260709135033_42_328.png"
document_role: note
year: 2026
locator_type: none
---

# 微信图片_20260709135033_42



## 用决策树 ID3 预测（按你笔记板块一的步骤）
待预测样本 X = (Outlook=Rain, Temperature=cool, Humidity=high, Wind=weak)
思路：按你的三步法建树——①算标签信息量 → ②各属性算加权和 → ③信息增益，选最大的分裂，然后顺着 X 的取值往下走。

### 第一步：求标签信息量 Info(D)
14天：yes 9个，no 5个。
$$Info(D)=-(9/14)\log_2(9/14)-(5/14)\log_2(5/14)=0.940$$

### 第二步：每个属性分组算加权和，再求信息增益（③）
**Outlook**（分 sunny / overcast / rain 三组）
- sunny: 1,2,8,9,11 → 5个（2yes,3no）Ent=0.971
- overcast: 3,7,12,13 → 4个（4yes,0no）Ent=0 ← 纯
- rain: 4,5,6,10,14 → 5个（3yes,2no）Ent=0.971
加权和 = 5/14×0.971 + 4/14×0 + 5/14×0.971 = 0.693
Gain(Outlook) = 0.940 − 0.693 = 0.247 ← 最大

**Humidity**（high / normal）
加权和 = 0.788；Gain = 0.152

**Wind**（weak / strong）
加权和 = 0.892；Gain = 0.048

**Temperature**（hot / mild / cool）
加权和 = 0.911；Gain = 0.029


