---
source_id: computer-networks-187
course_id: computer_networks
title: "PPP协议下的透明传输方法"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第三章：数据链路层/PPP协议下的透明传输方法.png"
document_role: note
year: 
locator_type: none
---

# PPP协议下的透明传输方法



## 透明传输
F是PPP帧的定界符，取值0x7E（01111110）。
帧结构：帧的首部 F | A | C | P；帧的数据部分（其中可能出现 F）；帧的尾部 FCS | F。
实现透明传输的方法：
- 面向字节的异步链路：字节填充法，插入“转义字符”。
- 面向比特的同步链路：比特填充法，插入“比特0”。


