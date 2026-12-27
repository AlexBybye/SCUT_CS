---
source_id: computer-networks-172
course_id: computer_networks
title: "CDMA的应用和为什么要正交"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第三章：数据链路层/CDMA的应用和为什么要正交.png"
document_role: note
year: 
locator_type: none
---

# CDMA的应用和为什么要正交



## 【应用举例】CDMA
假设所有站所发送的码片序列都是同步的，接收站D知道其他各站所特有的码片序列。A发送比特1，即A；B发送比特0，即$\bar B$；C未发送。D接收到$A+\bar B$并判断：
$$ (A+\bar B)\cdot A=A\cdot A+\bar B\cdot A=1+0=1$$
计算结果为数值1，被判断方发送了比特1。
$$ (A+\bar B)\cdot B=A\cdot B+\bar B\cdot B=0+(-1)=-1$$
计算结果为数值−1，被判断方发送了比特0。
$$ (A+\bar B)\cdot C=A\cdot C+\bar B\cdot C=0+0=0$$
计算结果为数值0，被判断方未发送。
参考公式：$S\cdot T=0,\ S\cdot\bar T=0,\ S\cdot S=1,\ S\cdot\bar S=-1$。


