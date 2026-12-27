---
source_id: computer-networks-201
course_id: computer_networks
title: "信道复用——码分复用"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第三章：数据链路层/信道复用——码分复用1.png"
document_role: note
year: 
locator_type: none
---

# 信道复用——码分复用



## 信道复用：码分复用CDM
（其它类别：频分复用FDM、时分复用TDM、波分复用WDM）
- 码分复用CDM是另一种共享信道的方法。实际上，由于该技术主要用于多址接入，人们更常用的名词是码分多址CDMA（Code Division Multiple Access）。
- 同理，频分复用FDM和时分复用TDM同样可用于多址接入，相应的名词是频分多址FDMA（Frequency Division Multiple Access）和时分多址TDMA（Time Division Multiple Access）。
- 在本课程中，我们不严格区分复用与多址的概念。可简单理解如下：
  - 复用是将单一媒体的频带资源划分成很多子信道，这些子信道之间相互独立，互不干扰。从媒体的整体频带资源上看，每个子信道只占用该媒体频带资源的一部分。
  - 多址（更确切地应该称为多点接入）处理的是动态分配信道给用户。这在用户仅仅暂时性地占用信道的应用中是必须的，而所有的移动通信系统基本上都属于这种情况。相反，在信道永久性地分配给用户的应用中，多址是不需要的（对于无线广播或电视广播站就是这样）。
  - 某种程度上，FDMA、TDMA、CDMA可以分别看成是FDM、TDM、CDM的应用。


