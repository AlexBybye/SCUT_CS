---
source_id: computer-networks-110
course_id: computer_networks
title: "http请求报文格式"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第六章：应用层/http请求报文格式.png"
document_role: note
year: 
locator_type: none
---

# http请求报文格式



HTTP的报文格式：HTTP是面向文本的，其报文中的每一个字段都是一些ASCII码串，并且每个字段的长度都是不确定的。
HTTP请求报文：请求行（方法 空格 URL 空格 版本 CRLF），首部行（首部字段名: 值 CRLF，可多行），空行CRLF，实体主体（通常不用）。CRLF是回车换行。
请求示例：
```
GET /index.htm HTTP/1.1
Host: www.hnust.cn
Connection: close
User-Agent: Mozilla/5.0
Accept-Language: cn

```
请求行指明方法GET、URL、HTTP版本；Host首部行指明服务器域名；Connection首部行告诉服务器发送完请求的文档后就可释放连接；User-Agent告诉服务器浏览器类型及版本；Accept-Language表示用户更希望优先得到中文版文档。报文最后还有一个空行。
Chrome浏览器（客户进程）与Nginx服务器（服务器进程）经TCP连接、端口80交换HTTP请求报文和响应报文。


