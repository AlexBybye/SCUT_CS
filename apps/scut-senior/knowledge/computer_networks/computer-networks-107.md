---
source_id: computer-networks-107
course_id: computer_networks
title: "SMTP的工作原理"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第六章：应用层/SMTP的工作原理.png"
document_role: note
year: 
locator_type: none
---

# SMTP的工作原理



简单邮件传送协议SMTP（Simple Mail Transfer Protocol）的基本工作原理：发送方邮件服务器周期性对邮件缓存扫描（例如30分钟），若发现邮件则与接收方邮件服务器建立TCP连接（使用熟知端口号25）。SMTP客户可发出14条SMTP命令，服务器有21种SMTP应答。
1. 服务器主动推送服务就绪应答220。
2. 客户端向服务器说明身份，告知自己SMTP服务器的域名：HELO hnust.edu.cn；若有效，服务器返回250。
3. 客户端告知邮件来自何方：MAIL FROM: <jgao1@hnust.edu.cn>；若合理，返回250，否则其他错误代码。
4. 客户端告诉服务器邮件去往何地：RCPT TO: <收件人地址>；若邮箱存在，返回250，否则其他错误代码。
5. 客户端通知准备发送邮件内容：DATA；若准备好接收，返回354，否则其他错误代码。
6. 客户端发送<邮件内容>，发送完毕还要发送结束符“.”；若收件成功，返回250，否则其他错误代码。
7. 客户端请求断开连接：QUIT；服务器返回221表示接受请求并主动断开连接。


