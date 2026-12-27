---
source_id: software-testing-020
course_id: software_testing
title: "Ch9 IntegrationTesting"
original_file: "学科资料/软件测试与质量保证/软院PPT/Ch9 IntegrationTesting.pdf"
document_role: note
year: 
locator_type: page
---

# Ch9 IntegrationTesting

<!-- page: 1 -->

Integration   Testing

Spring, 2026

1

<!-- page: 2 -->

Contents

 What is Integration Testing

 Approaches to Integration Testing

 Decomposition-based Integration

 Call-Graph based Integration

 MM Path based Integration

2

<!-- page: 3 -->

1. Lifecycle Testing Relationships

3

V-model: left descending development branch: Requirements Gathering → Analysis → Design → Specification → Code; right ascending testing branch: Code → Unit Testing → Integration Testing (highlighted) → System Testing → Acceptance Testing.

<!-- page: 4 -->

Testing Level Assumptions and Objectives

4



|Level|Assumptions|Goals|
|---|---|---|
|Unit|All other units are correct; Compiles correctly|Correct unit function; Coverage metrics satisfied|
|Integration|Unit testing complete|Interfaces correct; Correct function across units; Fault isolation support|
|System|Integration testing complete; Tests occur at port boundary|Correct system functions; Non-functional requirements tested; Customer satisfaction.|



<!-- page: 5 -->

Definitions – Integration Tests

  Integration test data is selected to ensure that the components or

sub-systems of a system are working correctly together.

  Test cases will explore different interactions between the

components, and make sure the correct results are produced.

5

<!-- page: 6 -->

Definitions – System Tests

  System test data is selected to ensure that the system as a whole

is working.

  Test cases will therefore explore the different inputs and

combinations of inputs to the system to ensure that the system
satisfies its specification

6

<!-- page: 7 -->

The Mars Climate Orbiter Mission

  mission failed in September 1999

  completed successful flight: 416,000,000 miles (665.600.600 km)
  41 weeks flight duration
  lost at beginning of Mars orbit

  An integration fault:

     Lockheed Martin used English units for acceleration calculations (pounds),

and Jet Propulsion Laboratory used metric units (newtons).

 NASA announced a US$ 50,000 project to discover how this

happened.

7

<!-- page: 8 -->

Integration Testing – Drivers and Stubs

  Drivers and Stubs are temporary

software components

    A test driver calls the software under test,

passing the test data as inputs.

    In manual testing, where the system

interface has not been completed, a test
driver is used in its place to provide the
interface between the test user and the
software under test.

8

Driver → Calls with test input values → Software under Test → Calls to stub software → Stub.

<!-- page: 9 -->

Integration Testing – Drivers and Stubs

  Drivers

    Drivers can have varying levels of sophistication.
    It could be hard-coded to run through a fixed series of input values, read

data from a prepared file, contain a suitable random number generator
etc..

  Stubs

    A stub is a temporary or dummy software that is required by the software

under test to operate properly.
    This is a throw-away version to allow testing to take place.
    It will provide a fixed or limited set of values to be passed to the software

under test.

9

<!-- page: 10 -->

2. Approaches to Integration Testing ( “source” of test cases)

  Decomposition-based Integration

  “Big bang” integration
  Top-down integration
   Bottom-up integration
   Sandwich integration

  Call graph-based Integration

   Pairwise integration
   Neighborhood integration

  Path-based Integration

   MM-Path based Integration

10

<!-- page: 11 -->

2.1 Decomposition-based Integration

    In this strategy, do the decomposition based on the functional characteristics of the system.

    A functional characteristic is defined by what the module does, that is, actions or

activities performed by the module.

Big bang integration

   big-bang groups the whole system and test it in a single test phase.

Top-down integration

   Top-down starts at the root of the tree and slowly work to lower level of the tree

Bottom-up integration

   Bottom-up mirrors top-down, it starts at the lower level implementation of
the system and work towards the main

Sandwich integration

    Sandwich is an approach that combines both top-down and bottom-up.

11

<!-- page: 12 -->

Big bang Integration

  Considers the whole system as a subsystem
  Tests all the modules in a single test session
  Only one integration testing session

No...
— stubs
— drivers
— strategy

  Very difficult fault isolation

12

Figure 1.1: Big bang integration, coverage of a test session. 模块树根节点有6个子节点（从左到右编号1–6）；第1子节点有1子节点，第2有2个，第4有3个且中间子节点再有1个子节点。一次测试会话的虚线范围为整棵树。

<!-- page: 13 -->

Top-Down Integration

  Breadth-first traversal ofthe functional decomposition tree.

• First step: Check main program logic, with all called units replaced by stubs that always return correct values.
• Move down one level
– replace one stub at a time with actual code.
– any fault must be in the newly integrated unit

 Early SUT prototype

 Throw-away code programming

13

Figure 1.3: Top-down integration, coverage of different sessions at different levels. 同一模块树的三次会话覆盖：首先根和6个直接子节点；然后第4个子节点及其3个直接子节点；最后第4子节点的中间子节点及其唯一子节点。从上往下分层测试。

<!-- page: 14 -->

Bottom-Up Integration

  Reverse of top-down integration

   Start at leaves of the functional decomposition tree.
   Driver units...

– call next level unit
– “drive” the unit with inputs
  As with top-down integration, one driver unit at a time is replaced with actual code.
  Any fault is (most likely) in the newly integrated code.

  Less throw-away code programming

  No prototype and Main program tested last

14

Figure 1.5: Bottom-up integration, coverage of different sessions at different levels. 会话覆盖依次为最低层（第4个根子节点下的中间子节点及其唯一子节点）、第4个根子节点及其3个直接子节点、根及6个直接子节点。

<!-- page: 15 -->

Sandwich integration

  Combines top-down approach and bottom-up approach

    Generally, higher level modules use a top-down approach (stub)
    Normally, lower-level modules use a bottom-up approach (driver)
  Testing converges to the middle
  Number of integration sessions can vary

  Top and bottom layers can be done in parallel
  Less stubs and drivers needed

  Hard to isolate problems

15

Figure 1.7: Sandwich integration, combining top-down and bottom-up approach. 上方虚线框含根及6个直接子节点，旁有向下箭头；底部虚线框圈出第4个根子节点下中间子节点及其唯一子节点，旁有向上箭头。并行自顶向下与自底向上集成。

<!-- page: 16 -->

CaseStudy --- The NextDate Program

  This program uses three variables: month, date and year.
  With the input, it returns the next date of the inputted date.

It has the following characteristics:

16



- Checks for valid input:
  - Must be positive integers
  - A month must be: $1\le month\le12$
  - A day must be: $1\le day\le31$
  - A year must be: 1812 ≤ 2012（原图如此）
- Takes leap years into consideration:
  - A year is leap year if is divisible by 4
  - Unless it is a century year, then it is only leap if is multiple of 400



<!-- page: 17 -->

Pseudo-code of the NextDate program implementation- Main()

17



input: A date
output: Next date of the day inputted

```text
Type Date: Integer month,Integer day,Integer year
Date     : today,tomorrow,aDate
1 Main integrationNextDate
2    getDate(today);                       /* message 1 */
3    printDate(today);                     /* message 2 */
4    tomorrow = incrementDate(today);      /* message 3 */
5    printDate(tomorrow);                  /* message 4 */
6 End Main
```
Function(Main) integrationNextDate(date)



<!-- page: 18 -->

Pseudo-code of the NextDate program implementation – isLeap()

18



input: A year
output: True if is a leap year, otherwise false

```text
7 Function Boolean isLeap(year)
8   if year divisible by 4 then
9      if year is NOT divisible by 100 then isLeap = True
10     else if year is divisible by 400 then isLeap = True
11     else isLeap = False
12  else isLeap = False
13 End (Function isLeap)
```
Function isLeap(year)



<!-- page: 19 -->

Pseudo-code of the NextDate program implementation – lastDayOfMonth()

19



input: A month and a year
output: The last day of the month in integer

```text
14 Function Integer lastDayOfMonth(month,year)
15    switch month do
16      case 1,3,5,7,8,10,12: lastDayOfMonth = 31
17      case 4,6,9,11: lastDayOfMonth = 30
18      case 2:
19        if isLeap(year) then lastDayOfMonth = 29;   /* message 5 */
20        else lastDayOfMonth = 28
21      endsw
22    endsw
23 End (Function lastDayOfMonth)
```
Function lastDayOfMonth(month,year)



<!-- page: 20 -->

Pseudo-code of the NextDate program implementation – validDate()

20



input: A date
output: True if the date is valid, otherwise false

```text
24 Function Boolean validDate(aDate)
25   if (aDate.Month > 0) ∧ (aDate.Month <= 12) then monthOK = True
26   else monthOK = False
27   if monthOK then
28      if (aDate.Day > 0) ∧ (aDate.Day <= lastDayOfMonth(aDate.Month,aDate.Year)) then dayOK = True; /* message 6 */
29      else dayOK = False
30   endif
31   if (aDate.Year > 1811) ∧ (aDate.Year <= 2012) then yearOK = True
32   else yearOK = False
33   if monthOK ∧ dayOK ∧ yearOK then validDate = True
34   else validDate = False
35 End (Function validDate)
```
Function validDate(aDate)



<!-- page: 21 -->

Pseudo-code of the NextDate program implementation –getDate()

21



input: A set of integers from user input
output: A date

```text
36 Function Date getDate(aDate)
37   repeat
38     Output("Enter a month:")
39     Input(aDate.Month)
40     Output("Enter a day:")
41     Input(aDate.Day)
42     Output("Enter a year:")
43     Input(aDate.Year)
44     getDate.Month = aDate.Month
45     getDate.Day = aDate.Day
46     getDate.Year = aDate.Year
47   until validDate(aDate);  /* message 7 */
48 End (Function getDate)
```
Function getDate(aDate)



<!-- page: 22 -->

Pseudo-code of the NextDate program implementation – incrementDate()

22



input: A date
output: The date incremented

```text
49 Function Date incrementDate(aDate)
50   if aDate.Day < lastDayOfMonth(aDate.Month) then aDate.Day = aDate.Day + 1; /* message 8 */
51   else
52      aDate.Day = 1
53      if aDate.Month = 12 then
54         aDate.Month = 1
55         aDate.Year = aDate.Year + 1
56      else aDate.Month = aDate.Month + 1
57   endif
58 End (Function incrementDate)
```
Function incrementDate(aDate)



<!-- page: 23 -->

Pseudo-code of the NextDate program implementation – printDate()

23



input: A date
output: The date in string

```text
59 Procedure String printDate(aDate)
60    Output("Day is ",aDate.Month,"/",aDate.Day,"/",aDate.Year)
61 End (Procedure printDate)
```
Procedure printDate(aDate)



<!-- page: 24 -->

Decomposition-based Integration --- the NextDate program ( Big Bang)

Compile all the modules in the functional decomposition tree and test the whole system in a single session

24

Figure 1.2: Big bang integration of the nextDate program. Main 分别指向 isLeap、lastDayOfMonth、validDate、getDate、incrementDate、printDate，虚线框包含七个节点。

<!-- page: 25 -->

Decomposition-based Integration --- the NextDate program ( Top-down)

  Start with Main as a target node and replace the children nodes one by one with stubs (only one stub in each test session).
 We must build the stub such that it returns correct values to the real module and compatible to the test cases.

A possible stub

for incrementDate:

The test cases will be limited by how
and what we code in the stub

Never called by Main directly

Not be able to isolate them withstubs with a top-down approach

25



input: A date
output: The following day of the inputted date

```text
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



Node with real code：Main。Main 指向 isLeap、lastDayOfMonth、validDate、getDate、incrementDate、printDate；灰色区域标注 Nodes that will be replaced by stubs，涵盖 getDate、incrementDate、printDate。

<!-- page: 26 -->

Decomposition-based Integration --- the NextDate program ( Bottom-up)

Begins with the leaves of the decomposition tree,  and use a driver version
of the unit that would normally call it to provide it with test cases.

 No need to substitute as many modules with temporary throw-away modules

A possible driver

for  isLeap:

isLeap_driver()

isLeap_driver)

26



input: None (Hardcoded test cases)
output: True if it match the expected result, otherwise false

```text
9 Function Integer lastDayOfMonth_driver()
10  Output("Pass 1900: ",(isLeap(1900) == False))
11  Output("Pass 1999: ",(isLeap(1999) == False))
12  Output("Pass 2000: ",(isLeap(2000) == True))
13 End (Function lastDayOfMonth_driver)
```



Node replaced by driver：Main。Nodes with real code（灰色区域）：isLeap、lastDayOfMonth、validDate、getDate、incrementDate、printDate；Main 分别指向六者。

<!-- page: 27 -->

Decomposition-based Integration --- the NextDate program ( Sandwich)

Sandwich integration combines top-down integration and bottom-up integration.

    In top-down by starting at the root of the functional decomposition tree, which

can test the main program at early stage.
   In bottom-up, we will have coverage that is easy to create test cases.

There are no strict guidelines in modules grouping

27

Figure 1.8: Sandwich integration of the nextDate program. Main 指向 isLeap、lastDayOfMonth、validDate、getDate、incrementDate、printDate。Bottom-up integration（左侧虚线区域）：Main、isLeap、lastDayOfMonth、validDate；Top-down integration（右侧灰色区域）：Main、getDate、incrementDate、printDate。

<!-- page: 28 -->

Pros and Cons of Decomposition-Based Integration

 Pros

— intuitively clear
— “build” with proven components
—  fault isolation varies with the number of units being Integrated

 Cons

— some branches in a functional decomposition may not correspond
with actual interfaces.
— stub and driver development can be extensive

28

<!-- page: 29 -->

2.2 Call Graph-based Integration

    Definition: The Call Graph of a program is a directed graph in which

– nodes are unit
– edges correspond to actual program calls (or messages)

    Call Graph Integration avoids the possibility of impossible edges in decomposition-based

integration.
    Can still use the notions of stubs and drivers.
    Can still traverse the Call Graph in a top-down or bottom-up strategy.

Two strategies

– Pair-wise integration
– Neighborhood integration

Degrees of nodes in the Call Graph indicate integration sessions

– test high indegree nodes first, or at least,
– pay special attention to “popular” nodes

29

Main→GetDate、IncrementDate、printDate；GetDate→ValidDate；ValidDate→lastDayOfMonth；IncrementDate→lastDayOfMonth；lastDayOfMonth→isLeap。

<!-- page: 30 -->

Pair-Wise Integration

    By definition, and edge in the Call Graph refers to an interface between the

units that are the endpoints of the edge.

    Every edge represents a pair of units to test.
    Fault isolation is localized to the pair being Integrated
    The number of integration testing sessions is the number of edges

30

Figure 2.2: Two pairs used in pairwise integration of the nextDate program. Main→getDate、printDate、incrementDate；getDate→validDate→lastDayOfMonth；incrementDate→lastDayOfMonth→isLeap。两个虚线配对框分别为 {Main, printDate} 与 {lastDayOfMonth, isLeap}。

<!-- page: 31 -->

Neighborhood Integration

    The neighborhood (or radius 1) of a node in a graph is the set of nodes that are one

edge away from the given node.

    This can be extended to larger sets by choosing larger values for the radius.
    Stub and driver effort is reduced.

31

Figure 2.4: Neighbourhood of lastDayOfMonth in neighbourhood integration of the nextDate program. Main→getDate、printDate、incrementDate；getDate→validDate→lastDayOfMonth；incrementDate→lastDayOfMonth→isLeap。虚线邻域覆盖 validDate、incrementDate、lastDayOfMonth、isLeap。

<!-- page: 32 -->

2.3 Path-Based Integration

 Motivation : an integration testing level construct similar to Paths Coverage for unit

testing
– extend the symbiosis of spec-based and code-based testing to the integration level
– greater emphasis on behavioral threads
– shift emphasis from interface testing to interactions (cofunctions) among units

 Need some new definitions

– source and sink nodes in a program graph
– module (unit ) execution path
– generalized message
– MM-Path

32

<!-- page: 33 -->

New and Extended Definitions

  A source node in a program is a statement fragment

at which program execution begins or resumes.

  A sink node in a unit is a statement fragment at

which program execution terminates.

  A module execution path is a sequence of

statements that begins with a source node and ends
with a sink node, with no intervening sink nodes.

  A message is a programming language mechanism

by which one unit transfers control to another unit,
and acquires a response from the other unit.

  Module/Message-Path – an interleaved sequence of

module execution paths and messages.

33



Figure 3.1: A MM-Path (dotted arrows) across units A, B and C.
- 实线结构 A：1→2→5、1→3→4→5；B：1→2→3→4；C：1→2→4→5、1→3→4→5。
- 虚线 MM-Path：A1→A3→B1→B2→C1→C2→C4→C5→B3→B4→A4→A5→出口。



<!-- page: 34 -->

MM-Path Definition and Example

An MM-Path is an interleaved sequence of module execution paths and messages.

An MM-Path
across three units

The node sequence

34



a：a1→a2→a3→a4，a4→a5（虚线）、a4→a6，a5→a7（虚线）、a6→a7，a7→a8；a4→b1（msg1），b5→a6（msg1 return）。
b：b1→b2→b3→b4，b4→b2、b4→b5；b2→c1（msg2），c9→b2（msg2 return）。
c：c1→c2，c2→c3（虚线）、c2→c4，c3→c9（虚线），c4→c5，c5→c6、c5→c7（虚线），c6→c8、c7→c8（虚线），c8→c9。





```text
<a1, a2, a3, a4>
    message msg1
<b1, b2>
    message msg2
<c1, c2, c4, c5, c6, c8, c9>
    msg2 return
<b3, b4, (b2, b3, b4)*, b5>
    msg1 return
<a6, a7, a8>
```



<!-- page: 35 -->

MM-Path based Integration --- the NextDate program

The MM-Paths begin in and return to the main program.

Main problem is knowing how many MM-Paths are required to complete the integration
test. The set of MM-Paths should traverse all source-to-sink paths.

The following fragment represent the first MM-Path for “5/27/2002”

35



~~~text
Main(1,2)
    message1
    getDate(36,37,38,39,40,41,42,43,44,45,46,47)
        message7
        validDate(24,25,26,27,28)
            message6
            lastDayOfMonth(14,15,16,23);  /* Point of quiescence */
        validDate(28,30,31,33,35)
    getDate(48)
Main(3)
~~~



<!-- page: 36 -->

Pros and Cons of Path-Based Integration

 Pros

  Hybrid of functional and structural testing
  Closely coupled with actual system behaviour
  Does not require stub or driver

 Cons

  Extra effort required to identify the MM-Paths

36

<!-- page: 37 -->

Comparison of Integration Testing Strategies

37



|Strategy Basis|Ability to test interfaces|Ability to test co-functionality|Fault isolation and resolution|
|---|---|---|---|
|Functional Decomposition|acceptable, but can be deceptive (phantom edges)|limited to pairs of units|good to a faulty unit|
|Call Graph|acceptable|limited to pairs of units|good to a faulty unit|
|MM-Path|excellent|complete|excellent to a faulty unit execution path|


