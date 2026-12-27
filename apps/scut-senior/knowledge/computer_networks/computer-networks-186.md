---
source_id: computer-networks-186
course_id: computer_networks
title: "MAC地址"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第三章：数据链路层/MAC地址.png"
document_role: note
year: 
locator_type: none
---

# MAC地址



## MAC地址（MAC地址 / IP地址 / ARP协议）
- 当多个主机连接在同一个广播信道上，要想实现两个主机之间的通信，则每个主机都必须有一个唯一的标识，即一个数据链路层地址。
- 在每个主机发送的帧中必须携带标识发送主机和接收主机的地址。由于这类地址是用于媒体接入控制MAC（Media Access Control），因此这类地址被称为MAC地址。
  - MAC地址一般被固化在网卡（网络适配器）的电可擦可编程只读存储器EEPROM中，因此MAC地址也被称为硬件地址。
网卡TP-LINK（普联）TG-3269C：
- EEPROM芯片例如93C46：存储MAC地址和网卡信息。
- BootROM插槽：网络无盘工作站的启动。
- REALTEK（瑞昱）8169SC芯片：实现以太网的数据链路层和物理层。
- 网络隔离变压器。


