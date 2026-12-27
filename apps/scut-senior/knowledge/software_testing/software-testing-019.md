---
source_id: software-testing-019
course_id: software_testing
title: "Ch8 UnitTesting"
original_file: "学科资料/软件测试与质量保证/软院PPT/Ch8 UnitTesting.pdf"
document_role: note
year: 
locator_type: page
---

# Ch8 UnitTesting

<!-- page: 1 -->

Unit  Testing

Spring, 2026

1

<!-- page: 2 -->

Contents

 What do we test?

 Unit Testing

 Test-Driven Development (TDD)

Automated Unit Testing

2

<!-- page: 3 -->

1. What do we test? - 一 the Focus of Concern

3



Context of use contains System. System contains two Subsystems, whose boundary is Integration. One subsystem includes two Units. The system interfaces with Sensor, Affector, Sensor (three blocks across subsystem/system boundary).

**Examples of systems in context**
- Mars rover
- Cell phone
- Clothes washing machine
- Point of sale system
- Telecom switch
- Software development tool



<!-- page: 4 -->

What do we test? - 一 the Focus of Concern

4



Context of use contains System; inside System, two Subsystems meet at Integration boundary, one subsystem contains two Units, and three interfaces are Sensor, Affector, Sensor.

**Levels of Testing**
- User testing, field testing



<!-- page: 5 -->

What do we test? - 一 the Focus of Concern

5

System contains two Subsystems with a boundary labeled Integration. Right subsystem contains two Unit blocks. Three blocks crossing subsystem boundaries are Sensor, Affector, Sensor.



**Levels of Testing**
- User testing, field testing
- System testing



<!-- page: 6 -->

What do we test? - 一 the Focus of Concern

6

System contains two Subsystems separated by Integration boundary; right subsystem contains two Units. (No sensor/affector blocks in this figure.)



**Levels of Testing**
- User testing, field testing
- System testing
  - With or without hardware



<!-- page: 7 -->

What do we test? - 一 the Focus of Concern

7



**Levels of Testing**
- User testing, field testing
- System testing
  - With or without hardware
- Integration testing



Two Subsystems meet at a boundary labeled Integration; the right subsystem contains two Units.

<!-- page: 8 -->

What do we test? - 一 the Focus of Concern

8



**Levels of Testing**
- User testing, field testing
- System testing
  - With or without hardware
- Integration testing
- Unit testing



<!-- page: 9 -->

2. Unit Testing

   Unit tests are mainly whitebox tests written by developers, and designed

to verify small units of program functionality.

• Key Metaphor: I.C. Testing
Integrated Circuits are tested individually for functionality before the whole circuit is
tested.

• Definitions
Whitebox – Unit tests are written with full knowledge of implementation details.

Developers – Unit tests are written by you, the developer, concurrently with
implementation.

Small Units – Unit tests should isolate one piece of software at a time.
• Individual methods and classes
Verify – Make sure you built ‘the software right.’ Testing against the contract.
• Contrast this with validation

9

<!-- page: 10 -->

Role of Unit Testing

Helps localize errors

    Failure indicates problem in the unit under test
 Find errors early

    Unit tests are written during development, usually by developer
    More expensive to fix defects found later by another team
 Avoid unnecessary functionality

  Write test first, only write enough code to get it working
Improve code quality code

 Helps developer deliver working code
 Assure minimum quality of units before integration into system

10

<!-- page: 11 -->

Unit Test and Scaffolding

11

Back end services — Unit — Client. The Unit is placed between the back end services and the client.

<!-- page: 12 -->

Scaffolding

12



Back end services — Unit — Client.
- Unit: Code to be tested.
- Back end services examples: Database, Network, Interconnected systems.
- Client example: Network client with GUI.



<!-- page: 13 -->

Unit Test and Scaffolding

13

Stub — Unit — Driver. Unit is Code to be tested; Stub and Driver are Substitute: Test support code.

<!-- page: 14 -->

Techniques for Unit Testing : Scaffolding

14



- Use “scaffold” to simulate external code
- External code – scaffold points
  1. Client code
  2. Underlying service code

1. Client API
- Model the software client for the service being tested
- Create a **test driver**
- Object-oriented approach:
  - Test individual calls and sequences of calls

Testers write driver code. Unit — Driver (illustrative diagram).



<!-- page: 15 -->

Techniques for Unit Testing : Scaffolding

15



- Use “scaffold” to simulate external code
- External code – scaffold points
  1. Client code
  2. Underlying service code

2. Service code
- Underlying services
  - Communication services
    - Model behavior through a communications interface
    - Database queries and transactions
  - Network/web transactions
  - Device interfaces
    - Simulate device behavior and failure modes
  - File system
    - Create file data sets
    - Simulate file system corruption
  - *Etc*
- Create a set of **stub** services or **mock** objects
  - *Minimal representations* of APIs for these services

Testers write stub code. Stub — Unit.



<!-- page: 16 -->

3. Test-Driven Development

Write the tests before the code

    Helps you think about corner cases when writing
    Helps you think about interface design
  Write code only when an automated test fails
  If you find a bug through other means, first write a test that fails, then fix
the bug

  Bug won’t resurface later
 Run tests as often as possible, ideally every time the code is changed

   Having comprehensive unit tests allows you to refactor code with

confidence

   Without unit tests, code is fragile — changes might break clients!

16

<!-- page: 17 -->

TDD - Test-Driven Development

Start

Write a test for

new capability

Refactor as needed

Compile

Run the test                                  Fix compile

errors

And see it pass

Write the code

Run the test
And see it fail

17

<!-- page: 18 -->

Test-Driven Development

An excellent practice promoted by the iterative and agile XP method , also
known as test-first development

Advantages

  The unit tests actually get written
  Programmer satisfaction leading to more consistent test writing
  Clarification of detailed interface and behavior
  Provable, repeatable, automated verification
  The confidence to change things

18

<!-- page: 19 -->

Test-Driven Development

  The most popular unit testing framework is the xUnit family

JUnit for java, NUnit for .NET, and so forth.

  Example: using JUnit and TDD to create the Sale class.
Before programming the Sale class, we write a unit testing method in a SaleTest class that
does the following

   Create a Sale
   Add some line items to it with the makeLineItem method
   Ask for the total and verify that it is the expected value
   Each testing method follows this pattern
   Create the fixture.
   Do something to it (some operation that you want to test).
   Evaluate that the results are as expected.

19

<!-- page: 20 -->

Refactoring

 Continuously refactoring code is another XP practice and applicable to all iterative

methods

   A structured, disciplined method to rewrite or restructure existing code without changing its

external behavior .
   Applying small transformation steps combined with re-executing tests each step.

 The essence of refactoring is applying small behavior preserving transformations

(each called a ‘refactoring’), one at a time .

 After each transformation, the unit tests are re-executed to prove that the refactoring

did not cause a regression （failure).

22

<!-- page: 21 -->

The Activities and Goals of Refactoring

 They are simply the activities and goals of good programming

   Remove duplicate code
   Improve clarity
   Make long methods shorter
   Remove the use of hand-coded literal constants
   And more …

 Some code smells include:

   Duplicated code
   Big method
   Class with many instance variables
   Class with lots of code
   Strikingly similar subclasses
   high coupling between many objects
   And so many other ways bad code is written …

23

<!-- page: 22 -->

Refactorings

Martin Fowler《Refactoring: Improving the Design of Existing Code》

24



| Refactoring | Description |
|---|---|
|Extract Method|Transform a long method into a shorter one by factoring out a portion into a private helper method.|
|Extract Constant|Replace a literal constant with a constant variable.|
|Introduce Explaining Variable (specialization of Extract Local Variable)|Put the result of the expression, or parts of the expression, in a temporary variable with a name that explains the purpose.|
|Replace Constructor Call with Factory Method|In Java, for example, replace using the *new* operator and constructor call with invoking a helper method that creates the object (hiding the details).|



<!-- page: 23 -->

4. Automated Unit Test

Testing Framework are tools that help manage and run your unit tests.
xUnit Framework： JUnit(java),  CppUnit(c++),   NUnit(.Net)

  Help achieve three properties of good unit tests:

• Automatic
Tests should be easy to run and check for correct completion.
  This allows developers to quickly confirm their code is working after a

change.

• Repeatable
Any developer can run the tests and they will work right away.
• Independent
Tests can be run in any order and they will still work.

29

<!-- page: 24 -->

30



## What is xUnit?
- A set of “Frameworks” for programming and automated execution of test-cases
- X stands for programming language
  - Most Famous is J-UNIT for Java
  - But exists for almost all programming languages
  - C-unit, Cpp-Unit, DUnit, JUnit NUnit, ...
- A framework is a collection of classes, procedures, and macros



<!-- page: 25 -->

31



## Basic Use of FrameWork
Inputs: cunit.lib, myUnit.c, myUnitTests.c → C-compiler → myUnitTests.exe → Test-report.xml.



<!-- page: 26 -->

32



## Concepts
- Assertions
  - Boolean expression that compares expected and actual results
  - The basic and smallest building-block
  - General: ASSERT (expected, actual)
- Test Case
  - A class that extends “TestCase”s
  - A composition of concrete test procedures
  - May contain several assertions and test for several test objectives
  - E.g all test of a particular function
- Test Suite
  - Collection of related test cases
  - Can be executed automatically in a single command



<!-- page: 27 -->

33



## xUnit
Object → YourClass (methods SomeMethod1, SomeMethod2). TestCase (setUp, tearDown) → TestYourClass. YourClass → TestYourClass. TestYourClass has tests: Test SomeMethod1; Test SomeMethod2; Test SomeMethod1 and SomeMethod2.



<!-- page: 28 -->

JUnit: A Java Unit Testing Framework

http://www.junit.org/

34



- Features
  - One click runs all tests
  - Visual confirmation of success or failure.
  - Source of failure is immediately obvious.
- JUnit framework interface
  - `@Test` annotation marks a test for the harness.
  - `org.junit.Assert` contains functions to check results.

Screenshots: toolbar tooltip Rerun Last Test; successful run green bar: Runs: 6/6, Errors: 0, Failures: 0; failed run red bar: Runs: 7/7, Errors: 0, Failures: 1. Test tree includes `edu.calpoly.csc435.othello.test.options.Construc…`, `edu.calpoly.csc435.othello.test.options.CloneTes…`, `doneDefaultOptions` (pass), `doneChangedOptions` (failure, selected), `edu.calpoly.csc435.othello.test.othelloboard.App…` (names clipped at image boundary).


