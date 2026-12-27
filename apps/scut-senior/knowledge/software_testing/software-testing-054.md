---
source_id: software-testing-054
course_id: software_testing
title: "ST 讲义（五）测试文档、静态测试与软件维护"
original_file: "学科资料/软件测试与质量保证/笔记（Lin是计院的笔记，其余来自软院兄弟们）/BomLook/ST 讲义（五）测试文档、静态测试与软件维护.docx"
document_role: note
year: 
locator_type: none
---

# ST 讲义（五）测试文档、静态测试与软件维护

**ST 讲义（五）测试文档、静态测试与软件维护**

**Ch6 测试文档**

**Test Plan 测试计划**

**什么是测试计划？**
- **测试计划**是一个描述软件测试**范围以及行为**的**文档。**这是在项目中**正式地测试**任意的软件/产品的**基础**
- 范围、方法、资源以及日程的试验活动
- **Master Test Plan（主要测试计划）**：针对一个项目/产品的一个单独的高层级测试计划，它统一了所有其他测试计划
- Testing Level Specific（测试级别特定）：针对每一层的测试设计测试计划
- 单元测试计划 —— 集成测试计划 —— 系统测试计划 —— 验收测试计划
- Testing Type Specific（测试类型特定）：针对特定领域进行测试
- 性能测试计划 —— 安全测试计划

**测试计划流程是什么样的？【2025 PPT 7 - 13】**

1.  **定义测试策略**

2.  **定义测试系统**

3.  **预估测试成本**

4.  **准备并回顾测试计划**

**Test Case 测试用例**

**什么是测试用例？**
- **测试用例**是由文档整理出来的一系列：**前置条件（前置需求）、流程（输入/行为）、后置条件（预期输出）**。这些内容都是测试人员用来决定系统是否符合需求或者是否正确运行的。
- 一个测试用例可以有一个或者多个**测试脚本（test scripts）**
- 测试脚本是用于执行测试的一系列指令
- 一个测试用例的集合被称为**测试包 (test suite)**



TEST PLAN（测试计划）包含 TEST SUITE A、B、C 三套测试集合。每个集合内有三个测试用例：
- TEST SUITE A：TEST CASE A1、A2、A3
- TEST SUITE B：TEST CASE B1、B2、B3
- TEST SUITE C：TEST CASE C1、C2、C3
每个 TEST CASE 均对应独立 TEST SCRIPT，并连接一个 TEST DATA（圆柱体图标）。



**Bug Report 故障报告/缺陷报告**

**什么是故障报告？**
- 一个用于**指出软件究竟出了什么问题的信息**的文档
- 它列出了原因或看到的错误，以指出什么被视为错误，还包括请求 和/或 如何解决它的详细信息。
- 清晰、可执行、易于完成
- 写故障报告（缺陷报告）的目的是  **get bugs fixed**

“This is what we have, this is what we should have instead, so fix it.”

“这是我们拥有的，**（但）**这**（才）**是我们应该拥有的，所以修复它。”

**BUG Report 的特征？【2025 PPT 17 - 23】**

**Test Summary Report 测试总结报告**

**什么是测试总结报告？**
- 测试总结报告是在测试项目结束时或测试完成后准备的**重要可交付成果（important deliverable）**。
- 测试总结报告的主要目的是**向项目干系人**去**解释**项目中**关于被执行测试的**各种细节以及活动。

After performing  **exhaustive testing**,  **publishing the test results, metrics, best practices, lessons learned, conclusions on ‘Go Live’ etc**. are extremely important to produce that as evidence for the Testing performed and the Testing conclusion.

在进行**详尽的测试**后，发布**测试结果、指标、最佳实践、经验教训、“上线”结论**等对于作为测试执行和测试结论的证据非常重要。

**测试总结报告包含了什么？【2025 PPT 29 及以后】**

**Ch10 静态测试**

**考试范围 2025 PPT 1 - 15**

**请注意，静态测试不考 Static Program Analysis**

**什么是静态测试？**

Static testing is the process of carefully and methodically reviewing and analyzing the software for bugs without executing it. （静态测试是不执行代码、而是仔细地且**有条不紊地（methodically）**回顾且分析软件，从而找到 BUGS 的流程）

这种测试非常有价值并且相比于基于执行的测试有好处。**根据研究，大量的错误可以通过静态测试被发现。**

从成本和生产力的角度来看，这种测试很有好处，因为错误很早被发现（并且纠正），且相比基于执行的测试来说更节省时间。

**Code Review / 代码评审**

**代码评审的重要元素**
- 发现问题
- 发现软件的问题，比如说忽略的条目，错误等
- 遵守规则
- 被评审的代码量，以及被评审的代码将要被花费的时间等
- 准备
- 为了贡献评审，每一个参与者应该提前做准备
- 书写报告
- 总结审查结果，向开发团队提供报告。

文贵被告

**非正式的代码评审**

Ø 同行评审

§ 一小群非正式的程序员和/或测试人员充当审阅者。

§ 参与者应遵循4个基本要素，即使审查是非正式的。

Ø 演练

§ 一个更正式的过程，代码的作者将代码正式地呈现给一小群程序员和/或测试人员。

§ 作者逐行阅读代码解释它的作用，审阅者倾听并提出问题。

§ 参与者应遵循4个基本要素。



## 正式代码检查
- 检查比走过场更全面。
  - 代码呈现器不是代码的作者。
  - 其他参与者是检查员。
  - 有一个主持人来确保规则得到遵守，会议顺利进行。
- 检查后，会编写一份报告。程序员然后进行更改，如有必要，进行重新检查。
- 正式的代码审查在查找代码和设计中的错误方面是有效的，并且越来越受欢迎。



**代码评审检查表**

**数据引用错误**

扩展知识，什么叫 OFF-BY-ONE 错误？



**Off-by-One 错误**是在循环和数组处理时经常出现的错误，可能会导致程序崩溃或数据错误。本文将详细介绍这种错误的成因、如何识别、预防和修复的方法。希望通过这篇文章，大家能够提高代码的健壮性，避免常见的编程陷阱。Off-by-One 错误是编程中常见的逻辑错误之一，尤其是在处理循环和数组时。由于索引从 0 开始，很多开发者在编写代码时容易忽略边界条件，从而导致这种错误。

Off-by-One Error: 编码中的常见陷阱 ⚠ - 腾讯云
cloud.tencent.com/developer/article/2469218





## Code review checklist: Data reference errors
- Is an un-initialized variable referenced?（未初始化？）
- Are array subscripts integer values and are they within the array's bounds?（数组越界？）
- Are there off-by-one errors in indexing operations or references to arrays?（下标O1错误？）
- Is a variable used where a constant would work better?（常量更好？）
- Is a variable assigned a value that's of a different type than the variable?（不同类型？）
- Is memory allocated for referenced pointers?（引用指针？）
- Are data structures that are referenced in different functions defined identically?（数据结构 Node）



Are data structures that are referenced in different functions defined identically? 不同函数中引用的数据结构定义是否相同？（比如说 Node 在链表、二叉树、N 叉树、图的定义是不同的）

**数据声明错误**



## Code review checklist: Data declaration errors
- Are the variables assigned correct length, type, storage class?（变量被分配了正确长度、类型、存储类？）
  - E.g. should a variable be declared a string instead of an array of characters? （用 String 还是 char[]？）
- If a variable is initialized at its declaration, is it properly initialized and consistent with its type?（声明、初始化是否一致？）
- Are there any variable with similar names?（是否重名？）
- Are there any variables declared that are never referenced or just referenced once (should be a constant)?（变量永未被引用/只引用一次？）
- Are all variables explicitly declared within a specific module?



Are all variables explicitly declared within a specific module? 所有变量都在特定模块中显式声明吗？

**计算错误**



## Code review checklist: Computation errors
- Do any calculations that use variables have different data types?（不同数据类型？）
  - E.g., add a floating-point number to an integer
- Do any calculations that use variables have the same data type but are different size?（同样数据类型+不同大小？）
  - E.g., add a long integer to a short integer
- Are the compiler's conversion rules for variables of inconsistent type or size understood?（编译器转换是否成功？）
- Is overflow or underflow in the middle of a numeric calculation possible?（上溢下溢？）
- Is it ever possible for a divisor/modulus to be 0?（除0错误？）
- Can a variable's value go outside its meaningful range?（业务是否有意义？）
  - E.g., can a probability be less than 0% or greater than 100%?
- Are parentheses needed to clarify operator presence rules?（是否要括号明晰优先级？）



**对比错误**



## Code review checklist: Comparison errors
- Are the comparisons correct?（比较运算符对不对？）
  - E.g., < instead of <=
- Are there comparisons between floating-point values?（涉及浮点值对比？）
  - E.g., is 1.0000001 close enough to 1.0000002 to be equal?
- Are the operands of a Boolean operator Boolean?（不同语言的布尔不同？）
  - E.g., in C 0 is false and non-0 is true



**控制流错误**



## Code review checklist: Control flow errors
- Do the loops terminate? If not, is that by design?（无限循环吗？）
- Does every switch statement have a default clause?（switch有default兜底吗？）
- Are there switch statements nested in loops?（switch存在嵌套循环吗？）
  - E.g., careful because break statements in switch statements will not exit the loop ... but break statements not in switch statements will exit the loop.
- Is it possible that a loop never executes? If it acceptable if it doesn't?
- Does the compiler support short-circuiting in expression evaluation?（编译器在表达式计算是否支持短路计算？）



**子程序参数错误**



## Code review checklist: Subroutine parameter errors
- If constants are passed to the subroutine as arguments are they accidentally changed in the subroutine?（常量在子程序是否可变？）
- Do the units of each parameter match the units of each corresponding argument?（参数是否匹配？）
  - E.g., English versus metric
  - This is especially pertinent for SOA components
- Do the types and sizes of the parameters received by a subroutine match those sent by the calling code?



**输入输出错误**



## Code review checklist: Input/Output errors
- If the file or peripheral is not ready, is that error condition handled?（错误条件能处理未准备好的文件/peripheral吗；peripheral=外设）
- Does the software handle the situation of the external device being disconnected?（未连接外设能处理吗？）
- Have all error messages been checked for correctness, appropriateness, grammar, and spelling?（错误信息被处理了吗？）
- Are all exceptions handled by some part of the code?（错误被处理了吗？）
- Does the software adhere to the specified format of the date being read from or written to the external device?



Does the software adhere to the specified format of the date being read from or written to the external device? / 软件是否遵循从外部设备读取或写入日期的指定格式？

**其他错误项**



## 代码审查检查清单：其他检查
- 你的代码通过lint测试了吗？例如，GCC编译器警告怎么样？
- 你的代码在其他操作系统平台上是否可移植？
- 代码是否处理ASCII和Unicode？
- 国际化问题怎么样？
- 你的代码是否依赖于已弃用的API？
- 你的代码能移植到字节序不同的架构上吗？
  - 例如，小端（随着内存地址的增加，数字意义增加）与大端（小端的相反）？



**Ch12 软件维护**

**什么是软件维护**

When the transition from development to evolution is  **not seamless**,  ***the process of changing the software after delivery*** is often called software maintenance.

当从开发到演进的过渡**不是无缝的**，**交付后更改软件**的过程通常称为软件维护。

Maintenance is the process of  **modifying a software system**  or component after delivery to correct faults,  **improve performance or other attributes**, or  **adapt to a changed environment**.

维护是在交付后**修改软件系统**或组件以纠正故障、**提高性能**或其他属性或**适应变化环境**的过程。

Ø Maintenance does not normally involve major changes to the system’s architecture

Ø 维护一般不涉及系统架构的大改动

Ø Maintenance requires program understanding

Ø 维护需要程序理解

| 软件维护 Maintenance | 在软件部署之后保持软件系统可操作所需求的活动 |
|---|---|
| 软件演变 Evolution | 将软件不断变好的持续改变 |



## Software Evolution
“Software development does not stop when a system is delivered but continues throughout the lifetime of the system”
- The system changes relate to changing needs—business and user
- The system evolves continuously throughout its lifetime
- Modern agile processes emphasize getting a few functionalities running, then adding new behaviors over time





## 软件演变
“软件开发不会因系统交付而停止，而是会贯穿整个系统生命周期”
- 系统变化与不断变化的需求-业务和用户有关
- 系统在其整个生命周期中不断进化
- 现代敏捷流程强调实现几个功能运行，然后随着时间的推移添加新的行为



**🌟 必考：软件维护的类型（CAPP）**



## 2. Types of Maintenance
- Corrective Maintenance
  - fixing latent errors
  - includes temporary patches and workarounds
- Adaptive Maintenance
  - responding to external changes
  - changes in hardware platform
  - changes in support software
- Perfective Maintenance
  - improving the as-delivered software
  - user enhancements
  - efficiency improvements
- Preventative Maintenance
  - Improves (future) maintainability
  - Documenting, commenting, etc.

Pie chart: corrective 21%; adaptive 25%; preventative 4%; perfective includes user enhancements 43%, efficiency 4%, other 3%. Total 100%.



**Corrective ~ 纠错性**
- 修复**潜在的**错误（包括了临时的**补丁和变通方法**  patches and workarounds）

**Adaptive ~ 适应性**
- 处理外部的变化（包括硬件平台的改变以及支持软件的改变）

**Perfective ~ 完善性**
- 提升已经发行的软件的（用户体验以及效率）

**Preventative ~ 预防性**
- 提升未来的可维护性（文档、注释等）



## Problems facing maintainers
- Maintenance programmers generally lack detailed knowledge about the system or application domain
  - Often scarce sources available to reference
  - Usually requires going to the source code to figure out how the system works
  - Experienced programmers have learned to distrust documentation, usually insufficient and out of date
    - When a quick-fix is done, the documentation is often not updated to reflect changes
- 47% of software maintenance effort devoted to understanding the software
  - E.g. if there are n modules and we change k of them, for each changed module we need to know possible interactions with the other n-1 modules
- >50% of effort can be attributed to lack of user understanding
  - Incomplete or mistaken reports of errors and enhancements
- Low Morale - Maintenance sometimes considered second-rate job





## 维护者面临的问题
- 维护程序员通常缺乏系统或应用领域的详细知识。
  - 经常缺乏可供参考的资料来源
  - 通常需要查看源代码才能了解系统的工作原理。
  - 经验丰富的程序员已经学会不信任文档，通常这些文档不充分且过时。
    - 当快速修复完成时，文档通常不会更新以反映变化
- 47%的软件维护工作致力于理解软件
  - 例如，如果有n个模块，我们更改了k个模块，对于每个更改的模块，我们需要知道与其他n-1个模块的可能交互。
- >50%的努力可以归因于用户理解不足
  - 错误和增强功能报告不完整或错误
- 低士气 - 维修有时被视为二流工作



**软件维护的生命周期（SMLC）**

Changes are implemented in the software system by following a software maintenance process

通过遵循软件维护过程在软件系统中实施变更

Problem Identification 问题定义 → Problem Analysis 软件分析 → Design 设计 → Implementation 软件执行 → System Test 系统测试 → Acceptance Test 验收测试 → Delivery 软件发行 → 回到 Problem Identification。

**软件的可维护性：软件可被修改的简单程度**
1. **理解程序**
1. 程序为改变
1. 编码风格

**额外的维护专有名词**

Ø Maintainability : The ease with which software can be modified

Ø Ripple effect : Changes in one software location can impact other components

Ø Impact analysis : Process of identifying how a change in terms of how a change will affect the rest of the system

Ø Traceability : The degree to which a relationship can be established between two or more software artifacts

Ø Legacy systems : A software system that is still in use, but the development team is no longer active

Ø 可维护性：修改软件的难易程度

Ø 涟漪效应：一个软件位置的变化会影响其他组件

Ø 影响分析：根据变化将如何影响系统的其余部分来确定变化的过程

Ø 可追溯性：两个或多个软件工件之间可以建立关系的程度

Ø 遗留系统：仍在使用但开发团队不再活跃的软件系统

**🌟 软件维护的主要活动（major main activities）**



## Major maintenance activities
We must understand an existing system before changing it
- How to make the change ?
- What are the potential ripple effects ?
- What skills and knowledge are required ?

- Identify the change
  - What to change, why to change it there
- Manage the process ... what resources are needed?
- Understand the program
  - How to make the change, determining the ripple effect
- Make the change
- Test the change
- Document and record the change



识别变化（是啥？为啥？）→ 管理过程（要啥资源？） → 理解程序（咋办？决定涟漪效应） → 做出改变 → 测试改变 → 文档记录 + 记录改变

**补充材料**
