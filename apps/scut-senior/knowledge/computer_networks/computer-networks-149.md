---
source_id: computer-networks-149
course_id: computer_networks
title: "发送方的复用和接收方的分用"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第五章：运输层/发送方的复用和接收方的分用.png"
document_role: note
year: 
locator_type: none
---

# 发送方的复用和接收方的分用



发送方的复用和接收方的分用：
- 发送方：应用进程经相应端口把应用报文交给UDP复用或TCP复用。UDP形成用户数据报（协议字段=17），TCP形成报文段（协议字段=6），IP复用将它们封装为IP数据报发送。
- 接收方：接收IP数据报后，IP分用根据协议字段17或6，分别递交UDP分用或TCP分用。UDP/TCP各自按目的端口把应用报文递交相应应用进程。


