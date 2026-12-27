---
source_id: computer-science-intro-007
course_id: computer_science_intro
title: "第4章"
original_file: "学科资料/计算机科学概论/PPT/第4章_1.ppt"
document_role: lecture_slides
year:
locator_type: slide
---

# 第4章

<!-- slide: 1 -->

## Chapter 4

- Gates and Circuits

<!-- slide: 2 -->

## Chapter Goals

- <number>
- Identify the basic gates and describe the behavior of each
- Describe how gates are implemented using transistors
- Combine basic gates into circuits
- Describe the behavior of a gate or circuit using Boolean expressions, truth tables, and logic diagrams

<!-- slide: 3 -->

## Chapter Goals

- <number>
- Compare and contrast a half adder and a full adder
- Describe how a multiplexer works
- Explain how an S-R latch operates
- Describe the characteristics of the four generations of integrated circuits

<!-- slide: 4 -->

## Computers and Electricity

- <number>
- Gate
- A device that performs a basic operation on
- electrical signals
- Circuits
- Gates combined to perform more
- complicated tasks

<!-- slide: 5 -->

## Computers and Electricity

- <number>
- How do we describe the behavior of gates and circuits?
- Boolean expressions
- Uses Boolean algebra, a mathematical notation for expressing two-valued logic
- Logic diagrams
- A graphical representation of a circuit; each gate has its
- own symbol
- Truth tables
- A table showing all possible input values and the associated
- output values

<!-- slide: 6 -->

## Gates

- <number>
- Six types of gates
  - NOT
  - AND
  - OR
  - XOR
  - NAND
  - NOR
- Typically, logic diagrams are black and white with gates distinguished only by their shape
- We use color for emphasis (and fun)

<!-- slide: 7 -->

## NOT Gate

- <number>
- A NOT gate accepts one input signal (0 or 1) and returns the opposite signal as output


Boolean Expression: X = A'
Logic Diagram Symbol: NOT gate, A → X（输出端带反相圆圈）。
Truth Table:
|A|X|
|---|---|
|0|1|
|1|0|


- Figure 4.1  Various representations of a NOT gate

<!-- slide: 8 -->

## AND Gate

- <number>
- An AND gate accepts two input signals
- If both are 1, the output is 1; otherwise,
- the output is 0
- Figure 4.2  Various representations of an AND gate


Boolean Expression: X = A · B
Logic Diagram Symbol: AND gate, A、B 为输入，X 为输出。
Truth Table:
|A|B|X|
|---|---|---|
|0|0|0|
|0|1|0|
|1|0|0|
|1|1|1|



<!-- slide: 9 -->

## OR Gate

- <number>
- An OR gate accepts two input signals
- If both are 0, the output is 0; otherwise,
- the output is 1
- Figure 4.3  Various representations of an OR gate


Boolean Expression: X = A + B
Logic Diagram Symbol: OR gate, A、B 为输入，X 为输出。
Truth Table:
|A|B|X|
|---|---|---|
|0|0|0|
|0|1|1|
|1|0|1|
|1|1|1|



<!-- slide: 10 -->

## XOR Gate

- <number>
- Figure 4.4  Various representations of an XOR gate
- An XOR gate accepts two input signals
- If both are the same, the output is 0; otherwise,
- the output is 1


Boolean Expression: X = A ⊕ B
Logic Diagram Symbol: XOR gate, A、B 为输入，X 为输出。
Truth Table:
|A|B|X|
|---|---|---|
|0|0|0|
|0|1|1|
|1|0|1|
|1|1|0|



<!-- slide: 11 -->

## XOR Gate

- <number>
- Note the difference between the XOR gate and the OR gate; they differ only in one input situation
- When both input signals are 1, the OR gate produces a 1 and the XOR produces a 0
- XOR is called the exclusive OR

<!-- slide: 12 -->

## NAND Gate

- The NAND gate accepts two input signals
- If both are 1, the output is 0; otherwise,
- the output is 1


Boolean Expression: X = (A · B)'
Logic Diagram Symbol: NAND gate（输出端带反相圆圈）, A、B 为输入，X 为输出。
Truth Table:
|A|B|X|
|---|---|---|
|0|0|1|
|0|1|1|
|1|0|1|
|1|1|0|


- Figure 4.5  Various representations of a NAND gate

<!-- slide: 13 -->

## NOR Gate

- <number>
- Figure 4.6  Various representations of a NOR gate
- The NOR gate accepts two input signals
- If both are 0, the output is 1; otherwise,
- the output is 0


Boolean Expression: X = (A + B)'
Logic Diagram Symbol: NOR gate（输出端带反相圆圈）, A、B 为输入，X 为输出。
Truth Table:
|A|B|X|
|---|---|---|
|0|0|1|
|0|1|0|
|1|0|0|
|1|1|0|



<!-- slide: 14 -->

## Review of Gate Processing

- <number>
- A NOT gate inverts its single input
- An AND gate produces 1 if both input values are 1
- An OR gate produces 0 if both input values are 0
- An XOR gate produces 0 if input values are the same
- A NAND gate produces 0 if both inputs are 1
- A NOR gate produces a 1 if both inputs are 0

<!-- slide: 15 -->

## Gates with More Inputs

- <number>
- Gates can be designed to accept three or more input values
- A three-input AND gate, for example, produces an output of 1 only if all input values are 1
- Figure 4.7  Various representations of a three-input AND gate


Boolean Expression: X = A · B · C
Logic Diagram Symbol: Three-input AND gate, inputs A, B, C and output X.
Truth Table:
|A|B|C|X|
|---|---|---|---|
|0|0|0|0|
|0|0|1|0|
|0|1|0|0|
|0|1|1|0|
|1|0|0|0|
|1|0|1|0|
|1|1|0|0|
|1|1|1|1|



<!-- slide: 16 -->

## Constructing Gates

- <number>
- Transistor
- A device that acts either as a wire that conducts electricity or as a resistor that blocks the flow of electricity, depending on the voltage level of an input signal
- A transistor has no moving parts, yet acts like a switch
- It is made of a semiconductor material, which is neither a particularly good conductor of electricity nor a particularly good insulator

<!-- slide: 17 -->

## Constructing Gates

- <number>
- A transistor has three terminals
  - A source
  - A base
  - An emitter, typically connected to a ground wire
- If the electrical signal is grounded, it is allowed to flow through an alternative route to the ground (literally) where it can do no harm
- Figure 4.8  The connections of a transistor
晶体管连接示意：左端为Base（基极）；上端连接Source（电源），此节点同时分支到右侧Output（输出）；下端Emitter（发射极）接Ground（地）。

<!-- slide: 18 -->

## Constructing Gates

- <number>
- The easiest gates to create are the NOT, NAND, and NOR gates
- Figure 4.9  Constructing gates using transistors
![image](../_visuals/efa5ede6d2761b6063edccc61dd85a3482cfe73529d5eb36d70887771311798d.jpg)

NOT gate：Source、Vin、Vout、Emitter、Ground；NAND gate：V1、V2输入两只串联晶体管，Source、Vout、Emitter、Ground；NOR gate：V1、V2输入两只并联晶体管，Source、Vout、Emitter、Ground。



<!-- slide: 19 -->

## Circuits

- <number>
- Combinational circuit
- The input values explicitly determine the output
- Sequential circuit
- The output is a function of the input values and the existing state of the circuit
- We describe the circuit operations using
  - Boolean expressions
  - Logic diagrams
  - Truth tables
- Are you surprised?

<!-- slide: 20 -->

## Combinational Circuits

- <number>
- Gates are combined into circuits by using the output of one gate as the input for another
逻辑关系：A、B进入与门得到 D=A·B；A、C进入另一个与门得到 E=A·C；D、E进入或门得到 X=D+E=AB+AC。

<!-- slide: 21 -->

## Combinational Circuits

- <number>
- Three inputs require eight rows to describe all possible input combinations
- This same circuit using a Boolean expression is (AB + AC)


|A|B|C|D|E|X|
|---|---|---|---|---|---|
|0|0|0|0|0|0|
|0|0|1|0|0|0|
|0|1|0|0|0|0|
|0|1|1|0|0|0|
|1|0|0|0|0|0|
|1|0|1|0|1|1|
|1|1|0|1|0|1|
|1|1|1|1|1|1|



<!-- slide: 22 -->

## Combinational Circuits

- <number>
- Consider the following Boolean expression A(B + C)
- Does this truth table look familiar?
- Compare it with previous table


|A|B|C|B + C|A(B + C)|
|---|---|---|---|---|
|0|0|0|0|0|
|0|0|1|1|0|
|0|1|0|1|0|
|0|1|1|1|0|
|1|0|0|0|0|
|1|0|1|1|1|
|1|1|0|1|1|
|1|1|1|1|1|


B、C先进入或门，输出B+C，再与A一起进入与门，输出 A(B+C)。

<!-- slide: 23 -->

## Combinational Circuits

- <number>
- Circuit equivalence
- Two circuits that produce the same output for identical input
- Boolean algebra allows us to apply provable mathematical principles to help design circuits
- A(B + C) = AB + BC (distributive law) so circuits must be equivalent

<!-- slide: 24 -->

## Properties of Boolean Algebra

- <number>


|Property|AND|OR|
|---|---|---|
|Commutative|AB = BA|A + B = B + A|
|Associative|(AB)C = A(BC)|(A + B) + C = A + (B + C)|
|Distributive|A(B + C) = (AB) + (AC)|A + (BC) = (A + B)(A + C)|
|Identity|A1 = A|A + 0 = A|
|Complement|A(A') = 0|A + (A') = 1|
|DeMorgan's law|(AB)' = A' OR B'|(A + B)' = A'B'|



<!-- slide: 25 -->

## Adders

- <number>
- At the digital logic level, addition is performed in binary
- Addition operations are carried out by special circuits called, appropriately, adders

<!-- slide: 26 -->

## Adders

- <number>
- The result of adding two binary digits could produce a carry value
- Recall that 1 + 1 = 10 in base two
- Half adder
- A circuit that computes the sum of two bits and produces the correct carry bit


|A|B|Sum|Carry|
|---|---|---|---|
|0|0|0|0|
|0|1|1|0|
|1|0|1|0|
|1|1|0|1|


- Truth table

<!-- slide: 27 -->

## Adders

- <number>
- Circuit diagram representing a half adder
- Boolean expressions
- sum = A  B
- carry = AB
半加器：输入A、B分别同时接异或门、与门。异或门输出 Sum=A⊕B，与门输出 Carry=A·B。

<!-- slide: 28 -->

## Adders

- <number>
- Full adder
- A circuit that takes the carry-in value into account
- Figure 4.10  A full adder


Logic Diagram: A、B输入异或门得到P=A⊕B；P和Carry-in输入第二个异或门输出Sum；P和Carry-in进入与门得到Q；A、B进入另一与门得到R；Q、R进入或门输出Carry-out。
Sum = A⊕B⊕Carry-in；Carry-out = A·B + (A⊕B)·Carry-in。

Truth Table:
|A|B|Carry-in|Sum|Carry-out|
|---|---|---|---|---|
|0|0|0|0|0|
|0|0|1|1|0|
|0|1|0|1|0|
|0|1|1|0|1|
|1|0|0|1|0|
|1|0|1|0|1|
|1|1|0|0|1|
|1|1|1|1|1|



<!-- slide: 29 -->

## Multiplexers

- <number>
- Multiplexer
- A circuit that uses a few input control signals to determine which of several output data lines is routed to its output

<!-- slide: 30 -->

## Multiplexers

- <number>
- The control lines S0, S1, and S2 determine which of eight other input lines
- (D0 … D7)
- are routed to the output (F)
- Figure 4.11  A block diagram of a multiplexer with three select control lines
8选1多路选择器示意：8路数据输入D0、D1、D2、D3、D4、D5、D6、D7；三个选择输入S0、S1、S2；一个输出F。


|S0|S1|S2|F|
|---|---|---|---|
|0|0|0|D0|
|0|0|1|D1|
|0|1|0|D2|
|0|1|1|D3|
|1|0|0|D4|
|1|0|1|D5|
|1|1|0|D6|
|1|1|1|D7|



<!-- slide: 31 -->

## Circuits as Memory

- <number>
- Digital circuits can be used to store information
- These circuits form a sequential circuit, because the output of the circuit is also used as input to the circuit

<!-- slide: 32 -->

## Circuits as Memory

- <number>
- An S-R latch stores a single binary digit (1 or 0)
- There are several ways an S-R latch circuit can be designed using various kinds of gates
与非门交叉反馈的RS锁存器：上方NAND门的输入为 $S,Y$、输出为 $X$；下方NAND门的输入为 $R,X$、输出为 $Y$。输出 $X$ 反馈至下方门，输出 $Y$ 反馈至上方门。逻辑关系为 $X=\overline{S\cdot Y}$、$Y=\overline{R\cdot X}$。
- Figure 4.12  An S-R latch

<!-- slide: 33 -->

## Circuits as Memory

- <number>
- The design of this circuit guarantees that the two outputs X and Y are always complements of each other
- The value of X at any point in time is considered to be the current state of the circuit
- Therefore, if X is 1, the circuit is storing a 1; if X is 0, the circuit is storing a 0
与非门交叉反馈的RS锁存器：上方NAND门的输入为 $S,Y$、输出为 $X$；下方NAND门的输入为 $R,X$、输出为 $Y$。输出 $X$ 反馈至下方门，输出 $Y$ 反馈至上方门。逻辑关系为 $X=\overline{S\cdot Y}$、$Y=\overline{R\cdot X}$。
- Figure 4.12  An S-R latch

<!-- slide: 34 -->

## Integrated Circuits

- <number>
- Integrated circuit (also called a chip)
- A piece of silicon on which multiple gates have been embedded
- Silicon pieces are mounted on a plastic or ceramic package with pins along the edges that can be soldered onto circuit boards or inserted into appropriate sockets

<!-- slide: 35 -->

## Integrated Circuits

- <number>
- Integrated circuits (IC) are classified by the number of gates contained in them


|Abbreviation|Name|Number of Gates|
|---|---|---|
|SSI|Small-Scale Integration|1 to 10|
|MSI|Medium-Scale Integration|10 to 100|
|LSI|Large-Scale Integration|100 to 100,000|
|VLSI|Very-Large-Scale Integration|more than 100,000|



<!-- slide: 36 -->

## Integrated Circuits

- <number>
- Figure 4.13  An SSI chip contains independent NAND gates
![image](../_visuals/11f73b403314e88c5593cfbf99439a3739ae14a8fd90b009fb4578396f3b70b5.jpg)

14引脚四与非门芯片：14为Power（电源），7为Ground（地）。第一组输入1、2，输出3；第二组输入4、5，输出6；第三组输入9、10，输出8；第四组输入12、13，输出11。各门为两输入NAND（与门输出带反相圆圈）。上排引脚从左至右14、13、12、11、10、9、8；下排从左至右1、2、3、4、5、6、7。



<!-- slide: 37 -->

## CPU Chips

- <number>
- The most important integrated circuit in any computer is the Central Processing Unit, or CPU
- Each CPU chip has a large number of pins through which essentially all communication in a computer system occurs

<!-- slide: 38 -->

## 作业

- <number>

- 1:P114 39 43 P115 60
- 2:思政小论文：通过 Internet进行信息检索，
- 写一篇综述介绍我国半导体技术发展的历史
- 和现状，然后和国外的现状进行对比分析，
- 结合目前中美贸易战中华为公司事件阐述你
- 的应对方法。
