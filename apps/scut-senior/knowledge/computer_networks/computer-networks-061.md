---
source_id: computer-networks-061
course_id: computer_networks
title: "OSPF与区域(Area)"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第四章：网络层/OSPF与区域(Area).png"
document_role: note
year: 
locator_type: none
---

# OSPF与区域(Area)



为了使OSPF能够用于规模很大的网络，OSPF把一个自治系统再划分为若干个更小的范围，叫做区域（Area）。

自治系统AS内：
- 区域0.0.0.1：N1–R1–N2，R2接N2、N3；N2 接区域边界路由器R3。
- 主干区域0.0.0.0：R3–R6–R5、R3–R5、R4–R5、R5–R7；R6 至其他自治系统。
- 区域0.0.0.2：R4–N5–R8–N4。
- 区域0.0.0.3：R7–N6–R9，R9接N7、N8。
- R3 将区域0.0.0.1的LSA传入主干，并向区域0.0.0.1转发区域0.0.0.0、0.0.0.2、0.0.0.3的LSA。
- R4 将区域0.0.0.2的LSA传入主干，并向区域0.0.0.2转发区域0.0.0.0、0.0.0.1、0.0.0.3的LSA。
- R7 将区域0.0.0.3的LSA传入主干，并向区域0.0.0.3转发区域0.0.0.0、0.0.0.1、0.0.0.2的LSA。

区域内路由器 IR (internal router)：R1, R2, R8, 49（原图末项写作49，图中对应标注R9）
区域边界路由器 ABR (area border router)：R3, R4, R7
主干路由器 BBR (backbone router)：R3, R4, R5, R6, R7
自治系统边界路由器 ASBR (AS border router)：R6


