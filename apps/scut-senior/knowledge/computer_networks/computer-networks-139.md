---
source_id: computer-networks-139
course_id: computer_networks
title: "TCP的拥塞控制之慢开始和拥塞避免"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第五章：运输层/TCP的拥塞控制之慢开始和拥塞避免.png"
document_role: note
year: 
locator_type: none
---

# TCP的拥塞控制之慢开始和拥塞避免



## 5.5 TCP的拥塞控制
慢开始（slow-start）｜拥塞避免（congestion avoidance）｜快重传（fast retransmit）｜快恢复（fast recovery）。
图示横轴传输轮次，纵轴拥塞窗口cwnd。初始ssthresh=16。轮次0–4的cwnd依次为1、2、4、8、16（慢开始）；轮次4–12为16、17、18、19、20、21、22、23、24（拥塞避免）。
重传计时器超时，判断网络很可能出现了拥塞：
1. 将ssthresh值更新为发生拥塞时cwnd值的一半，即12。
2. 将cwnd值减少为1，并重新开始执行慢开始算法。
轮次13–17的cwnd为1、2、4、8、12；轮次17–21为12、13、14、15、16（拥塞避免）。
- “慢开始”是指一开始向网络注入的报文段少，并不是指拥塞窗口cwnd增长速度慢。
- “拥塞避免”并非指完全能够避免拥塞，而是指在拥塞避免阶段将拥塞窗口控制为按线性规律增长，使网络比较不容易出现拥塞。


