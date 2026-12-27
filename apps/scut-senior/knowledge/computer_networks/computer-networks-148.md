---
source_id: computer-networks-148
course_id: computer_networks
title: "保活计时器"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第五章：运输层/保活计时器.png"
document_role: note
year: 
locator_type: none
---

# 保活计时器



TCP客户与TCP服务器已建立连接（ESTABLISHED），客户出现故障，服务器如何发现？
- TCP服务器进程每收到一次TCP客户进程的数据，就重新设置并启动保活计时器（2小时定时）。
- 若保活计时器定时周期内未收到TCP客户进程发来的数据，则当保活计时器到时后，TCP服务器进程就向TCP客户进程发送一个探测报文段，以后则每隔75秒钟发送一次。若一连发送10个探测报文段后仍无TCP客户进程的响应，TCP服务器进程就认为TCP客户进程所在主机出了故障，接着就关闭这个连接。


