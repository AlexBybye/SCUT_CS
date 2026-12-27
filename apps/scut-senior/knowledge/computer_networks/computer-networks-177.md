---
source_id: computer-networks-177
course_id: computer_networks
title: "CSMACA协议的信道预约和虚拟载波监听"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第三章：数据链路层/CSMACA协议的信道预约和虚拟载波监听2.png"
document_role: note
year: 
locator_type: none
---

# CSMACA协议的信道预约和虚拟载波监听



## CSMA/CA协议的信道预约和虚拟载波监听
- 除RTS帧和CTS帧会携带通信需要持续的时间，数据帧也能携带通信需要持续的时间，这称为802.11的虚拟载波监听机制。
- 由于利用虚拟载波监听机制，站点只要监听到RTS帧、CTS帧或数据帧中的任何一个，就能知道信道被占用的持续时间，而不需要真正监听到信道上的信号，因此虚拟载波监听机制能减少隐藏站带来的碰撞问题。
图示A、B位于A的作用范围，B、C、D位于C的作用范围，B位于两范围交集，A与C互为隐藏站。A发送数据帧给B；C知道信道将被占用多长时间，在这段时间内不能发送帧。


