---
source_id: computer-networks-123
course_id: computer_networks
title: "记住A和AAAA"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第六章：应用层/记住A和AAAA.png"
document_role: note
year: 
locator_type: none
---

# 记住A和AAAA



## 域名服务器的主要功能 P481

提供域名解析服务：将域名映射为资源记录（A类型、AAAA类型）。

资源记录格式：Domain_name · Time_to_live · Class · Type · Value。

解析方法：递归解析（recursive）、迭代/反复（iterative）。

| Type | Meaning | Value |
|---|---|---|
| SOA | Start of authority | Parameters for this zone |
| A | IPv4 address of a host | 32-Bit integer |
| AAAA | IPv6 address of a host | 128-Bit integer |
| MX | Mail exchange | Priority, domain willing to accept email |
| NS | Name server | Name of a server for this domain |
| CNAME | Canonical name | Domain name |
| PTR | Pointer | Alias for an IP address |
| SPF | Sender policy framework | Text encoding of mail sending policy |
| SRV | Service | Host that provides it |
| TXT | Text | Descriptive ASCII text |


