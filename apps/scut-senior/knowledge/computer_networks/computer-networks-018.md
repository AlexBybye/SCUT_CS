---
source_id: computer-networks-018
course_id: computer_networks
title: "TCP滑动窗口大小选择"
original_file: "学科资料/计算机网络（全英&普通）/自测题目及解答/TCP滑动窗口大小选择.png"
document_role: note
year: 
locator_type: none
---

# TCP滑动窗口大小选择



考虑一个RTT为20 ms的TCP连接。假设网络容量是10 Mbps，数据段长是1000 Bytes。如果要充分利用网络容量，所需的滑动窗口大小是多少？

- A. 400 kilobits
- B. 200 kilobits
- C. 25000 packets
- D. 400 packets

【B】最佳窗口大小 $W=2BD=B\times RTT$（其中 $D$ 是单向延迟，$RTT=2D$）。对于这个问题，

$$W=0.02\times10000000\ \mathrm{bits}=200\ \mathrm{kbits}=25\ \mathrm{kBytes}=25\ \mathrm{packets}.$$


