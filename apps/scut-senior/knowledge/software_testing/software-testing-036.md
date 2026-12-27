---
source_id: software-testing-036
course_id: software_testing
title: "软件测评-8-软件质量度量"
original_file: "学科资料/软件测试与质量保证/计院PPT/软件测评-8-软件质量度量.ppt"
document_role: note
year: 
locator_type: slide
---

# 软件测评-8-软件质量度量

<!-- slide: 1 -->

- <number>
- 2010年度广州市电子商务发展专项资金
- 扶持项目
- 软件测试与质量保障
- 华南理工大学计算机科学与工程学院
- 聂勇伟 副教授
- nieyongwei@scut.edu.cn
- 第八章 - 软件质量度量

<!-- slide: 2 -->

## 主要内容

- 概述-关于软件质量
- 软件代码度量
- 覆盖率度量
- 软件缺陷度量
- 软件质量度量标准
- 软件质量度量工具的应用

<!-- slide: 3 -->

## 概述-关于软件质量:定义

  - “产品或者服务的整体功能和特点 用以满足明确或者隐含的需要的能力” (ISO 8402)
  - “软件产品满足特定需求的能力” (DoD-STD-2168)
  - “系统，组件或者过程满足客户或者用户需要或者期望的程度” (IEEE standard 610.12-1990)
  - ANSI/IEEE Std 729-1983定义软件质量为：“与软件产品满足规定的和隐含的需求的能力有关的特征或特性的全体”
  - M.J.Fisher将软件质量定义为：“所有描述计算机软件优秀程度的特性的组合。”
  - 软件产品满足明确或隐含需求的能力有关的特证和特性的总和。(GB／T16260—1996)

<!-- slide: 4 -->

## 软件质量的含义

  - 需求是度量软件质量的基础
  - 遵守标准中规定的开发准则
  - 满足明确定义需求，还要满足隐含的需求
  - 软件质量是各种特性的复杂组合

> 备注：隐含的需求，没有表达出来，需要需求分析人员发觉

<!-- slide: 5 -->

## 软件质量的角度

- 用户最感兴趣：
  - 如何使用软件
  - 使用效果如何
  - 软件性能如何
- 软件开发团队：
  - 开发出符合需求的软件
  - 产品的可实现性
  - 运用最少的资源、最快的进度开发出产品
- 软件维护者团队：对软件维护方面的特性感兴趣
- 对企业的管理层来说，注重的是总体利益和长远利益，质量好的软件一般可以帮助企业扩大市场。

<!-- slide: 6 -->

## 软件质量模型（1）

- 软件质量由软件质量特性反映
- 软件质量的特性需要用软件质量模型来描述
- 软件质量模型为分层模型
- 基质量特性由一些子质量特性和度量构成

<!-- slide: 7 -->

## 软件质量模型（2）

- 1977年  McCall质量模型
- 1978年  Boehm质量模型
- 1985年  ISO9126质量模型

<!-- slide: 8 -->

## McCall质量模型

- McCall质量模型是McCall等人于1977年提出的软件质量模型。
- McCall质量模型是基于11个特性的，分别面向软件产品的运行、修订、变迁。

<!-- slide: 9 -->

## McCall软件质量模型



**产品修正 PRODUCT REVITION**：可维护性(Maintainability)、可测试性(Testability)、灵活性(Flexibility)。

**产品转移 PRODUCT TRANSITION**：互连性(Interoperability)、可移植性(Portability)、复用性(Reusability)。

**产品运行 PRODUCT OPERATIONS**：正确性(Correctness)、可靠性(Reliability)、可使用性(Usability)、效率(Efficiency)、完整性(Integrity)。



<!-- slide: 10 -->

## Boehm质量模型

- 1978年Boehm等人提出了基于分层结构的软件质量模型
- 它既包含了用户的期望和需要的概念，又包括McCall质量模型中没有的硬件特性。

<!-- slide: 11 -->

![image](../_visuals/997732c2f20bbb82d653c50465de4e4b67d714428ede12634a4b3d91b9b571fb.png)

软件质量 → 可移植性、可使用性、可维护性。可使用性包括可靠性、效率、人类工程；可维护性包括可测试性、可理解性、可修改性。右侧质量要素为设备独立性、自包含性、正确性、完备性、健壮性、一致性、可计测性、设备效率、可存取性、通信性、自描述性、结构化性、简单性、清晰性、可扩充性；详细多对多连线见图。



<!-- slide: 12 -->

## Boehm质量模型特点

- Boehm质量模型兼顾不同类型的用户
  - 最终顾客：系统做了顾客所期望的事，顾客对系统非常满意
  - 要将软件移植到其他软硬件系统下使用的客户
  - 维护系统的程序员

<!-- slide: 13 -->

## ISO 9126质量模型

- 1991年，ISO发布了ISO/IEC9126
- 6个质量特性：
  - 功能性
  - 可靠性
  - 可维护性
  - 效率
  - 可使用性
  - 可移植性
- 定义了21个子特性。
- ISO/IEC9126标准现在被分为了两部
  - ISO/IEC9126(软件产品质量)
  - ISO/IEC14598(软件产品评价)。

<!-- slide: 14 -->

## ISO 9126质量模型



外部和内部质量：
- 功能性：适合性、准确性、互操作性、保密安全性、功能性的依从性。
- 可靠性：成熟性、容错性、易恢复性、可靠性的依从性。
- 易用性：易理解性、易学性、易操作性、吸引性、易用性的依从性。
- 效率：时间特性、资源利用性、效率依从性。
- 维护性：易分析性、易改变性、稳定性、易测试性、维护性的依从性。
- 可移植性：适应性、易安装性、共存性、易替换性、可移植性的依从性。



<!-- slide: 15 -->

## ISO 9126质量模型特点

- 出发点在于使软件最大限度的满足用户明确的和潜在的需求。
- 六个质量特性最大可能的涵盖了质量模型中所有的因素，而且彼此的交叉性最小。
- 软件质量特性与子特性的定义考虑了
  - 用户的角度
  - 开发者的角度
  - 管理者的角度

<!-- slide: 16 -->

## 关于软件质量的总结

- 质量需要对应需求、以可接受性和实现的证据来衡量
- 没有质量度量来做质量管理只能是幻想
- 质量不必是“最好”的，质量是用户想要的和愿意购买的
- 质量保证>测试

<!-- slide: 17 -->

- ´当你可以对一个事物进行测量并且能够量化的表述时，才算真正了解它，当你不能这么做时，你的知识还不满足你的需要。
- Lord Kelvin 开尔文-物理学家, 1889
- ´不可测量的东西，你无法控制它
- De Marco 软件专家, 1982

<!-- slide: 18 -->

## 什么是度量(Metric)？

- 任何测量的单位
  - e.g. Cm, Litre, Ohm, Second, Color
- 描述一个实体的属性
- 度量的类型：
  - 和项目相关
    - 时间表/开支
  - 估算测量
    - 功能点
  - 代码度量

<!-- slide: 19 -->

## 什么是软件度量

- 定义：
  - 是对软件开发项目、过程及其产品进行数据定义、收集以及分析的持续性定量化过程
- 目的：理解、预测、评估、控制和改善
- 方法：测试、审核、调查
- 工具：统计、图表、数字、模型
- 最终：量化的指标

<!-- slide: 20 -->

## 度量什么？

- 复杂性
- 规模
- 测试路径
- 冗余
- 结构
- 模块性
- 可维护性
- 可靠性
- 可复用性
- 可测量的
- 不可测量的
- 5.2o-2s

<!-- slide: 21 -->

## 质量因子-准则-度量关系

- 质量树概念
- 质量
- 因子 1
- 因子 2
- 因子 L
- 准则 1
- 准则 J
- 准则 M
- 度量 K
- 度量 1
- 度量 N

> 备注：If we look futher into the previous slide, here we have an example of a  generic quality model- Quality Tree Concept. 
Metrics are the baseline. Metrics help to evaluate a certain quality criteria. One ore more criterias help evaluating a certain quality factor. All (it can also be only one) quality factors together present the overall quality.
Usually you pick one factor (e.g. maintenance), define criterias and finally associate metrics with the different criterias. This approach is reasonable because there are some quality factors which are more or less mutually exclusive (e.g. performance and portability)

<!-- slide: 22 -->

## 度量

- 因子
- 准则
- 度量
- 可维护性
- 自描述性
- 简单性
- 简明性
- 模块性
- 嵌套级别数
- 环路数
- 可执行语句数
- 操作数频率
- 语句平均长度
- 组件层数
- 注释率

> 备注：All the models seen before end at the criteria level. The criterias themselves are hardly to measure. There must be another, more detailed level which adds the quantifiable component ==> the metrics.

All the metrics are objectively measurable either by manually counting them or having them calculated by a tool.

<!-- slide: 23 -->

## 好的度量元

- 必须：
- 直观的
- 应当:
- 和错误出现有直接关系
- 客观的
- 语言独立
- 和测试工作量直接有关
- 自动化
- 简单

<!-- slide: 24 -->

## 代码质量度量

- 代码质量度量可以反映软件的内部质量的质量特性

<!-- slide: 25 -->

## 源代码度量元

- Halstead度量
- 功能点度量
- 代码行统计度量
- 代码基本统计度量
- McCabe度量
- 系统级度量
- 面向对象度量

<!-- slide: 26 -->

## Halstead 度量

- 起源：
- 1977年 Maurice Halstead 发明
- 直接测量模块的操作符和操作数的复杂性
- 基于源代码测量模型的复杂性，重点关注计算的复杂性
- 由于应用与代码，经常作为可维护性方面的度量
- 关于其实用价值有广泛的不同意见
- Source: Software Engineering Institute Carnegie Mellon

<!-- slide: 27 -->

## Halstead度量

- Halstead度量基于四个从源码中而来的量数
- n1 = 独立的 操作符数目
- n2 = 独立的操作数的数目
- N1 = 操作符的总数
- N2 =操作数的总数
- 度量 	公式
- Program length 	N= N1 + N2
- Program vocabulary 	n= n1 + n2
- Volume 	V= N * (LOG2 n)
- Difficulty                                                                          D= (n1/2) * (N2/n2)
- Effort 	E= D * V
- 基于上面的计算，得到五个度量...

<!-- slide: 28 -->

## 例子：请你计算一下

- main()
- {
- int a, b, c, avg;
- scanf("%d %d %d", &a, &b, &c);
- avg = (a + b + c) / 3;
- printf("avg = %d", avg);
- }
- n1 = 10:                 main, (), {}, int, scanf, &, =, +, /, printf
- n2 = 7:                   a, b, c, avg, "%d %d %d", 3, "avg = %d“
- N1 = 16
- N2 = 15

> 备注：n1=10:   int  =  ,  ;  for  (  <=  +=  )  *=
n2= 5:   f  1  n  7  I
N1 =16:  int  =  ,  =  ;  for  (  int  =  ;  <=  ; +=  )  *=  ;
N2 =12:   f  1  n  7  i  1  i  n  i  1  f  i

<!-- slide: 29 -->

## Halstead好处

- 不必深入分析程序的结构
- 预测错误的数目
- 预测维护的工作量
- 对报告和预测项目的健康程度有帮助
- 对整个程序有帮助
- 计算简单
- 适合任何编程语言
- 经过很多工业研究，结果都支持使用Halstead 来预测开发工作量和平均缺陷

<!-- slide: 30 -->

## 功能点Function Point

- 起源：
- 1977 由A.J.Albrecht提出并与IBM合作
- 测量软件的大小和生产力
- 技术：
- 基本功能点分为5组: 外部输出, 外部查询, 外部输入, 内部逻辑文件,外部接口文件.
- 功能点就是最终用户的业务功能,比如对输入的查询.
- 和软件完成的功能紧密相关
- Source: Software Engineering Institute Carnegie Mellon

<!-- slide: 31 -->

## 功能点

- 优点
- 被广泛接受作为一种有效途径:
- 很大的用户社区；International Function Point Group (IFPG) 多于 1,200 会员公司 http://www.ifpug.org/
- 建立每小时功能点的生产率
- 评估对需求的支持
  - 估计软件项目的规模
- 使模块的比较容易实现
- 评估系统变更的开销
- 在IFPG的实践手册中提供标准的练习和例子，说明如何来计算和使用功能点

<!-- slide: 32 -->

## 行统计度量

- 指每个模块的行数, 包括代码,注释, 空白行, 混合代码和注释.
- 技术
- LOC分为:
- Lines-of-Code (LOC) 度量提供代码的总量, 但是无法测量内容
- 空白行-	 没有文本，只有空格和tab的行数
- 代码行- 	只包含代码和空格的行
- 注释行- 	仅包含注释行
- 混合行- 	包含代码和注释行
- nl – 模块中的所有行数，包括代码注释和空白行

<!-- slide: 33 -->

## 行统计度量

- 优点
- 可以反映代码的物理上的规模
- 可以指出特定的模块, 例如注释和空白行的模块
- 可以指出难以理解的模块.  (注释行通常可以增加可读性，即使非常庞大的注释量往往也说明这个模块难以理解.)

<!-- slide: 34 -->

## 代码基本度量

- 控制结构中的最大嵌套层次
- 函数返回点数量
- 声明的局部变量个数
- 函数参数个数
- 代码注释率
- 文件中外部变量的个数
- 扇入、扇出数
- …

<!-- slide: 35 -->

## 练习：请计算最大嵌套层次



```c
void _near _pascal CloseAllChildren ()
{
    register HWND hwndT;

    ShowWindow(hwndMDIClient,0);

    while ( hwndT = GetWindow (hwndMDIClient, 5)){

    while (hwndT && GetWindow (hwndT, 4))
        hwndT = GetWindow (hwndT, 2);

    if (!hwndT)
        break;

    SendMessage (hwndMDIClient, 0x0221, (WORD)hwndT, 0L);
    }
}
```


- 1
- 2
- 3
- 4

<!-- slide: 36 -->

## McCabe 度量

- 起源
- Cyclomatic Complexity (圈复杂度)由Thomas McCabe 于1976年提出
- 测量模块内部独立线性路径数量
- 这种度量相对于其他方法简单直接
- 程序的健壮性和信心的一个广泛的衡量标准
- 被引用为程序复杂度, 或者McCabe复杂度

<!-- slide: 37 -->

## McCabe复杂度

- 《结构化测试：使用圈复杂度的一种测试方法学》
- NIST(美国标准技术协会)的测试标准


NIST Special Publication 500-235

Structured Testing: A Testing Methodology Using the Cyclomatic Complexity Metric

Arthur H. Watson; Thomas J. McCabe

Prepared under NIST Contract 43NANB517266

Dolores R. Wallace, Editor

Computer Systems Laboratory, National Institute of Standards and Technology, Gaithersburg, MD 20899-0001. September 1996.



<!-- slide: 38 -->

## McCabe度量

- 优点
- 广泛应用的静态软件度量
- 和其他度量互补
- 独立于开发语言
- 扩展到可以包括设计和结构复杂度
- 基于软件结构的严格的数学分析

<!-- slide: 39 -->

## McCabe度量

- 优点
- 可以应用到几个领域:
- 代码维护风险分析
  - 代码随着维护复杂性会增加.通过对维护前和维护后的代码进行复杂度测量可以对变更的风险进行监视，管理并降低风险
- 代码开发的风险分析：
  - 在开发过程中，控制复杂度
- 测试的计划
  - McCabe复杂度给出了测试用例的准确数量，辅助测试计划，高复杂性的模块需要非常多的测试，可以通过把模块划分为简单的若干个模块来降低测试的数量
- 再工程
  - McCabe复杂性分析提供了代码结构的深入分析，再工程风险与代码复杂度有关，这种深入分析可以对风险和开销分析有帮助

<!-- slide: 40 -->

## McCabe度量

- McCabe度量包含...
- 圈复杂度(v(G))
- 基本复杂度(ev(G))
- 模块设计复杂度(iv(G))
- 设计复杂度 (S0)
- 集成复杂度(S1)

<!-- slide: 41 -->

## 圈复杂度

- 定义:  圈复杂度, v, 是测量一个模块逻辑复杂度的值，它表示测试一个模块需要的最小的努力，v值就是独立的线性路径的条数，也就是需要测试的最少路径.
- 优点
  - 量化逻辑复杂度
  - 预测最小的测试工作量
  - 指导测试过程

<!-- slide: 42 -->

## 计算圈复杂度

- 3种方法:
- - 形式化方法
- - 判定法
- - 区域法
- 不同方法，同样的结果

<!-- slide: 43 -->

## 形式化方法

- 计算所有的边和节点
- 使用公式
- v(G) = e - n + 2
- v(G) = 15 - 12 + 2
- Example:
- v(G) = 5
- 1
- 2
- 3
- 4
- 5
- 6
- 7
- 8
- 9
- 10
- 11
- 12
- 1
- 2
- 3
- 4
- 5
- 6
- 7
- 10
- 8
- 9
- 12
- 13
- 14
- 11
- 15

<!-- slide: 44 -->

## 判定方法

- 计算所有的判定分支并加 1
- v(G) = 4 + 1
- Example :
- v(G) = 5
- v(G) = Predicates + 1

<!-- slide: 45 -->

## 区域方法

- 计算页面上被图形分割的区域
- Example:
- v(G) = 5
- 1
- 2
- 3
- 4
- 5
- 注意，画图的时候线不要交叉

<!-- slide: 46 -->

## 圈复杂度

- 1
- 4
- 2
- 6
- 7
- 8
- 9
- 11
- 13
- 14
- 15
- 3
- 5
- 10
- 12
- 方法三
- regions = 11 Beware of crossing lines
- R1
- R2
- R3
- R4
- R5
- R6
- R7
- R8
- R9
- R10
- R11
- 19
- 1
- 2
- 3
- 4
- 5
- 6
- 7
- 8
- 9
- 10
- 11
- 12
- 13
- 14
- 15
- 16
- 17
- 18
- 20
- 21
- 22
- 23
- 24
- 方法一
- e = 24, n = 15
- v = 24 -15 +2
- v = 11
- =2
- =1
- =1
- =2
- =1
- =1
- =1
- =1
- 方法二
- v =  + 1
- v = 11

<!-- slide: 47 -->

## 基本复杂度

- 定义:  基本复杂度, ev, 是测试模块的非结构化程度的值，ev是简化后的流图的圈复杂度值，在流图中去掉那些结构化的部分，其余的就是那些非结构化的代码.
- 好处
  - 量化非结构化程度
  - 揭示代码质量
  - 预测维护的工作量
  - 帮助模块化进程

<!-- slide: 48 -->

## 流图简化

- 圈复杂度 = 4
- v(G) = 4
- McCabe’s 基本复杂度 ev(G)
- 去掉结构化部分重新计算复杂度
- 基本复杂度 = 1
- ev(G) = 1

<!-- slide: 49 -->

## 非结构化的逻辑（不能简化）

- Branching out of a loop
- Branching in to a loop
- Branching into a decision
- Branching out of a decision

<!-- slide: 50 -->

## 例子

- v = 5
- Reduced flowgraph
- v = 3
- Therefore ev of the original flowgraph = 3
- ev=3

<!-- slide: 51 -->

## 基本复杂度

- 基本复杂度帮助发现非结构化的代码
- 好的设计
- 迅速恶化
- v  = 10
- ev = 1
- v  = 11
- ev = 10

> 备注：Loop可以简化

<!-- slide: 52 -->

## 怎样管理和减少v和ev

- 时间
- 减少和管理
- v 和 ev
- 1
- 20
- 15
- 10
- 重视结构设计和方法
- 遵守编码标准
- QA 程序和评审
- 自动化工具
- 模块化

<!-- slide: 53 -->

## 模块设计复杂度

- 定义:  模块设计复杂度, iv,是测量模块和其子模块之间的控制结构的一个值，这个值会量化测试模块和其子模块之间的调用耦合度.
- 模块设计复杂度是简化流图后的圈复杂度值，简化过程是去除不影响调用结构的判定和节点

<!-- slide: 54 -->

## 设计简化规则

- Rule 1: Sequential
- Rule 3: Conditional
- Rule 4:  Looping
- Rule 2: Repetitive
- Rule 0: Call
- *
- *
- *
- 非调用节点
- 调用节点
- 0路径和更多非调用节点
- 任何节点，调用和非调用

<!-- slide: 55 -->

## 模块设计复杂度

- 例子:
- main
- proge
- progd
- iv = 3
- Therefore,
- iv of the original flowgraph = 3
- Reduced Flowgraph
- v = 3
- proge()
- progd()
- main
- v = 5
- proge()
- progd()
- main()
- {
- if (a == b) progd();
- if (m == n) proge();
- switch(expression)
- {
- case value_1:
- statement1;
- break;
- case value_2:
- statement2;
- break;
- case value_3:
- statement3;
- }
- }

<!-- slide: 56 -->

## 系统设计复杂度

- 定义:  设计复杂度, S0,设计复杂度以数量来衡量程序模块之间的相互作用关系，它提供了系统级模块设计复杂度的概况，有助于衡量进行自底向上集成测试的工作量.
  - S0 =   iv叶子节点没有下级调用，所以S0 = iv = 1.

<!-- slide: 57 -->

## 系统设计复杂度

- 如何评价当前的设计复杂度 ?
- Marketing
- Development
- Revenue
- Support
- Maintenance
- 计算设计复杂度(S0)...

<!-- slide: 58 -->

## 系统设计复杂度

- System Design Complexity S0 =  Module Design Complexity (iv(G))
- Development
- Marketing
- Revenue
- Support
- Maintenance
- iv(G) =2
- iv(G) =2
- iv(G) =1
- iv(G) =3
- iv(G) =1
- S0 =  iv(G)
- S0 = 2 + 3 + 2 + 1 + 1
- S0 = 9
- 计算设计复杂度(S0)...

<!-- slide: 59 -->

## 集成复杂度

- 集成复杂度S1 =  S0 -n + 1, 这里 S0 是整个设计或子设计的设计复杂度，n是设计总模块的数量.

<!-- slide: 60 -->

## 集成复杂度

- Marketing
- Revenue
- Support
- Maintenance
- Development
- 例子1:
- 测试系统的集成需要什么 ?
- 为了激励其这些模块之间的相互作用需要最小的测试数是多少？
- McCabe 集成复杂度 S1 = 5
- ( S1 =  S0 -n + 1  =  9 - 5 + 1 = 5 )

<!-- slide: 61 -->

## 例子1

![image](../_visuals/8df1f4c41c8430580e8533aa2c03523c5ca221b1ab18ca18b454cce69b9bec2e.png)

Flowgraphs for 'lowrisk' in 'graphs'. Page 1 of 3, 3X. Program: graphs; File: graphs.c; lowrisk (A); Language: c; Cyclomatic Graph; Cyclomatic 7; Essential 1; Design 4. 05/10/96. Superimposed, Upward Flows, Loop Exits, Plain Edges. 节点0–20。


- 可靠
  - 逻辑简单
  - 不易犯错
  - 容易测试
- 可维护
  - 结构很好
  - 容易理解
  - 容易修改

<!-- slide: 62 -->

## 例子2

- 不可靠
  - 逻辑复杂
  - 容易犯错
  - 难以测试
- 可维护
  - 可以被理解
  - 可以被修改
  - 复杂度可以被降低
![image](../_visuals/595acd3dca86e690352aabf3382b35620afa1913d23e4c1776f0b5c15f24e83f.png)

Flowgraphs for 'unreliable' in 'graphs'. Page 1 of 3, 3X. Program: graphs; File: graphs.c; unreliable (B); Language: c; Cyclomatic Graph; Cyclomatic 16; Essential 1; Design 3. 05/10/96. Superimposed, Upward Flows, Loop Exits, Plain Edges. 节点0–40。



<!-- slide: 63 -->

## 例子3

- 不可靠
  - 容易犯错
  - 非常难测试
- 不可维护
  - 难以理解
  - 难以修改
  - 难以降低复杂度
![image](../_visuals/5968d8db45edad35314c4550cfda650161e1391f55b665d1bc7b6d828712031c.png)

Flowgraphs for 'unmaintainable' in 'graphs'. Page 1 of 3, 3X. Program: graphs; File: graphs.c; unmaintainable (C); Language: c; Cyclomatic Graph; Cyclomatic 22; Essential 22; Design 6. 05/10/96. Superimposed, Upward Flows, Loop Exits, Plain Edges.



<!-- slide: 64 -->

## 例子4

- 问题:当软件的复杂度超过一定的边界时，软件变得毫无希望
  - 使用时容易发生错误
  - 修正起来太复杂
- 结论: 在开发过程或维护过程中控制复杂度
  - 远离度量的门限
![image](../_visuals/ecb3a9f41a31e29eb66d3a0c46d9b99a8af5dce802a895f58fd1a92b8a2b7579.png)

Zoom Graphics. Page 1 of 1, 3X. Program: tricky; RUNCOM (D); Cyclomatic Graph; Cyclomatic 192; Essential 151; Design 36. 05/10/96. Superimposed, Upward Flows, Loop Exits, Plain Edges.


  - 重新开发过于庞大

<!-- slide: 65 -->

## 其它项目度量举例

- CoCoMo模型
  - 1981年 Boehm提出“构造性成本模型”（Constructive Cost Model）
  - 软件分为
    - 组织型：各类应用程序
    - 半独立型：各类实用程序、编译程序等
    - 嵌入型：实时处理、控制程序、操作系统
  - 工作量（人月）E=aLb
    - a, b是常数，适当范围选择数值
    - L是代码行估计值，单位是千行代码
  - 例如：
    - 嵌入型项目E = 3.6*(代码行/1000) 1.20 人/月
    - 组织型项目E = 2.4*(代码行/1000) 1.05人/月
    - 半独立型E = 3.0*(代码行/1000) 1.12人/月

<!-- slide: 66 -->

## 主要内容

- 概述-关于软件质量
- 软件代码度量
- 覆盖率度量
- 软件缺陷度量
- 软件质量度量标准
- 软件质量度量工具的应用

<!-- slide: 67 -->

## 覆盖率度量

- 衡量测试充分性的指标
- 代码覆盖率

<!-- slide: 68 -->

## 代码覆盖率

- 软件代码被真正测试过的比率
  - 通常以百分比表示
  - 完全的覆盖率增强测试者对软件的信心
- 多种覆盖率度量
    - 函数入口
    - 调用对
    - 语句覆盖
    - 分支覆盖
    - MC/DC覆盖率
    - 目标码覆盖率

<!-- slide: 69 -->

## 代码覆盖率的意义

- 黑盒测试
- 白盒测试
- % of
- coverage
- 测试时间

<!-- slide: 70 -->

## 函数入口覆盖率

- 入口覆盖率=调用过的函数数量/总函数数量
- 最基本的覆盖率度量，简单地测量哪些函数被调用过了

<!-- slide: 71 -->

## 调用对覆盖率

- 调用对覆盖率=执行过的调用对/总的调用对
- 集成测试（部件测试）阶段最常用的覆盖率度量
- 衡量模块间调用关系被测试过的程度

<!-- slide: 72 -->

## 语句覆盖率

- 执行过的语句的比例
- 语句覆盖率，即执行过的语句的百分比
- = 	起码执行过一次的语句的数量	被测代码中所有语句的数量
- 单元测试阶段最弱的覆盖率度量
- 不非常彻底
  - 忽略了空的分支
  - 在这个例子里，只需要一个‘true’ 条件的测试用里就可以完全覆盖所有语句:
    - IF (cond_a) & (cond_b) & (cond_c) THEN
    - do_something;
    - END_IF;
  - 忽略了复杂的条件

<!-- slide: 73 -->

## 分支覆盖

- 即判定覆盖
- 条件判定的扇出确定执行过的百分比
- = 	起码执行过一次条件判定的扇出数目	所有条件判定的扇出数目
- 包容语句覆盖
- 仍然忽略了复杂的条件
  - IF (cond_a) & (cond_b) & (cond_c) THEN......
- 根据图形理论（流程图）定义

<!-- slide: 74 -->

## MC/DC的定义

- 在RTCA/DO178B中，修正的条件判定覆盖率
- （Modified Condition/Decision Coverage）的
- 定义：
  - 程序中的每一个入口和出口都至少被执行一次；
  - 程序中的每一个条件和所有可能结果至少出现一次；
  - 每个判定中的每一个条件必须能够独立影响判断的结果，即在其它条件不变的情况下，仅改变这个条件的值，可使判断结果改变。

<!-- slide: 75 -->

## MC/DC的实际意义

- MC/DC是DO-178B中首次提出的，开始是为了提高航空软件测试中的覆盖率水平。在 DO-178B中阐明了MC/DC的意义:
- 对于关键性的实时程序而言，超过半数的可执行代码可能都与布尔运算表达式有关，表达式的复杂性应得到关注。MC/DC的提出是为了引起对布尔表达式的关注…

<!-- slide: 76 -->

## MC/DC示例

| 测试用例 | A | B | C | 判定结果 |
|---|---|---|---|---|
| 1 | T | T | T | T |
| 2 | T | T | F | T |
| 3 | T | F | T | T |
| 4 | T | F | F | F |
| 5 | F | T | T | F |

- A and (B or C)
- 表达式为一个判定，A、B、C均为条件
- 列出其满足修正的条件判定覆盖(MC/DC)的测试用例集
- A:{1,5}
- B:{2,4}
- C:{3,4}

<!-- slide: 77 -->

## MC/DC发现的主要软件问题

- ORF: Operator Reference Faults，例如“与”被误写成“或”；
- VNF: Variable Negation Faults，一个变量被误写成了它的否定；
- ENF: Expression Negation Faults，一个表达式被误写成了它的否定。

<!-- slide: 78 -->

## ORF示例

- 仍以A && (B || C)为例，为其满足MC/DC覆盖率设计了一组测试用例，但是在代码中却误写成了A || (B || C),见下列真值表：
- F
- T
- T
- F
- 5
- F
- F
- F
- T
- 4
- T
- T
- F
- T
- 3
- T
- F
- T
- T
- 2
- T
- T
- T
- T
- 1
- 判定结果
- C
- B
- A
- 测试用例
- 表达式
- 中“与”误
- 写成了
- ”或”
- T
- T
- T
- F
- 5
- T
- F
- F
- T
- 4
- T
- T
- F
- T
- 3
- T
- F
- T
- T
- 2
- T
- T
- T
- T
- 1
- 判定结果
- C
- B
- A
- 测试用例

<!-- slide: 79 -->

## VNF示例

- 将A && (B || C)误写成
$\overline{A} \land (B\lor C)$（原图使用 `&&`、`||`）。
- F
- T
- T
- F
- 5
- F
- F
- F
- T
- 4
- T
- T
- F
- T
- 3
- T
- F
- T
- T
- 2
- T
- T
- T
- T
- 1
- 判定结果
- C
- B
- A
- 测试用例
- 一个变量
- 被误写成
- 了它的
- 否定

| 测试用例 | A | <br> | B | C | 判定结果 |
|---|---|---|---|---|---|
| 1 | T | F | T | T | F |
| 2 | T | F | T | F | F |
| 3 | T | F | F | T | F |
| 4 | T | F | F | F | F |
| 5 | F | T | T | T | T |

$\overline{A}$

<!-- slide: 80 -->

## 主要内容

- 概述-关于软件质量
- 软件代码度量
- 覆盖率度量
- 软件缺陷度量
- 软件质量度量标准
- 软件质量度量工具的应用

<!-- slide: 81 -->

## 软件缺陷度量

- 缺陷度量就是对项目过程中产生的缺陷数据进行采集和量化，将分散的缺陷数据统一管理，使其有序而清晰，然后通过采用一系列数学函数，对数据进行处理，分析缺陷密度和趋势等信息，从而提高产品质量和改进开发过程
  - 组织级缺陷度量，目的是了解组织的整体缺陷情况，了解客户对组织的质量满意度，建立组织基线，确定改进活动。
  - 项目级缺陷度量，目的是了解项目实时质量情况（很多项目只在最后度量，包括那些迭代式开发的项目，实际上为时已晚），预测缺陷造成的发布后维护工作量，了解客户对项目的质量满意度。
  - 个体缺陷度量，目的是了解个体缺陷产生的详细原因，并实施行动进行改进。

<!-- slide: 82 -->

| <br>信息需要 | <br>可度量概念 | <br>度 量 元 | <br>派生度量元 |
|---|---|---|---|
| 通过模块的各类型缺陷数来评价软件质量 | 模块缺陷分布 | 每个模块的各类缺陷数目 | 各模块的缺陷个数百分比 |
| 通过总体的各类型缺陷数来评价软件质量 | 总体缺陷分布 | 每类缺陷的数目 | 每类缺陷占总缺陷的比例 |
| 通过缺陷密度评价模块稳定性 | 缺陷密度 | 每个模块的各类缺陷数目 | 每个模块的各类缺陷密度及比例 |
| 判断缺陷数量的趋势 | 总体趋势 | 各种状态缺陷的数量 | 各种状态缺陷的数量的比例 |
| 判断缺陷驻留时间 | 缺陷排除情况 | 缺陷数量排行、缺陷发现时间、缺陷清除时间 | 整体缺陷清除率、阶段性缺陷清除率、缺陷的驻留时间 |
| 确定哪种缺陷发现方式有效 | 缺陷数量和种类 | 缺陷种类 | 缺陷密度、同行评审发现错误率、测试发现的缺陷数、PPQA发现的缺陷数 |

<!-- slide: 83 -->

## 缺陷密度

- “在测试中发现缺陷多的地方，还有更多的潜在缺陷将会被发现” Glenford J. Myers
- 缺陷密度=已知缺陷数量/产品规模
- 每KLOC或每个功能点的缺陷数，缺陷密度越低意味着产品质量越高
- 还需要什么？
  - 缺陷管理流程

<!-- slide: 84 -->

## 缺陷管理

- 目的：
  - 确保每个被发现的缺陷都能够被解决
  - 收集缺陷数据并根据缺陷趋势曲线确定软件过程阶段

<!-- slide: 85 -->



缺陷过程：新建 → 打开 → 已修复 → 已关闭。

变更过程：已输入 → 在评审 → 已分派 → 已解决 → 结束。其中已分派 → 在评审（重新考虑）；已解决 → 已分派（重做）；已分派与实施双向连接，实施包含分派任务及文件/目录。

同步关系：新建↔已输入；打开↔在评审/已分派；已修复↔已解决；已关闭↔结束。



<!-- slide: 86 -->

## 主要内容

- 概述-关于软件质量
- 软件代码度量
- 覆盖率度量
- 软件缺陷度量
- 软件质量度量标准
- 软件质量度量工具的应用

<!-- slide: 87 -->

## 软件质量标准

- 国外篇
  - 1999年，国际标准化组织ISO将ISO/SEC 9126-1991分成两个系列的标准：
    - ISO/IEC 14598 《软件工程 产品评价》，注重软件质量评价的支持和评价过程
    - ISO/IEC 9126 《软件工程 产品质量》，注重软件本身的质量度量模型
  - 近几年国际软件工程标准化组织，一直在对软件产品评价与质量度量领域的国际标准进行研究，主要对象有：
    - ISO/IEC 12119-1994 “信息技术 软件包 质量要求和测试”
    - ISO/IEC 9126 “软件工程 产品质量”
    - ISO/IEC 14598 “软件工程 产品评价”

<!-- slide: 88 -->

## 软件质量标准

- 国外篇（续）
  - 从2005年开始ISO陆续发布以下ISO/IEC 25000系列标准
    - ISO/IEC 25000-2005 “软件工程 软件产品质量要求和评价（SQuaRE) SQuaRE指南”
    - ISO/IEC 25020-2007 “软件工程 软件产品质量要求和评价（SQuaRE) 质量指南”
    - ISO/IEC 25030-2007 “软件工程 软件产品质量要求和评价（SQuaRE) 质量度量”
    - ISO/IEC 25040 “软件工程 软件产品质量要求和评价（SQuaRE) 质量评价”
    - ISO/IEC 25051-2006 “软件工程 软件产品质量要求和评价（SQuaRE) 现货软件质量要求与测试说明” （代替了ISO/IEC 12119-1994)

<!-- slide: 89 -->

## 软件质量标准

- 国内篇：
  - 目前国内主要是在引进国际标准的基础上，结合国内软件测试颁布了一系列软件质量标准。

<!-- slide: 90 -->

## 软件质量标准

- 国内篇（续）：
- GB/T 16260-2006 “软件工程 产品质量”
- GB/T 18905-2002 “软件工程 产品评价”
- GB/T 15532-2008 “计算机软件测试规范”
- GB/T 17544-1998 “信息技术 软件包 质量要求和测试

<!-- slide: 91 -->

## 软件质量度量标准

- GB／T16260—1996 /2004 信息技术 软件产品评价 质量特性及其使用指南
- GB/T 16260-2006
- GJB 5236-2004 军用软件质量度量

<!-- slide: 92 -->

## GB/T 16260-2006 “软件工程 产品质量”

- GB/T 16260-2006是对GB/T16260-1996 “信息技术软件产品评价质量特性及其使用指南”的修订，保留了与之相同的软件质量特性。
- GB/T 16260-2006分为以下几部分：
  - 第一部分GB/T 16260.1-2006 :  质量模型
  - 第二部分GB/T 16260.2-2006 ：外部度量
  - 第三部分GB/T 16260.3-2006 ：内部度量
  - 第四部分GB/T 16260.4-2006 ：使用质量的度量
- GB/T 16260-2006从软件的获取、需求、开发、使用、评价、支持、维护、质量保证和审核相关的不同视角来确定和评价软件产品质量，可以被开发者、需求方、质量保证人员和独立评价者，特别是那些对确定和评价软件产品质量负责的人员所使用。

<!-- slide: 93 -->

## GB/T 18905-2002 “软件工程 产品评价”

- GB/T 18905-2002系列标准等同于ISO/IEC 14598标准是为软件产品质量的测量、评估和评价提供了方法。
- 软件质量评价的基本部分包括：质量模型、评价方法、软件的测量和支持工具。
- GB/T 18905-2002系列由6部分组成：
  - GB/T 18905.1-2002，概述软件产品评价的产品，提供评价需求和指南
  - GB/T 18905.2-2002，策划和管理
  - GB/T 18905.3-2002，开发者用的过程
  - GB/T 18905.4-2002，需求方用的过程
  - GB/T 18905.5-2002，评价者用的过程
  - GB/T 18905.6-2002，评价模块的文档编制
- 从适用范围上，GB/T 18905-2002是供软件的开发者、软件的需求方和独立的评价者，特别是供那些负责软件产品评价的人员使用的。

<!-- slide: 94 -->

## GB/T 15532-2008 “计算机软件测试规范”

- GB/T 15532-2008对主要的测试类别按照“测试对象和目的”、“测试的组织和管理”、“技术要求”、“测试内容”、“测试环境”、“测试方法”、“准入条件”、“准出条件”、“测试过程”和“输出文档”等条目做出要求。
- 在附录中还介绍了软件测试方法、软件可靠性的推荐模型、软件测试部分模板、软件测试内容的对应关系等
- GB/T15532-2008规定了计算机生命周期内各类软件产品的基本测试方法、过程和准则，适用于计算机软件生命周期的全过程，适合计算机软件的开发机构、测试机构及相关人员使用

<!-- slide: 95 -->

## GB/T 17544-1998 “信息技术 软件包 质量要求和测试”

- GB/T 17544-1998等同于ISO/IEC 12119-1994,它规定了软件包的质量要求及针对这些要求如何对软件包进行测试的规则。
- 质量要求从产品描述、用户文件、程序及数据三个方面进行了规定，测试细则依据这些规定来制订。
- GB/T 17544-1998适用于软件包，例如文本处理程序、电子表格、数据库程序、图形软件包、技术或科学函数计算程序及实用程序等。

<!-- slide: 96 -->

## 军用软件测试标准

- GJB 2434-2004 “军用软件产品评价”
- GJB 1268-2004 “军用软件验收要求”
- GJB 5234-2004 “军用软件验证和确认”
- GJB 5236-2004 “军用软件质量度量”
- GJB/Z 141-2004 “军用软件测试指南”
- GJB/Z 142-2004 “军用软件安全性分析指南”

<!-- slide: 97 -->

## GJB 5236-2004 军用软件质量度量

- 军用软件产品的质量模型和基本的度量
- 软件质量
- 可靠性
- 功能性
- 易用性
- 效率
- 维护性
- 可移植性
- 适合性
- 准确性
- 互操作性
- 安全保密性
- 功能性的
- 依从性
- 成熟性
- 容错性
- 易恢复性
- 可靠性
- 依从性
- 易理解性
- 易学性
- 易操作性
- 吸引性
- 易用性
- 依从性
- 时间特性
- 资源利用性
- 效率的依从性
- 易分析性
- 易改变性
- 稳定性
- 易测试性
- 维护性的
- 依从性
- 适应性
- 易安装性
- 共存性
- 易替换性
- 可移植性
- 依从性

<!-- slide: 98 -->

## 软件度量的误区

- 目的不明，事后发现度量的内容与管理无关；
- 使用度量去评价个人；
- 开发人员拒绝执行，认为会否认其工作业绩；
- 度量过多，要求广泛收集数据，程序繁琐，不堪重负；
- 认为度量结果报告无法引导管理活动；
- 管理部门看到可能发生的问题或无成功的结果，而放弃 支持度量工作
- 过分强调LOC单个因素的度量

<!-- slide: 99 -->

## 主要内容

- 概述-关于软件质量
- 软件代码度量
- 覆盖率度量
- 软件缺陷度量
- 软件质量度量标准
- 软件质量度量工具的应用

<!-- slide: 100 -->

## 软件质量度量工具

- McCabe
- Logiscope

<!-- slide: 101 -->

## 关于McCabe

- 40多年的关键系统软件测试经验 .
  - 已分析过超过 250亿行的代码
  - 数以千计的用户在使用
  - 适用于关键性工程
  - 大量政府和商业客户

<!-- slide: 102 -->

## 发展历程

- Tom McCabe 1976年发表《软件复杂度》的论文
- 1977年建立McCabe&Associates公司，推广结构测试方法
- 1982年发表论文《结构测试：使用圈复杂度的软件测试方法》（美国国家标准局专刊500-99），McCabe测试技术被美国国家标准技术学会（NIST）采用
NIST Special Publication 500-235. Structured Testing: A Testing Methodology Using the Cyclomatic Complexity Metric. McCabe & Associates.

<!-- slide: 103 -->

## McCabe复杂度在业界的应用

<!-- slide: 104 -->

## McCabe复杂度

- 由以下机构的独立研究证明
  - 美国国防部
  - 美国海军武器系统
  - 通用电子
- 圈复杂度可以很好的预测
  - 错误发生的可能性
  - 代码可被理解的程度
  - 维护的工作量
  - 调试的容易程度
- 经验显示，McCabe复杂度与错误发生率密切相关

<!-- slide: 105 -->

## McCabe IQ 结构

- McCabe IQ Framework
- (Code analysis, Execution monitoring, Data usage, Visualization)
- McCabe Source Code Parsing Technology
- C  C++  Java  JSP  Visual Basic  PERL  Cobol
- VB.NET  Fortran  Ada  PL1  ASM370  M204
- McCabe
- EQ
- McCabe
- Test (Coverage)
- McCabe
- Change
- McCabe
- Slice
- McCabe
- Data
- McCabe
- Compare
- McCabe
- OO

<!-- slide: 106 -->

## McCabe EQ

- 怎样度量和提高软件质量?
![image](../_visuals/9d10389908ca1f49eb3d75e03d4d1af86270063afd99290f86535be54bd49896.jpg)

Battlemap. Program Multipad, Functional View, Standard Mode. System Metrics: S0=100, S1=83, ObjectS1=83 [root: MPFrameWndProc]. Coloring on metrics evg and vg (primary/secondary). 节点颜色绿/黄/红区分指标；根节点 MPFrameWndProc，CommandHandler，以及 ReadFile、ChangeFile、PrintFile、Find、FindNext、FindPrev、QueryCloseAllChildren、AlreadyOpen、AddFile、GetPrinterDC、MyFindText、LoadFile、RealSlowCompare 等调用节点。Program 'Multipad' loaded.




Module Metrics, Page 1, 03/11/98. Program: cache.

| Module Name | Mod # | v(G) | ev(G) | iv(G) | # Lines | Line # |
|---|---:|---:|---:|---:|---:|---:|
| main | 2 | 15 | 1 | 14 | 115 | 240 |
| cache:BlockToReplace | 18 | 9 | 1 | 3 | 40 | 171 |
| cache:PlaceAddressInCache | 15 | 5 | 3 | 2 | 26 | 213 |
| cache:fAddressInCache | 14 | 5 | 3 | 2 | 24 | 110 |
| cache:DisplayCache | 6 | 3 | 1 | 3 | 20 | 88 |
| cache:WriteAddress | 10 | 3 | 1 | 2 | 16 | 153 |
| cache:log2 | 4 | 3 | 1 | 1 | 12 | 58 |
| cache:ReadAddress | 9 | 2 | 1 | 2 | 15 | 136 |
| cache:CreateCache | 5 | 2 | 1 | 2 | 14 | 72 |
| cache:SetNumFromBlockFrame | 17 | 1 | 1 | 1 | 9 | 368 |
| cache:BlockFrameFromAddress | 16 | 1 | 1 | 1 | 9 | 357 |
| Total | | 49 | 15 | 33 | 300 | |
| Average | | 4.45 | 1.36 | 3.00 | 27.27 | |

Rows in Report: 11.


Metric Trends — Page 1 of 5 v(G)。Program: pget3；Metric: v(G) (02/19/98 to current)；Thr 10.00；Min 1.00。趋势图绿色折线从高于黄色阈值线下降到与其相交，随后下降至低于阈值并趋于平坦。Page 1 03/09/98。Module Name / v(G) 02/19/98：do_asku nov1、do_gotu nov1、do_many_avch nov1、do_many_ward nov1、do_many nov1、do_gprec_loop_split nov1、do_gprec_loop nov1、do_gprec nov1、do_match nov1、do_gokay nov1、pget_main 77。Total 77；Average 77.00；Maximum 77；Rows in Report: 11。

<!-- slide: 107 -->

## 测量软件质量

- 得到代码的流程图
节点边：0→1*→2→3；3→4*→5→6；3→13*→14→15→16；6→7→12；6→8→9*→10；10以黄色回路回到8；8以紫色弧线连到11；11→12；16→17→18*→19→23；16→20→21*→22→23；12→24；23→24；24→25。星号标记绿色节点。
- 简单的, 结构好的代码
向左红箭头（上一页/返回按钮图示）。

<!-- slide: 108 -->

## 测量软件质量

- 得到代码的流程图
![image](../_visuals/a80bbf5af569ce888b7567f4bde52de184b1d7adfe6ac14af5b345060251ba13.png)

密集控制流图。节点编号从0至194，可见青色普通连接、灰白标注、绿色星号高亮节点以及黄色、紫色循环弧线；具体路径请见图。


- 复杂的, 结构差的代码
向左红箭头（上一页/返回按钮图示）。
- 难 于 理 解
红色方块（停止按钮图示）。
- 不 好 测 试
红色方块（停止按钮图示）。
- 可能带有错误
红色方块（停止按钮图示）。

<!-- slide: 109 -->

## 测量软件质量

- 强大的图形技术帮助系统分析
- 散点图比较任意两个度
向左红箭头（上一页/返回按钮图示）。
![image](../_visuals/ad77f000ea8764e30ad2db4e794154e825871f2b5122cae6b5ab689c920eae7d.png)

横轴 v(G)、纵轴 ev(G)，标记交点附近坐标 (10.00, 4.00)。绿色星形散点；部分沿底部聚集，另一组总体从左下向右上分布。


- Unstructure
- Logic size
- 不可信的,难维护的函数
红色方块（停止按钮图示）。
- 可信的,易于维护的函数
红色方块（停止按钮图示）。

<!-- slide: 110 -->

## 软件可视化

- 颜色可配置
- 关注模块之间的调用关系
![image](../_visuals/fc42e089eacd8dc23380fba64fa479ba26f20e6c4b463051bc5d0aff0e1b3d84.png)

节点：2 main（红）、8 commands（红）、26 command:cmd_char（黄）、53 command:cmd_erase、116 caret_char、112 bell、115 control_char、75 backspace、117 vbell、129 tputs、118 putc、126 flush、130 write（绿）。青色连接展示功能调用及共享下级节点。


- 内部复杂度低

- 内部复杂度中

- 内部复杂度高

- 提高理解
向右红箭头（下一页/前进按钮图示）。
- 部分代码放大
向右红箭头（下一页/前进按钮图示）。

<!-- slide: 111 -->

## 软件可视化

![image](../_visuals/3d1827613865117890f104a2a5176a0f29846e4c4900a0e3e3f1e0e822d90d70.png)

AH init_option；源码行341–368：
```c
init_option()
{
    register struct option *o;
    register char *p;
    /* First do special cases, not in option table. */
    first_cmd = every_first_cmd = (0);
    f_nbufs = 5; /* -bf */
    p_nbufs = 12; /* -bp */
    p = all_options;
    *p++ = 'b';
    for (o = option; o->oletter != '\0'; o++)
    {
        /* Set each variable to its default.
         * Also make a list of all options, in "all_options".
         */
        *(o->ovar) = o->odefault;
        *p++ = o->oletter;
        if (o->otype & 02)
            *p++ = ((o->oletter)-'a'+'A');
    }
    *p = '\0';
}
```
高亮第356行（AH1 AH2）；341行AH0，362行AH3，364行AH4，365行AH5，366行AH6 AH7，368行AH8。


- 逻辑图和代码列表
向左红箭头（上一页/返回按钮图示）。
- 图形和代码之间
- 交叉参考

<!-- slide: 112 -->

## 测试路径的设计

![image](../_visuals/bbeff5570c9e5dd329f2c5f88588a041685be0cb2666b43129a55e4a75873ecb.png)

Test Paths for 'convert'; Page 6 of 8 convert; Magnification Level: 2; Graph (45)%；Program Convert；convert (G)；Cyclomatic Test Path (6 of 8)；Cyclomatic 8；Essential 1；Design 2。05/17/02；Superimposed、Upward Flows、Loop Exits、Plain Edges。Cyclomatic Test Path 6 (of 8) 可见序列：0 1 2 3 4 5 6 13 14 15 16 17 18 19 ... 26 27 28 29 30 31 32 33 34（窗口截断中段）。
- 39(3): ret_val==OK ==> TRUE
- 45(4): type ==> OCTAL
- 69(14): ret_val==OK ==> TRUE
- 83(21): digit>9 ==> TRUE
- 94(27): temp_number!=0 ==> FALSE



<!-- slide: 113 -->

## 评估软件变更影响

- 某一模块修改对整体系统的影响。
- 模块内部包含代码的修改

<!-- slide: 114 -->

## 评估软件变更影响

- 模块内部包含代码的修改
- 工具会给出模块的影响

<!-- slide: 115 -->

## McCabe Test

- 关注于动态测试
- 设定测试计划
- 评定测试覆盖率
- 定位测试过的代码
- 提高软件可靠性，降低风险
![image](../_visuals/21df41a8ab86fc6a7de2c4e9d85293e671086ef89eb455dd5cdca8d395603e31.jpg)

Battlemap。Program Multipad, Functional View, Coverage Mode。System Metrics: S0=100, S1=83, ObjectS1=83 [root: MPFrameWndProc]。Coloring on Path Coverage。可见黄色节点5 MPFrameWndProc、22 CommandHandler、50 QueryCloseAllChildren；绿色47 Find；红色40 ReadFile、41 ChangeFile、46 PrintFile、48 FindNext、49 FindPrev、51 CloseAllChildren、62 AddFile、63 GetPrinterDC、64 MyFindText、91 LoadFile、92 RealSlowCompare；底部提示 Import complete。




Test Coverage Report — Page 1 10/02/98
|Module Name|v(G)|% Paths Covered|iv(G)|% iv(G) Covered|Branches|% Branches Covered|
|---|---:|---:|---:|---:|---:|---:|
|AlreadyOpen|9|11.11|5|20.00|17|11.76|
|AddFile|4|0.00|4|0.00|7|85.71|
|LoadFile|4|25.00|4|25.00|7|57.14|
|ReadFile|4|0.00|3|0.00|7|71.43|
|ChangeFile|3|0.00|3|0.00|5|0.00|
|RealSlowCompare|6|33.33|3|66.67|11|54.55|
|MyFindText|5|60.00|5|60.00|9|88.89|
|FindPrev|1|100.00|1|100.00|1|100.00|
|FindNext|1|100.00|1|100.00|1|100.00|
|Find|1|100.00|1|100.00|1|100.00|
|GetPrinterDC|9|0.00|7|0.00|17|0.00|
|PrintFile|15|0.00|14|0.00|29|0.00|
|MPFrameWndProc|8|75.00|8|75.00|10|80.00|
|InitializeMenu|11|54.55|6|33.33|21|66.67|
|CloseAllChildren|5|0.00|4|0.00|9|0.00|
|CommandHandler|27|29.63|26|30.77|31|29.03|
|MPError|1|100.00|1|100.00|1|100.00|
|QueryCloseAllChildren|4|25.00|4|25.00|7|71.43|
|Total|118||100||191||
|Average|6.56|39.65|5.56|40.88|10.61|56.48|
Rows in Report: 18（照图记录）。


![image](../_visuals/0e455b269d2bc7950a9eb907174465a3fde358d744abef94d4c10aab5a07d8ff.png)

Test Paths for 'main'。Page 1 of 9 main；Program: shape；main (BM)；Cyclomatic Test Path (1 of 9)；Cyclomatic 9；Essential 4；Design 6。路径序列可见 0 1 2 3 4 5 6 7 8 11 ... 33 34 35 40 41 42 47 48 49 50 51 52 53 58 59 60 61（中间被窗口截断）。
- 1622(6): argc==1 ==> TRUE
- 1629(15): !strcmp(szAddshape,"y") ==> FALSE
- 1637(23): !strcmp(szAddshape,"y") ==> FALSE
- 1647(35): theShapeList.Elements() ==> FALSE
- 1656(42): theShapeList.Elements() ==> FALSE
- 1670(53): !strcmp(szAddshape,"y") ==> FALSE



<!-- slide: 116 -->

## 聚焦软件测试

- 自动跟踪软件执行
- 得到测试信息
- 产生覆盖率报告
- 存储覆盖率结果

<!-- slide: 117 -->

## 聚焦软件测试

![image](../_visuals/a8be66ad355c5f061c85518a522e4bb84fb3d74b963e268c85b94bb495a42d02.png)

软件覆盖视图：大量青色连线与灰色连线交叉构成网络，部分节点以红白微小标记显示；需比较实际图形中覆盖边。




Branch Coverage Metrics — Page 1 08/10/98; Program: chess
|Module Name|# Branches|# Covered|% Covered|
|---|---:|---:|---:|
|UnmakeMove|35|0|0.00|
|SEARCH:UpdatePieceList|5|0|0.00|
|SEARCH:EnPassant|5|0|0.00|
|ShowNodeCnt|3|0|0.00|
|SMessageBox|1|0|0.00|
|MakeMove|59|13|22.03|
|castle|37|10|27.03|
|VerifyMove|27|13|48.15|
|SqAtakd|41|20|48.78|
|algbr|13|7|53.85|
|SEARCH:LinkMove|27|15|55.56|
|MoveList|13|8|61.54|
|SEARCH:GenMoves|21|14|66.67|
|ElapsedTime|15|11|73.33|
|UpdateClocks|11|9|81.82|
|ZeroRPT|5|5|100.00|
|InitializeStats|11|11|100.00|
|Total|329|136|738.76|
|Average|19.35|8.00|43.46|
Rows in Report: 17


- 覆盖率报告
![image](../_visuals/b0ea9d9504e7724a5ca2d2ba443f2627c79aa139d8013ff7f94c248e9697134c.png)

Slice for 'OutputMove'。Graph (47)%；Program: chess；OutputMove (CE)；Edge Coverage Graph；Cyclomatic 7；Essential 1；Design 7；08/10/98；Superimposed、Upward Flows、Loop Exits、Plain Edges。Annotated Source Listing，Program: chess，File: ..\MSWDSP.i，Language: instc_app；CE OutputMove；v(G)=7, ev(G)=1, iv(G)=7，Start Line 80570。源码高亮多处分支条件：`root->flags & 0x0400`、`root->score == -9999`、`root->score == 9998`、`root->score < -9000`、`root->score > 9000`、`flag.post`，及消息提示、显示更新、节点计数。原图右端截断的代码不补写。


- 测试的路径
- 测试的代码

<!-- slide: 118 -->

## 聚焦软件测试

![image](../_visuals/831fa7499f2a9215f42fd0113e13a758592f2e62bc217e2a565db21de291f110.png)

软件覆盖视图，青色边相较前图呈现不同实际执行覆盖范围；灰色、红白节点标记与青色覆盖连线需保留。


Chess；菜单 File / Edit / Options / Skill / Side / Colors / Hint。标准国际象棋初始棋盘（红方棋子在第7–8横排、白方在第1–2横排）；Computer is black；It is White's turn；You: 5:00；Computer 未显示时间。
- 可以测试任何类型的应用
向左红箭头（上一页/返回按钮图示）。

<!-- slide: 119 -->

## 聚焦软件测试

- 走棋…...
向左红箭头（上一页/返回按钮图示）。
Chess；菜单 File / Edit / Options / Skill / Side / Colors / Hint。标准国际象棋初始棋盘（红方棋子第7–8横排、白方第1–2横排）；Computer is black；It is White's turn；You: 5:00；Computer 未显示时间。

<!-- slide: 120 -->

## 聚焦软件测试

- 执行被跟踪…
- 跟踪文件产生
向左红箭头（上一页/返回按钮图示）。
Chess。My move is e7e6；Computer: 5:00；You: 0:00；Computer is black；It is White's turn。画面白兵已从 e2 移到 e4，红方 e7 兵仍显示在 e7，其余可见棋子处于初始位置。
- 跟踪文件
- 001000101100

<!-- slide: 121 -->

![image](../_visuals/65a85e44c1d4acbf95c7dc78c5ca550ef2357f6e15e829e5c4f8a900d3b41339.png)

覆盖网络图：主要交叉连线为灰白色而非青色，节点保留红白标记。


- 图形显示覆盖率信息
- 输入跟踪信息
向左红箭头（上一页/返回按钮图示）。
- 001000101100
- 聚焦软件测试

<!-- slide: 122 -->

## 聚焦软件测试

![image](../_visuals/a8be66ad355c5f061c85518a522e4bb84fb3d74b963e268c85b94bb495a42d02.png)

软件覆盖视图：大量青色连线与灰色连线交叉构成网络，部分节点以红白微小标记显示；需比较实际图形中覆盖边。


- 显示执行路径
- 显示测试的程度
向左红箭头（上一页/返回按钮图示）。
- 被测的代码

<!-- slide: 123 -->

## 聚焦软件测试

![image](../_visuals/fc42e089eacd8dc23380fba64fa479ba26f20e6c4b463051bc5d0aff0e1b3d84.png)

节点：2 main（红）、8 commands（红）、26 command:cmd_char（黄）、53 command:cmd_erase、116 caret_char、112 bell、115 control_char、75 backspace、117 vbell、129 tputs、118 putc、126 flush、130 write（绿）。青色连接展示功能调用及共享下级节点。




Data Dictionary；File / Reports / Highlight / Help；4 data elements in specified data set；cmd_col ... curr_ac。
|Dcl Name|Type|Module|
|---|---|---|
|glo cmd_col|int|cmd_char|
|glo cmd_col|int|cmd_erase|
|glo cmd_col|int|commands|
|glo curr_ac|int|main|
Page 1 of 1；Locate Element；Data Set ...；Create Class ...；Find Module on Battlemap。


- 数据集合
- 显示数据集合
向左红箭头（上一页/返回按钮图示）。
- 数据字典，分析数据的使用

<!-- slide: 124 -->

## 可视化数据

- 数据可以跟踪
![image](../_visuals/d37f07af247e78c7455047e22daf785e6ef7049410117bf7b983c9d6fed21df7.png)

节点：2 main、8 commands（灰底红字）；23 cmd_char（灰底红字）；50 cmd_erase、121 caret_char、120 control_char、123 putc（灰底绿字）；117 bell、73 backspace、122 vbell、134 tputs、131 flush、135 write（绿底）。青色连线及箭头详见图。


- 数据在这里

<!-- slide: 125 -->

## 可视化软件

![必要图示](../_visuals/a958e0069ee18af70b0eeadc239eaf9c2e683c330f87d9d014921248f79a0751.png)

McCabe 分析界面：左侧编号 0—37 的控制流图，Loop Exits、Plain Edges；右侧 File: ..\ch.1，Language: c_npp，Module Letter/Name，v(G)=12，ev(G)=5，iv(G)=6，Start Line=278，模块 A fch_get。屏幕右边原本截断，省略号表示截断。
```c
fch_get()
{
    register struct buf *bp;
    register int n;
    register int end;
    POSITION pos;

    /*
     * Look for a buffer holding the desired bloc…
     */
    for (bp = buf_anchor.next; bp != ((struct bu…
        if (bp->block == ch_block)
            goto found;
    /*
     * Block is not in a buffer.
     * Take the least recently used buffer
     * and read the desired block into it.
     */
    bp = buf_anchor.prev;
    bp->block = ch_block;
    pos = ch_block * 1024;
    if (ispipe)
    {
        /*
         * The block requested should be one …
         * the last block read.
         */
        if (ch_block != ++last_piped_block)
        {
```
结构标注：278 A0；288 A1 A2；289 A3*；290 A4；296 A5 A6*；299 A7；305 A8*。


- 跟踪到流程图和代码列表中
- 数据在这里
- 强大的数据显示工具
向左红箭头（上一页/返回按钮图示）。

<!-- slide: 126 -->

## McCabe的质量分析报告



McCabe质量分析报告（目录节选）：

| 章节 | 页码 |
|---|---:|
| 2. 被分析的源代码文件清单 | 2 |
| 3. 软件质量详细报告 | 3 |
| 3.1 静态质量分析模型 | 3 |
| 3.1.1 质量因素 | 3 |
| 3.1.2 质量标准 | 3 |
| 3.1.3 复杂度 | 3 |
| 3.2 函数可测试性的分析报告 | 3 |
| 3.2.1 质量报告 | 3 |
| 3.2.2 函数 Metrics 详细描述 | 8 |
| 3.2.3 函数可视化详细报告 | 9 |
| 3.3 函数稳定性的分析报告 | 10 |
| 3.3.1 质量报告 | 10 |
| 3.3.2 函数 Metrics 详细描述 | 15 |
| 3.3.3 函数可视化详细报告 | 15 |
| 3.4 函数可改变性的分析报告 | 16 |
| 3.4.1 质量报告 | 16 |
| 3.4.2 函数 Metrics 详细描述 | 21 |
| 3.4.3 函数可视化详细报告 | 22 |
| 3.5 函数可分析性的分析报告 | 23 |
| 3.5.1 质量报告 | 23 |
| 3.5.2 函数 Metrics 详细描述 | 28 |
| 3.5.3 函数可视化详细报告 | 28 |




根据以上统计，此被测程序中可分析性质量等级为差的函数共10个，在被分析的源代码中占7.24%，其余统计结果如下：

| 质量因素 | 优秀 | 良好 | 合格 | 差 |
|---|---:|---:|---:|---:|
| 可分析性 | 78 | 34 | 16 | 10 |

McCABE IQ 质量分析报告，第27页。

### 3.5.2 函数 Metrics 详细描述
描述质量报告中处于等级差的函数 Metrics 统计。

| 函数名字 | File | vg | evg | 行数 |
|---|---|---:|---:|---:|
| ChessWndProc | D:\chess\CHESS.C | 112 | 23 | 484 |
| EVAL\KingScan | D:\chess\EVAL.C | 31 | 21 | 74 |
| EVAL\PawnValue | D:\chess\EVAL.C | 60 | 42 | 124 |

最后一行底部被工具栏遮挡，余下未展示。



<!-- slide: 127 -->

## 软件质量度量工具

- McCabe
- Logiscope

<!-- slide: 128 -->

## Logiscope 工具集

- Logiscope 是领先的质量评估工具集:
- Logiscope RuleChecker
  - 自动代码规则检查
- Logiscope QualityChecker
  - 质量评估与图形代码视图
- Logiscope TestChecker
  - 基于结构的测试与测试覆盖率分析

> 备注：The lists below show the supported languages and dialects for Logiscope: 
CANSIKernighan & RitchieMicrosoft 1.5Microsoft 2.0Microtech research 4.4SUN CGNU 3.0GNU D950 1.1HP CIARDIAB 4.4Borland 3.0Borland 5.0C++GNU 2.7HP C++Microsoft 1.5Microsoft 2.0Microsoft 5.0Microsoft 6.0Sun Sparc C++ compiler 4.0IBM C++ 3.1Digital C++ 6.0AdaAda 83Ada 95JavaJDK 2 compiler

<!-- slide: 129 -->

## Logiscope QualityChecker

- 对于C, C++, Ada & Java，提供了超过了190个程序度量元与面向对象的度量元
- 可裁剪的适于项目/公司的质量模型
- 可定制的自动报表生成工具 (HTML, Word)
- 与开发环境集成 (IDEs)

> 备注：Out-of context file parsing means that you don ’t need all the project files to study a single file. You can even take a UNIX C source file and study it alone on Windows.

<!-- slide: 130 -->

## 用Logiscope 进行控制流分析

- 对测试的需求:
    - “函数不得具有过分复杂的结构”
    - “应该避免重复的源代码”
    - “在一个块中，在一个分支语句或exit语句之后不得有其它语句”…
- 原理:
  - 把每个函数的控制流表示为一个图形
  - 查找易错的结构 :
    - 非均匀过程流
    - 缺乏处理层次
    - 缺乏代码的重构
    - 死代码…

<!-- slide: 131 -->

## 用Logiscope 进行控制流分析

- 缺乏处理层次 ?

> 备注：This graphic suggests that the code might be better decomposed into extra functions, to improve maintenability.

<!-- slide: 132 -->

## 用Logiscope 进行控制流分析

- 重复的代码 ?  缺乏对类的重构 ?

> 备注：This graphic suggests that the code might have identical pieces (copy-paste?) that should be refactored & placed in a single function, to avoid maintaining 3 times the same code. Finding this during a peer review could be very time-consuming.

<!-- slide: 133 -->

## 用Logiscope 进行控制流分析

    - 非均匀过程流! A bug ?

> 备注：A switch without a break – may be on purpose, may be a bug (missing a « ; »). Click and naviage to the code to check. Even if normal, a special test may be required.

<!-- slide: 134 -->

## 用Logiscope 进行控制流分析

- 死代码 !

<!-- slide: 135 -->

## 用Logiscope 分析组件的耦合

- 对测试的需求:
  - “对操作系统的依赖性应该进行优化/使依赖性最小”,
  - “对非自己开发的软件的依赖性应该进行优化/使依赖性最小”
  - “应该严格限制软件单元之间的依赖性” …
- 原理:
  - 在组件之间用图形来表示调用/使用关系,
  - 把组件分组后组合到更高的层次,
  - 分析组件间的耦合性。

<!-- slide: 136 -->

## 用图形表示软件的构架

- 指出程序的缺陷
  - 缺乏层次,
  - 递归调用：直接与间接,
  - 关键资源 (被多个组件所调用)…
- 从图形视图的任意一点回到源代码
- main
- reset
- dummy
- score
- find_digit
- format_output
- skipline
- prompt
- getcod
- play
- ram
- rom
- make_cod
- print

<!-- slide: 137 -->

## 用Logiscope 进行代码质量评估

- 对测试的需求:
  - “组件的内部结构不应该过分复杂”
- 原理:
  - 对每个组件度量其复杂性属性
  - 把结果与极限值进行比较
  - 测量值超出极限值的比率
- 可变更性
- DRCT_CALLS
- DRCT_CALLS
- 可分析性
- 可测试性
- 稳定性
- PATH
- PARA
- VG
- STMT
- AVGS
- COMF
- PARA
- PARA
- LVAR
- VOCF
- GOTO
- NBCALLING
- RETU
- LEVL

> 备注：The Kiviat analysis provides a graphic display of the state of an object (component or application) with respect to limit values:
• each axis represents a metric,
• limits are indicated by two circles: the inner circle corresponds to the minimum value accepted, and the outer circle corresponds to the maximum value accepted,
• the polygon links all values obtained for the object analyzed,
• limit values defined and values found for the various metrics are given in the upper left hand corner of the graph (See the graph below),
• the overall assessment of results is immediate. If values are acceptable, the polygon will be drawn between the two circles. Kiviat graphs can thus be compared to a template.
 In our example, STABILITY is good (only the number of Direct calls is out of bounds) but TESTABILITY is poor (Number of levels and number of paths are also out of bounds)

The Kiviat chart, although a simple idea, is one of our key differentiators. Logiscope uses multiple metrics to identify higher level quality values (McCabe for instance will focus on VG). This is similar to estimating the risk of driving a car. Speeding is a risk factor, but if the driver is also elderly, has had a drink, if the road is wet… the risk is high, even though the parameters may be OK seperately.

<!-- slide: 138 -->

## Logiscope QualityChecker 提供质量度量元

- 综合的度量元组
  - 函数域
  - 类域
  - 应用程序域
  - 复杂性
- 可以创建需定制的度量元
  - 用基本度量元的组合
  - 用脚本来写新的度量元
- 支持所有的语言:
  - 圈复杂度 V(G),
  - 注释频率,
  - 嵌套的层次数,
  - 执行路径数,
  - 宏的数量,
  - 等等.
- 面向对象的语言:
  - 继承树的深度,
  - 类的耦合度,
  - 类的内聚性,
  - 方法的继承重构,
  - 依赖的方法的个数,
  - 等等.

> 备注：OLE support: allows users to integrate Logiscope results in other Windows applications such as Word, Excel, etc.

READ !

<!-- slide: 139 -->

## 用 Logiscope来评价代码质量

- 符合ISO 9126 的质量模型
  - 提炼质量特性与特征来进行软件质量度量
  - 设置性能层次/极限值，比率层次
  - 经过裁剪可以适合项目或公司的需求
- 因素
- 准则
- 度量元
- 极限值
- [1..10]
灰度质量等级示意条：竖向由白色、浅灰、灰色、灰色至黑色区域组成；前四格等高，下方黑区较长。对应页面另列优秀、一般、好、差等质量等级。
- 优秀
- 一般
- 好
- 差
- 功能性
- 可靠性
- 可用性
- 可维护性
- 效率
- 可移植性
- 可分析性
- 可变更性
- 稳定性
- 可测试性
- 圈复杂度
- 层次个数
- 参数的个数

> 备注：ISO 9126 provides the definition of the characteristics and associated quality evaluation process to be used when specifying the requirements for and evaluating the quality of software products throughout their life cycle. (Note: This standard does not provide sub-characteristics and metrics, nor the method for measurement, rating and assessment.)

It is important to note that most companies focus on functionality; the standard indicates it’s just one area out of 6.
Factor & criteria need to be tuned to each organization. For instance a Install Wizard is important for Microsoft Word, not for nuclear power plant surveillance systems.

Functionality:  is the set of attributes that bear on the existence of a set of functions and their specified properties. The functions are those that satisfy stated or implied needs. 
Reliability :is the set of attributes that bear on the capability of software to maintain its level of performance under stated conditions for a stated period of time. 

Usability :is the set of attributes that bear on the effort needed for use, and on the individual assessment of such use, by a stated or implied set of users. 

Efficiency is the set of attributes that bear on the relationship between the level of performance of the software and the amount of resources used, under stated conditions. 

Maintainability is the set of attributes that bear on the effort needed to make specified modifications. 

Portability is the set of attributes that bear on the ability of software to be transferred from one environment.

<!-- slide: 140 -->

- <number>
- 谢  谢！
- 华南理工大学 计算机科学与工程学院
- 广州市番禺区大学城华南理工大学
- 邮编：510006
- 电子邮件: nieyongwei@scut.edu.cn
