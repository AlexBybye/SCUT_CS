---
source_id: computer-networks-145
course_id: computer_networks
title: "三报文握手"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第五章：运输层/三报文握手.png"
document_role: note
year: 
locator_type: none
---

# 三报文握手



TCP使用“三报文握手”建立连接。
- 初始：TCP客户CLOSED（关闭），TCP服务器CLOSED，服务器被动打开后进入LISTEN（监听）。
- 第1次：客户主动打开，发送TCP连接请求 $SYN=1,seq=x$，客户进入SYN-SENT（同步已发送）；服务端收到后进入SYN-RCVD（同步已接收）。
- 第2次：服务器发送针对TCP连接请求的确认 $SYN=1,ACK=1,seq=y,ack=x+1$。
- 第3次：客户发送针对TCP连接请求的确认的确认 $ACK=1,seq=x+1,ack=y+1$，客户进入ESTABLISHED（连接已建立）；服务端收到确认后进入ESTABLISHED。
- 双方数据传输。
第三次是否多余？不多余！这是为了防止已失效的连接请求报文段突然又传送到了TCP服务器，因而导致错误。


