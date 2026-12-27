---
source_id: computer-networks-222
course_id: computer_networks
title: "PDU和SDU"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第一章：概论/PDU和SDU.png"
document_role: note
year: 
locator_type: none
---

# PDU和SDU



- 协议数据单元PDU：对等层次之间传送的数据包称为该层的协议数据单元。
- 服务数据单元SDU：同一系统内，层与层之间交换的数据包称为服务数据单元。
- 多个SDU可以合成为一个PDU；一个SDU也可划分为几个PDU。
|对等层次|PDU名称|图中两侧实体|
|---|---|---|
|应用层|报文（message）|A↔F|
|运输层|TCP报文段（segment）或UDP用户数据报（datagram）|B↔G|
|网络层|IP数据报或分组（packet）|C↔H|
|链路层|帧（frame）|D↔I|
|物理层|比特流（bit stream）|E↔J|
每个系统内部下层向上层提供服务，层与层间使用服务原语交换SDU。


