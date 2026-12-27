---
source_id: computer-networks-096
course_id: computer_networks
title: "边界网关协议BGP的衡量"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第四章：网络层/边界网关协议BGP的衡量.png"
document_role: note
year: 
locator_type: none
---

# 边界网关协议BGP的衡量



## 4.6.4 边界网关协议BGP的基本工作原理
- 外部网关协议EGP（例如边界网关协议BGP）。
  - 在不同自治系统内，度量路由的“代价”（距离、带宽、费用等）可能不同。因此，对于自治系统之间的路由选择，使用“代价”作为度量来寻找最佳路由是不可行的。
  - 自治系统之间的路由选择必须考虑相关策略（政治、经济、安全等）。
图示：AS4希望到达AS5。左图AS1、AS3、AS4、AS5在国内，AS2在国外且可能存在安全威胁，策略路径以AS4→AS1→AS3→AS5绕开AS2。右图AS1随便过，AS2付费可过，AS3不可过，体现选择路径要考虑自治系统的通行策略。


