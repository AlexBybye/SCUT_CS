---
source_id: computer-networks-190
course_id: computer_networks
title: "PPP的工作状态机"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第三章：数据链路层/PPP的工作状态机.png"
document_role: note
year: 
locator_type: none
---

# PPP的工作状态机



## 工作状态
PPP链路状态转移：
- 静止 → 建立：检测到载波并建立物理层连接。
- 建立 → 静止：LCP配置协商失败。
- 建立 → 鉴别：LCP配置协商成功。配置选项包括：1. 最大帧长；2. 鉴别协议：（1）无需鉴别，（2）口令鉴别协议PAP，（3）挑战握手鉴别协议CHAP。
- 鉴别 → 网络：无需鉴别或鉴别成功。
- 鉴别 → 终止：鉴别失败。
- 网络 → 打开：NCP配置。PPP链路的两端互相交换网络层特定的NCP分组。如果在PPP链路上运行的是IP，则使用IP控制协议IPCP来对PPP链路的每一端配置IP模块（如分配IP地址）。
- 打开：可以进行数据通信。
- 打开 → 终止：出现故障或终止请求。
- 终止 → 静止：载波停止。


