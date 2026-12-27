---
source_id: computer-networks-125
course_id: computer_networks
title: "邮件读取协议POP3和IMAP"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第六章：应用层/邮件读取协议POP3和IMAP4.png"
document_role: note
year: 
locator_type: none
---

# 邮件读取协议POP3和IMAP



常用的邮件读取协议有以下两个：

- 邮局协议POP（Post Office Protocol），POP3是其第三个版本，是因特网正式标准。非常简单、功能有限的邮件读取协议。用户只能以下载并删除方式或下载并保留方式从邮件服务器下载邮件到用户方计算机。不允许用户在邮件服务器上管理自己的邮件（例如创建文件夹、对邮件进行分类管理等）。
- 因特网邮件访问协议IMAP（Internet Message Access Protocol），IMAP4是其第四个版本，目前还只是因特网建议标准。功能比POP3强大的邮件读取协议。用户在自己的计算机上就可以操控邮件服务器中的邮箱，就像在本地操控一样，因此IMAP是一个联机协议。

示意：发送方用户代理使用SMTP向发送方邮件服务器发送邮件，服务器之间使用SMTP发送邮件；接收方用户代理使用邮件读取协议POP3或IMAP4从接收方邮件服务器获取邮件。


