---
source_id: computer-networks-176
course_id: computer_networks
title: "CSMACA协议的信道预约和虚拟载波监听"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第三章：数据链路层/CSMACA协议的信道预约和虚拟载波监听.png"
document_role: note
year: 
locator_type: none
---

# CSMACA协议的信道预约和虚拟载波监听



## 3.6.4 媒体接入控制——动态接入控制——随机接入
载波监听多址接入/碰撞避免CSMA/CA（Carrier Sense Multiple Access/Collision Avoidance）。
CSMA/CA协议的信道预约和虚拟载波监听：
- 除源站和目的站以外的其他各站，在收到CTS帧（或数据帧）后就推迟接入到无线局域网中。这样保证了源站和目的站之间的通信不会受到其他站的干扰。
- 如果RTS帧发生碰撞，源站就收不到CTS帧，需执行退避算法重传RTS报文。
- 由于RTS帧和CTS帧很短，发送碰撞的概率、碰撞产生的开销及本身的开销都很小。而对于一般的数据帧，其发送时延往往大于传播时延（因为是局域网），碰撞概率很大，一旦发生碰撞而导致数据帧重发，则浪费的时间很多，因此用很小的代价对信道进行预约往往是值得的。802.11标准规定了3种供用户选择的情况：使用RTS帧和CTS帧；不使用RTS帧和CTS帧；只有当数据帧的长度超过某一数值时才使用RTS帧和CTS帧。
时序：源站等待DIFS后发RTS，目的站等待SIFS后回CTS，源站等待SIFS发数据帧，目的站等待SIFS回ACK。其他站按虚拟载波监听网络分配向量NAV（NAV指出了信道将被占用的时间）推迟接入。


