---
source_id: computer-networks-215
course_id: computer_networks
title: "数据包转发过程中IP地址与MAC地址的变化"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第三章：数据链路层/数据包转发过程中IP地址与MAC地址的变化.png"
document_role: note
year: 
locator_type: none
---

# 数据包转发过程中IP地址与MAC地址的变化



数据包转发过程中IP地址与MAC地址的变化情况。
拓扑：H1(IP1,MAC1)—R1左(IP3,MAC3)/右(IP4,MAC4)—R2左(IP5,MAC5)/右(IP6,MAC6)—H2(IP2,MAC2)。各段链路中IP数据报均保持IP1→IP2，帧地址分别为MAC1→MAC3、MAC4→MAC5、MAC6→MAC2。
数据包转发过程中源IP地址和目的IP地址保持不变；源MAC地址和目的MAC地址逐个链路（或逐个网络）改变。


