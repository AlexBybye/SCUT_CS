---
source_id: computer-networks-147
course_id: computer_networks
title: "为什么三次握手而不是两次握手？"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第五章：运输层/为什么三次握手而不是两次握手？.png"
document_role: note
year: 
locator_type: none
---

# 为什么三次握手而不是两次握手？



## 5.8.1 TCP的运输连接管理——TCP的连接建立
失效TCP连接请求报文滞留网络。TCP客户随后发出正常TCP连接请求，TCP服务器发送针对该请求的确认；两端进入连接已建立状态，数据传输，随后释放连接并进入关闭状态。原来失效的TCP连接请求这时才到达服务器。若只有两次握手，服务器会再次发送针对TCP连接请求的确认并错误进入连接已建立状态；客户端对此不理睬，仍为关闭状态。服务器会一直等待TCP客户进程发来数据。


