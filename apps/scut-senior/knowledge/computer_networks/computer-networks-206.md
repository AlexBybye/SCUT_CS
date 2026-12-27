---
source_id: computer-networks-206
course_id: computer_networks
title: "停止等待协议的信道利用率"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第三章：数据链路层/停止等待协议的信道利用率.png"
document_role: note
year: 
locator_type: none
---

# 停止等待协议的信道利用率



## 停止-等待协议SW
（对照回退N帧协议GBN、选择重传协议SR）
停止-等待协议的信道利用率：
$$U=\frac{T_D}{T_D+RTT+T_A}$$
发送方发送数据分组的时间为 $T_D$，往返时延为 $RTT$，接收方发送确认分组的时延为 $T_A$。完成一次数据发送和确认后再开始下一次数据发送。

假设信道长度2000km，数据分组长度1500B，发送速率10Mbit/s。（忽略 $T_A$，因为 $T_A$ 一般都远小于 $T_D$。）
$$U\approx\frac{T_D}{T_D+RTT}=\frac{\frac{1500\times8\text{ bit}}{10\times10^6\text{ bit/s}}}{\frac{1500\times8\text{ bit}}{10\times10^6\text{ bit/s}}+\frac{2000\times10^3\text{ m}}{2\times10^8\text{ m/s}}\times2}=\frac{1.2\text{ ms}}{1.2\text{ ms}+20\text{ ms}}\approx5.66\%$$
若提高发送速率到100Mb/s：
$$U\approx\frac{\frac{1500\times8\text{ bit}}{100\times10^6\text{ bit/s}}}{\frac{1500\times8\text{ bit}}{100\times10^6\text{ bit/s}}+\frac{2000\times10^3\text{ m}}{2\times10^8\text{ m/s}}\times2}=\frac{0.12\text{ ms}}{0.12\text{ ms}+20\text{ ms}}\approx0.6\%$$

- 当往返时延RTT远大于数据帧发送时延TD时（例如使用卫星链路），信道利用率非常低。
- 若出现重传，则对于传送有用的数据信息来说，信道利用率还要降低。
- 为了克服停止-等待协议的信道利用率很低的缺点，就产生了另外两种协议，即后退N帧协议GBN和选择重传协议SR。


