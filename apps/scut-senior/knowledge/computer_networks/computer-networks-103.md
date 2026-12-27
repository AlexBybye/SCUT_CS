---
source_id: computer-networks-103
course_id: computer_networks
title: "FTP的基本工作原理"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第六章：应用层/FTP的基本工作原理.png"
document_role: note
year: 
locator_type: none
---

# FTP的基本工作原理



## 6.5 文件传送协议FTP：FTP的基本工作原理
主动模式（建立数据通道时，FTP服务器主动连接FTP客户）：
1. FTP客户随机选择临时端口号，主动向FTP服务器熟知端口21建立TCP连接。
2. TCP连接用于传送控制命令。
3. 有数据要传输时，FTP客户通过命令通道告知FTP服务器来与自己的另一个临时端口号建立TCP连接，建立数据通道。
4. FTP服务器使用熟知端口20主动连接客户另一个临时端口。
5. 新TCP连接用于传送数据。
被动模式（建立数据通道时，FTP服务器被动等待FTP客户的连接）：
1. FTP客户随机选择临时端口号，主动向FTP服务器熟知端口21建立TCP连接。
2. TCP连接用于传送控制命令。
3. 有数据要传输时，FTP客户通过命令通道告知FTP服务器开启某个临时端口被动等待TCP连接，建立数据通道。
4. FTP客户另选临时端口，主动向FTP服务器随机选择的临时端口建立TCP连接。
5. 新TCP连接用于传送数据。


