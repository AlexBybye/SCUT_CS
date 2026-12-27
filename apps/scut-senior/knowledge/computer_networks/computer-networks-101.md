---
source_id: computer-networks-101
course_id: computer_networks
title: "DHCP的工作过程"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第六章：应用层/DHCP的工作过程.png"
document_role: note
year: 
locator_type: none
---

# DHCP的工作过程



## 6.3 动态主机配置协议DHCP：DHCP的工作过程
DHCP服务器1与服务器2均使用UDP 67，DHCP客户使用UDP 68。

|阶段|报文|源IP地址|目的IP地址|
|---|---|---|---|
|寻找DHCP服务器|DISCOVER|0.0.0.0|255.255.255.255|
|提供IP地址租用|OFFER|DHCP服务器1或2|255.255.255.255|
|接受IP地址租约|REQUEST|0.0.0.0|255.255.255.255|
|确认IP地址租约|ACK|选中的DHCP服务器1|255.255.255.255|
服务器1使用ARP确保所选IP地址未被网络中其他主机占用。客户使用ARP检测所分配的IP地址是否已被占用：若被占用，给DHCP服务器发送DHCP DECLINE报文撤销IP地址租约，并重新发送DHCP DISCOVER报文；若未被占用，可以使用租约中的IP地址与网络其他主机通信。
IP地址续约：经过0.5倍租用期，客户以租用地址为源IP，向DHCP服务器1发送DHCP REQUEST。情况1：收到ACK（源DHCP服务器1、目的租用地址），得到新的租用期；情况2：收到NACK（同样源、目的），立即停止使用租用IP并重新发送DHCP DISCOVER；情况3：不响应，在0.875倍租用期后再次发送DHCP REQUEST（图中目的地址仍标注DHCP服务器1）。若达到全部租用期仍未完成续约，立即停止使用并重新发送DHCP DISCOVER报文。图中另有随时解除IP地址租约：DHCP RELEASE，源0.0.0.0、目的255.255.255.255（按原图标注）。


