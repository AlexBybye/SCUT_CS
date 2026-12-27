---
source_id: computer-networks-170
course_id: computer_networks
title: "Access端口的接收处理方法"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第三章：数据链路层/Access端口的接收处理方法.png"
document_role: note
year: 
locator_type: none
---

# Access端口的接收处理方法



## 3.11.2 虚拟局域网VLAN的实现机制
IEEE 802.1Q帧 / 交换机的端口类型。
- Access端口一般用于连接用户计算机。
- Access端口只能属于一个VLAN。
- Access端口的PVID值与端口所属VLAN的ID相同（默认为1）。
- Access端口接收处理方法：一般只接受“未打标签”的普通以太网MAC帧。根据接收帧的端口的PVID给帧“打标签”，即插入4字节VLAN标记字段，字段中的VID取值与端口的PVID取值相等。
- Access端口发送处理方法：若帧中的VID与端口的PVID相等，则“去标签”并转发该帧；否则不转发。
图示交换机端口1、2（PVID=2）连VLAN2的A、B；端口3、4（PVID=3）连VLAN3的C、D。C发送广播帧，交换机标为VID=3，只向同VLAN3的端口4转发，不向VLAN2转发。


