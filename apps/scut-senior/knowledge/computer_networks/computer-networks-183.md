---
source_id: computer-networks-183
course_id: computer_networks
title: "CSMA协议的信道利用率"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第三章：数据链路层/CSMA协议的信道利用率.png"
document_role: note
year: 
locator_type: none
---

# CSMA协议的信道利用率



## CSMA/CD协议——信道利用率
时间轴：可能发生多次碰撞，进行多次退避，每个争用期$2\tau$，之后发送成功占用信道时间$T_0+\tau$；发送一帧所需平均时间包含这些争用期、发送时间及尾部传播时延。
考虑以下理想情况：
- 各主机发送帧都不会产生碰撞；
- 总线一旦空闲就有某个主机立即发送帧；
- 发送一帧占用总线时间为$T_0+\tau$，而帧本身的发送时间是$T_0$。
极限信道利用率
$$S_{max}=\frac1{1+a},\qquad a=\frac{\tau}{T_0}.$$
参数a的值尽量小，以提高信道利用率。以太网端到端的距离受到限制（$\tau$减小）；以太网帧的长度应尽量长些（$T_0$增大）。


