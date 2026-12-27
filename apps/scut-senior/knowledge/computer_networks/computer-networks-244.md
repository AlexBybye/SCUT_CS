---
source_id: computer-networks-244
course_id: computer_networks
title: "Nagle算法和Clark算法"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/一些题目/Nagle算法和Clark算法.png"
document_role: note
year: 
locator_type: none
---

# Nagle算法和Clark算法



TCP的传输策略：

- Nagle算法：当数据以每次一个字节方式进去发送方时，发送方第一次只发送一个字节，然后将其余的字节缓冲起来，直到第一个字节被确认时，再将缓冲区里的数据发送出去。
- Clark算法：禁止接收方发送只有一个字节的窗口更新数据段。它必须等待一段时间，直到有了一定数量的可用空间之后再告知对方。


