---
source_id: computer-networks-134
course_id: computer_networks
title: "TCP拥塞控制的4个特性"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第五章：运输层/TCP拥塞控制的4个特性.png"
document_role: note
year: 
locator_type: none
---

# TCP拥塞控制的4个特性



## 5.5 TCP的拥塞控制

慢开始（slow-start）、拥塞避免（congestion avoidance）、快重传（fast retransmit）、快恢复（fast recovery）。发送方发送TCP数据报文段，接收方返回TCP确认报文段。

- 发送方维护一个叫做拥塞窗口cwnd的状态变量，其值取决于网络的拥塞程度，并且动态变化。
  - 拥塞窗口cwnd的维护原则：只要网络没有出现拥塞，拥塞窗口就再增大一些；但只要网络出现拥塞，拥塞窗口就减少一些。
  - 判断出现网络拥塞的依据：没有按时收到应当到达的确认报文（即发生超时重传）。
- 发送方将拥塞窗口作为发送窗口swnd，即swnd=cwnd。
- 维护一个慢开始门限ssthresh状态变量：
  - 当cwnd<ssthresh时，使用慢开始算法；
  - 当cwnd>ssthresh时，停止使用慢开始算法而改用拥塞避免算法；
  - 当cwnd=ssthresh时，既可使用慢开始算法，也可使用拥塞避免算法。


