---
source_id: computer-organization-018
course_id: computer_organization
title: "微信图片_20250414112235"
original_file: "学科资料/计算机组成原理/计组平时重难点内容/微信图片_20250414112235.jpg"
document_role: note
year: 2025
locator_type: none
---

# 微信图片_20250414112235



4、为微指令分配微地址。
01H：PC→AR，PC+1；02H：MEM→IP（图中如此），分支ADD/JMP。
ADD分支：20H（PC→AR，PC+1）→04H（MEM→DA1）→05H（R0→DA2）→06H（DA1+DA2→R0）→01H。
JMP分支：21H（PC→AR，PC+1；部分字被地址标签盖住）→07H（MEM→PC）→01H。
四、微程序设计技术：（一）控制字段的编码方法；（二）下址字段的设计方法；（三）微指令格式的类型；（四）控制存储器和动态微程序设计；（五）毫微程序设计。


