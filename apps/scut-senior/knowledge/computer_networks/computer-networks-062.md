---
source_id: computer-networks-062
course_id: computer_networks
title: "OSPF工作过程"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第四章：网络层/OSPF工作过程.png"
document_role: note
year: 
locator_type: none
---

# OSPF工作过程



## 4.6.3 开放最短路径优先OSPF的基本工作原理
OSPF的基本工作过程（R1 与 R2）：
1. R1 → R2 问候分组，R2 → R1 问候分组，建立和维护邻居关系。
2. R1 → R2 数据库描述分组，R2 → R1 数据库描述分组；R1 → R2 链路状态请求分组；R2 → R1 链路状态更新分组；R1 → R2 链路状态确认分组。链路状态数据库同步。
3. ……30分钟或链路状态发生变化：R1 → R2 链路状态更新分组；R2 → R1 链路状态确认分组。新情况下链路状态数据库同步。


