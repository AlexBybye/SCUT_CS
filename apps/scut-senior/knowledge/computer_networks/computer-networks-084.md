---
source_id: computer-networks-084
course_id: computer_networks
title: "直接封装RIP、OSPF、BGP的协议"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第四章：网络层/直接封装RIP、OSPF、BGP的协议.png"
document_role: note
year: 
locator_type: none
---

# 直接封装RIP、OSPF、BGP的协议



【2017年 题37】直接封装RIP、OSPF、BGP报文的协议分别是：
A. TCP、UDP、IP；B. TCP、IP、UDP；C. UDP、TCP、IP；D. UDP、IP、TCP。答案D。
【解析】
- RIP→UDP（端口号520）→IP（协议字段的值17）。
- OSPF→IP（协议字段的值89）。
- BGP→TCP（端口号179）→IP（协议字段的值6）。


