---
source_id: computer-networks-112
course_id: computer_networks
title: "万维网计算题"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第六章：应用层/万维网计算题.png"
document_role: note
year: 
locator_type: none
---

# 万维网计算题



【修改自2011年 题47 第（3）问】假设HTTP1.1协议以持续的非流水线方式工作，一次请求-响应的时间为RTT，rfc.html页面引用了2个JPEG小图像，则浏览器从开始建立TCP连接到收到全部内容为止，需要多少个RTT？
【解析】时间线：TCP三报文握手建立连接（1RTT）；请求rfc.html并响应（1RTT）；请求第一个JPEG并响应（1RTT）；请求第二个JPEG并响应（1RTT）；总计4RTT。
持续连接方式：服务器发送响应后仍保持连接，使同一客户和该服务器可以继续在这条连接上传送后续HTTP请求报文和响应报文。非流水线方式：只有收到上一个请求的响应，才能发送下一个请求。


