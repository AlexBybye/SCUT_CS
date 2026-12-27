---
source_id: computer-networks-111
course_id: computer_networks
title: "万维网缓存与代理服务器"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第六章：应用层/万维网缓存与代理服务器.png"
document_role: note
year: 
locator_type: none
---

# 万维网缓存与代理服务器



万维网缓存与代理服务器：
- 在万维网中还可以使用缓存机制以提高万维网的效率。
- 万维网缓存又称为Web缓存（Web Cache），可位于客户机，也可位于中间系统上，位于中间系统上的Web缓存又称为代理服务器（Proxy Server）。
- Web缓存把最近的一些请求和响应暂存在本地磁盘中。当新请求到达时，若发现这个请求与暂时存放的请求相同，就返回暂存的响应，而不需要按URL的地址再次去因特网访问该资源。
图：校园网客户→代理服务器（步骤1请求）。代理服务器已有缓存记录Last-Modified、Expires，经R1、R2和因特网向原始服务器发送步骤2请求（If-modified-since: Last-Modified）。若原始对象已更改，则步骤3响应的实体为已更改对象；代理服务器向客户给出步骤4响应。


