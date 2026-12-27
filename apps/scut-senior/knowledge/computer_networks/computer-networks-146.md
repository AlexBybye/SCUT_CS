---
source_id: computer-networks-146
course_id: computer_networks
title: "不用四次挥手的后果"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第五章：运输层/不用四次挥手的后果.png"
document_role: note
year: 
locator_type: none
---

# 不用四次挥手的后果



TCP通过“四报文挥手”来释放连接（最后确认丢失的反例）。
1. 双方ESTABLISHED（连接已建立），数据传输。
2. 客户主动关闭，发送TCP连接释放 $FIN=1,ACK=1,seq=u,ack=v$，进入FIN-WAIT-1（终止等待1）。
3. 服务器被动关闭，通知应用进程，进入CLOSE-WAIT（关闭等待），发送TCP普通确认 $ACK=1,seq=v,ack=u+1$；客户进入FIN-WAIT-2（终止等待2）。服务器仍可向客户传输数据。
4. 服务器发送TCP连接释放 $FIN=1,ACK=1,seq=w,ack=u+1$，进入LAST-ACK（最后确认）。
5. 客户发送TCP普通确认 $ACK=1,seq=u+1,ack=w+1$ 后立即进入CLOSED（关闭），该确认丢失。
6. 服务器超时重发TCP连接释放 $FIN=1,ACK=1,seq=w,ack=u+1$（可多次重发）；因客户已经关闭，服务器得不到确认，无法进入CLOSED状态。


