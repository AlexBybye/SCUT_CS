---
source_id: computer-networks-142
course_id: computer_networks
title: "UDP和TCP的区别"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第五章：运输层/UDP和TCP的区别2.png"
document_role: note
year: 
locator_type: none
---

# UDP和TCP的区别



UDP（User Datagram Protocol）是面向应用报文的：发送方应用进程交付多个独立的应用层报文，UDP为每个报文添加UDP首部，形成各自独立的数据报；接收方UDP移除首部后向应用进程逐个递交应用层报文。
TCP（Transmission Control Protocol）是面向字节流的：发送方应用进程逐字节交付数据，TCP缓存后按段组织发送；接收方TCP重组后按字节流向应用进程递交数据。图示发送字节编号21、20、19…，缓存18、17、16、15、14，分段举例13、12、11；10、9等，接收方缓存5、4，向应用交付0、1、2、3。


