---
source_id: computer-networks-188
course_id: computer_networks
title: "PPP协议的帧格式"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第三章：数据链路层/PPP协议的帧格式.png"
document_role: note
year: 
locator_type: none
---

# PPP协议的帧格式



## 帧格式
|字段|F|A|C|P|帧的数据部分|FCS|F|
|---|---|---|---|---|---|---|---|
|长度|1字节|1字节|1字节|2字节|不超过1500字节|2字节|1字节|

帧的首部 F A C P，帧的尾部 FCS F。
- 标志（Flag）字段：PPP帧的定界符，取值为0x7E
- 地址（Address）字段：取值为0xFF，预留（目前没有什么作用）
- 控制（Control）字段：取值为0x03，预留（目前没有什么作用）
- 协议（Protocol）字段：指明帧的数据部分送交哪个协议处理
  - 取值0x0021表示：帧的数据部分为IP数据报。7E FF 03 0021 | IP数据报 | FCS 7E
  - 取值0xC021表示：帧的数据部分为LCP分组。7E FF 03 C021 | LCP分组 | FCS 7E
  - 取值0x8021表示：帧的数据部分为NCP分组。7E FF 03 8021 | NCP分组 | FCS 7E
- 帧检验序列（Frame Check Sequence）字段：CRC计算出的校验位


