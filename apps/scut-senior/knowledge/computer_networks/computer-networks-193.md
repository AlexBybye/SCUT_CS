---
source_id: computer-networks-193
course_id: computer_networks
title: "Truck端口的特性"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第三章：数据链路层/Truck端口的特性.png"
document_role: note
year: 
locator_type: none
---

# Truck端口的特性



## IEEE 802.1Q帧：交换机的端口类型
- Trunk端口一般用于交换机之间或交换机与路由器之间的互连
- Trunk端口可以属于多个VLAN
- 用户可以设置Trunk端口的PVID值。默认情况下，Trunk端口的PVID值为1。
- Trunk端口发送帧处理方法：
  - 对VID等于PVID的帧，“去标签”再转发；
  - 对VID不等于PVID的帧，直接转发；
- Trunk端口接收帧处理方法：
  - 接收“未打标签”的帧，根据接收帧的端口的PVID给帧“打标签”，即插入4字节VLAN标记字段，字段中的VID取值与端口的PVID取值相等。
  - 接收“已打标签的帧”；

图示：VLAN1包含A、B、E、F，VLAN2包含C、D、G、H。交换机1的Access端口1、2（PVID=1）连接A、B，端口3、4（PVID=2）连接C、D；交换机2的Access端口1、2（PVID=1）连接E、F，端口3、4（PVID=2）连接G、H。两台交换机以Trunk端口5（PVID=1）互连。VID=2的广播帧在Trunk链路上保留VID标签，向VLAN2的接入端口转发。


