---
source_id: computer-networks-144
course_id: computer_networks
title: "UDP和TCP的区别"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第五章：运输层/UDP和TCP的区别4.png"
document_role: note
year: 
locator_type: none
---

# UDP和TCP的区别



用户数据报协议UDP（User Datagram Protocol）：首部字段依次为源端口（2字节）、目的端口（2字节）、长度（2字节）和检验和（2字节）。首部+数据部分组成UDP用户数据报，首部仅8字节。
传输控制协议TCP（Transmission Control Protocol）：TCP报文段=首部+数据部分；首部最小20字节、最大60字节。固定部分（20字节）逐行包括：源端口｜目的端口；序号；确认号；数据偏移｜保留｜紧急、确认、推送、复位、同步、终止（控制字段）｜窗口；检验和｜紧急指针。可变部分（最大40字节）：选项（长度可变）｜填充。


