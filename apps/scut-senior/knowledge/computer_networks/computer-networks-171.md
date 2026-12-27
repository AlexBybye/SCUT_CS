---
source_id: computer-networks-171
course_id: computer_networks
title: "CDMA中码片序列挑选的规则与正交化"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第三章：数据链路层/CDMA中码片序列挑选的规则与正交化.png"
document_role: note
year: 
locator_type: none
---

# CDMA中码片序列挑选的规则与正交化



码片序列的挑选原则如下：
1. 分配给每个站的码片序列必须各不相同，实际常采用伪随机码序列。
2. 分配给每个站的码片序列必须相互正交（规格化内积为0）。
令向量S表示站S的码片序列，令向量T表示其他任何站的码片序列。两个不同站S和T的码片序列正交，就是向量S和T的规格化内积为0：
$$S\cdot T\equiv\frac1m\sum_{i=1}^m S_iT_i=0,\quad S\cdot\bar{T}=0$$
$$S\cdot S\equiv\frac1m\sum_{i=1}^m S_iS_i=\frac1m\sum_{i=1}^m S_i^2=\frac1m\sum_{i=1}^m(\pm1)^2=1,\quad S\cdot\bar S=-1$$


