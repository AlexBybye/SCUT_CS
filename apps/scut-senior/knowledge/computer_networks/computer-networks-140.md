---
source_id: computer-networks-140
course_id: computer_networks
title: "TCP超时重传时间选择之RTTs"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第五章：运输层/TCP超时重传时间选择之RTTs.png"
document_role: note
year: 
locator_type: none
---

# TCP超时重传时间选择之RTTs



## 5.6 TCP超时重传时间的选择
A、B已建立TCP连接。A先后发送TCP数据报文段0、1，B分别返回TCP确认报文段0、1，测得往返时间RTT0、RTT1。
- 不能直接使用某次测量得到的RTT样本来计算超时重传时间RTO。
- 利用每次测量得到的RTT样本，计算加权平均往返时间RTT_s（又称为平滑的往返时间）。
$$RTT_{s1}=RTT_1$$
$$新的RTT_s=(1-\alpha)\times旧的RTT_s+\alpha\times新的RTT样本$$
在上式中，$0\leq\alpha<1$：
若 $\alpha$ 很接近于0，则新RTT样本对RTT_s的影响不大；若 $\alpha$ 很接近于1，则新RTT样本对RTT_s的影响较大；已成为建议标准的RFC6298推荐的 $\alpha$ 值为1/8，即0.125。
- 用这种方法得出的加权平均往返时间RTT_s就比测量出的RTT值更加平滑。
- 显然，超时重传时间RTO应略大于加权平均往返时间RTT_s。


