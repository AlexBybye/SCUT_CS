---
source_id: computer-networks-179
course_id: computer_networks
title: "CSMACA协议的帧间间隔IFS定义"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第三章：数据链路层/CSMACA协议的帧间间隔IFS定义.png"
document_role: note
year: 
locator_type: none
---

# CSMACA协议的帧间间隔IFS定义



## 3.6.4 媒体接入控制——动态接入控制——随机接入
载波监听多址接入/碰撞避免CSMA/CA（Carrier Sense Multiple Access/Collision Avoidance）。帧间间隔IFS（InterFrame Space）：
- 802.11标准规定，所有的站点必须在持续检测到信道空闲一段指定时间后才能发送帧，这段时间称为帧间间隔IFS。
- 帧间间隔的长短取决于该站点要发送的帧的类型：高优先级帧需要等待的时间较短，因此可优先获得发送权；低优先级帧需要等待的时间较长。若某个站的低优先级帧还没来得及发送，而其他站的高优先级帧已发送到信道上，则信道变为忙态，因而低优先级的帧就只能再推迟发送了。这样就减少了发生碰撞的机会。
- 短帧间间隔SIFS（28μs）是最短的帧间间隔，用来分隔开属于一次对话的各帧。一个站点应当能够在这段时间内从发送方式切换到接收方式。使用SIFS的帧类型有ACK帧、CTS帧、由过长的MAC帧分片后的数据帧，以及所有回答AP探询的帧和在PCF方式中接入点AP发送出的任何帧。
- DCF帧间间隔DIFS（128μs），它比短帧间间隔SIFS要长得多，在DCF方式中用来发送数据帧和管理帧。


