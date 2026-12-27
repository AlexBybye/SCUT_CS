---
source_id: computer-networks-160
course_id: computer_networks
title: "复用技术的计算"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第二章：物理层/复用技术的计算.png"
document_role: note
year: 
locator_type: none
---

# 复用技术的计算



A、B、C三个工作站。码片序列正交，m=4。
- 发送方：发送1，码片序列本身；发送0，码片序列的反码；复用，线性叠加，S。
- 接收方：解复用，接收谁就用谁的码片序列，S·A；结果为1，表明收到了一个“1”；结果为-1，表明收到了一个“0”；结果为0，表明对方未发送。

Sender Codes：$A=(1,-1,1,-1)$，$B=(1,1,-1,-1)$，$C=(1,-1,-1,1)$。
Transmitted Signal：$S=+A-B=(0,-2,2,0)$。
Receiver Decoding：$S\times A=(0,2,2,0)$，Sum=4，A sent “1”；$S\times B=(0,-2,-2,0)$，Sum=-4，B sent “0”；$S\times C=(0,2,-2,0)$，Sum=0，C didn't send。（归一化除以m。）
P99教材2.4.4小节：一个m=8的例子。


