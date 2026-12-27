---
source_id: computer-networks-168
course_id: computer_networks
title: "ARP响应报文"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第三章：数据链路层/ARP响应报文.png"
document_role: note
year: 
locator_type: none
---

# ARP响应报文



ARP请求报文（广播）：
主机A：192.168.0.1，00-0C-85-72-AB-72；B：192.168.0.2，00-E0-F9-A3-43-77；C：192.168.0.3，00-0C-CF-B8-4A-82。
B发出的ARP请求报文封装在MAC帧中，目的地址为FF-FF-FF-FF-FF-FF，A和C均收到。
报文内容：“我的IP地址为192.168.0.2；我的MAC地址为00-E0-F9-A3-43-77；我想知道IP地址为192.168.0.3的主机的MAC地址。”
A：不是问我，不用理会！
C：1. 将B的IP地址与MAC地址记录到自己的ARP高速缓存表中；2. 给B发送ARP响应，以告知自己的MAC地址。


