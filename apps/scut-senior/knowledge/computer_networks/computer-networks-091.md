---
source_id: computer-networks-091
course_id: computer_networks
title: "路由信息协议RIP与距离向量"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第四章：网络层/路由信息协议RIP与距离向量.png"
document_role: note
year: 
locator_type: none
---

# 路由信息协议RIP与距离向量



## 4.6.2 路由信息协议RIP的基本工作原理
- 路由信息协议RIP（Routing Information Protocol）是内部网关协议IGP中最先得到广泛使用的协议之一，其相关标准文档为RFC 1058。
- RIP要求自治系统AS内的每一个路由器都要维护从它自己到AS内其他每一个网络的距离记录。这是一组距离，称为“距离向量D-V（Distance-Vector）”。
- RIP使用跳数（Hop Count）作为度量（Metric）来衡量到达目的网络的距离。
  - 路由器到直连网络的距离定义为1。
  - 路由器到非直连网络的距离定义为所经过的路由器数加1。
  - 允许一条路径最多只能包含15个路由器。“距离”等于16时相当于不可达。因此，RIP只适用于小型互联网。
图：N1—R1—N2—R2—N3—R3—N4；R1到直连N1的距离为1；R3到N2的距离为1+1=2。


