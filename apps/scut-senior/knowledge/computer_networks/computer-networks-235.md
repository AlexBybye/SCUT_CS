---
source_id: computer-networks-235
course_id: computer_networks
title: "时延及其类型（排队时延包含在处理时延）"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第一章：概论/时延及其类型（排队时延包含在处理时延）.png"
document_role: note
year: 
locator_type: none
---

# 时延及其类型（排队时延包含在处理时延）



网络性能指标：速率、带宽、吞吐量、时延、时延带宽积、往返时间、利用率、丢包率。

网络时延：发送时延、传播时延、处理时延（图中分别标于终端发送、链路传播、路由器处理的位置）。

$$\text{发送时延}=\frac{\text{分组长度（b）}}{\text{发送速率（b/s）}}$$

发送速率示例：

| 网卡的发送速率 | 信道带宽 | 接口速率 | 发送速率 |
|---|---|---|---|
| 1Gb/s | 1Gb/s | 1Gb/s | 1Gb/s |
| 100Mb/s | 1Gb/s | 1Gb/s | 100Mb/s |
| 1Gb/s | 100Mb/s | 1Gb/s | 100Mb/s |

应做到各设备间以及传输介质的速率匹配。


