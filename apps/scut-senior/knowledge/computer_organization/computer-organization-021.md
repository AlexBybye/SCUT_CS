---
source_id: computer-organization-021
course_id: computer_organization
title: "微信图片_202504141123131"
original_file: "学科资料/计算机组成原理/计组平时重难点内容/微信图片_202504141123131.png"
document_role: note
year: 2025
locator_type: none
---

# 微信图片_202504141123131



硬布线控制器设计举例：设计实现ADD和JMP指令的硬布线控制器。ADD和JMP均为二字节指令；ADD指令的第一个字是操作码和寄存器地址，第二个字是立即数；JMP指令第一个字是操作码，第二个字是转移的直接地址。
表7-1 存放在存储器中的二条指令内容：
|指令地址|指令机器码|助记符/用途|
|---|---|---|
|0000 0100|0101 0000|ADD R0,06H|
|0000 0101|0000 0110|立即数|
|0000 0110|1000 0000|JMP 04H|
|0000 0111|0000 0100|转移地址|
1、首先列出ADD和JMP指令的执行过程。
ADD：M0 PC→AR，PC+1→PC（取指令地址）；M1 RAM→IR，J1#（取指令并译码）；ADD·M2 PC→AR，PC+1→PC（取指令第二字地址）；ADD·M3 RAM→ALU（取数据）；ADD·M4 Ri→ALU（送寄存器数据）；ADD·M5 ALU(+)→Ri（计算并存结果）。
JMP：M0 PC→AR，PC+1→PC；M1 RAM→IR，J1#；JMP·M2 PC→AR，PC+1→PC（取指令第二字地址）；JMP·M3 RAM→ALU（取转移地址）；JMP·M4 ALU→PC（执行转移）。


