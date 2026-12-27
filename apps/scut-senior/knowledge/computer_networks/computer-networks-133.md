---
source_id: computer-networks-133
course_id: computer_networks
title: "TCP拥塞控制4个特性的例子"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第五章：运输层/TCP拥塞控制4个特性的例子.png"
document_role: note
year: 
locator_type: none
---

# TCP拥塞控制4个特性的例子



TCP拥塞控制曲线：纵轴为拥塞窗口cwnd，横轴为传输轮次。

- 初始ssthresh=16。第0～4轮慢开始，cwnd依次为1、2、4、8、16。
- 第4～12轮拥塞避免，cwnd线性递增：16、17、18、19、20、21、22、23、24。
- 第12轮超时重传：ssthresh更新值1=24/2=12，更新cwnd的值为1。
- 第13～17轮慢开始：cwnd依次为1、2、4、8、12。
- 第17～21轮拥塞避免：12、13、14、15、16。
- 第21轮收到3个重复确认（快重传），随后快恢复：ssthresh更新值2=16/2=8，更新cwnd的值为ssthresh的值。
- 第22～26轮拥塞避免：cwnd依次为8、9、10、11、12。


