---
source_id: computer-networks-150
course_id: computer_networks
title: "四报文挥手"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第五章：运输层/四报文挥手.png"
document_role: note
year: 
locator_type: none
---

# 四报文挥手



TCP通过“四报文挥手”来释放连接。
1. 双方ESTABLISHED（连接已建立）并数据传输。
2. 客户主动关闭，发送TCP连接释放 $FIN=1,ACK=1,seq=u,ack=v$，进入FIN-WAIT-1（终止等待1）。
3. 服务器被动关闭，通知应用进程，进入CLOSE-WAIT（关闭等待），发送TCP普通确认 $ACK=1,seq=v,ack=u+1$，客户进入FIN-WAIT-2（终止等待2）。此时服务器可继续向客户传输数据。
4. 服务器发送TCP连接释放 $FIN=1,ACK=1,seq=w,ack=u+1$，进入LAST-ACK（最后确认）。
5. 客户发送TCP普通确认 $ACK=1,seq=u+1,ack=w+1$ 后进入TIME-WAIT（时间等待）；服务器收到后进入CLOSED（关闭）。
6. 客户等待2MSL后进入CLOSED。
MSL（Maximum Segment Lifetime）意思是最长报文段寿命，RFC793建议为2分钟。


