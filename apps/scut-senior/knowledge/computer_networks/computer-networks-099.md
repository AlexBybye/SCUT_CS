---
source_id: computer-networks-099
course_id: computer_networks
title: "DHCP中继代理"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第六章：应用层/DHCP中继代理.png"
document_role: note
year: 
locator_type: none
---

# DHCP中继代理



DHCP中继代理：给该路由器配置DHCP服务器的IP地址并使之成为DHCP中继代理！
- Web服务器：IP地址192.168.1.1，子网掩码255.255.255.0，默认网关192.168.1.254，域名www.hnust.cn。
- 路由器接口0：192.168.1.254，掩码255.255.255.0；接口1：192.168.0.254，掩码255.255.255.0。
- DHCP服务器：192.168.0.252/24。
- DNS服务器：192.168.0.253/24，域名www.hnust.cn对应IP地址192.168.1.1。
右侧客户接入网络后发出广播DHCP DISCOVER；中继路由器跨子网向DHCP服务器发送单播DHCP DISCOVER；客户端可以自动获取到IP地址等网络配置信息。


