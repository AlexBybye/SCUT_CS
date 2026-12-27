---
source_id: computer-networks-063
course_id: computer_networks
title: "OSPF概述"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第四章：网络层/OSPF概述.png"
document_role: note
year: 
locator_type: none
---

# OSPF概述



## 4.6.3 开放最短路径优先OSPF的基本工作原理
- 开放最短路径优先OSPF（Open Shortest Path First），是为克服RIP的缺点在1989年开发出来的。
  - “开放”表明OSPF协议不是受某一家厂商控制，而是公开发表的。
  - “最短路径优先”是因为使用了Dijkstra提出的最短路径算法SPF。
- OSPF是基于链路状态的，而不像RIP那样是基于距离向量的。
- OSPF采用SPF算法计算路由，从算法上保证了不会产生路由环路。
- OSPF不限制网络规模，更新效率高，收敛速度快。
- 链路状态是指本路由器都和哪些路由器相邻，以及相应链路的“代价”（cost）。
  - “代价”用来表示费用、距离、时延、带宽，等等。这些都由网络管理人员来决定。
- 使用OSPF的每个路由器都会产生链路状态通告LSA（Link State Advertisement）。LSA中包含以下内容：
  - 直连网络的链路状态信息
  - 邻居路由器的链路状态信息
- LSA被封装在链路状态更新分组LSU中，采用洪泛法发送。
- 使用OSPF的每个路由器都有一个链路状态数据库LSDB，用于存储LSA。
- 通过各路由器洪泛发送封装有自己LSA的LSU分组，各路由器的LSDB最终将达到一致。
- 使用OSPF的各路由器基于LSDB进行最短路径优先SPF计算，构建出各自到达其他各路由器的最短路径，即构建各自的路由表。
- OSPF有以下五种分组类型
  - 问候（Hello）分组
  - 数据库描述（Database Description）分组
  - 链路状态请求（Link State Request）分组
  - 链路状态更新（Link State Update）分组
  - 链路状态确认（Link State Acknowledgment）分组
- OSPF在多点接入网络中路由器邻居关系的建立
  - 选举指定路由器DR（designated router）和备用的指定路由器BDR（backup designated router）
  - 所有的非DR/BDR只与DR/BDR建立邻居关系
  - 非DR/BDR之间通过DR/BDR交换信息
- 为了使OSPF能够用于规模很大的网络，OSPF把一个自治系统再划分为若干个更小的范围，叫做区域（Area）。
  - 划分区域的好处就是把利用洪泛法交换链路状态信息的范围局限于每一个区域而不是整个自治系统，这就减少了整个网络上的通信量。


