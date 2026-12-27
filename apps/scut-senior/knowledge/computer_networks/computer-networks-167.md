---
source_id: computer-networks-167
course_id: computer_networks
title: "香农公式"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第二章：物理层/香农公式.png"
document_role: note
year: 
locator_type: none
---

# 香农公式



## 香农公式
带宽受限且有高斯白噪声干扰的信道的极限信息传输速率：
$$C=W\times \log_2(1+\frac{S}{N})$$
- C：信道的极限信息传输速率（单位 b/s）。
- W：信道带宽（单位 Hz）。
- S：信道内所传信号的平均功率。
- N：信道内的高斯噪声功率。
- S/N：信噪比，使用分贝(dB)作为度量单位。
$$\text{信噪比(dB)}=10\times\log_{10}(\frac{S}{N})\quad(\mathrm{dB})$$

信道带宽或信道中信噪比越大，信息的极限传输速率越高。在实际信道上能够达到的信息传输速率要比该公式的极限传输速率低不少。这是因为在实际信道中，信号还要受到其他一些损伤，如各种脉冲干扰、信号在传输中的衰减和失真等，这些因素在香农公式中并未考虑。


