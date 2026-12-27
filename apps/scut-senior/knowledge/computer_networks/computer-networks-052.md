---
source_id: computer-networks-052
course_id: computer_networks
title: "BGP与BGP交流"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第四章：网络层/BGP与BGP交流.png"
document_role: note
year: 
locator_type: none
---

# BGP与BGP交流



- 在配置BGP时，每个自治系统的管理员要选择至少一个路由器作为该自治系统的“BGP发言人”。
- 不同自治系统的BGP发言人要交换路由信息，首先必须建立TCP连接，端口号为179。
  - 在此TCP连接上交换BGP报文以建立BGP会话
  - 利用BGP会话交换路由信息（例如，增加新的路由，或撤销过时的路由，以及报告出错的情况等）
  - 使用TCP连接交换路由信息的两个BGP发言人，彼此称为对方的邻站（neighbor）或对等站（peer）
- BGP发言人除了运行BGP外，还必须运行自己所在自治系统所使用的内部网关协议IGP，例如OSPF或RIP。

示意：AS1、AS2、AS3采用OSPF，AS4、AS5采用RIP。自治系统之间经BGP发言人连接（AS1–AS2、AS1–AS3、AS1–AS4、AS2–AS3、AS2–AS5、AS3–AS5）。图中 AS1 与 AS2 的两个 BGP 发言人之间标明 TCP 连接、BGP 会话、交换路由信息。


