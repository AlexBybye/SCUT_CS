---
source_id: computer-networks-166
course_id: computer_networks
title: "编码方式（重点）"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第二章：物理层/编码方式（重点）.png"
document_role: note
year: 
locator_type: none
---

# 编码方式（重点）



## 2.4 编码与调制——常用编码
比特流：10010111。下表每对字母表示一个码元的前后半位电平（H高、L低、Z零）。
|编码|1|0|0|1|0|1|1|1|
|---|---|---|---|---|---|---|---|---|
|不归零|HH|LL|LL|HH|LL|HH|HH|HH|
|归零|HZ|LZ|LZ|HZ|LZ|HZ|HZ|HZ|
|曼彻斯特|HL|LH|LH|HL|LH|HL|HL|HL|
|差分曼彻斯特|HL|HL|HL|LH|LH|HL|LH|HL|
不归零编码存在同步问题；归零编码自同步、编码效率低；曼彻斯特编码（传统以太网，10Mb/s）在码元中间时刻的跳变既表示时钟，又表示数据。差分曼彻斯特编码：1. 跳变仅表示时钟；2. 码元开始处电平是否发生变化表示数据。


