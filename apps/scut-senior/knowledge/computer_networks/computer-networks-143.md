---
source_id: computer-networks-143
course_id: computer_networks
title: "UDP和TCP的区别"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第五章：运输层/UDP和TCP的区别3.png"
document_role: note
year: 
locator_type: none
---

# UDP和TCP的区别



## 5.3 UDP和TCP的对比
用户数据报协议UDP（User Datagram Protocol）：因特网传输中数据可能丢失、误码；仅仅丢弃，其它什么也不做！网络层向上提供无连接不可靠传输服务，UDP运输层向上提供无连接不可靠传输服务（适用于IP电话、视频会议等实时应用）。
传输控制协议TCP（Transmission Control Protocol）：基于TCP连接的可靠信道，不会出现传输差错（误码、丢失、乱序、重复）。网络层向上提供无连接不可靠传输服务，TCP运输层向上提供面向连接可靠传输服务（适用于要求可靠传输的应用，例如文件传输）。
分层：应用层、运输层、网际层、网络接口层。


