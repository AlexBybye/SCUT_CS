---
source_id: software-testing-056
course_id: software_testing
title: "ST 讲义（四）V 模型四大测试"
original_file: "学科资料/软件测试与质量保证/笔记（Lin是计院的笔记，其余来自软院兄弟们）/BomLook/ST 讲义（四）V 模型四大测试.docx"
document_role: note
year: 
locator_type: none
---

# ST 讲义（四）V 模型四大测试

**ST 讲义（四）V 模型四大测试**

后面的章节很符合软件学院四大文科的特点：章节切分详细 + 记忆为主

因此，讲义（四）和 讲义（五）都会**基于 REVIEW 进行复习**，讲义仅供参考，大家复习还是得以 PPT 为主

不考的内容讲义只会写标题，不会写正文

讲义（四）会按照 V 模型的测试顺序进行复习，而讲义（五）会补充一系列测试的细节

**序、测试层级划分**



## What do we test? - – the Focus of Concern
Two Subsystems meet at boundary labeled Integration, the right subsystem includes two Units.

**Levels of Testing**
- User testing, field testing
- System testing
  - With or without hardware
- Integration testing





## What do we test? - – the Focus of Concern
Unit (single highlighted unit box)

**Levels of Testing**
- User testing, field testing
- System testing
  - With or without hardware
- Integration testing
- Unit testing (red-outlined).



**Ch7 单元测试（白） Unit**

不管以后是否从事测开岗，单元测试都是必须要掌握的。

单元测试指的是针对可独立运行模块进行测试，关注程序内部的执行逻辑、内存占用、异常处理、数据 CRUD

单元测试的典型框架：XUnit

**🌟 什么是单元测试？**
- 单元测试主要是由**开发者**写的**白盒测试**，它被设计用于**验证小单元程序的功能**。
- Key Metaphor: I.C. Testing（关键隐喻：I.C. 测试/集成电路测试）
- 集成电路在整个电路被测试之前，会单独地测试模块的功能
- 定义关键词



Definitions

- Whitebox – Unit tests are written with **full knowledge** of implementation **details**.
- Developers – Unit tests are written by you, the developer, **concurrently with implementation**.
- Small Units – Unit tests should **isolate one piece of software** at a time.
- Individual methods and classes
- Verify – Make sure you **built ‘the software right.’** Testing against the contract.
- Contrast this with validation.


- **Whitebox**  白盒
- **Developers**  开发者
- **Small Units**  小单元
- **Verify**  验证（经典 Verification 和 Validation 的对比）

**单元测试的任务？**



- All independently path tests in the unit
  - Calculation errors, incorrect comparisons, inappropriate control flows
- Local data structure testing in the unit
  - Variable initialization, datatypes, buffer overflow, memory address exception
- Unit interface test
  - method parameters, I/O access, file or network etc.
- Unit boundary value test
- Every error handling path test in the unit
- Memory analysis
  - Memory allocation, memory leak





- 单元中的所有独立路径测试：计算错误、不正确的比较、不适当的控制流程。
- 单元中的局部数据结构测试：变量初始化、数据类型、缓冲区溢出、内存地址异常。
- 单元接口测试：方法参数、I/O访问、文件或网络等。
- 单元边界值测试。
- 单元中的每个错误处理路径测试。
- 内存分析：内存分配、内存泄漏。



**🌟 单元测试的作用？**
- Helps  **localize errors**  （帮助定位错误）
- Failure indicates problem in the unit undet test（失败表示单元测试存在问题）
- Find errors  **early**（尽早发现错误）
- Unit tests are written during development, usually by developer（单元测试在开发过程中一般由开发人员编写）
- More expensive to fix defects found later by another team（修复其他团队后来发现的缺陷成本更高）
- Avoid  **unnecessary functionality**（避免不必要的功能）
- Write test first, only write enough code to get it working（先写测试，只写足够的代码让它工作）
- Improve  **code quality**（提高代码质量）
- Helps developer deliver working code （帮助开发者发布工作代码）
- Assure minimum quality of units before integration into system （在集成系统之前确保代码单元的最小质量）

**单元测试的流程？**

单元测试是软件开发中针对代码最小可测试单元（如函数、方法、类）的验证过程，其核心流程如下：

**1. 计划阶段**
- **确定测试范围**：明确需要测试的代码单元（如函数、类或模块）。
- **选择测试框架**：根据语言选择工具（如 Java 用 JUnit，Python 用 pytest，JavaScript 用 Jest）。
- **定义测试目标**：明确要验证的功能、边界条件、异常场景等。

**2. 编写测试用例**
- **覆盖三种场景**：
- **正常输入**：验证预期结果（如  add(2,3)  返回  5）。
- **异常输入**：测试错误处理（如传递空值或非法参数）。
- **边界条件**：测试极端值（如数组越界、零值、最大最小值）。
- **隔离依赖**：使用 Mock/Stub 技术模拟外部依赖（如数据库、API）。

**示例（Python/pytest）：**

| Python  def test_divide():     # 正常场景     assert divide(10, 2) == 5       # 异常场景（除数为零）     with pytest.raises(ValueError):                  divide(10, 0) |
|---|

**3. 执行测试**
- **运行测试套件**：通过命令行或 IDE 执行测试（如  pytest test_math.py）。
- **生成报告**：查看通过/失败的用例，分析代码覆盖率（使用工具如  coverage.py、JaCoCo）。

**4. 分析结果**
- **定位失败用例**：根据错误信息定位代码问题（如逻辑错误、未处理的异常）。
- **优化测试用例**：补充遗漏场景或修复测试逻辑。

**5. 修复与回归测试**
- **修改代码**：修复缺陷后重新运行相关测试。
- **回归验证**：确保修复未破坏其他功能（自动化工具可快速执行）。

**6. 自动化与持续集成（CI）**
- **集成到 CI/CD**：通过 Jenkins、GitHub Actions 等工具自动触发测试。
- **监控覆盖率**：设定覆盖率阈值（如 ≥80%），确保测试有效性。

**7. 维护测试用例**
- **同步代码变更**：当业务逻辑调整时，同步更新测试用例。
- **定期重构**：合并重复用例，提升测试代码可读性。

**流程图**

| Plain Text  计划 → 编写用例 → 执行测试 → 分析结果 → 修复问题 → 回归测试 → 自动化集成 → 持续维护 |
|---|

**关键原则**
- **FIRST 原则**：
- **Fast**（快速）：测试应秒级完成。
- **Isolated**（隔离）：用例间无依赖。
- **Repeatable**（可重复）：结果稳定不随机。
- **Self-Validating**（自验证）：自动判断通过/失败。
- **Timely**（及时）：测试与代码同步编写。

FIRST 快歌冲演技

通过规范流程，单元测试可显著提升代码质量，降低维护成本。

**单元测试的组成？**

Back end services（Examples: Database, Network, Interconnected systems）与 Client（Example: Network client with GUI）之间有 Unit。Unit 标记为 Code to be tested。

在单元测试中，**STUB**（桩单元）、**UNIT**（被测代码）和**DRIVER**（驱动模块）是构成测试环境的核心组件，其作用如下：

**1. STUB（桩单元）**

用于**替代被测代码依赖的下层模块**，模拟其行为并返回预设结果，以实现被测代码的**逻辑隔离**。
- **特点**：
- 模拟被调用函数的功能，返回硬编码的预期值。
- 当依赖的模块未完成或需要特定场景模拟时使用（如异常处理、边界条件）。
- **示例**：若被测函数调用未实现的子函数，需编写桩函数模拟返回值（如返回固定值或异常）。

**2. UNIT（被测代码）**

即需验证的**最小功能单元**（如函数、类），需覆盖其所有逻辑分支和边界条件。
- **测试重点**：
- **功能性**：输入输出是否符合预期。
- **健壮性**：异常输入或环境下的行为（如空指针、越界）。
- **性能**：执行时间和资源占用（特殊场景需针对性测试）。

**3. DRIVER（驱动模块）**

作为**被测代码的调用入口**，负责传递测试输入、触发执行并验证结果。
- **功能**：
- 接收测试用例的输入和预期输出。
- 调用被测单元并传递参数。
- 比较实际输出与预期结果，生成测试报告。
- **适用场景**：当被测代码无法独立运行（如非顶层模块）时，需驱动模块模拟主程序逻辑。

**4. 测试支持代码的替代关系**
- **STUB**和**DRIVER**共同构成**测试支持代码**，替代真实依赖以实现隔离测试：
- **STUB**替代下层依赖（如数据库、外部接口），避免外部不确定性。
- **DRIVER**替代上层调用者，控制被测代码的执行流程。
- **协作示例**：  当测试函数A时，若其依赖函数B未完成，需用STUB模拟B的返回值；同时通过DRIVER调用A，传入不同参数验证逻辑分支。

**5. 何时使用这些组件？**
- **需编写STUB**：依赖模块未测试、需模拟复杂场景（如网络超时）。
- **需编写DRIVER**：被测代码非独立可执行（如中间层函数）。
- **无需STUB/DRIVER**：被测代码为最底层函数（无依赖）或依赖已通过测试且稳定。

通过合理设计这三者，可实现**高内聚、低耦合的单元测试**，确保被测代码的独立性和可重复性。

**TDD（测试驱动开发）**

详情请搜索关键词 TDD：[ST 讲义（一）测试介绍](https://a1npn29y3xu.feishu.cn/wiki/ARw3wQyggijXsnk5Z1dc5K3Cnve?from=from_copylink)

**XUnit（自动化测试框架）【2025 PPT 20-34】**



4. Automated Unit Test

- Testing Framework are tools that help manage and run your unit tests.（测试框架是用于帮助管理以及运行单元测试的工具）
- xUnit Framework: JUnit(java), CppUnit(c++), NUnit(.Net)
- Help achieve three properties of good unit tests:（如何实现3种好的单元测试呢？）
  - Automatic 自动化: Tests should be easy to run and check for correct completion.
- This allows developers to quickly confirm their code is working after a change.
  - Repeatable 可重复: Any developer can run the tests and they will work right away.
  - Independent 独立的: Tests can be run in any order and they will still work.



具体到特定语言的 XUnit，感兴趣的同学多多实操即可。

**Ch8 集成测试（黑 + 白） Integration**

**考试范围 2025 PPT 1 - 26**

**请注意，集成测试不考 Call-Graph（调用图），不考 MM based Integration**



Contents
- What is Integration Testing
- Approaches to Integration Testing
  - Decomposition-based Integration
  - Call-Graph based Integration
  - MM Path based Integration

手写：功能分解集成策略：分层、逐模块。Top-Down 自顶向下，可以是树/图 (DFS/BFS)；Bottom-Up 自底向上，节省集成所需可靠性代码；Big-Bang 大爆炸。如果进一步知晓模块间的调用关系，哪些节点是最重要的，怎么知晓“有交互的集成”。pair 结对测试，集成用例多；重要节点、邻近区域、模块变得更大，形成集成测试。开发者，如果还知道模块的所有代码。MM Path 模块测试，路径执行过程有无错误。输入→输出，执行路径/跨模块之间的路径 msg. module execution path。平衡与权衡，ROI 投入产出比。





Integration Testing（集成测试，涉及到不同模块的交互）

Testing Level Assumptions and Objectives 测试层级的假设及目标

- Unit assumptions 单元假设：All other units are correct（假设其余单元是正确的）；Compiles correctly（编译通过）。
- Unit goals：Correct unit function（正确单元函数）；Coverage metrics satisfied（覆盖评判标准）。
- Integration assumptions 集成假设：Unit testing complete（单元测试完成）。
- Integration goals：Interfaces correct（接口正确）；Correct function across units；Fault isolation support（更容易定位到集成故障）。
- System assumptions 系统假设：Integration testing complete（集成测试完成）；Tests occur at port boundary（端-端）。
- System goals：Correct system functions（正确系统功能）；Non-functional requirements tested（非功能需求被测试）；Customer satisfaction（顾客满足）。

手写：系统作为整体，更多重心在非功能（性能指标、安全性漏洞）。



**什么是集成测试？**



Definitions – Integration Tests

- Integration test data is selected to ensure that the components or sub-systems of a system are working correctly together.（集成测试数据被选择，从而保证组件或子系统能一起正确地工作）
- Test cases will explore different interactions between the components, and make sure the correct results produced.（测试用例探索组成部分之间的不同交互，确保生成正确结果。）

手写：行为与预期一致；Unit 一定要 Driver 和 Stub。Integration 还需要相关工作吗？



**🌟 Drivers and Stubs 驱动模块和桩单元**



Drivers and Stubs are temporary software components（临时的软件组成部分）。

- A test driver calls the software under test, passing the test data as inputs. 测试驱动器：在测试中调用软件，通过测试数据作为输入。
- In manual testing, where the system interface has not been completed, a test driver is used in its place to provide the interface between the test user and the software under test.（人工测试；为测试用户和被测试的软件提供接口。）

Driver → Calls with test input values → Software under Test → Calls to stub software → Stub.



Ø Drivers

§ Drivers can have varying levels of sophistication.

§ It could be  **hard-coded**  to run through a fixed series of input values, read data from  **a prepared file**, contain a suitable  **random number generator**  etc.

Ø 驱动程序

§ 驱动程序可以有不同程度的复杂程度。

§ 它可以被**硬编码**以运行一系列固定的输入值，从**准备好的文件**中读取数据，包含合适的**随机数生成器**等。

Ø Stubs

§ A stub is a  **temporary or dummy software**  that is required by the software under test to operate properly.

§ This is a  **throw-away version**  to allow testing to take place.

§ It will provide a  **fixed or limited set of values**  to be passed to the software under test.

Ø 存根

§ 存根是被测软件正常运行所需的**临时或虚拟软件**。

§ 这是一个**一次性版本**，允许进行测试。

§ 它将提供一组**固定或有限的值**以传递给被测软件。

**基于功能分解的集成测试**

**方法集**



- In this strategy, do the decomposition based on the functional characteristics of the system.（基于系统功能集成）
  - A functional characteristic is defined by what the module does, that is, actions or activities performed by the module.（模块做了什么，被模块执行的行为或活动）
- Big bang integration（大爆炸）: big-bang groups the whole system and test it in a single test phase.
- Top-down integration（向下）: Top-down starts at the root of the tree and slowly work to lower level of the tree.
- Bottom-up integration（向上）: Bottom-up mirrors top-down, it starts at the lower level implementation of the system and work towards the main.
- Sandwich integration: Sandwich is an approach that combines both top-down and bottom-up.



**Big bang**



Big bang Integration（大爆炸）

- Considers the whole system as a subsystem（考虑整个系统作为子系统）。
- Tests all the modules in a single test session（在单独测试会话中测试所有模块）。
- Only one integration testing session（只有一个集成测试会话）。
- No... stubs, drivers, strategy.
- Very difficult fault isolation（难以隔离错误〔静态〕）。

手写：逐层逐模块去测；模块的输入与输出，很难的故障隔离。
Figure 1.1: Big bang integration, coverage of a test session. 虚线框包含整棵模块分解树。





Top-Down Integration

- Breadth-first traversal of the functional decomposition tree（广度优先搜索）。
  - First step: Check main program logic, with all called units replaced by stubs that always return correct values.（假设全对）
  - Move down one level
    - replace one stub at a time with actual code.（随后更换为真实代码）
    - any fault must be in the newly integrated unit（分析新集成的单元是否有误）。
- Depth-first traversal（深度优先搜索）。
- Early SUT prototype
- Throw-away code programming

手写：顶层模块单元测试；suppose all the dependencies were correct；同层 BFS，深入模块 DFS。
Figure 1.3: Top-down integration, coverage of different sessions at different levels. 树图虚线框由根及首层向中间子树再向底层扩展。





Bottom-Up Integration（脱离了系统原型）

- Reverse of top-down integration
  - Start at leaves of the functional decomposition tree.
  - Driver units... call next level unit; “drive” the unit with inputs（逐层往上）。
- As with top-down integration, one driver unit at a time is replaced with actual code.
- Any fault is (most likely) in the newly integrated code.
- Less throw-away code programming
- No prototype and Main program tested last.

Figure 1.5: Bottom-up integration, coverage of different sessions at different levels. 虚线框从最底层叶节点向中间子树、根及首层扩展。





Sandwich integration 三明治集成（混合TD & BU）

- Combines top-down approach and bottom-up approach
  - Generally, higher level modules use a top-down approach (stub)
  - Normally, lower-level modules use a bottom-up approach (driver)
- Testing converges to the middle
- Number of integration sessions can vary
- Top and bottom layers can be done in parallel
- Less stubs and drivers needed
- Hard to isolate problems（问题：故障难以隔离；难以隔离问题）

Figure 1.7: Sandwich integration, combining top-down and bottom-up approach. 虚线框分别覆盖顶层与底层，箭头向中间收敛。



**对比 Top-Down Bottom-Up Sandwich**

**[集成测试方法的对比总结表格.md]**

**🌟 期末例题：NextDate Program**

**Python 实现**

| Python  NextDate Program（Python 简化版）  def is_leap_year(year):     return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)   def days_in_month(month, year):     days = [-1, 31, 28 + is_leap_year(year), 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]     return days[month]   def next_date(year, month, day):     day += 1     if day > days_in_month(month, year):         day = 1         month += 1         if month > 12:             month = 1             year += 1     return year, month, day   def print_date(year, month, day):     print(f"{year} {month:02d} {day:02d}")           def is_valid(year, month, day):     return (1812 <= year <= 2012) or not (1 <= month <= 12) or not (1 <= day <= days_in_month(month, year))   def main():     year, month, day = map(int, input().split()) # get_date(today)     print(f"{year} {month:02d} {day:02d}") # print_date(today)     if not is_valid(year, month, day):         print("Invalid")     else:         year, month, day = next_date(year, month, day) # tomorrow = next_date(today)         print_date(year, month, day) # print_date(tomorrow)   if __name__ == "__main__":          main() |
|---|

**集成测试**

**BIGBANG**

编译所有的模块，并且测试整一个系统



Decomposition-based Integration --- the NextDate program (Big Bang)（执行一遍）

Compile all the modules in the functional decomposition tree and test the whole system in a single session.

Main 的子节点：isLeap、lastDayOfMonth、validDate、getDate、incrementDate、printDate。 虚线框覆盖全部节点。Figure 1.2: Big bang integration of the nextDate program.



**自顶向下**

从 Main 方法开始测试，然后逐个桩单元进行测试。

我们必须构建存根，使其向真实模块返回正确的值并与测试用例兼容。

| Python  def increment_date(year, month, day):     if year == 1999 and month == 12 and day == 31:         year += 1         month = 1         day = 1     elif year == 2000 and month == 2 and day == 28:         day += 1     elif year == 2000 and month == 2 and day == 29:         month += 1         day = 1          return year, month, day # 先面向结果编程，然后再替换成真实方法，不会直接调用 main 函数 |
|---|



Decomposition-based Integration --- the NextDate program (Top-down)

- Start with Main as a target node and replace the children nodes one by one with stubs (only one stub in each test session).
- We must build the stub such that it returns correct values to the real module and compatible to the test cases.

A possible stub for incrementDate:
```text
input : A date
output: The following day of the inputted date
Date : d31121999,d28022000,d28021999,next
1 Function Date incrementDate(aDate)
2   d12311999 = Date(12,31,1999)
3   d02282000 = Date(02,28,2000)
4   d02281999 = Date(02,28,1999)
5   if aDate == d12311999 then next = Date(01,01,2000)
6   else if aDate == d02282000 then next = Date(02,29,2000)
7   else if aDate == d02281999 then next = Date(03,01,1999)
8 End (Function incrementDate)
```
The test cases will be limited by how and what we code in the stub.

Main 的子节点：isLeap、lastDayOfMonth、validDate、getDate、incrementDate、printDate。 Main: Node with real code，手写 Driver；前三个子节点 Never called by Main directly，还不能以自顶向下方法用 stub 隔离；getDate、incrementDate、printDate 为 Nodes that will be replaced by stubs。
手写：硬编码。面向结果编程，先保证对测试用例是正确的，再替换为真实的方法。问题：测试用例固定，忽视了调用关系。



**自底向上**

| Python  def test_is_leap_year():     assert is_leap_year(1900) == False     assert is_leap_year(1999) == False     assert is_leap_year(2000) == True          assert is_leap_year(2004) == True |
|---|



Decomposition-based Integration --- the NextDate program (Bottom-up)

Begins with the leaves of the decomposition tree, and use a driver version of the unit that would normally call it to provide it with test cases.

No need to substitute as many modules with temporary throw-away modules.

A possible driver for isLeap:
```text
input : None (Hardcoded test cases)
output: True if it match the expected result, otherwise false
9 Function Integer isLeap_driver()
10   Output("Pass 1900: ",(isLeap(1900) == False))
11   Output("Pass 1999: ",(isLeap(1999) == False))
12   Output("Pass 2000: ",(isLeap(2000) == True))
13 End (Function isLeap_driver)
```
Main 的子节点：isLeap、lastDayOfMonth、validDate、getDate、incrementDate、printDate。 Main 为 Node replaced by driver；所有子节点为 Nodes with real code。



**三明治测试**



Decomposition-based Integration --- the NextDate program (Sandwich)

Sandwich integration combines top-down integration and bottom-up integration.
- In top-down by starting at the root of the functional decomposition tree, which can test the main program at early stage.
- In bottom-up, we will have coverage that is easy to create test cases.

There are no strict guidelines in modules grouping. 手写：同时来做，减少执行时间，灵活。
Main 的子节点：isLeap、lastDayOfMonth、validDate、getDate、incrementDate、printDate。 Bottom-up integration 虚线框左侧包含 isLeap、lastDayOfMonth、validDate 以及 Main 附近；Top-down integration 灰色区域覆盖 Main、getDate、incrementDate、printDate。Figure 1.8: Sandwich integration of the nextDate program.



**优势和不足**

| 优势 | Intuitively clear 清晰直观<br>"build" with proven components 使用经过验证的组件进行“构建”<br>Fault isolation varies with the number of units being Integrated 故障隔离随着被集成的单元数量而变化 |
|---|---|
| 不足 | some branches in a functional decomposition may not correspond with actual interfaces. 函数分解中的某些分支可能与实际接口不对应<br>stub and driver development can be extensive 每次加一个模块，就要加 stub 和 driver，消耗大 |

**Ch9 系统测试（黑） System**

**什么是系统测试？**



1. What is System Testing

系统测试测什么？（非）功能是否与需求说明书一致？

- Tests the behavior of a system as a whole, with respect to scenarios and requirements.（系统作为整体来测试行为、场景与需求）
  - Assumes all components already work well（假设所有组件工作正常）。
  - Integration testing finish (checking software quality by testing two or more dependent software modules as a group or a (sub)system).（集成测试完成后开始。）
- Black-box testing techniques are used.（黑盒测试）
  - Reconciles software against top-level requirements
  - Tests stem from concrete use cases in the requirements
- Verifies that the new SW system integrates with the existing environment. This may include other systems, hardware, people and databases.（集成已有环境，包括其他系统、硬件、人员与DB。）



使用了**黑盒测试**技术

§ Reconciles software against top-level requirements

§ Tests stem from concrete use cases in the requirements

§ 根据顶级要求协调软件

§ 测试源于需求中的具体用例

**系统测试的类型**
- 按照测试的目的做区分，而不是它的范围或者机制（mechanism）
- 功能测试：确保功能需求符合预期
- 非功能测试：确保非功能需求符合预期
- 回归测试

**🌟 功能测试**

**定义**

测试的默认假设
- 功能测试验证软件的行为是否符合预期
- 它也包括了测试**坏的输入**，去校验**隐含假设（implicit assumptions）**
- 例：即使给了一个离谱的输入，程序也应该做出合理的回复
- 削减所有级别的测试，但**重在单元测试**
- 系统测试使用的接口：用户接口、网络接口、专用硬件接口等

**策略**



Functional Testing Strategy

- The selection of Test Cases is based on Black-Box Testing.
- Application of Scenario Testing, Equivalence Partitions, Boundary Value Analysis, Error Guessing, Decision-Table Testing, Random Testing etc. is relatively straightforward.
  - Like Unit Testing, test cases and test data are selected using the technique being used.
  - The only difference is that instead of calling a method with the specified parameters, the data must be entered into the interface as appropriate, and then the results collected from the interface.



基于黑盒测试（等价类划分、边界值分析、场景测试、错误估计、决策表测试、随机测试等）=> 直接

类似单元测试，测试用例和测试数据都使用正在使用的技术进行选择。

唯一不同的是，不是调用指定参数的方法，而是要**视情况将数据输入接口，然后从接口收集结果**。

**非功能测试**

**定义**

测试软件的质量 "-ilities"



2.2 System Testing (Non - Functional)

- Roughly, testing things that are not “functionality”
- Generally, tests quality of the software, also called the “-ilities”
  - Usability
  - Reliability
  - Maintainability
  - Security
  - Performance
  - ……

Functional vs. Nonfunctional: Functional testing concerns what the software does. Nonfunctional testing concerns how it does it.（功能性测试强调“软件做了什么”；非功能性测试强调“软件怎么做的”。）

- Nonfunctional testing is an umbrella term for many test types.
  - Note these aren't all mutually exclusive!
  - Not all of these may be carried out on the product or be applicable to it.



**具体内容【2025 PPT 8 - 11】**

**🌟 回归测试**

Making sure that code changes haven’t broken existing functionality, performance, security, etc.（确保代码更改没有破坏现有功能、性能、安全性等。）

回归测试的必要性是：无论是修复过往的 BUG 还是新增某个特性，引入新 BUG 是很常见的。

在实际应用中，这意味着在代码发生变更以后**要重新跑测试用例**。

With good  **test automation**  and good  **unit/integration/system/**etc. tests. This is literally running tests again after a change.

通过良好的**测试自动化**和良好的**单元/集成/系统**/等测试。这实际上是在更改后再次运行测试。

**测试自动化【2025 PPT 13 - 17】**



1) 手动软件测试速度慢，容易出错，且难以准确重复：

测试所有工作流程/所有字段/所有负面场景是耗时的
变得无聊，因此容易出错，因为人类测试者会失去注意力。
当测试人员回家时，当天的测试结束。

2) 然而，软件测试需要快速、准确和可重复：

经常执行，没有时间惩罚。
测试结果可以作为质量指标。
是可重复的，以便进行回归测试。



**🌟 测试自动化的优缺点**



The Key Differences Between Manual and Automated Testing

Benefits and drawbacks automated testing has:

Pros: (High ROI & Faster GoTo market)
- Supports execution of repeated Test Cases
- Aids in testing a large Test Matrix
- Enables parallel execution
- Encourages unattended execution
- Improves accuracy thereby reducing human-generated errors
- Saves time and money

Cons:
- Automation instruments are usually expensive;
- It is ineffective in testing user experience in applications;
- Coding knowledge and experience are a must.



**优点**
- **高投资回报率（ROI） & 加快产品上市速度**
- 支持重复测试用例的执行
- 支持大规模测试矩阵的覆盖测试
- 支持并行执行（如多环境同步测试）
- 支持无人值守执行（自动化脚本可定时运行）
- 提高准确性，减少人为错误
- 节省时间和成本

**缺点**
- 自动化工具通常成本高昂；
- 无法有效评估应用的用户体验（如界面友好性、交互流畅度）；
- 必须掌握编程知识及相关经验。

**注**：
- **术语对照**：
- *Test Matrix*  → 测试矩阵（指多环境、多配置组合的测试场景）。
- *Unattended Execution*  → 无人值守执行（无需人工干预的自动化运行）。
- **适用场景**：
- 自动化测试适用于回归测试、负载测试等重复性任务，但需权衡初期投入与长期收益。

**🌟 性能测试**

**定义**



- knows as ‘Perf Testing’, is a type of testing performed to check how application or software performs under workload in terms of responsiveness and stability.
- The Performance Test goal is to identify and remove performance bottlenecks from an application. It is a subset of performance engineering.
- This test is mainly performed to check whether the software meets the expected requirements for application speed, scalability, and stability.

Speed – Determines whether the application responds quickly
Scalability – Determines maximum user load the software application can handle.
Stability – Determines if the application is stable under varying loads



用于检查应用程序或软件**在工作负载下**在响应性和稳定性方面表现的测试类型。

性能测试的目标是从应用中识别并且移除性能瓶颈。这是**性能工程的子集。**

这一种测试主要用于检查软件的速度、可扩展性和稳定性是否符合预期需求。

**速度：**应用的响应快不快

**可扩展性：**软件应用能处理的最大用户负载

**稳定性：**在不同的负载下应用是否稳定

**常见的性能问题**



- **Long Load time** – Load time is normally the initial time it takes an application to start. This should generally be kept to a minimum.
- **Poor response time** – Response time is the time it takes from when a user inputs data into the application until the application outputs a response to that input.
- **Poor scalability** – A software product suffers from poor scalability when it cannot handle the expected number of users or when it does not accommodate a wide enough range of users.
- **Bottlenecking** – Bottlenecks are obstructions in a system which degrade overall system performance. Bottlenecking is when either coding errors or hardware issues cause a decrease of throughput under certain loads. Bottlenecking is generally fixed by either fixing poor running processes or adding additional Hardware.
- Some common performance bottlenecks are
  - CPU utilization
  - Memory utilization
  - Network utilization
  - Disk usage





- 长加载时间 - 加载时间通常是应用程序启动的初始时间。这通常应保持在最小。
- 响应时间短——响应时间是从用户向应用程序输入数据到应用程序输出对该输入的响应所花费的时间。
- 可扩展性差 - 当软件产品无法处理预期数量的用户或无法容纳足够多的用户时，就会受到可扩展性差的困扰。
- 瓶颈 - 瓶颈是系统中降低整体系统性能的障碍。当编码错误或硬件问题导致在特定负载下吞吐量下降时，就会出现瓶颈。瓶颈通常可以通过修复运行不良的进程或添加额外的硬件来修复。
- 一些常见的性能瓶颈是
  - CPU 使用率
  - 内存利用率
  - 网络利用率
  - 磁盘使用情况



**性能测试指标：监控的参数**

**Processor Usage –** an amount of time processor spends executing non-idle threads.

处理器使用率：处理器用于执行非空闲线程的时间量

**Memory use** **–** amount of physical memory available to processes on a computer.

内存利用率：计算机上进程的物理可用存储器量

**Disk time –** amount of time disk is busy executing a read or write request.

磁盘时间：磁盘忙于执行读或写请求的时间量

**Bandwidth –** shows the bits per second used by a network interface.

带宽：展示了一个网络接口每秒钟使用的比特位

**Response time** **–** time from when a user enters a request until the first character of the response is received.

响应时间：从用户输入请求到收到响应的第一个字符的时间。

**Throughput** **–** rate a computer or network receives requests per second.

吞吐量：每秒钟电脑或者网络获取请求的比率

**Hits per second** **–** the no. of hits on a web server during each second of a load test.

每秒命中数：在负载测试的每一秒期间 Web服务器 上的命中数

§ …… 其他参数

**性能测试样例（基线测试 ）**



## Example Performance Test Cases

手写：最大支持并发数。验证测试用例。基线测试；服务层级同意。

- Baseline Test: To run each scenario with 1 Vuser and multiple iterations in order to identify whether the application performance meets the business Service Level Agreement or not.
- Verify response time is not more than 4 secs when 1000 users access the website simultaneously.
- Verify response time of the Application Under Load is within an acceptable range when the network connectivity is slow
- Verify response time of the application under low, moderate and heavy load conditions.
- Check the maximum number of users that the application can handle before it crashes.
- Check database execution time when 500 records are read/written simultaneously.
- Check CPU and memory usage of the application and the database server under peak load conditions



以下是  **基线测试（Baseline Test）**  的翻译与说明：

**定义**
- 通过  **1个虚拟用户（Vuser）**  执行多轮次场景，验证应用程序性能是否符合业务  **服务级别协议（SLA）**。

**测试目标**
1. **验证响应时间**
- 当  **1000名用户同时访问网站**  时，响应时间不超过4秒。
- 在网络连接缓慢时，验证  **负载下应用程序的响应时间**  是否在可接受范围内。
- 在  **低、中、高负载条件**  下，检查应用程序的响应时间。
1. **验证系统极限**
- 检查应用程序在崩溃前能处理的最大用户数。
- 验证  **同时读写500条记录时**  的数据库执行时间。
1. **资源监控**
- 在峰值负载条件下，检查应用程序和数据库服务器的  **CPU及内存使用率**。

**注**：
- **基线测试的核心作用**：
- 建立性能基准，用于后续压力测试、负载测试的对比参照。
- 确保系统在基础场景中满足业务 SLA 要求（如响应时间、资源占用）。
- **关键指标**：
- *SLA*：服务级别协议（例如响应时间、系统可用性等承诺）。
- *Vuser*：虚拟用户（模拟真实用户行为的测试工具配置）。
- **适用场景**：
- 上线前性能验收测试、系统优化后的基准验证。

此翻译可直接用于技术文档或测试报告，重点保留了原始技术细节和测试逻辑。

![必要图示](../_visuals/e229a79c58be3cf92b8e0088ff99d79befa3ce89dd38c151df227170bb31b910.png)

Horizontal axis: Number of Concurrent Users (Load); vertical indicators: Utilization (U), Throughput (X), Response Time (R).

Regions: Light Load → The Optimum Number of Concurrent Users (最佳并发用户数) → Heavy Load → The Maximum Number of Concurrent Users (最大的并发用户数) → Buckle Zone.
1. Resource Saturated; 2. Throughput Falling; 3. End Users Effected.

Green utilization curve rises and tends to saturate; purple throughput first rises, peaks before maximum concurrent users, then falls; blue response time initially changes slowly and eventually rises sharply after maximum users.

手写：利用率、吞吐量、响应时间变化程度、资源使用情况；单位时间能给多少个用户服务（服务比例）。最好；瓶颈；并发用户数量。趋于饱和。响应时间无限期延长，无法提供有效服务。吞吐量由于服务比例减少而下滑。规模越来越大，响应时间越来越长。



**性能测试的类型**

| 负载测试 | Checks the application’s ability to perform under anticipated user loads.<br>The objective is to identify  **performance bottlenecks**  before the software application goes live.<br>检查应用程序在预期用户负载下执行的能力。<br>目标是在软件应用程序上线之前识别**性能瓶颈**。 |
|---|---|
| 压力测试 | Involves testing an application under extreme workloads to see how it handles high traffic or data processing. The objective is to identify the  **breaking point**  of an application.<br>涉及在极端工作负载下测试应用程序，以了解它如何处理高流量或数据处理。目标是确定应用程序的**崩溃点**。 |
| 持久测试 | To make sure the software can handle the expected load over a  **long period of time**.<br>确保软件能够**长时间处理预期负载**。 |
| 尖锋测试 | Tests the software’s reaction to  **sudden large spikes**  in the load generated by users.<br>测试软件对用户产生的**突然大负载峰值**的反应。 |
| 容量测试 | Under Volume Testing  **large no. of. Data**  is populated in a database and the overall software system’s behavior is monitored.<br>The objective is to check software application’s performance under varying  **database volumes**.<br>在容量测试下，**大量数据**被填充到数据库中，并监控整个软件系统的行为。<br>目标是检查软件应用程序在不同**数据库卷**下的性能。 |

**🌟 性能测试 vs 负载测试 vs 压力测试 vs 容量测试**

性能测试是负载测试和压力测试的**父集**



- The primary goal of performance testing includes establishing the benchmark behavior of the system.
- The benchmark and standard of the application should be set in terms of attributes like speed, response time, throughput, resource usage, and stability. All these attributes are tested in a performance test.
- Exposing defects in an application related to buffer overflow, memory leaks and mismanagement of memory etc.





- 性能测试的主要目标包括建立系统的基准行为。
- 应用程序的基准和标准应该根据速度、响应时间、吞吐量、资源使用和稳定性等属性设置。所有这些属性都将在性能测试中进行测试。
- 揭露与缓冲区溢出、内存泄漏和内存管理不善等相关的应用程序中的缺陷。





| | Performance Testing | Load testing | Stress testing |
|---|---|---|---|
| Domain | Superset of load and stress testing | A subset of performance testing. | A subset of performance testing. |
| Scope | Very wide scope. Includes - Load Testing, Stress Testing, capacity testing, volume testing, endurance testing, spike testing, scalability testing and reliability testing, etc. | Narrower scope as compared to performance testing. | Narrower scope as compared to performance testing. |
| Major goal | To set the benchmark and standards for the application. | To identify the upper limit of the system, set SLA of the app and see how the system handles heavy load volumes. | To identify how the system behaves under intense loads and how it recovers from failure. Basically, to prepare your app for the unexpected traffic spike. |

手写：必考；预期之内流量，预期之内系统可处理的；负载（高峰值 server 地址）；目的有差别；非常高强度下，系统是何时崩溃的；预料之外的流量；压力：不同带宽下稳定性、超过阈值下的响应时间。持续加压直到崩溃点。用户逐步加压是相同的，但是最终结果是不同的。上限/预期可处理压力是多少。



|  | **性能测试** | **负载测试** | **压力测试** |
|---|---|---|---|
| 领域 | 父集 | 子集 | 子集 |
| 范围 | 广泛（负载、压力、容量、持续、尖峰、可扩展性、可靠性） | 更窄 | 更窄 |
| 目标 | 为应用设计 benchmark 规则 以及标准 | 要确定系统的上限，可设置应用程序的 SLA 并查看系统如何处理重负载卷。 | 确定系统在负载不足时的行为方式以及它如何从故障中恢复。基本上，让您的应用程序为意外的流量高峰做好准备。 |
| 负载极限 | 都在突破阈值以下和突破阈值以上 | 直到崩溃的为止 | 高于崩溃阈值 |
| 考察属性 | 项目使用、可靠性、可扩展性、资源使用、响应时间、吞吐量、速度等 | 峰值性能、服务器吞吐量、各种负载水平下的响应时间**（低于崩溃的阈值），**H/W 环境的充足性 | 超出带宽容量、响应时间**（超过崩溃阈值）**等的稳定性。 |
| 发现的问题 | 所有性能问题，包括运行时膨胀与速度、延迟、吞吐量等有关的问题等。负载平衡问题、带宽问题、系统容量过载、数据吞吐量问题等。 | 负载平衡问题、带宽问题、系统容量过载、数据吞吐量问题等。 | 安全漏洞，存在腐败问题，在过载、缓慢、内存泄漏等情况下。 |

|  | **容量测试** | **负载测试** | **压力测试** |
|---|---|---|---|
| 领域 | 大量数据 | 大量用户 | 过多用户、过多数据，towards 系统崩溃 |

In volume testing, it is checked as to how the system behaves against a certain volume of data.

在容量测试中，检查系统对一定数据量的行为。

Thus,  **the databases are stuffed with their maximum capacity**  and their performance levels, like response time and server throughput, are monitored.

因此，数据库**充满了最大容量**，并且监控了响应时间和服务器吞吐量等**性能水平**。

**性能测试步骤**

定义测试环境 → 决定测试指标 → 计划 & 设计 → 配置测试环境 → 实现测试设计 → 运行测试 → 分析、微调 & 重测试。



1. **Identify your testing environment** – Know your physical test environment, production environment and what testing tools are available. Understand details of the hardware, software and network configurations

2. **Identify the performance acceptance criteria** – This includes goals and constraints for throughput, response times and resource allocation. It is also necessary to identify project success criteria outside of these goals and constraints.

Testers should be empowered to set performance criteria and goals because often the project specifications will not include a wide enough variety of performance benchmarks.





1. 确定您的测试环境 - 了解您的物理测试环境、生产环境以及可用的测试工具。了解硬件、软件和网络配置的详细信息。

2. 确定绩效验收标准——这包括产量、响应时间和资源分配的目标和约束。在这些目标和制约因素之外，还必须确定项目的成功标准。

测试人员应该被赋予设定性能标准和目标的权力，因为项目规范通常不会包含足够多样化的性能基准。





3. **Plan & design performance tests** – Determine how usage is likely to vary amongst end users and identify key scenarios to test for all possible use cases. It is necessary to simulate a variety of end users, plan performance test data and outline what metrics will be gathered.

4. **Configuring the test environment** – Prepare the testing environment before execution. Also, arrange tools and other resources.

5. **Implement test design** – Create the performance tests according to your test design.

6. **Run the tests** – Execute and monitor the tests.

7. **Analyze, tune and retest** – Consolidate, analyze and share test results. Then fine tune and test again to see if there is an improvement or decrease in performance. Since improvements generally grow smaller with each retest, stop when bottlenecking is caused by the CPU. Then you may have the consider option of increasing CPU power.





3. 计划与设计性能测试 - 确定最终用户之间的使用情况可能如何变化，并确定测试所有可能用例的关键场景。有必要模拟各种最终用户，计划性能测试数据并概述将收集哪些指标。

4. 配置测试环境 - 在执行前准备测试环境。同时，安排工具和其他资源。

5. 实施测试设计 - 根据您的测试设计创建性能测试。

6. 运行测试 - 执行并监控测试。

7. 分析、调优和重新测试 - 整合、分析和共享测试结果。然后进行微调并再次测试，以查看性能是否有提高或下降。由于每次重新测试时改进通常都会变小，因此在CPU导致瓶颈时停止。然后您可以考虑增加CPU功率的选项。



![必要图示](../_visuals/42034e448426c7bb02da62e21c8d0efe19df85d712826cb8b51080eb0c12e388.png)

## Performance Tuning
手写：瓶颈出现在哪里？原因在哪个过程中产生？逐步排查监控。指标。背后存在复杂的网状。

Clients → Internet → Web服务器 → 应用服务器 → 数据库服务器。
客户端响应时间慢（左侧时序曲线出现几个峰值）；假如定位在数据库响应时间长（右侧时序曲线多个峰值）。



**自动化性能测试**



## Performance Testing Automation
手写：怎么实现“模拟上万用户”；相同测试脚本、执行时间、一致结果。

**advantages of Automation Testing:**
- The same test script can be used for every execution by just making changes in test data (wherever required)
- Execution time is much less compared to manual execution
- Consistent results

Diagram: Load Generator ↔ Network; Performance Testing ↔ Network; Network ↔ Application Server remote Datacentre; Application Server ↔ Backoffice Application; Application Server ↔ Distribution Server. Backoffice Application and Distribution Server are connected vertically.





## Performance Test Tools
1. **HP LoadRunner** – is the most popular performance testing tools on the market today. This tool is capable of simulating hundreds of thousands of users, putting applications under real-life loads to determine their behavior under expected loads. Loadrunner features a virtual user generator which simulates the actions of live human users.

LoadRunner Architecture Diagram: Controller → VUGEN, ANALYZE, AGENT MACHINE. AGENT MACHINE → WEB SERVER in system under test; APPLICATION SERVER → WEB SERVER and DATABASE SERVER. amazon.com.
手写：负载、模拟用户请求、虚拟用户；控制器；分析器、统计可视化；负载发生机器；按照什么方式模拟真实业务场景？

2. **Apache Jmeter** – one of the leading tools used for load testing of web and application servers



**Ch11 验收测试（黑） Acceptance**

**🌟 什么是验收测试？**
- 验收测试是**软件测试的最终阶段**，此时系统被测试去检验**是否符合其业务要求。**
- 验收测试通常由客户或者终端用户实施，目的是为了检验产品是否符合发行标准。
- 时间点在系统测试之后，最终发布之前
- **使用黑盒测试方法**

**验收测试的组成部分**

***Software Configuration Review 软件配置审查***

通常的软件配置项包括：

① 主要的软件程序配置，通常包括源代码、可执行程序、软件安装以及配置脚本，核心的测试脚本或者测试程序

② 主要的技术文档

③ 主要的开发管理文档



## Contents of Acceptance Testing

Complete the following checks for the software configuration:
(1) Source code check
- Normative check
- Data type check
- Check external interfaces
(2) Software consistency check
- Compile check
- Install and uninstall tests
- Run the module consistency check

Check the following items for documents:
- Completeness
- Normative
- Targeted
- Complete independence
- Flexibility
- Traceability





完成软件配置的以下检查：
（1）源代码检查
- 规范性检查
- 数据类型检查
- 检查外部接口
（2）软件一致性检查
- 编译检查
- 安装和卸载测试
- 运行模块一致性检查

检查以下项目以查找文件：
- 完整性
- 标准的
- 有针对性的
- 完全的独立性
- 灵活性
- 可追溯性



***Software Validity Testing 软件有效性测试***



2. Software validity test
- Software interface testing
- Usability testing
- Functional testing (including normal business process testing and error handling capability testing)
- Performance test (including load, volume and stress testing)
- Software executing environment and system platform configuration testing
- Robustness testing (including recovery tests under various hardware and software failures)
- Reliability testing
- Compatibility testing
- Data backup testing
- Security testing





2. 软件有效性测试
- 软件接口测试
- 可用性测试
- 功能测试（包括正常业务流程测试和错误处理能力测试）
- 性能测试（包括负载、容量和压力测试）
- 软件执行环境和系统平台配置测试
- 鲁棒性测试（包括在各种硬件和软件故障下的恢复测试）
- 可靠性测试
- 兼容性测试
- 数据备份测试
- 安全测试



**验收测试的内容**



软件配置评审：源代码、编码列表、技术文档、管理文档。
软件有效性测试：需求确认、项目协议、用户文档、系统软件。
软件配置评审与软件有效性测试分别指向用户同意，再指向软件版本发行。底部水平箭头向左。



**验收测试注意事项【2025 PPT 8 - 9】**

**安装测试 【2025 PPT 10 - 14】**

**Alpha 测试 和 Beta 测试**

他们都是验收测试的类型，都是客户确认方法（Customer Validation methodologies）。这两种测试方法都可以在产品上线的时候帮忙建立信心，从而在市场的产品上取得成功。



Unit Testing → Integration Testing → System Testing → Alpha Testing → Beta Testing. User Acceptance Testing 指向 Alpha Testing 与 Beta Testing。

Alpha and Beta Testing phases mainly focus on discovering the bugs from an already tested product and they give a clear picture of how the product is used by the real-time users.

1. 从已经被测试的产品中发现 BUG
2. 为这个产品在实际用户的使用描绘出清晰的图景



**Alpha 测试**

验收测试，开发者视角。

要么开发者内部进行测试，要么给潜在的终端用户进行测试，不对外开放测试渠道。

**Beta 测试**

验收测试，在客户或者终端用户的视角进行测试。一般来说会对外开放测试渠道。

It is performed after alpha testing and in the real-world environment without the presence or control of developers. / 它是在公司内测后在真实环境中执行的，没有开发人员的存在或控制。

**对比表格**

| Alpha Testing | Beta Testing |
|---|---|
| 基本概念方面 |  |
| 客户确认的第一步 | 客户确认的第二步 |
| 开发者视角：测试环境 | 真实的市场环境 |
| 活动可被控制 | 活动不可被控制 |
| Alpha Release | Beta Release |
| Issues / Bugs 直接在被定义的工具上打日志，被开发者高优先级地修复 | Issues / Bugs 从真实的用户中以建议或者反馈的形式提出，它们将会被考虑成为未来发布版本的改进和优化 |
| 参与人员方面 |  |
| 技术专家、掌握好的领域知识专业测试人员、项目主要专家 | 目标受众终端用户 |
| 测试时长方面 |  |
| 执行了许多测试周期 | 只执行了 1 或 2 个测试周期 |
| 奖励方面 |  |
| 对参与者没有特别的奖励 | 参与者有特别的奖励 |

**🌟 必考：软件测试四大阶段的对比**



| Items | Unit Testing | Integration Testing | System Testing | Acceptance Testing |
|---|---|---|---|---|
| Test object | Software units, such as functions, classes, components, modules | Interfaces between modules, such as parameter passing | The entire system, including hardware and software | The entire system, including hardware and software |
| Test basis | Detailed software design | Software architecture design | Software requirements specification | Requirements specification, contract, acceptance criteria |
| Tester | Developer or white box test engineer | Developers and testers work together | primarily the responsibility of professional testers | User-dominant, developer and tester work together |
| Test methods | White box test is mainly used | Black box testing is mainly used while white box testing is the secondary | Fully black-box testing | Fully black-box testing |
| Test data | Real data is generally not used | Real data is generally not used | Use or simulate real business data whenever possible | Use or simulate real business data whenever possible |



|  | 单元测试 | 集成测试 | 系统测试 | 验收测试 |
|---|---|---|---|---|
| 测试对象 | 软件单元（函数、类、组件、模块） | 模块之间的接口，比如说参数传递 | 整一个系统，包括硬件和软件 | 整一个系统，包括硬件和软件 |
| 测试基础 | 细致的软件设计 | 软件架构设计 | 软件需求确认 | 需求确认，协议，验收协议 |
| 测试人员 | 开发人员或白盒测试工程师 | 开发人员和一起工作的测试人员 | 主要是专业测试人员 | 用户主导，开发者和测试人员共同工作 |
| 测试方法 | 白 1<br>黑 2 | 黑 1<br>白 2 | 黑 | 黑 |
| 测试数据 | 真实数据一般不使用 | 真实数据**一般不使用** | **尽可能****使用**或者模拟真实业务数据 | **尽可能使用**或者模拟真实业务数据 |

Use or simulate real business data  **whenever possible**
