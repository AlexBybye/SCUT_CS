---
source_id: software-testing-021
course_id: software_testing
title: "2012软件测试试题（回忆版）"
original_file: "学科资料/软件测试与质量保证/试卷（大多来自软件学院仓库，本科目只有Lin一人回忆版...）/2012软件测试试题（回忆版）.docx"
document_role: past_exam
year: 2012
locator_type: none
---

# 2012软件测试试题（回忆版）

**2012届软件测试试题（回忆版）**
- **名词解释**

<!-- question: software-testing-021-Q1 -->

1. **Software Test**



software testing
- … to find bugs
- … as early in the software development processes as possible
- … and make sure they get fixed.



<!-- question: software-testing-021-Q2 -->

1. **Static white-box testing**



Static white-box testing
Static white-box testing is the process of carefully and methodically reviewing the software design, architecture, or code for bugs without executing it.



<!-- question: software-testing-021-Q3 -->

1. **TDD(Test-Drivern Development)**



什么是测试驱动？
测试驱动是一种开发形式：
1. 首先要编写测试代码
2. 除非存在相关测试，否则不编写任何的产品代码
3. 由测试来决定需要编写什么样的代码
4. 要求维护一套详尽的测试集





TDD – Test-Driven Development 测试驱动开发
Start → Write a test for new capability → Compile → Fix compile errors → Run the test And see it fail → Write the code → Run the test And see it pass → Refactor as needed → Write a test for new capability（循环）。



<!-- question: software-testing-021-Q4 -->

1. **H模型**

这个示意图仅仅演示了在整个生产周期中某个层次上的一次测试“微循环”。图中的其他流程可以是任意开发流程。



H模型
- 测试流程：
  - 测试准备活动：测试计划、测试设计、测试开发。
  - 测试执行活动：测试运行、测试评估。
图示：测试准备→测试就绪点→测试执行→测试流程；其他流程（如设计流程）与测试流程并行，在测试就绪点由向上箭头进入测试执行相关节点。


- **简答**

<!-- question: software-testing-021-Q5 -->

1. **画出Junit框架图并简要描述**



JUnit框架
|类型|属性/方法|设计模式标注|
|---|---|---|
|Test|run(TestResult)|Composite:Component|
|TestCase|run(TestResult), runTest(), setUp(), tearDown(); fName|Command, Template Method, Composite:Leaf, Pluggable Selector|
|TestSuite|run(TestResult), addTest(Test)|Composite|
|TestResult||Collecting Parameter|
|自定义测试类|runTest()|Adapter (Class)|

TestCase 与 TestSuite 实现 Test；TestSuite 聚合 Test（fTests）；TestCase 关联 TestResult；自定义测试类继承 TestCase。





JUnit (JUnit3)
JUnit常用的接口和类
1. Test接口：运行测试和收集测试结果；
2. TestCase抽象类：定义测试中固定方法；
   - TestCase是Test接口的抽象实现（不能被实例化，只能被继承）
3. Assert静态类：一系列断言方法的集合；
4. TestSuite测试包类：多个测试的组合
   - TestSuite类负责组装多个TestCase，待测得类中可能包括对被测类的多个测试
5. setUp方法和tearDown方法



<!-- question: software-testing-021-Q6 -->

1. 软件维护的4类



软件维护的定义
- 在软件运行／维护阶段对软件产品进行的修改就是所谓的维护。
- 维护的类型有四种：
  - 改正性维护
  - 适应性维护
  - 完善性维护
  - 预防性维护



改正性维护
- 在软件交付使用后，因开发时测试的不彻底、不完全，必然会有部分隐藏的错误遗留到运行阶段。
- 这些隐藏下来的错误在某些特定的使用环境下就会暴露出来。
- 为了识别和纠正软件错误、改正软件性能上的缺陷、排除实施中的误使用，应当进行的诊断和改正错误的过程就叫做改正性维护。



适应性维护
- 在使用过程中，外部环境（新的硬、软件配置）、数据环境（数据库、数据格式、数据输入/输出方式、数据存储介质）可能发生变化。
- 为使软件适应这种变化，而去修改软件的过程就叫做适应性维护。





完善性维护
- 在软件的使用过程中，用户往往会对软件提出新的功能与性能要求。
- 为了满足这些要求，需要修改或再开发软件，以扩充软件功能、增强软件性能、改进加工效率、提高软件的可维护性。
- 这种情况下进行的维护活动叫做完善性维护。



预防性维护
- 预防性维护是为了提高软件的可维护性、可靠性等，为以后进一步改进软件打下良好基础。
- 预防性维护定义为：采用先进的软件工程方法对需要维护的软件或软件中的某一部分（重新）进行设计、编制和测试。



<!-- question: software-testing-021-Q7 -->

1. **Please explain “ Not all bugs found will be fixed”**



(6) Not All the Bugs You Find Will Be Fixed
- There's not enough time.
- It's really not a bug.
- It's too risky to fix.
- It's just not worth it.

The decision-making process usually involves the software testers, the project managers, and the programmers.


1. **什么是压力测试？请根据LoadRunner描述压力测试的步骤**

压力测试
压力测试是在一种需要反常数量、频率或资源的方式下，执行可重复的负载测试或强度测试，以检查程序对异常情况的抵抗能力，找出性能瓶颈。





压力测试工具—LoadRunner
1) Virtual User Generator 创建脚本
- 创建脚本，选择协议
- 录制脚本
- 编辑脚本
- 检查修改脚本是否有误
2) 中央控制器（Controller）来调度虚拟用户
- 创建Scenario，选择脚本
- 设置机器虚拟用户数
- 设置Schedule
- 如果模拟多机测试，设置Ip Spoofer
3) 运行脚本
- 分析scenario
4) 分析测试结果


- **应用分析**
1. 根据以下程序（大概是这样吧，每行代码前有数字），画出程序流程图，并使用判定覆盖（decision  coverage）

void Func(int a, int b,int c)

{

if (a>0 and b>1)

{

a=a-b;

if(c>0 and a<0)

c=a+b;

else {

if(c < -2 and )

c=c+1;

else c=b+1;

}

}

}

<!-- question: software-testing-021-Q8 -->

1. 先给出一个注册界面（注册界面包括手机号，姓名，邮箱等）

已知，电话号码由三部分组成
- Area code ,  为空或者0086
- Prefix code，3位数字，第一位数字为1，第二位数字大于等于3
- Post coed，  8位数字

<!-- question: software-testing-021-Q9 -->

1. 根据等价类划分及边界条件写出其测试用例。

<!-- question: software-testing-021-Q10 -->

1. 根据图（即那个注册界面），来确定测试策略来完成该测试。
