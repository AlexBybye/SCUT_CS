---
source_id: computer-networks-105
course_id: computer_networks
title: "SMTP协议题目"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第六章：应用层/SMTP协议题目.png"
document_role: note
year: 
locator_type: none
---

# SMTP协议题目



【2013年 题40】下列关于SMTP协议的叙述中，正确的是（A）。
I.只支持传输7比特ASCII码内容（√）；II.支持在邮件服务器之间发送邮件（√）；III.支持从用户代理向邮件服务器发送邮件（√）；IV.支持从邮件服务器向用户代理发送邮件。
A.仅I、II和III；B.仅I、II和IV；C.仅I、III和IV；D.仅II、III和IV。
【解析】发送方用户代理的SMTP客户经TCP连接使用SMTP向发送方邮件服务器发送邮件。发送方邮件服务器的SMTP客户经TCP连接使用SMTP向接收方邮件服务器的SMTP服务器发送邮件。接收方用户代理通过TCP连接使用POP3从接收方邮件服务器的POP3服务器读取邮件；也可使用IMAP读取邮件。


