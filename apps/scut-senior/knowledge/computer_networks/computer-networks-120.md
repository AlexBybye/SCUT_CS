---
source_id: computer-networks-120
course_id: computer_networks
title: "网站cookie"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第六章：应用层/网站cookie.png"
document_role: note
year: 
locator_type: none
---

# 网站cookie



## 使用Cookie在服务器上记录用户信息

万维网服务器：www.bilibili.com；用户主机中的浏览器与服务器使用TCP连接，端口号80。

1. 浏览器发送HTTP请求。
2. 服务器为该客户生成一个唯一的Cookie识别码，并以此为索引在服务器的后端数据库中创建一个项目，用来记录该用户访问该网站的各种信息。
3. 服务器发送HTTP响应，`Set-Cookie: 12345678`。
4. 浏览器将Cookie信息存入文件。
5. 再次访问时，浏览器从文件读取Cookie。
6. 浏览器发送HTTP请求，`Cookie: 12345678`。
7. 服务器根据Cookie识别码就可以识别出该用户，并返回该用户的个性化网页。
8. 服务器发送HTTP响应。


