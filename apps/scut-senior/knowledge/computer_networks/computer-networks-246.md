---
source_id: computer-networks-246
course_id: computer_networks
title: "令牌桶计算"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/一些题目/令牌桶计算.png"
document_role: note
year: 
locator_type: none
---

# 令牌桶计算



1. (1) 主机能以10Mb/s全速发送数据的最大可能的时间发生在令牌桶满载的时候，现已知：令牌桶容量 $S=20\mathrm{Mb}$，主机平均速率为 $\rho=2\mathrm{Mb/s}$，信道速率为 $C=10\mathrm{Mb/s}$。

设全速发送数据的最大时间为 $T_{\max}$，依题意，应有：

$$S+\rho T_{\max}=CT_{\max}$$
$$T_{\max}=C/(r-\rho)=20/(10-2)=2.5\mathrm{s}$$

即为2.5秒。（原图第二式的符号写作 $C/(r-\rho)$，按数值计算实际为令牌桶容量除以发送速率与令牌生成速率之差。）

(2) 主机能以10Mb/s发送的最大数据量 $V_{\max}$ 为：

$$V_{\max}=T_{\max}\times C=2.5\mathrm{s}\times10\mathrm{Mb/s}=25\mathrm{M(bits)}.$$


