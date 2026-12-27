---
source_id: computer-networks-119
course_id: computer_networks
title: "电子邮件发送和接收过程"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第六章：应用层/电子邮件发送和接收过程.png"
document_role: note
year: 
locator_type: none
---

# 电子邮件发送和接收过程



## 6.6 电子邮件

发送方用户代理（SMTP客户）通过TCP连接使用SMTP发送邮件 → 发送方邮件服务器（SMTP服务器接收、SMTP客户发送）通过TCP连接使用SMTP发送邮件 → 接收方邮件服务器（SMTP服务器接收、POP3服务器提供读取） ← 接收方用户代理（POP3客户）通过TCP连接使用POP3读取邮件。

邮件发送阶段使用SMTP；接收方从接收方邮件服务器读取邮件时使用POP3。图中各方经因特网连接。


