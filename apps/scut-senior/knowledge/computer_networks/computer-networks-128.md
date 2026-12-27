---
source_id: computer-networks-128
course_id: computer_networks
title: "RTO的计算"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第五章：运输层/RTO的计算.png"
document_role: note
year: 
locator_type: none
---

# RTO的计算



## 5.6 TCP超时重传时间的选择

RFC6298建议使用下式计算超时重传时间RTO：

$$RTO=RTT_S+4\times RTT_D$$

加权平均往返时间 $RTT_S$：

$$RTT_{S1}=RTT_1$$
$$\text{新的 }RTT_S=(1-\alpha)\times\text{旧的 }RTT_S+\alpha\times\text{新的 RTT 样本}$$
$$0\le\alpha<1$$

RFC6298推荐 $\alpha=1/8=0.125$。

RTT偏差的加权平均 $RTT_D$：

$$RTT_{D1}=RTT_1\div2$$
$$\text{新的 }RTT_D=(1-\beta)\times\text{旧的 }RTT_D+\beta\times|RTT_S-\text{新的 RTT 样本}|$$
$$0\le\beta<1$$

RFC6298推荐 $\beta=1/4=0.25$。


