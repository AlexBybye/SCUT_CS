---
source_id: computer-networks-077
course_id: computer_networks
title: "无分类地址的IPv4地址"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第四章：网络层/无分类地址的IPv4地址.png"
document_role: note
year: 
locator_type: none
---

# 无分类地址的IPv4地址



## 4.3.4 无分类编址的IPv4地址
CIDR使用“斜线记法”，或称CIDR记法。即在IPv4地址后面加上斜线“/”，在斜线后面写上网络前缀所占的比特数量。
【举例】128.14.35.7/20：网络前缀占用的比特数量20；主机编号占用的比特数量32−20=12。
CIDR实际上是将网络前缀都相同的连续的IP地址组成一个“CIDR地址块”。
我们只要知道CIDR地址块中的任何一个地址，就可以知道该地址块的全部细节：地址块的最小地址、最大地址、地址数量、聚合某类网络（A类、B类或C类）的数量、地址掩码（也可继续称为子网掩码）。


