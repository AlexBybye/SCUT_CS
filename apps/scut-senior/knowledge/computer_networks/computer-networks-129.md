---
source_id: computer-networks-129
course_id: computer_networks
title: "TCP包序号的确定"
original_file: "学科资料/计算机网络（全英&普通）/图片笔记（开源，来源未知）/第五章：运输层/TCP包序号的确定.png"
document_role: note
year: 
locator_type: none
---

# TCP包序号的确定



答案解析：正确答案1001,1101,1301,1101,1301,1601。

| 包 | 长度 | 序号（SN） |
|---|---:|---|
| 1 | 100 | 1001（ISN+1） |
| 2 | 200 | 1101（1001+100，包1的SN+包1的长度） |
| 3 | 300 | 1301（1101+200，包2的SN+包2的长度） |

| ACK包 | ACK Number |
|---|---:|
| 1 | 1101 |
| 2 | 1301 |
| 3 | 1601 |


