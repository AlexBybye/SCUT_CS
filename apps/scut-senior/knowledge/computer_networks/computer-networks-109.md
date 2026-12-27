---
source_id: computer-networks-109
course_id: computer_networks
title: "http响应报文"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第六章：应用层/http响应报文.png"
document_role: note
year: 
locator_type: none
---

# http响应报文



HTTP的报文格式：HTTP是面向文本的，其报文中的每一个字段都是一些ASCII码串，并且每个字段的长度都是不确定的。
HTTP响应报文格式：状态行由版本、空格、状态码、空格、短语、CRLF组成；其后为一个或多个首部行（首部字段名: 值 CRLF），再加空白行CRLF，最后实体主体（有些响应报文不用）。CRLF为回车换行。

|响应报文中常见状态行|含义|
|---|---|
|HTTP/1.1 202 Accepted|接受请求|
|HTTP/1.1 400 Bad Request|错误的请求|
|HTTP/1.1 404 Not Found|找不到页面|


