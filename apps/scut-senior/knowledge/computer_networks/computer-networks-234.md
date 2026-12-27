---
source_id: computer-networks-234
course_id: computer_networks
title: "数据量和速率（比特率）"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第一章：概论/数据量和速率（比特率）.png"
document_role: note
year: 
locator_type: none
---

# 数据量和速率（比特率）



网络性能指标：速率、带宽、吞吐量、时延、时延带宽积、往返时间、利用率、丢包率。
比特：计算机中数据量的单位，也是信息论中信息量的单位。一个比特就是二进制数字中的一个1或0。
常用数据量单位：8 bit=1 Byte；$KB=2^{10}B$；$MB=K\cdot KB=2^{20}B$；$GB=K\cdot MB=2^{30}B$；$TB=K\cdot GB=2^{40}B$。
速率：连接在计算机网络上的主机在数字信道上传送比特的速率，也称为比特率或数据率。常用单位bit/s (b/s, bps)，$kb/s=10^3b/s$，$Mb/s=10^6b/s$，$Gb/s=10^9b/s$，$Tb/s=10^{12}b/s$。
例1：待发送数据块大小100 MB，网卡发送速率100 Mbps，发送完需要多长时间？严格来说，M的含义不同，不能直接约掉：$$\frac{100\ MB}{100\ Mb/s}=\frac{2^{20}\times8b}{10^6b/s}=8.388608\,s$$ 平时估算可以直接约掉M，结果约为$\frac{B}{b/s}=8s$。


