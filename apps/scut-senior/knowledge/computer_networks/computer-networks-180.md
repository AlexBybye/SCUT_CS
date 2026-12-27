---
source_id: computer-networks-180
course_id: computer_networks
title: "CSMACA协议的退避算法"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第三章：数据链路层/CSMACA协议的退避算法.png"
document_role: note
year: 
locator_type: none
---

# CSMACA协议的退避算法



## CSMA/CA协议的退避算法
时间轴上五个站点A、B、C、D、E的帧发送顺序：A→C→D→E→B。
- A最先发送帧，其他站点在其发送期间产生发送需求。
- A发送结束后等待DIFS，B、C、D开始各自退避，C的退避最早结束，C发送帧；B、D冻结剩余退避时间。
- C发送结束并经过DIFS后，B、D解冻继续，E也进入退避，D最先完成并发送；B、E冻结剩余退避时间。
- D发送结束并经过DIFS后解冻继续，E先完成退避并发送帧，B冻结。
- E发送结束并经过DIFS后，B解冻并发送；发送后再次等待DIFS并退避。
图中各灰色框标示冻结剩余退避时间、冻结或解冻后的阶段，各蓝色框为数据帧。


