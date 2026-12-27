---
source_id: computer-organization-022
course_id: computer_organization
title: "微信图片_202504141123132"
original_file: "学科资料/计算机组成原理/计组平时重难点内容/微信图片_202504141123132.png"
document_role: note
year: 2025
locator_type: none
---

# 微信图片_202504141123132



2、写出每个机器周期必需发送的微操作控制信号序列。
取指令公操作：M0 PC→IB，IB→AR，PC+1；M1 MEMR#（内存读），IB→IR，J1#。
ADD：ADD·M2 PC→IB，IB→AR，PC+1；ADD·M3 MEMR#，IB→ALU；ADD·M4 Ri→IB，IB→ALU；ADD·M5 ALU(F=A+B)，IB→Ri。
JMP：JMP·M2 PC→IB，IB→AR，PC+1；JMP·M3 MEMR#，IB→ALU；JMP·M4 ALU(F=A)，IB→PC。
3、综合所有的微操作控制信号，优化和实现。即对于某一个微操作控制信号，将上述列表中凡是在冒号右边出现该信号的机器周期，把其左边的条件（与项）作为一个或项，全部进行或运算，即得到该微操作控制信号的逻辑函数。图中前一组公式有弹框部分遮挡；按前述可见控制序列可整理为 PC→IB、IB→AR、PC+1 的条件均有 M0+ADD·M2+JMP·M2；MEMR含M1+ADD·M3+JMP·M3；IB→IR含M1；IB→ALU含ADD·M3+ADD·M4+JMP·M3；Ri→IB含ADD·M4。弹框可见：ALU(+)→Ri=ADD·M5+……；ALU→PC=JMP·M4+……；ALU(F=A+B)=ADD·M5+……；IB→Ri=ADD·M5+……；ALU(F=A)=JMP·M4+……；IB→PC=JMP·M4+……。若某个微操作控制信号必须在某个机器周期内的Tn时刻有效，则表达式还要“与”Tn时钟周期信号。对逻辑函数优化，使逻辑电路最简，用硬件电路实现。
硬布线控制器与微程序控制器比较：
|比较内容|微程序控制器|硬布线控制器|
|---|---|---|
|工作原理|微操作控制信号事先以微程序的形式存放在控存中，执行指令时读出即可|微操作控制信号由组合逻辑电路根据当前指令码、状态和时序即时产生|
|执行速度|慢|快|
|规整性|较规整|繁琐、不规整|
|应用场合|CISC CPU|RISC CPU|
|易扩充性|易扩充修改|困难|


