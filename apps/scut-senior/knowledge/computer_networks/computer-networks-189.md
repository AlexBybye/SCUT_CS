---
source_id: computer-networks-189
course_id: computer_networks
title: "PPP协议的组成"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第三章：数据链路层/PPP协议的组成.png"
document_role: note
year: 
locator_type: none
---

# PPP协议的组成



PPP协议为在点对点链路传输各种协议数据报提供了一个标准方法，主要由以下三部分构成：
- 对各种协议数据报的封装方法（封装成帧）
- 链路控制协议LCP：用于建立、配置以及测试数据链路的连接
- 一套网络控制协议NCPs：其中的每一个协议支持不同的网络层协议

|层次|支持的协议或链路|
|---|---|
|网络层|TCP/IP中的IP；Novell NetWare网络操作系统中的IPX；Apple公司的AppleTalk|
|数据链路层 PPP|一套网络控制协议NCPs；封装成帧；链路控制协议LCP|
|物理层|面向字节的异步链路；面向比特的同步链路|


