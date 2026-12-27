---
source_id: computer-networks-205
course_id: computer_networks
title: "停止等待协议的4种基本内容"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第三章：数据链路层/停止等待协议的4种基本内容.png"
document_role: note
year: 
locator_type: none
---

# 停止等待协议的4种基本内容



停止-等待协议SW（对照另外两种协议：回退N帧协议GBN；选择重传协议SR）。
四种时序示意（发送方、接收方通过互联网相连，时间轴 t 向下）：
1. 确认与否认：发送方发送 DATA，接收方返回 ACK；第二个 DATA 发生误码时接收方丢弃并返回 NAK；发送方重传 DATA，收到 ACK。
2. 超时重传：DATA 丢失，发送方计时器超时后重传 DATA，接收方返回 ACK；发送方继续发送 DATA，接收方返回 ACK。
3. 确认丢失：发送 DATA0 后 ACK 丢失，发送方超时重传 DATA0；接收方丢弃重复数据但返回 ACK；发送方继续发送 DATA1 并收到 ACK。
4. 确认迟到：DATA0 发出后 ACK0 迟到，发送方超时再次发送 DATA0 后收到原 ACK0，继而发送 DATA1；接收方丢弃重复 DATA0 并再次返回 ACK0；发送方重复确认被忽略，接收 DATA1 的 ACK1 后继续发送 DATA0。


