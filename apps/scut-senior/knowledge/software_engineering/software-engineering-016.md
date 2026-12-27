---
source_id: software-engineering-016
course_id: software_engineering
title: c-slides
original_file: "学科资料/软件工程/课件/c-slides06(110408).ppt"
document_role: note
year: 
locator_type: slide
---

# c-slides

<!-- slide: 1 -->

## Chapter 6

- 细述对象
- Copyright 2006 Pearson/Prentice Hall. All rights reserved.

<!-- slide: 2 -->

## Contents

- 6.1   什么是 OO?
- 6.2   OO 开发过程
- 6.3   用例
- 6.4   OO的表示: 一个使用UML的例子
- 6.5   OO 系统设计
- 6.6	OO 程序设计
- 6.7	OO 测度
- 6.8   信息系统的例子
- 6.9  	实施系统的例子
- 6.10 本章对单个开发人员的意义

<!-- slide: 3 -->

## 本章内容

- 面向对象开发的特殊性质
- 用例
- 使用UML
- 面向对象的系统设计
- 面向对象的程序设计
- 面向对象的测度

<!-- slide: 4 -->

## 6.1 什么是 OO?

- OO是一种软件开发方法，它将问题的解决方案组织为离散对象的集合
  - 数据结构
  - 行为操作

<!-- slide: 5 -->

## 6.1 什么是 OO?补充资料 6.1 皇家汽车服务站系统的需求

- 皇家汽车服务站提供三种服务
- 系统必须按月跟踪账单，按日跟踪加油站提供的产品和服务
- 加油站经理可以利用系统控制库存
- 系统会记录信用卡的历史记录
- 系统只适用于定期的老客户
- 系统必须处理和其他系统交互的数据需求
- 系统必须记录税款及其相关信息
- 加油站必须能在需要时检查税收记录
- 系统会给客户发送定期消息
- 客户可以按日租用加油站停车场的停车位
- 系统维护一个账户信息库
- 加油站经理必须在需要的时候能够查看账户信息
- 系统能够给出对价格和折扣的分析报告
- 系统不可用的时间不能超过24小时
- 系统应该保护客户的信息，以防止未授权访问
- 系统能够自动通知账户的所有者

<!-- slide: 6 -->



# Weather system description
A weather data collection system is required to generate weather maps on a regular basis using data collected from remote, unattended weather stations and other data sources such as weather observers, balloons and satellites. Weather stations transmit their data to the area computer in response to a request from that machine.

The area computer validates the collected data and integrates it with the data from different sources. The integrated data is archived and, using data from this archive and a digitised map database a set of local weather maps is created. Maps may be printed for distribution on a special-purpose map printer or may be displayed in a number of different formats.



<!-- slide: 7 -->

## 6.1 什么是 OO?面向对象的特性

- 标识
- 抽象
- 分类
- 封装
- 继承
- 多态
- 持久性

<!-- slide: 8 -->

## 6.1 什么是 OO?对象和类

- 引用或句柄: 对象的名称
- 对象具有
  - 属性 (例如颜色，大小，位置)
  - 行为或操作 (例如起飞，降落，维修)
- 每个对象都是某个类的实例
- 类: 用来描述一组具有相同属性和行为的对象
- 方法: 某个类的操作的特定实现

<!-- slide: 9 -->

## 6.1 什么是 OO?对象和类 (continued)

- 对象分组为类的例子
对象分类示意图：自行车、咖啡杯、大象（两种形象归为同类）、飞机（四种飞机形象归为同类）分别画在各自轮廓区域内，示意对象类别与实例。

<!-- slide: 10 -->

## 6.1 什么是 OO?对象和类 (continued)

- 用方框表示类
- 方框表示了
  - 对象名
  - 属性
  - 行为


## Elephant
属性：Color: text；Number_of_tusks: Integer；Location: text；Weight: float；Height: float。
方法：move_to(location)；wash(date)；feed(amount, date, time)。



<!-- slide: 11 -->

## 6.1 什么是 OO?类的层次结构

- 类的层次是根据类间的相同性或差异性组织的
  - 层次呈现出 OO 类的继承结构
- 一个类定义成子类
- 子类可以继承父类的结构、行为以及属性
- 抽象类用于简化层次
  - 抽象类不能定义对象，除非作为一个子类的实例

<!-- slide: 12 -->

## 6.1 什么是 OO?类层次 (continued)

- 类层次形成的例子


Before：Diesel Fuel、Auto Fuel两个类分别拥有Octane、Cost_per_gallon、amount_remaining()。
After：抽象类（Abstract class）Fuel拥有Octane、Cost_per_gallon、amount_remaining()；Diesel Fuel与Auto Fuel分别继承Fuel，不再各自重复定义共有成员。



<!-- slide: 13 -->

## 6.2 OO 开发过程

- OO 开发过程的优点之一是语言的一致性
- 用OO表示法需要从三个视角表示类
  - 静态视图: 描述对象，属性，行为和关系
  - 动态视图: 描述通信，控制/计时，状态以及状态改变
  - 限制: 描述关于结构和动态行为的约束

<!-- slide: 14 -->

## 6.2 OO 开发过程OO 需求

- 通常使用用户的语言来完成，而且要讨论可能存在于应用领域内的概念和场景
- 概念包括信息、服务和责任
- 领域知识使开发人员能够：
  - 理解系统将要使用的背景
  - 以用户可理解的方式描述需求

<!-- slide: 15 -->

## 6.2 OO 开发过程OO 设计

- 通常使用 OO 方法表示规格说明
- 系统设计识别并表示对象和类 ，而且要知道每个对象的属性和行为的细节
- 系统设计也要识别对象和类的交互和关系
- 程序设计在模型中插入计算特征
- 程序设计插入一些类库的细节
- 程序设计考虑非功能需求

<!-- slide: 16 -->

## 6.2 OO 开发过程OO 编码和测试

- 编码就是将模型转换为 OO程序设计语言
- 随着需求的进展和成熟，实现人员必须细化层次结构并作出相应的调整
- 测试一个OO系统包含一些测试其他任何类型系统所执行的相同活动

<!-- slide: 17 -->

## 6.2 OO 开发过程OO 编码和测试 (continued)

- 不同类型的测试与OO结构的关系
测试层次与抽象级别（Abstraction level，向上升高）：Class→Class Hierarchy→Subsystem→System。Unit testing（单元测试）覆盖 Class、Class Hierarchy；System testing（系统测试）覆盖 Subsystem、System。Integration testing（集成测试）由低层向上；Acceptance testing（验收测试）处于高层。

<!-- slide: 18 -->

## 6.3 用例

- 通过建模用户、外部系统或其他外部实体与要开发的系统之间的对话，用例描述系统应该具有或展现的特定功能
- 用例图的4个要素
  - 参与者
  - 用例
  - 扩充
  - 使用

<!-- slide: 19 -->

## 6.3用例用例的例子

- 皇家汽车服务站需求概述
Customer（客户）关联 Billing Services（账单服务）；Refueling（加油）、Parking（停车）、Maintenance（维修）三个用例的箭头均指向 Billing Services。

<!-- slide: 20 -->

## 6.3用例用例的例子 (continued)

- 皇家汽车服务站图的第一次扩充，使其包括预防性维护
用例关系：Manager、Customer 均分别关联 Parking、Refueling 和 Maintenance Services；Preventive Maintenance（预防性维修）以 extends 扩展 Maintenance Services。

<!-- slide: 21 -->

## 6.3用例用例的例子 (continued)

- 对皇家汽车服务站的第二次扩充，使其包括信用卡系统
Billing Services 关联 Customer、Credit Card System、Manager；Refuel、Parking、Maintenance 三个用例的箭头均指向 Billing Services。

<!-- slide: 22 -->

## 6.3用例用例的例子 (continued)

- 对皇家汽车服务站的第三次扩展，使其包括库存和会计
业务用例关系：Customer—Billing Services；Printer System—Billing Services、Accounting Services；Credit Card System—Maintenance Services。Fuel Services、Parking Services、Maintenance Services 的箭头均指向 Billing Services。Accounting Services→Manager，Controlling Inventory→Manager；Controlling Inventory—Fuel Ordering System、Parts Ordering System。

<!-- slide: 23 -->

## 6.3用例识别参与者

- 哪些用户或小组使用系统执行某项任务?
- 应该需要哪些用户或小组才能使系统完成它的功能?
- 哪些外部系统使用系统执行某项任务？
- 哪些外部系统、用户或小组给系统发送信息？
- 哪些外部系统、用户或小组接收来自系统的信息?

<!-- slide: 24 -->

## 6.4 OO的表示：一个使用UML的例子

- 工作流图
- 对象模型
- 时序图
- 协作图
- 包图
- 构件图
- 部署图

<!-- slide: 25 -->

## 6.4 OO的表示：一个使用UML的例子（2）

- 如何将UML用于需求规格说明、设计和编码中。


## UML在需求、设计和编码各阶段中的应用
- Requirements：Object models、UML use case descriptions and diagrams→Requirements Specifications；Workflow diagrams、Class definitions and relationships→Scenarios。
- Design：Requirements Specifications→UML activity diagrams；Scenarios→UML sequence diagrams。States 类图：UML activity diagrams、UML state diagrams；Class Structure：UML class diagrams、UML object diagrams；Interactions：UML sequence diagrams、UML collaboration diagrams。类图与对象图双向关联；类图→state diagrams，对象图→state diagrams；类图与sequence diagrams双向联系，类图→collaboration diagrams；sequence 与collaboration diagrams 双向关联。
- Coding：UML package diagrams、UML component diagrams、UML deployment diagrams。



<!-- slide: 26 -->

## 6.5 OO 系统设计需求陈述。提取名词

- 结构
- 外部系统
- 设备
- 角色
- 操作过程
- 地点
- 组织机构
- 将要构造的系统所操纵的事情

<!-- slide: 27 -->

## 6.5 OO 系统设计建类向导

- 用某些方式需要“处理”什么？
- 哪些项具有多个属性？
- 什么时候一个类有多个对象？
- 什么是基于需求本身的， 而不是从对需求的理解中导出的？
- 什么属性和操作总是适用于一个类或对象？

<!-- slide: 28 -->

## 6.5 OO 系统设计将候选类和对象分组：第一步

| 属性 | 类 |
|---|---|
| 个人支票 | 客户 |
| 税 | 维护 |
| 价格 | 服务 |
| 现金 | 停车 |
| 信用卡 | 加油 |
| 折扣 | 帐单<br>购买<br>加油站经理 |

<!-- slide: 29 -->

## 6.5 OO系统设计首先将候选类和对象分组：第二步

| 属性 | 类 |
|---|---|
| 个人支票<br>税<br>价格<br>现金<br>信用卡<br>折扣<br>生日<br>姓名<br>地址 | 顾客<br>维护<br>服务<br>停车<br>账单<br>购买<br>定期信息<br>加油站经理 |

<!-- slide: 30 -->

## 6.5 OO系统设计首先将候选类和对象分组：第三步

| 属性 | Classes |
|---|---|
| 个人支票<br>税<br>价格<br>现金<br>信用卡<br>折扣<br>生日<br>姓名<br>地址 | 顾客<br>维护<br>服务<br>停车<br>账单<br>购买<br>定期信息<br>加油站经理<br>警告信<br>零配件<br>账户<br>库存<br>信用卡系统<br>零配订购件系统<br>燃料订购系统 |

<!-- slide: 31 -->

## 6.5 OO系统设计识别行为原则

- 祈使动词
- 被动词
- 动作
- 事情或想起的事件
- 角色
- 操作过程
- 某个组织机构提供的服务

<!-- slide: 32 -->

## 6.5 OO 系统设计UML 方框

- UML方框是为了表示类之间的关系


UML类的三层表示：Class name；Attribute : type = initial value；Operation(arg list) : return type。
类 Bill：
- 属性：`Issue_date : Date`、`Payment_date : Date`。
- 操作：`price()`、`taxes()`、`customer()`、`purchases()`、`add_to_bill(customer, amount, date)`。



<!-- slide: 33 -->

## 6.5 OO 系统设计UML 方框描述类关系

- 继承关系 (is-a relationship): 允许下面的方框继承上面方框的属性和行为
继承（Inheritance，is-a）：Subclass/Subtype `Parking`（属性 `Price : number = 5.00`）的箭头指向 Superclass/Supertype `Services`（属性 `Discount_rate : number`、操作 `price()`）。
空心三角形符号（尖端朝上，UML泛化箭头头部）。

<!-- slide: 34 -->

## 6.5 OO 系统设计 UML 方框描述类关系（2）

- 每个订单都和一个销售员相关联 (相关联的)
- 订单项是订单的一部分 (组合)
类图：Salesperson — receives — Order，Salesperson端基数1，Order端基数1..*；Order — includes — Ordered item 为组合（Order端实心菱形，基数1；Ordered item端1..*）；Order — has — Customer 为聚合（Order端空心菱形），未标基数。

<!-- slide: 35 -->

## 其他几种表示类之间关系的方法

- 6.5 OO 系统设计 UML 方框描述类关系（3） (详细解说UML类图关系)
类之间五种关系线：association（关联，两类之间实线）；composition（组合，实线及菱形端点）；aggregation（聚合，实线及菱形端点）；dependency（依赖，虚线箭头）；navigation（导航，实线箭头）。原图两个菱形色深接近，按各自标签区分。
空心三角形符号，尖端朝右。

<!-- slide: 36 -->

## 6.5 OO 系统设计 用注释和限定词描述UML

- 如何用注释和限定词来进一步描述类的关联
UML关系补充：class A、class B 以实线关联；该关联线中部的虚线连接 associative class（关联类）。class B 另外以虚线连接折角矩形 note（注释）。下方 qualified association（限定关联）：class（类方框）与实线之间嵌入一个小矩形 qualifier（限定符）。

<!-- slide: 37 -->

## 6.5 OO 系统设计皇家汽车服务站第一次设计

![image](../_visuals/dc680511e9ad3c49635046dc8ff9618bece1cc0ab3f3a2f076a0e0f31d02a5e0.jpg)

类图阶段一。类及属性：Periodic Messages(text)、Customer(name,address,birth_date)、Warning Letters(text)、Account(account_number)、Credit Card System、Purchase(date,tax_rate)、Bill(issue_date,payment_date)、Station Manager、Vehicle Maintenance(price)、Part(part_number,price,discount_rate,min_quantity=2,current_quantity)、Fuel(price,discount_rate,min_quantity=100,current_quantity)、Parking(location,price)、Inventory、Parts Ordering System、Fuel Ordering System。
关系：Customer与Periodic Messages、Warning Letters、Account相连；Account—Purchase；Purchase—Bill、Fuel、Vehicle Maintenance、Parking；Vehicle Maintenance—Part；Parking—Fuel、Inventory；Inventory—Part、Parts Ordering System、Fuel Ordering System。具体实线、菱形端点保留原类图。



<!-- slide: 38 -->

## 6.5 OO 系统设计皇家汽车服务站第二次设计

![image](../_visuals/56111e92e21cf3b008eb4b982e6cbae0a92967abfa1112573eeab2d49e452b52.jpg)

类图阶段二。类及属性：Customer(name,address,birth_date,account_number)、Message(text)、Warning Letters(text)、Periodic Messages(text)、Purchase(date,tax_rate)、Credit Card System、Bill(issue_date,payment_date)、Station Manager、Services(price,discount_rate)、Vehicle Maintenance(price)、Parking Space(location)、Parking(location,price)、Refuel(gallons,price)、Inventory、Fuel(min_quantity=100,current_quantity)、Parts Ordering System、Fuel Ordering System、Part(part_number,price,discount_rate,min_quantity=2,current_quantity)。
关系：Periodic Messages、Warning Letters 指向 Message；Customer—Message、Purchase；Credit Card System—Purchase；Purchase—Bill、Services；Warning Letters—Bill；Parking Space—Parking；Parking、Vehicle Maintenance 指向 Services；Vehicle Maintenance—Part；Refuel—Fuel；Inventory以菱形连Fuel和Part，并连Parts Ordering System和Fuel Ordering System。



<!-- slide: 39 -->

## 6.5 OO 系统设计皇家汽车服务站第三次设计

![image](../_visuals/8f41ec88a28b7b8940c38c378800b5e954f9fff2c8696625e24d2b1266a9a780.jpg)

类图阶段三（补充操作、多重度与服务站）。类及成员：Message(text)、Warning Letters、Periodic Messages、Customer(name,address,birth_date,account_number)、Purchase(date,tax_rate;price(),tax())、Bill(issue_date,payment_date;price(),tax())、Credit Card System、Service Station(dormant_account())、Services(discount_rate;price())、Parking(price)、Parking Space(location;is_available())、Refuel(gallons,price;price())、Vehicle Maintenance(price;price())、Fuel(min_quantity=100,current_quantity)、Part(part_number,price,discount_rate,min_quantity=2,current_quantity)、Inventory(order_fuel(),order_part())、Parts Ordering System、Fuel Ordering System。
关系图含 Message 的泛化箭头；Customer与Purchase相连（Customer端0..*，Purchase端1）；Purchase与Bill相连（Purchase端1，Bill端1..*，Bill端菱形）；Service Station—Credit Card System及Purchase（Purchase端1..*）；Parking—Parking Space（1与0..1）；Parking、Refuel、Vehicle Maintenance 指向Services；Fuel—Refuel（0..*与1），Fuel—Inventory（1与1）；Part—Vehicle Maintenance（0..*及1），Part—Inventory（图示菱形及1..*），Inventory—Parts Ordering System、Fuel Ordering System。原图保留所有端点及多重度。



<!-- slide: 40 -->

## 6.5 OO 系统设计类描述模板

- 进行更详细的描述
- 告诉我们
  - 类在整个层次结构中的位置
  - 输出控制
  - 基数
  - 与其他类的关联
- 详细说明类的操作，以及访问类的公共接口

<!-- slide: 41 -->

## 6.5 OO 系统设计类描述模板的例子

- 类名:  refuel
- 类别:  service
- 外部文档:
- 输出控制:  Public
- 层数:  n
- 层次:
- 超类:  services
- 关联:
- fuel in association <name>
- 操作名:  price
- 公有成员:  refuel
- 文档:
- // Calculates fuel final price
- 前置条件:
- gallons > 0
- Object diagram:  (unspecified)
- 语义:
- final_price = gallons * price
- Object diagram:  (unspecified)
- 并发性:  sequential
- 公共接口:
- 操作:
- price
- 私有接口:
- 属性:
- gallons
- price
- 实现:
- 属性:
- gallons
- price
- 状态机:  no
- 并发性:  sequential
- 持久性:  transient

<!-- slide: 42 -->

## 6.5 OO 系统设计包图

- 将系统看作是一小组包，并随后可以扩充成更大一组的类
- 当各个类属于不同的包时，包图说明了类之间的依赖关系
- 两个项是依赖的，是指如果一个项的定义发生改变，则会引起另外一个项的改变变化

<!-- slide: 43 -->

## 6.5 OO 系统设计皇家汽车服务站的包图

- 这里有四个主要包
- 服务包由五个关键类组成
包图：Products → External Systems（虚线依赖箭头），Customers→Products、Customers→Services（虚线）。Services 包内容（图中虚线引出）：类 Services（price()、discount_rate）；Parking（price）、Refuel（Gallons、price、price()）、Vehicle Maintenance（price、price()）分别指向 Services。Parking — Parking Space（location、is_available()），Parking端1、Parking Space端0..1。

<!-- slide: 44 -->

## 6.5 OO 系统设计交互图

- 用来描述设计中的对象如何处理操作和行为
- 两种交互图
  - 时序图: 说明活动或行为发生的时序
  - 协作图: 说明对象之间是如何静态链接的

<!-- slide: 45 -->

## 6.5 OO 系统设计皇家汽车服务站的时序图

- 显示的是 refuel 类的用例
顺序图，自左至右生命线：Customer、Service Station、Credit Card System、Purchase、Refuel。消息：Customer→Service Station: `refuel()`；Service Station→Credit Card System: `verify customer(credit_card_num, amount)`；Service Station→Customer: `pay_by_cash()`，附注 cancel credit card transaction；Service Station→Purchase: `new_purchase(customer, refuel, date, gallons)`，附注 transaction okay；Purchase→Refuel: `new_refuel(customer, date, gallons)`。

<!-- slide: 46 -->

## 6.5 OO 系统设计皇家汽车服务站的协作图

- 显示停车用例
协作/通信图：对象 Customer、Parking Space、Service Station、Purchase、Parking。按编号消息：1 Customer→Parking Space `parking()`；2 Parking Space→Service Station `next_available()`；3 Parking Space→Customer `parking_at(location)`；4 Parking Space→Purchase `new_purchase(customer, parking, date, location)`；5 Purchase→Parking `new_parking(customer, location)`。

<!-- slide: 47 -->

## 6.5 OO 系统设计状态图

- 文档化系统的动态模型
- 说明
  - 一个对象可能经历的状态
  - 触发对象从一个状态转移到另一个状态的事件
  - 每一个状态变化所导致的动作
- 一个对象状态是与一组属性值相关的，并且当发送或接收消息时就会发生事件

<!-- slide: 48 -->

## 6.5 OO 系统设计状态图的例子

- 黑点: 起始节点
- 白点中放一个小黑点: 结束节点
- 矩形: 状态
- 箭头: 状态转移
状态图：初始→Authorizing，自循环守卫 `[time <= 7]`。Authorizing→Authorized，Authorized经 `[payment okay]`→Purchased→终止。Authorizing经 `[payment not okay]`→Rejected→终止。

<!-- slide: 49 -->

## 6.5 OO 系统设计皇家汽车服务站的状态图

- fuel 和 parts 类的状态图


两个库存状态机：
- Fuel：属性 min_quantity=100, current_quantity；初始→Normal stock，Normal stock在 `[amount of fuel >= minimum]` 自循环；进入 Low stock，Low stock在 `[amount of fuel < minimum]` 自循环；`[delivery of new fuel]` 返回 Normal stock；Normal stock可到终止。
- Part：属性 part_number、price、discount_rate、min_quantity=2、current_quantity；初始→Normal stock，Normal stock在 `[number of parts >= minimum]` 自循环；进入 Low stock，Low stock在 `[amount of parts < minimum]` 自循环；`[delivery of new parts]` 返回 Normal stock；Normal stock可到终止。



<!-- slide: 50 -->

## 6.5 OO 系统设计皇家汽车服务站的状态图

- inventory 类的状态图, 订购零配件或燃料: 不同的条件会触发每一个状态
Inventory（操作 `order_fuel()`、`order_part()`）状态机：初始→Normal stock，可直接结束。Normal stock经 `[fuel low in stock]`→Low fuel→Order fuel，Order fuel有自循环，经 `[deliver fuel]` 返回Normal stock；Normal stock经 `[parts low in stock]`→Low parts→Order parts，Order parts有自循环，经 `[deliver parts]` 返回Normal stock。

<!-- slide: 51 -->

## 6.5 OO 系统设计活动图

- 用来建模类中的过程或活动流
- 当用条件判断调用哪个活动时，活动图就用判定节点来表示选择
活动图：初始→Activity A→Activity B→决策菱形，右支 output X；下支分叉到 Activity C、Activity D，两支活动均指向最终节点。

<!-- slide: 52 -->

## 6.5 OO 系统设计皇家汽车服务站的活动图

- inventory 类的活动图
- 可能有两个判定
  - 一个用于验证是否有足够的燃料
  - 另一个用于验证零配件是否在库存中
活动图：初始→verify stock→分两支 verify fuel stock、verify parts stock。燃料支若 okay，则向左经菱形直接进入最终节点；否则进入 order fuel 后终止。零件支若 okay，则向右经菱形直接进入最终节点；否则 order parts 后终止。

<!-- slide: 53 -->

## 6.6 OO 程序设计

- 从系统设计的对象和类开始
- 程序设计中
  - 必须对数据作出更为详细的判断
  - 必须详细说明每个对象接口的特征
  - 必须知道每个操作的操作签名
    - 每个操作的名称
    - 用作操作参数的对象
    - 操作返回值命名
- 对象接口: 对象所有操作签名的集合

<!-- slide: 54 -->

## 6.6 OO 程序设计程序设计考虑：

- 非功能需求
- 可复用构件
- 复用可复用构件
- 用户界面需求
- 数据结构和管理细节

<!-- slide: 55 -->

## 6.6 OO 程序设计构造范式

- 白盒复用: 某个类继承另一个类的性质
  - 给我们一个编译时系统的静态视图
  - 修改更容易并且更直接
  - 不能在运行时轻易修改继承关系
- 黑盒复用: 通过组装进行构造
  - 强制在系统设计中使用封装
  - 使得很容易用某个构造块替换另外一个构造快
  - 那些对象引用另外一些对象并不是总是很清晰的

<!-- slide: 56 -->

## 6.6 OO 程序设计设计助手

- 工具包: 一组相关的、具有明确定义功能的类的集合
- 模式: 抽象体系结构元素的模板
  - 背景: 解释模式使用的情形
  - 约束: 背景中的要素
- 框架: 对特定领域的一部分进行的复用

<!-- slide: 57 -->

## 6.6 OO 程序设计用户界面设计

- 定义将与系统进行交互的人
- 开发系统可能执行任务的每种方式的场景
- 设计用户命令的层次
- 细化用户与系统交互的时序
- 涉及层次中相关的类，以实现用户界面设计决策
- 把用户界面类集成到整个系统的类层次中

<!-- slide: 58 -->

## 6.6 OO 程序设计用户界面设计 (continued)

- 用户界面设计的第一步是以书面的形式布置交互
- 左边的图给出了纸质账单，右边的部分实现开账单过程自动化
![必要图示](../_visuals/3eeecb070c730fe9370939962e95465498a82d9763c52a675cbf313509ca8a81.png)

**Before**

Royal Service Station
65 Ninth Avenue
New York City, NY
BILL

Customer: ______
Date: ______

Purchases

| Date | Type | Amount |
|---|---|---|
| | | |

Total:

**After**

BILL

Customer name: [input]
Issue date: [input]

Purchases

| Date | Type | Amount |
|---|---|---|
| | | |

OK? [button]; purchases list with vertical scrollbar; Total: [input].



<!-- slide: 59 -->

## 6.6 OO 程序设计用户界面设计的例子

- 新的付账屏幕的可能涉及


| Class | Members |
|---|---|
| Window | size; width; customer(); issue_date(); total; purchases; show_bill() |
| Bill | issue_date : DateTime; payment_date : DateTime; price(); tax(); customer(); list_purchases() |
| Purchase | tax(); Tax_rate(); date : DateTime; Price() |
| OK_button | |
| Text Box | |

Window aggregates Bill, OK_button and Text Box (open diamonds at Window). Bill–Purchase association: 1 at Bill, 1..* at Purchase.



<!-- slide: 60 -->

## 6.6 OO 程序设计数据管理设计

- 四个步骤
  - 识别数据、数据结构以及它们之间的关系
  - 设计服务以管理数据结构和关系
  - 找出工具，诸如数据管理系统，来实现某些数据管理任务
  - 设计类和类层次以检查数据管理功能
- OO 解决方案可以使用传统的文件或关系数据库, 但是与OO数据库最容易交互

<!-- slide: 61 -->

## 6.6 OO 程序设计数据管理设计: 应用关系数据库

- 数据库跟踪车辆维护和零配件


Classes:

- Services: discount_rate : float = 0.0; price()
- Vehicle Maintenance: price; price()
- Part: part_number; discount_rate
- Product: min_quantity : float; current_quantity : float; price : float

Vehicle Maintenance → Services; Part → Product; Vehicle Maintenance–Part: 0..* at both ends.

**vehicle maintenance**

| ID | discount_rate | price |
|---|---|---|
| 1 | 10 | 20 |
| 2 | 10 | 35 |
| 3 | 15 | 5 |

**part X vehicle**

| ID | part_number |
|---|---|
| 1 | 1 |
| 2 | 12 |
| 3 | 6 |

**part**

| part_number | min_quantity | current_quantity | price | discount |
|---|---|---|---|---|
| 1 | 10 | 20 | 134.00 | 0.0 |
| 2 | 10 | 14 | 6.50 | 0.0 |
| 3 | 15 | 25 | 21.75 | 5.0 |



<!-- slide: 62 -->

## 6.6 OO 程序设计任务管理设计

- 任务: 系统的处理
  - 事件驱动的任务: 当一个特定的事件发生时启动
  - 时间驱动任务: 在特定时间调用
- 四个步骤
  - 识别要执行的任务
  - 确定任务的优先级
  - 创建一个任务来协调所有其他任务
  - 为每个任务设计对象，并定义它们之间的关系

<!-- slide: 63 -->

## 6.6 OO 程序设计任务管理设计: 任务定义的例子

- 任务名: 订购零配件
- 描述: 目的是当库存已经没有足够的零配件时，自动订购新的零配件
- 优先级: 高，当库存警告报告库存中没有足够的零配件时就会激活它
- 包括的服务: 检验库存
- 由谁管理/管理: 服务站系统
- 通信手段: 与订购零配件连接的调制解调器

<!-- slide: 64 -->

## 6.6 OO 程序设计任务管理设计: 观察者模式

- 当抽象至少具有两个方面，并且其中一些依赖于另外一些时，观者者模式很有用
  - 一对多的依赖关系
- 包括四个主要概念
  - 主题
  - 观察者
  - 具体主题
  - 具体观察者

<!-- slide: 65 -->

## 6.6 OO 程序设计观察者模式 (continued)

- 下图表示了观察者模式概念之间的关系


- Subject: attach(Observer); detach(Observer); notify()
- Observer: update()
- Concrete Subject: getState(); setState(); subjectState
- Concrete Observer: update(); observerState

Subject → Observer (observers). Concrete Subject → Subject; Concrete Observer → Observer; Concrete Observer → Concrete Subject.

Subject.notify(): for all I in observers { update() }
Concrete Subject.getState(): return subject State
Concrete Observer.update(): observerState = subject->getState()



<!-- slide: 66 -->

## 6.6 OO 程序设计观察者模式 (continued)

- 观察者模式的时序图，说明4个概念是如何交互的


Lifelines: Concrete Subject, Concrete Observer 1, Concrete Observer 2.

1. Concrete Observer 1 → Concrete Subject: setState()
2. Concrete Subject → itself: notify()
3. Concrete Subject → Concrete Observer 1: update()
4. Concrete Observer 1 → Concrete Subject: getState()
5. Concrete Subject → Concrete Observer 2: update()
6. Concrete Observer 2 → Concrete Subject: getState()



<!-- slide: 67 -->

## 6.7 OO测度OO 规模测度

- Pfleeger (1991): 适用对象和方法作为基本的规模测度
- Lorenz 和 Kidd 定义了规模的9个方面
  - 场景脚本的数目 (NSS)
  - 关键类的数目
  - 支持类的数目
  - 每个关键类的平均支持类数目
  - 子系统的数目
  - 类规模
  - 子类重载的操作的数目 (NOO)
  - 子类增加的操作的数目
  - 特化索引
    - SI = (NOO X 层次) / (总的类方法)

<!-- slide: 68 -->

## 6.7 OO 测度 开发的不同阶段中，Lorenz 和Kidd 的度量集合

| 度量 | 需求描述 | 系统设计 | 程序设计 | 编码 | 测试 |
|---|---|---|---|---|---|
| 场景脚本的数目 | X |  |  |  |  |
| 关键类的数目 | X | X |  |  |  |
| 支持类的数目 |  |  | X |  |  |
| 平均支持类的数目 |  |  | X |  |  |
| 子系统的数目 |  |  | X | X |  |
| 类规模 |  | X | X | X |  |
| 子类重载的操作的数目 |  | X | X | X | X |
| 子类增加的操作的数目 |  | X | X | X |  |
| 特化索引 |  | X | X | X | X |

<!-- slide: 69 -->

## 6.7 OO 测度皇家汽车服务站的OO视图

- 用Lorenz 和Kidd 的度量，场景脚本的数目等于6


Actors: Customer; Credit Card System; Printer System; Manager; Fuel Ordering System; Parts Ordering System.

Use cases: Biling Services [原图拼写]; Fuel Services; Maintenance Services; Parking Services; Accounting Services; Controlling Inventory.

Connections: Customer–Biling Services; Printer System–Biling Services; Printer System–Accounting Services; Credit Card System–Maintenance Services; Fuel Services → Biling Services; Parking Services → Biling Services; Maintenance Services → Biling Services; Accounting Services → Manager; Controlling Inventory–Manager; Controlling Inventory–Fuel Ordering System; Controlling Inventory–Parts Ordering System.



<!-- slide: 70 -->

## 6.7 OO 测度皇家汽车服务站的类层次，以及 Lorenz和 Kidd 测度



| Metric | Min | Max |
|---|---:|---:|
| Number of Key Classes | 17 | 17 |
| Class Size | 1 | 7 |
| Number of Operations Overridden | 0 | 1 |
| Number of Operations Added | 0 | 0 |
| Specialization Index | 0 | 1 |

Classes:
- Message: text
- Warning Letters
- Periodic Messages
- Customer: name, address, birth_date, account_number
- Purchase: date, tax_rate, price(), tax()
- Bill: issue_date, payment_date, price(), tax()
- Credit Card System
- Service Station: dormant_account()
- Parking: price
- Services: discount_rate, price()
- Parking Space: location, is_available()
- Fuel: min_quantity=100, current_quantity
- Refuel: gallons, price, price()
- Vehicle Maintenance: price, price()
- Part: part_number, price, discount_rate, min_quantity=2, current_quantity
- Inventory: order_fuel(), order_part()
- Parts Ordering System
- Fuel Ordering System

Relationships:
- Warning Letters → Message; Periodic Messages → Message; Warning Letters–Bill.
- Customer (0..*)–Purchase (1); Purchase (1)–Bill (1..*, filled diamond at Bill).
- Service Station → Purchase (1..* at Purchase); Service Station–Credit Card System.
- Parking → Services (0..* at Services); Refuel → Services; Vehicle Maintenance → Services.
- Parking (1)–Parking Space (0..1).
- Fuel (0..*)–Refuel (1).
- Fuel (1)–Inventory (1, filled diamond at Inventory).
- Vehicle Maintenance–Part (0..* at Part).
- Part (1)–Inventory (1..*, filled diamond at Inventory).
- Inventory–Parts Ordering System; Inventory–Fuel Ordering System.



<!-- slide: 71 -->

## 6.7 OO 测度OO 设计的测度

- Chidamber和 Kemerer 设计了一套OO开发的度量
  - 每个类的加权方法 = nci
    - i=1
  - 继承深度
  - 孩子数目
  - 对象间的耦合度
  - 类的响应度
  - 方法缺少的内聚度

<!-- slide: 72 -->

## 6.7 OO 测度 开发不同阶段中Chidamber 和 Kemerer 度量集

| 度量 | 系统设计 | 程序设计 | 编码 | 测试 |
|---|---|---|---|---|
| 每个类的加权方法 | X | X |  | X |
| 继承深度 | X | X |  | X |
| 孩子的数目 | X | X |  | X |
| 对象间的耦合度 |  | X |  | X |
| 类的响应度 |  | X | X |  |
| 方法缺少内聚度 |  | X | X | X |

<!-- slide: 73 -->

## 6.7 OO 测度Chidamber-Kemerer 度量应用于皇家汽车服务站系统设计



Classes: Message (text); Warning Letters; Periodic Messages; Customer (name, address, birth_date, account_number); Purchase (date, tax_rate*, price(), tax()); Bill (issue_date, payment_date, price(), tax()).

Warning Letters → Message; Periodic Messages → Message; Warning Letters–Bill. Customer (0..*)–Purchase (1); Purchase (1)–Bill (1..*, filled diamond at Bill). Two cropped connections at Purchase: incoming arrow; line with 1..* at Purchase and 0..* at cropped end.

| Metric | Bill | Purchase | Warning Letters | Periodic Messages | Message | Customer |
|---|---:|---:|---:|---:|---:|---:|
| Weighted Methods / Class | 4 | 2 | 0 | 0 | 0 | 2 |
| Number of Children | 0 | 0 | 0 | 2 | 2 | 0 |
| Depth of Inheritance Tree | 0 | 0 | 1 | 0 | 0 | 0 |
| Response for a Class | - | - | - | - | - | - |
| Coupling Between Objects | 2 | 4 | 1 | 1 | 1 | 2 |
| Lack of Cohesion in Methods | - | - | - | - | - | - |



<!-- slide: 74 -->

## 6.7 OO 测度计算方法中内聚度的缺少

- 给定类 C，它有n 个方法, M1 到 Mn
- 假定 {Ijj} 是方法 M  使用的实例变量
- 我们可以定义 P 为对 (Ir , Is) 的集合，其中 Ir 和 Is, 没有共享的公共成员
  - P = {(Ir , Is) | Ir ∩ Is = Ø}
- Q 是 (Ir , Is) 对的集合，其中 Ir 和 Is  至少共享一个公共成员
  - Q = {(Ir , Is) | Ir ∩ Is ≠ Ø}
- 于是可以将 C  中方法缺少内聚度定义为
  - |P|-|Q| ，如果 |P| > |Q|
  - 0 ，其他情况

<!-- slide: 75 -->

## 6.7 OO 测度Chidamber-Kemerer 度量应用于皇家汽车服务站的程序设计



Classes:
- Window: size, width, customer(), issue_date(), total, purchases; show_bill()
- Bill: issue_date : DateTime; payment_date : DateTime; price(), tax(), customer(), list_purchases()
- Warning Letters
- Purchase: date : DateTime; tax_rate : float; price(), tax()
- OK_button
- Text Box

Window composition of Bill, OK_button, Text Box (filled diamonds at Window). Bill–Warning Letters. Bill (1..*)–Purchase (1, filled diamond at Bill). Purchase has two cropped connections: upper 1 to 0..*, lower 1..* to 0.

| Metric | Bill | Purchase | Warning Letters | Okay button | Window | Textbox |
|---|---:|---:|---:|---:|---:|---:|
| WMC | 4 | 2 | 0 | 0 | 1 | 0 |
| NOC | 0 | 0 | 0 | 0 | 0 | 0 |
| DIT | 0 | 0 | 1 | 0 | 1 | 0 |
| RFC | - | - | - | - | - | - |
| CBO | 3 | 4 | 2 | 1 | 3 | 1 |
| LCOM | - | - | - | - | - | - |



<!-- slide: 76 -->

## 6.7 OO 测度其他度量

- Li 和 Henry (1993): 用这些度量来预测维护期间类的变化规模
  - 消息传递耦合
  - 数据抽象耦合
- Travassos (1999)
  - 平均操作规模
  - 每个操作的平均参数数目

<!-- slide: 77 -->

## 6.7 OO 测度Travassos 度量应用于皇家汽车服务站的时序图



| Metric | Min | Max |
|---|---:|---:|
| Average operation size | 5 | 5 |
| Average number of parameters per operation | 0 | 4 |

Participants: Customer, Service Station, Parking Space, Purchase, Parking.

1. Customer → Service Station: Parking()
2. Service Station → Parking Space: next_available()
3. Service Station → Customer: parking_at(location); note: space is available
4. Service Station → Purchase: new_purchase(customer, parking, date, location)
5. Purchase → Parking: new_parking(customer, date, location)



<!-- slide: 78 -->

## 6.7 OO 测度在何处进行 OO 测度

| 度量 | 用例 | 类图 | 交互图 | 类描述 | 状态图 | 包图 |
|---|---|---|---|---|---|---|
| 场景脚本的数目 | X |  |  |  |  |  |
| 关键类数目 |  | X |  |  |  |  |
| 支持类数目 |  | X |  |  |  |  |
| 每个关键类的平均支持类数目 |  | X |  |  |  |  |
| 子系统数目 |  |  |  |  |  | X |
| 类规模 |  | X |  | X |  |  |
| 子系统重载的操作个数 |  | X |  |  |  |  |
| 自系统增加的操作个数 |  | X |  |  |  |  |
| 特化索引 |  | X |  |  |  |  |
| 类的加权方法 |  | X |  |  |  |  |
| 继承的深度 |  | X |  |  |  |  |
| 孩子的数目 |  | X |  |  |  |  |
| 对象间的耦合度 |  | X |  |  |  |  |
| 类的响应度 |  |  |  | X |  |  |
| 方法中缺少内聚 |  |  |  | X |  |  |
| 平均操作数目 |  |  | X |  |  |  |
| 每个操作的平均参数数目 |  |  | X |  |  |  |
| 操作复杂度 |  |  |  | X |  |  |
| 公有和保护性的百分比 |  |  |  | X |  |  |
| 数据成员的共有访问 |  |  |  | X |  |  |
| 根类的数目 |  | X |  |  |  |  |
| 扇入/扇出 |  | X |  |  |  |  |

<!-- slide: 79 -->

## 6.8 信息系统的例子皮卡地里系统用例的数据流图



Processes: Select Suitable time; Price the time; Create Suggested campaign. External entity: Advertising agencies.

- Episode → Select Suitable time
- Breakchart day → Select Suitable time
- Predicted rating → Select Suitable time
- Commercial break → Select Suitable time
- Select Suitable time → Price the time: Suitable time
- Select Suitable time → Commercial spot
- Select Suitable time → Advertising agencies: Unavailable campaign
- Advertising agencies → Select Suitable time: Campaign requirements
- Commercial break → Price the time
- Ratecard segment → Price the time
- Spot rate → Price the time
- Ratecard period → Price the time
- Price the time → Create Suggested campaign: Priced time
- Commercial spot → Create Suggested campaign
- Advertising agencies → Create Suggested campaign: Campaign requirements
- Create Suggested campaign → Advertising agencies: Suggested campaign
- Create Suggested campaign → Advertising agencies: Unavailable campaign
- Advertising agency records → Create Suggested campaign
- Create Suggested campaign → Advertising campaign
- Create Suggested campaign → Product



<!-- slide: 80 -->

## 6.8 信息系统的例子广告活动的类图

- 第一次设计的处理收视率预测的两个类


**Advertising Agency**
- agency_name, agency_address, agency_phone_number
- create_agency, delete_agency, calculate_budget, summarize_campaigns, reference_agency_names, update_agency_name, reference_agency_address

**Predicted Rating**
- rating_date, rating_time, rating_value, rating_type
- create_rating, delete_rating, calculate_average_ratings, reference_rating_value, update_rating_value, reference_rating_date, update_rating_date

Message: Summarize campaigns → Advertising Agency.
Advertising Agency → Predicted Rating: Message: Calculate average ratings.
Predicted Rating → Advertising Agency: Return: Average ratings.



<!-- slide: 81 -->

## 6.9 实时系统的例子

- 阿丽亚娜 -5 用面向对象的方法实现的， 那么复用的方式要么是组装要么是继承
- 组装的方法:  将 SRI 看作是黑盒，由主系统调用
- 继承的方法:   SRI 结构和行为都是公开可见的，尽可能多地从弗雷那里继承结构和行为

<!-- slide: 82 -->

## 6.10 本章对单个开发人员的意义

- 对用例进行细化，以便生成系统设计，并对系统如何解决手头的问题给出高层描述
- 程序设计实现非功能性需求
- UML 已经成为描述OO系统方法的事实标准
- 几种常用于测量OO工件的规模和特性的量度
