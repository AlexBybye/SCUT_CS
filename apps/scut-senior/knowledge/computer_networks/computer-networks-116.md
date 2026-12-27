---
source_id: computer-networks-116
course_id: computer_networks
title: "域名解析的过程一般先有递归解析（图左），再有迭代解析"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第六章：应用层/域名解析的过程一般先有递归解析（图左），再有迭代解析.png"
document_role: note
year: 
locator_type: none
---

# 域名解析的过程一般先有递归解析（图左），再有迭代解析



## 递归查询（递归解析、迭代/反复解析）

Flits.cs.vu.nl 想查询 noise.cs.uchicago.edu 的IP地址。

1. 发起方 flits.cs.vu.nl → 本地名称服务器（cs.vu.nl）：noise.cs.uchicago.edu。
2. 本地服务器 → 根名称服务器（a.root-servers.net）：query。
3. 根服务器 → 本地服务器：edu。
4. 本地服务器 → edu名称服务器（a.edu-servers.net）：query。
5. edu服务器 → 本地服务器：uchicago.edu。
6. 本地服务器 → 芝加哥大学名称服务器：query。
7. 芝加哥大学名称服务器 → 本地服务器：cs.uchicago.edu。
8. 本地服务器 → 芝加哥大学计算机系名称服务器：query。
9. 计算机系名称服务器 → 本地服务器：128.135.24.19。
10. 本地服务器 → 发起方：128.135.24.19。


