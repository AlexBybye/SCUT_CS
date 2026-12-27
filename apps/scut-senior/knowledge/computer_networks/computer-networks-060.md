---
source_id: computer-networks-060
course_id: computer_networks
title: "OSPF与Hello分组"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第四章：网络层/OSPF与Hello分组.png"
document_role: note
year: 
locator_type: none
---

# OSPF与Hello分组



- OSPF相邻路由器之间通过交互问候（Hello）分组，建立和维护邻居关系。
  - Hello分组封装在IP数据报中，发往组播地址224.0.0.5；
  - 发送周期为10秒
  - 40秒未收到来自邻居路由器的Hello分组，则认为该邻居路由器不可达。

IP数据报字段：源IP（路由器接口IP）｜目的IP 224.0.0.5｜协议号89｜OSPF首部｜OSPF分组载荷。

拓扑：R1↔R2（100Mbps，R1接口1）、R2↔R3（10Mbps）、R3↔R4（1.544Mbps）、R4↔R1（1Gbps，R1接口0）。每对相邻路由器双向发送 Hello 分组。
**R1的邻居表**
|邻居ID|接口|“死亡”倒计时|
|---|---|---|
|R2|1|36秒|
|R4|0|18秒|


