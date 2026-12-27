---
source_id: computer-networks-102
course_id: computer_networks
title: "FTP传输命令时所用的连接"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第六章：应用层/FTP传输命令时所用的连接.png"
document_role: note
year: 
locator_type: none
---

# FTP传输命令时所用的连接



【2009年 题40】FTP客户和服务器间传递FTP命令时，使用的连接是（A）。
A.建立在TCP之上的控制连接；B.建立在TCP之上的数据连接；C.建立在UDP之上的控制连接；D.建立在UDP之上的数据连接。
【解析】FTP客户和服务器之间要建立以下两个并行的TCP连接：一个是控制连接，在整个会话期间一直保持打开，用于传送FTP相关控制命令；另一个是数据连接，用于文件传输，在每次文件传输时才建立，传输结束就关闭。


