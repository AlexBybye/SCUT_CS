---
source_id: software-testing-012
course_id: software_testing
title: "Ch3 TestPrinciple"
original_file: "学科资料/软件测试与质量保证/软院PPT/Ch3 TestPrinciple.pdf"
document_role: note
year: 
locator_type: page
---

# Ch3 TestPrinciple

<!-- page: 1 -->

Principles of Software Testing

Spring, 2026

1

<!-- page: 2 -->

Contents

   Static and Dynamic Verification

  Black and White Box Testing

  Test Artefacts

2

<!-- page: 3 -->

1.   Static and Dynamic Verification

   Static Verification does not require the execution of the software code, while

Dynamic Verification does.

   Static Verification (or Static Analysis) can be as straightforward as having

someone of training and experience reading through the code to search for
faults.

  Dynamic Verification (or Software Testing) confirms the operation of a

program by executing it.

3

<!-- page: 4 -->

Static Verification

 It could also take a mathematical approach consisting of symbolic execution of the

program

 It could be a formal approach consisting of symbolic verification of the translation

between the specification and the source code

4

<!-- page: 5 -->



```c
int twice (int v) {
    return 2*v;
}

void testme (int x, int y) {
    z = twice (y);
    if (z == x) {
        if (x > y+10)
            ERROR;
        }
    }
}

/* simple driver exercising testme() with sym inputs */
int main() {
    x = sym_input();
    y = sym_input();
    testme(x, y);
    return 0;
}
```

Figure 2. Execution tree for the example in Figure 1.
- 2*y == x: false → x=0, y=1; true → x > y+10.
- x > y+10: false → x=2, y=1; true → x=30, y=15, ERROR!



<!-- page: 6 -->

Dynamic Verification

 Test Cases are created that guide the selection of suitable Test Data (consisting

of Input values and Expected Output values

 The Input values are provided as inputs to the

program during execution

 The Actual Outputs are collected from the

program, and then they are compared with the
Expected Outputs.

   The Ideal system is represented by the specification while the Real system is the actual code.
   For a test to be successful a pass result is not required. A failed test will also impart some new knowledge about

the system

5



Test Input Data → Real System → Actual Output → Compare → Test Result.
Test Input Data → Ideal System → Expected Output → Compare.



<!-- page: 7 -->

2. Black and White Box Testing

 Black Box testing is based entirely on the program specification and aims to

verify that the program meets the specified requirements

 White box testing uses the implementation of the software to derive the tests.

The tests are designed to exercise some aspect of the program code

6

<!-- page: 8 -->

Compare Black and White Box Testing

7



| Black-Box Testing | White-Box Testing |
|---|---|
| Tests are only dependent on the specification. | Tests are dependent on both the implementation and the specification. |
| Tests can be re-used if the code is updated to fix a fault, or additional functionality is added. | Tests are generally invalidated by any changes to the code. |
| Tests only require the specification to be developed. | Tests require that the code is written prior to developing the tests. |
| Tests do not ensure that all the code components have been exercised however, and thus are liable to missing “errors of commission” where extra functionality has been added to the code that is not in the specification. | Tests ensure that all the (selected) components have been exercised, however they do not ensure that the specification has been fully covered. They are thus liable to missing “errors of omission” where required functionality has not been implemented. |
| In general, it is difficult to automate measuring the effectiveness of Black-Box tests (i.e. how much of the specification has been covered). | In general, it is relatively easy to automate measurement of the effectiveness of White-Box tests (i.e. how much of the implementation has been covered). |



<!-- page: 9 -->

Coverage Interpretation

Black-Box testing provides for coverage of the specification, but not full coverage
of the implementation. That is, there may be code in the implementation that
produces results not stated in the specification.

White-Box testing provides for coverage of the implementation, but not of the

specification. That is there may be behaviour stated in the specification for which
there is no code in the implementation.

9

<!-- page: 10 -->

Black-Box Testing

The basic principle of Black-Box Testing can be expressed in a number of
different ways:

1. Test against the specification.
2. Use test coverage criteria based on the
specification.
3. Develop test cases derived from the
specification.
4. “Exercise” the specification.

10

“Input Domain”: Set of input values → (Specification) → Set of output values: “Output Domain”.

<!-- page: 11 -->

White-Box Testing

The basic principle of White-Box Testing can be expressed:

1. Test against the implementation
2. Use test coverage criteria based on the
implementation
3. Develop test cases derived from the
implementation
4. “Exercise” implementation

11



Inputs → internal directed graph → Outputs.

Name unlabeled nodes by position: A (left middle), B (upper left), C (upper right), D (lower left), E (lower right), F (right middle). Edges: Inputs→A; A→B; A→D; B→C; B→E; B→F; C→F; D→E; E→F; F→Outputs.



<!-- page: 12 -->

Fault Insertion

 The most common technique is referred to as Mutation Testing where faults (or
“mutations”) are inserted into the source code, and the code checked to see if the
mutant produces a different output.

 In Strong Mutation Testing this check is carried out by executing the code.

12

<!-- page: 13 -->

Offut’s 5 sufficient mutations

• AOR (arithmetic operator replacement)
Replace one of the arithmetic operators by one
of the others

  ABS: -ABS(), ABS(), 0

  AOR: + - * / %

• LCR (logical connector replacement)
Replace one of the logical operators by one of
the others

  LCR: (a && b) or (a || b) ->

(a other-op b), (a), (b)

(a op true), (a op false), (true op b), (false op b)

• ROR (Relational operator replacement)
Replace one of the relational operators by one
of the others

  ROR: (a cmp b) ->

a [< <= > >= != ==] b, true, false

• UOI (unary operator insertion) Insert a unary
operator before the expression

  UOI: insert “! - ++ --” before expression

13

<!-- page: 14 -->

3. Test Artefacts

14



| ID | Test Cases Covered | Inputs | Expected Output |
|---|---|---|---|
| | | (parameter names here) | (parameter names here) |
| (ID) etc | (List here) | (Values here) | (Values here) |





Test Cases → Test Data → Test → Test Log.
- Test Specifications: Test Cases, Test Data
- Code: Test
- Results: Test Log


