---
source_id: artificial-intelligence-intro-037
course_id: artificial_intelligence_intro
title: "微信图片_20260709135131_43"
original_file: "学科资料/人工智能导论/押押押/微信图片_20260709135131_43_328.png"
document_role: note
year: 2026
locator_type: none
---

# 微信图片_20260709135131_43



汇总：
Outlook 0.247 > Humidity 0.152 > Wind 0.048 > Temperature 0.029
根节点选 Outlook。

## 第三步：X 是 Rain，进入 rain 分支继续分裂
X 的 Outlook=Rain，只看 rain 这5天：
|Day|Temperature|Humidity|Wind|PlayTennis|
|---|---|---|---|---|
|4|mild|high|weak|yes|
|5|cool|normal|weak|yes|
|6|cool|normal|strong|no|
|10|mild|normal|weak|yes|
|14|mild|high|strong|no|

子集信息量：(3yes,2no) → Info = 0.971
在这个子集里，对剩下的属性再算增益（你笔记③：“在选定属性条件下，再求其他属性增益”）。先试 Wind：
- weak: 4,5,10 → 全是 yes (3,0) Ent=0
- strong: 6,14 → 全是 no (0,2) Ent=0
加权和 = 0
Gain(Wind) = 0.971 − 0 = 0.971 ← 完美分裂，直接选它
rain 分支下用 Wind 一刀切干净：weak 全打球，strong 全不打。

### 第四步：顺着 X 走到叶子
X: Outlook=Rain → 进 rain 分支
Wind=weak → 落到“全是 yes”的叶子
**预测结果：PlayTennis = yes(打网球)**


