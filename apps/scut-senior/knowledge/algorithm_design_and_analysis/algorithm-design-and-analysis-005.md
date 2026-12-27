---
source_id: algorithm-design-and-analysis-005
course_id: algorithm_design_and_analysis
title: 1-sort
original_file: "学科资料/算法设计与分析/PPT-英文版/1-sort.pdf"
document_role: note
year: 
locator_type: page
---

# 1-sort

<!-- page: 1 -->

Design and Analysis ofAlgorithms

Sorting

Si  Wu

School of CSE, SCUT

cswusi@scut.edu.cn

TA: 1684350406@qq.com

1

<!-- page: 2 -->

2



## The problem of sorting

Input: A sequence $\langle a_1,a_2,\ldots,a_n\rangle$ of numbers.

Output: A permutation $\langle a'_1,a'_2,\ldots,a'_n\rangle$ of the input sequence such that $a'_1\le a'_2\le\cdots\le a'_n$.

Example: input 8, 2, 4, 9, 3, 6; output 2, 3, 4, 6, 8, 9.



<!-- page: 3 -->

Overview

Goals:

Start using frameworks for describingand
analyzingalgorithms.
– See how to describe algorithms inpseudocode.
– Begin using asymptotic notation toexpress

running-time analysis.
– Learn the technique of “divide and conquer”in

the context of merge-sort.
– Examine two algorithms for sorting: insertion-sort

and merge-sort.

3

<!-- page: 4 -->

Insertion Sort

Sorting a hand of cards using insertion sort.

4

插入排序的扑克牌示例：左手持有已按升序排好的梅花2、4、5、10，右手拿着梅花7准备插入。7应插在5与10之间，插入后的顺序为2、4、5、7、10。

<!-- page: 5 -->

5



## Insertion sort

```text
INSERTION-SORT(A, n)   ▷ A[1..n]
  for j ← 2 to n
    do key ← A[j]
       i ← j - 1
       while i > 0 and A[i] > key
         do A[i+1] ← A[i]
            i ← i - 1
       A[i+1] = key
```

数组图示：位置 1 到 j−1 为已排序部分；取位置 j 的 key，从 i=j−1 开始将比 key 大的元素右移，然后插入 key。



<!-- page: 6 -->

6

插入排序示例：8, **2**, 4, 9, 3, 6（当前 key=2）。



```text
INSERTION-SORT(A, n)   ▷ A[1..n]
  for j ← 2 to n
    do key ← A[j]
       i ← j - 1
       while i > 0 and A[i] > key
         do A[i+1] ← A[i]
            i ← i - 1
       A[i+1] = key
```



<!-- page: 7 -->

7

插入排序示例：8, **2**, 4, 9, 3, 6；将 2 插到 8 之前。

<!-- page: 8 -->

8

插入排序示例：8, **2**, 4, 9, 3, 6 → 2, 8, **4**, 9, 3, 6；下一 key=4。

<!-- page: 9 -->

9

插入排序示例：8, **2**, 4, 9, 3, 6 → 2, 8, **4**, 9, 3, 6；将 4 插到 8 之前。

<!-- page: 10 -->

10

插入排序示例：8, **2**, 4, 9, 3, 6 → 2, 8, **4**, 9, 3, 6 → 2, 4, 8, **9**, 3, 6；下一 key=9。

<!-- page: 11 -->

11

插入排序示例：8, **2**, 4, 9, 3, 6 → 2, 8, **4**, 9, 3, 6 → 2, 4, 8, **9**, 3, 6；9 保持在 8 之后。

<!-- page: 12 -->

12

插入排序示例：8, **2**, 4, 9, 3, 6 → 2, 8, **4**, 9, 3, 6 → 2, 4, 8, **9**, 3, 6 → 2, 4, 8, 9, **3**, 6；下一 key=3。

<!-- page: 13 -->

13

插入排序示例：8, **2**, 4, 9, 3, 6 → 2, 8, **4**, 9, 3, 6 → 2, 4, 8, **9**, 3, 6 → 2, 4, 8, 9, **3**, 6；将 3 插在 2 与 4 之间。

<!-- page: 14 -->

14

插入排序示例：8, **2**, 4, 9, 3, 6 → 2, 8, **4**, 9, 3, 6 → 2, 4, 8, **9**, 3, 6 → 2, 4, 8, 9, **3**, 6 → 2, 3, 4, 8, 9, **6**；下一 key=6。

<!-- page: 15 -->

15

插入排序示例：8, **2**, 4, 9, 3, 6 → 2, 8, **4**, 9, 3, 6 → 2, 4, 8, **9**, 3, 6 → 2, 4, 8, 9, **3**, 6 → 2, 3, 4, 8, 9, **6**；将 6 插在 4 与 8 之间。

<!-- page: 16 -->

16



插入排序示例：

| 步骤 | 当前排列 | key |
|---|---|---|
| 初始 | 8, 2, 4, 9, 3, 6 | 2 |
| 1 | 2, 8, 4, 9, 3, 6 | 4 |
| 2 | 2, 4, 8, 9, 3, 6 | 9 |
| 3 | 2, 4, 8, 9, 3, 6 | 3 |
| 4 | 2, 3, 4, 8, 9, 6 | 6 |
| 5 | 2, 3, 4, 6, 8, 9 | done |



<!-- page: 17 -->

Insertion Sort (anotherexample)

INSERTION-SORT (A, n) ⊳
A[1 . . n]
1
for j ← 2 to n
2
do key ← A[j ]
3
i ← j – 1
4
while i > 0 and A[i] > key
5
do A[i + 1] ← A[i]
6
i ← i – 1
7
A[i + 1] = key

Initial

j=2

j=3

1
2
3
4
5
6

1
2
3
4
5
6

1
2
3
4
5
6

-∞
8
5
7
9
6
4

-∞
8
5
7
9
6
4

-∞
5
8
7
9
6
4

j=4
j=5
j=6

1
2
3
4
5
6
1
2
3
4
5
6
1
2
3
4
5
6

-∞
5
7
8
9
6
4

-∞
5
6
7
8
9
4

-∞
5
7
8
9
6
4

17

Insertion Sort (another example)：初始数组 [8,5,7,9,6,4]，前置哨兵 −∞。各轮开始时的数组为：j=2 [8,5,7,9,6,4]（key=5）；j=3 [5,8,7,9,6,4]（key=7）；j=4 [5,7,8,9,6,4]（key=9）；j=5 [5,7,8,9,6,4]（key=6）；j=6 [5,6,7,8,9,4]（key=4）。该箭头图对应最后一轮：5、6、7、8、9各向右移动一格，4经长弧移到首位，最终 [4,5,6,7,8,9]。

<!-- page: 18 -->

Running time

•
The running time depends on the input: an already
sorted  sequence is easier to sort.

•
Parameterize the running time by the size of the
input, since short sequences are easier to sort
than long ones.

•
Generally, we seek upper bounds on the running
time,  because everybody likes a guarantee.

18

<!-- page: 19 -->

19



## Θ notation

**Math:**

$$
\Theta(g(n))=\{f(n):\ \text{there exist positive constants }c_1,c_2,\text{ and }n_0\\\text{ such that }0\le c_1g(n)\le f(n)\le c_2g(n)\text{ for all }n\ge n_0\}
$$

**Engineering:**
- Drop low-order terms; ignore leading constants.
- Example: $3n^3+90n^2-5n+6046=\Theta(n^3)$.



<!-- page: 20 -->

20



## Asymptotic performance

When n gets large enough, a Θ(n²) algorithm always beats a Θ(n³) algorithm.

- We shouldn’t ignore asymptotically slower algorithms, however.
- Real-world design situations often call for a careful balancing of engineering objectives.
- Asymptotic analysis is a useful tool to help to structure our thinking.

图示：横轴 n，纵轴 T(n)，两条曲线在 n₀ 处交叉，之后渐近复杂度较低的算法耗时更少。



<!-- page: 21 -->

Analysis of INSERTION-SORT

INSERTION-SORT (A, n)
⊳A[1 . . n]
cost
times
1
for j ← 2 to n
c1
𝑛- 1
2
do key ← A[j ]
3
i ← j – 1
4
while i > 0
and A[i] > key
5
6
7

do A[i + 1] ←A[i]

i ← i – 1
A[i + 1] = key

21

<!-- page: 22 -->

Analysis of INSERTION-SORT

INSERTION-SORT (A, n)
⊳A[1 . . n]
cost
times
1
for j ← 2 to n
c1
𝑛- 1
2
do key ← A[j ]
c2
𝑛- 1
3
i ← j – 1
4
while i > 0
and A[i] > key
5
6
7

do A[i + 1] ←A[i]

i ← i – 1
A[i + 1] = key

22

<!-- page: 23 -->

Analysis of INSERTION-SORT

INSERTION-SORT (A, n)
⊳A[1 .
. n]
cost
times
1
for j ← 2 to n
c1
𝑛- 1
2
do key ← A[j ]
c2
𝑛- 1
3
i ← j–
1
c3
𝑛- 1
4
while i> 0 and A[i]
> key
5
6
7

do A[i + 1] ←A[i]

i ← i – 1
A[i + 1] = key

23

<!-- page: 24 -->

Analysis of INSERTION-SORT

INSERTION-SORT (A, n) ⊳A[1 . . n]
cost
times
1
for j ← 2 to n
c1
𝑛- 1
2
do key ← A[j ]
c2
𝑛- 1
𝑛−1
c3

i ← j – 1

3
4
5
6
7

𝑛

while i > 0 and A[i] > key

c4
෍

𝑡𝑗

j=2

do A[i + 1] ←A[i]

i ← i – 1
A[i + 1] = key

24

<!-- page: 25 -->

Analysis of INSERTION-SORT

INSERTION-SORT (A, n) ⊳A[1 . . n]
cost
times
1
for j ← 2 to n
c1
𝑛- 1
2
do key ← A[j ]
c2
𝑛- 1

i ← j – 1

𝑛-1
c3

3
4
5
6
7

𝑛

while i > 0 and A[i] > key

c4
c5

෍

𝑡𝑗

j=2

do A[i + 1] ←A[i]
i ← i – 1
A[i + 1] = key

𝑛

෍

(𝑡𝑗−1)

j=2

25

<!-- page: 26 -->

Analysis of INSERTION-SORT

INSERTION-SORT (A, n) ⊳A[1 . . n]
cost
times
1
for j ← 2 to n
c1
𝑛- 1
2
do key ← A[j ]
c2
𝑛- 1

i ← j – 1

𝑛-1
c3
c4
c5
c6

3
4
5
6
7

𝑛

while i > 0 and A[i] > key

෍

𝑡𝑗

j=2

do A[i + 1] ←A[i]

𝑛

෍

(𝑡𝑗−1)

j=2

i ← i – 1
A[i + 1] = key

𝑛

෍

(𝑡𝑗−1)

j=2

26

<!-- page: 27 -->

Analysis of INSERTION-SORT

INSERTION-SORT (A, n)
⊳A[1 . . n]
cost
times
1
for j ← 2 to n
c1
𝑛- 1
2
3
4

do key ← A[j ]

c2
c3
c4

𝑛- 1
𝑛- 1
σj=2

i ← j – 1

while i > 0 and A[i] > key

𝑛
𝑡𝑗

𝑛(𝑡𝑗−1)

5
do A[i + 1] ←A[i]
c5
σj=2

𝑛(𝑡𝑗−1)

6
i ← i – 1
c6
σj=2

7
A[i + 1] = key
c7
𝑛- 1

27

<!-- page: 28 -->

Analysis of INSERTION-SORT

INSERTION-SORT (A, n)
⊳A[1 . . n]
cost
times
1
for j ← 2 to n
c1
𝑛- 1
2
3
4

do key ← A[j ]

c2
c3

𝑛-1
n-1

i ← j – 1

𝑛

while i > 0 and A[i] > key

c4

𝑡𝑗

෍

j=2

5
do A[i + 1] ←A[i]
c5
෍

𝑛

(𝑡𝑗−1)

j=2

6
i ← i – 1
c6
෍

𝑛

(𝑡𝑗−1)

j=2

7
A[i + 1] = key
c7
𝑛−1

Let 𝑇(𝑛) = running time of INSERTION-SORT.

𝑛
(𝑡𝑗−1) +
c6 σj=2

𝑛
𝑡𝑗+ c5 σj=2

𝑇(𝑛) = c1 (𝑛– 1) + c2(𝑛– 1) + c3(𝑛– 1) + c4 σj=2

𝑛
(𝑡𝑗−1) + c7(𝑛– 1)

28

<!-- page: 29 -->

INSERTION-SORT (A, n) ⊳A[1 . . n]
cost
times
1
for j ← 2 to n
c1
𝑛-1
2
do key ← A[j ]
c2
𝑛−1
𝑛−1
c3
c4
c5
c6

i ← j – 1

3
4
5
6
7

𝑛

while i > 0 and A[i] > key

෍

𝑡𝑗

j=2

do A[i + 1] ←A[i]
i ← i – 1
A[i + 1] = key
c7

𝑛

෍

(𝑡𝑗−1)

j=2

𝑛

෍

(𝑡𝑗−1)

j=2

𝑛−1
𝑇(𝑛) = c1 (𝑛– 1) + c2(𝑛– 1) + c3(𝑛– 1) + c4 σj=2

𝑛
(𝑡𝑗−1) +
c6 σj=2

𝑛
𝑡𝑗+ c5 σj=2

𝑛
(𝑡𝑗−1) + c7(𝑛– 1)

Best-case: The array is already sorted.


Always find that A[i ] ≤keyupon the first time the while loop test is run
(when i = j −1).


All 𝑡𝑗are1.


Running time is

𝑇(𝑛) = 𝑐1(𝑛−1)+ 𝑐2 (𝑛−1)+ 𝑐3 (𝑛− 1)+ 𝑐4 (𝑛− 1)+ c7 ( n −1)

=(𝑐1 + 𝑐2 + 𝑐3 + 𝑐4 + 𝑐7 )𝑛− (𝑐1 +𝑐2 + 𝑐3 + 𝑐4 +𝑐7)


Can express 𝑇(𝑛) as𝑎𝑛+𝑏for constants 𝑎and 𝑏(that depend on the
statement costs 𝑐𝑖) ⇒𝑇(𝑛)is a linear function of 𝑛. ⇒𝑇(𝑛)=Θ(𝑛)

29

<!-- page: 30 -->

INSERTION-SORT (A, n)
⊳A[1 . . n]
cost
times
1
for j ← 2 to n
c1
𝑛-1
2
3
4

do key ← A[j ]

c2
c3
c4

𝑛-1
𝑛-1

i ← j – 1

𝑛

while i > 0 and A[i] > key

𝑡𝑗

෍

j=2

𝑛

5
do A[i + 1] ←A[i]
c5
෍

(𝑡𝑗−1)

j=2

𝑛

6
i ← i – 1
c6
෍

(𝑡𝑗−1)

j=2

7
A[i + 1] = key
c7
𝑛−1

𝑛
(𝑡𝑗−1) +
c6 σj=2

𝑛
𝑡𝑗+ c5 σj=2

𝑇(𝑛) = c1(n-1) + c2(𝑛– 1) + c3(𝑛– 1) + c4 σj=2

𝑛
(𝑡𝑗−1) + c7(𝑛– 1)

Worst-case: The array is in reverse sorted order.


Always find that A[i ] > key in while loop test.

30

<!-- page: 31 -->

INSERTION-SORT (A, n)
⊳A[1 . . n]
cost
times
1
for j ← 2 to n
c1
𝑛-1
2
3
4

do key ← A[j ]

c2
c3
c4

𝑛-1
𝑛-1

i ← j – 1

𝑛

while i > 0 and A[i] > key

𝑡𝑗

෍

j=2

𝑛

5
do A[i + 1] ←A[i]
c5
෍

(𝑡𝑗−1)

j=2

𝑛

6
i ← i – 1
c6
෍

(𝑡𝑗−1)

j=2

7
A[i + 1] = key
c7
𝑛−1

𝑛
(𝑡𝑗−1) +
c6 σj=2

𝑛
𝑡𝑗+ c5 σj=2

𝑇(𝑛) = c1(n-1) + c2(𝑛– 1) + c3(𝑛– 1) + c4 σj=2

𝑛
(𝑡𝑗−1) + c7(𝑛– 1)

Worst-case: The array is in reverse sorted order.

Have to compare keywith all elements to the left of the jth

position ⇒compare with j−1 elements.

31

<!-- page: 32 -->

INSERTION-SORT (A, n)
⊳A[1 . . n]
cost
times
1
for j ← 2 to n
c1
𝑛-1
2
3
4

do key ← A[j ]

c2
c3
c4

𝑛-1
𝑛-1

i ← j – 1

𝑛

while i > 0 and A[i] > key

𝑡𝑗

෍

j=2

𝑛

5
do A[i + 1] ←A[i]
c5
෍

(𝑡𝑗−1)

j=2

𝑛

6
i ← i – 1
c6
෍

(𝑡𝑗−1)

j=2

7
A[i + 1] = key
c7
𝑛−1

𝑛
(𝑡𝑗−1) +
c6 σj=2

𝑛
𝑡𝑗+ c5 σj=2

𝑇(𝑛) = c1(n-1) + c2(𝑛– 1) + c3(𝑛– 1) + c4 σj=2

𝑛
(𝑡𝑗−1) + c7(𝑛– 1)

Worst-case: The array is in reverse sorted order.


Since the while loop exits because ireaches 0, there's one additional test
after the j − 1 tests ⇒tj = j .

32

<!-- page: 33 -->

INSERTION-SORT (A, n)
⊳A[1 . . n]
cost
times
1
for j ← 2 to n
c1
𝑛-1
2
3
4

do key ← A[j ]

c2
c3
c4

𝑛-1
𝑛-1

i ← j – 1

𝑛

while i > 0 and A[i] > key

𝑡𝑗

෍

j=2

𝑛

5
do A[i + 1] ←A[i]
c5
෍

(𝑡𝑗−1)

j=2

𝑛

6
i ← i – 1
c6
෍

(𝑡𝑗−1)

j=2

7
A[i + 1] = key
c7
𝑛−1

𝑛
(𝑡𝑗−1) +
c6 σj=2

𝑛
𝑡𝑗+ c5 σj=2

𝑇(𝑛) = c1(n-1) + c2(𝑛– 1) + c3(𝑛– 1) + c4 σj=2

𝑛
(𝑡𝑗−1) + c7(𝑛– 1)

Worst-case: The array is in reverse sorted order.

𝑛(𝑡𝑗−1) = σj=2

𝑛(𝑗−1)

σj=2

33

<!-- page: 34 -->

INSERTION-SORT (A, n)
⊳A[1 . . n]
cost
times
1
for j ← 2 to n
c1
𝑛-1
2
3
4

do key ← A[j ]

c2
c3
c4

𝑛-1
𝑛-1

i ← j – 1

𝑛

while i > 0 and A[i] > key

𝑡𝑗

෍

j=2

𝑛

5
do A[i + 1] ←A[i]
c5
෍

(𝑡𝑗−1)

j=2

𝑛

6
i ← i – 1
c6
෍

(𝑡𝑗−1)

j=2

7
A[i + 1] = key
c7
𝑛−1

𝑛
(𝑡𝑗−1) +
c6 σj=2

𝑛
𝑡𝑗+ c5 σj=2

𝑇(𝑛) = c1(n-1) + c2(𝑛– 1) + c3(𝑛– 1) + c4 σj=2

𝑛
(𝑡𝑗−1) + c7(𝑛– 1)

Worst-case: The array is in reverse sorted order. Runningtime:


𝑇(𝑛) = c1(𝑛– 1) + c2(𝑛– 1) + c3(𝑛– 1) + c4 ( 𝑛(𝑛+1)

2
- 1) +
c6 ( 𝑛(𝑛−1)

2
- 1) + c5 ( 𝑛(𝑛−1)

𝒂
𝒄

b

2
- 1) + c7(𝑛– 1)

=
𝑛2 +
c1 + c2 + c3 - ( c4

2 + c5
2 +c6
2 ) + 𝑐7 𝑛− (𝑐1 + 𝑐3 + 𝑐4 +c7)

(c4

2 + c5
2 +c6
2 )

34

<!-- page: 35 -->

INSERTION-SORT (A, n)
⊳A[1 . . n]
cost
times
1
for j ← 2 to n
c1
𝑛-1
2
3
4

do key ← A[j ]

c2
c3
c4

𝑛-1
𝑛-1

i ← j – 1

𝑛

while i > 0 and A[i] > key

𝑡𝑗

෍

j=2

𝑛

5
do A[i + 1] ←A[i]
c5
෍

(𝑡𝑗−1)

j=2

𝑛

6
i ← i – 1
c6
෍

(𝑡𝑗−1)

j=2

7
A[i + 1] = key
c7
𝑛−1

𝑛
(𝑡𝑗−1) +
c6 σj=2

𝑛
𝑡𝑗+ c5 σj=2

𝑇(𝑛) = c1(n-1) + c2(𝑛– 1) + c3(𝑛– 1) + c4 σj=2

𝑛
(𝑡𝑗−1) + c7(𝑛– 1)

Worst-case: The array is in reverse sortedorder.


𝐶𝑎𝑛𝑒𝑥𝑝𝑟𝑒𝑠𝑠
𝑇𝑛𝑎𝑠𝑎𝑛2 + 𝑏𝑛+ 𝑐𝑓𝑜𝑟𝑐𝑜𝑛𝑠𝑡𝑎𝑛𝑡𝑠𝑎,b, c


𝑇(𝑛) 𝑖𝑠𝑎𝑞𝑢𝑎𝑑𝑟𝑎𝑡𝑖𝑐𝑓𝑢𝑛𝑐𝑡𝑖𝑜𝑛𝑜𝑓𝑛.⇒𝑇(𝑛)=Θ(𝑛2)

35

<!-- page: 36 -->

Order of Growth

We will only consider order of growth of running time:

• We can ignore the lower-order terms, since they are
relatively insignificant for very largen.
• We can also ignore leading term’s constant coefficients,
since theyare  not as important for the rate of growth in
computational efficiency for  very large n.
• For the insertion-sort algorithm, we just said that best case
was linear to n and worst/averagecase quadratic to n.

36

<!-- page: 37 -->

Designing Algorithms

•We discussed insertion sort

- Can we design better than n2 sortingalgorithms?

- We will do so using one of the most powerful
algorithm design techniques.

37

<!-- page: 38 -->

Divide-and-Conquer

•To solve problem P:

- Divide P into smaller problems P1, P2, …,Pk.

- Conquer by solving the (smaller) subproblems recursively.

- Combine the solutions to P1, P2, …, Pk into the solution for P.

38

<!-- page: 39 -->

Merge-SortAlgorithm

•Using divide-and-conquer, we can obtain the Merge-
Sort algorithm

- Divide: Divide the n elements into two subsequences
of n/2elements  each.

- Conquer: Sort the two subsequences recursively.
- Combine: Merge the two sorted subsequences to
produce thesorted answer.

39

<!-- page: 40 -->

Merge-Sort (A, p, r)

• INPUT: a sequence of n numbers stored in array A

• OUTPUT: an ordered sequence of n numbers

40

<!-- page: 41 -->

Merge (A, p, q,r)

41



```text
MERGE(A, p, q, r)
1  n₁ ← q - p + 1
2  n₂ ← r - q
3  create arrays L[1..n₁ + 1] and R[1..n₂ + 1]
4  for i ← 1 to n₁
5      do L[i] ← A[p + i - 1]
6  for j ← 1 to n₂
7      do R[j] ← A[q + j]
8  L[n₁ + 1] ← ∞
9  L[n₂ + 1] ← ∞
10 i ← 1
11 j ← 1
12 for k ← p to r
13     do if L[i] ≤ R[j]
14            then A[k] ← L[i]
15                 i ← i + 1
16            else A[k] ← R[j]
17                 j ← j + 1
```

注：第9行按原图所示转录。



Merging two sorted arrays：左数组自下而上 [2, 7, 13, 20]，右数组自下而上 [1, 9, 11, 12]。当前比较 2 和 1。

<!-- page: 42 -->

42

Merging two sorted arrays：左数组自下而上 [2, 7, 13, 20]，右数组自下而上 [1, 9, 11, 12]。当前比较 2 和 1。

<!-- page: 43 -->

43

Merging two sorted arrays：左端 2、右端 1 比较，选择右端 1，当前合并输出 [1]。

<!-- page: 44 -->

44

Merging two sorted arrays：已输出 [1]；左边剩 [2,7,13,20]，右边剩 [9,11,12]，接下来比较 2 和 9。

<!-- page: 45 -->

45

Merging two sorted arrays：先选择右端 1，再比较左端 2 和右端 9，选择左端 2。当前输出 [1,2]。

<!-- page: 46 -->

46

Merging two sorted arrays：当前输出 [1,2]；左边剩 [7,13,20]，右边剩 [9,11,12]，接下来比较 7 和 9。

<!-- page: 47 -->

47

Merging two sorted arrays：比较 7 与 9，选择左端 7，当前输出 [1,2,7]。

<!-- page: 48 -->

48

Merging two sorted arrays：当前输出 [1,2,7]；左边剩 [13,20]，右边剩 [9,11,12]，接下来比较 13 和 9。

<!-- page: 49 -->

49



**Merging two sorted arrays（合并两个有序数组）**

两个输入数组按图中从底向上读取：$A=[2,7,13,20]$，$B=[1,9,11,12]$。每次比较两组尚未取出的最小元素，圈出较小值，将其顺次输出。

| 步骤 | A当前元素 | B当前元素 | 输出 |
|---|---:|---:|---:|
| 1 | 2 | 1 | 1 |
| 2 | 2 | 9 | 2 |
| 3 | 7 | 9 | 7 |
| 4 | 13 | 9 | 9 |

截至图示步骤，已输出 $[1,2,7,9]$。



<!-- page: 50 -->

50



**Merging two sorted arrays（合并两个有序数组）**

两个输入数组按图中从底向上读取：$A=[2,7,13,20]$，$B=[1,9,11,12]$。每次比较两组尚未取出的最小元素，圈出较小值，将其顺次输出。

| 步骤 | A当前元素 | B当前元素 | 输出 |
|---|---:|---:|---:|
| 1 | 2 | 1 | 1 |
| 2 | 2 | 9 | 2 |
| 3 | 7 | 9 | 7 |
| 4 | 13 | 9 | 9 |

截至图示步骤，已输出 $[1,2,7,9]$。下一步待比较 13 和 11（黄色标记，尚未输出）。



<!-- page: 51 -->

51



**Merging two sorted arrays（合并两个有序数组）**

两个输入数组按图中从底向上读取：$A=[2,7,13,20]$，$B=[1,9,11,12]$。每次比较两组尚未取出的最小元素，圈出较小值，将其顺次输出。

| 步骤 | A当前元素 | B当前元素 | 输出 |
|---|---:|---:|---:|
| 1 | 2 | 1 | 1 |
| 2 | 2 | 9 | 2 |
| 3 | 7 | 9 | 7 |
| 4 | 13 | 9 | 9 |
| 5 | 13 | 11 | 11 |

截至图示步骤，已输出 $[1,2,7,9,11]$。



<!-- page: 52 -->

52



**Merging two sorted arrays（合并两个有序数组）**

两个输入数组按图中从底向上读取：$A=[2,7,13,20]$，$B=[1,9,11,12]$。每次比较两组尚未取出的最小元素，圈出较小值，将其顺次输出。

| 步骤 | A当前元素 | B当前元素 | 输出 |
|---|---:|---:|---:|
| 1 | 2 | 1 | 1 |
| 2 | 2 | 9 | 2 |
| 3 | 7 | 9 | 7 |
| 4 | 13 | 9 | 9 |
| 5 | 13 | 11 | 11 |

截至图示步骤，已输出 $[1,2,7,9,11]$。下一步待比较 13 和 12（黄色标记，尚未输出）。



<!-- page: 53 -->

53
Time?



**Merging two sorted arrays（合并两个有序数组）**

两个输入数组按图中从底向上读取：$A=[2,7,13,20]$，$B=[1,9,11,12]$。每次比较两组尚未取出的最小元素，圈出较小值，将其顺次输出。

| 步骤 | A当前元素 | B当前元素 | 输出 |
|---|---:|---:|---:|
| 1 | 2 | 1 | 1 |
| 2 | 2 | 9 | 2 |
| 3 | 7 | 9 | 7 |
| 4 | 13 | 9 | 9 |
| 5 | 13 | 11 | 11 |
| 6 | 13 | 12 | 12 |

截至图示步骤，已输出 $[1,2,7,9,11,12]$。



<!-- page: 54 -->

54



**Merging two sorted arrays（合并两个有序数组）**

两个输入数组按图中从底向上读取：$A=[2,7,13,20]$，$B=[1,9,11,12]$。每次比较两组尚未取出的最小元素，圈出较小值，将其顺次输出。

| 步骤 | A当前元素 | B当前元素 | 输出 |
|---|---:|---:|---:|
| 1 | 2 | 1 | 1 |
| 2 | 2 | 9 | 2 |
| 3 | 7 | 9 | 7 |
| 4 | 13 | 9 | 9 |
| 5 | 13 | 11 | 11 |
| 6 | 13 | 12 | 12 |

截至图示步骤，已输出 $[1,2,7,9,11,12]$。

Time = $\Theta(n)$ to merge a total of $n$ elements (linear time).



<!-- page: 55 -->

Action of MergeSort

1
2
2
3
4
5
6
7

merge

2
4
5
7

1
2
3
6

merge

merge

2
5

4
7

1
3

2
6

merge

merge

merge

merge

5
2
4
7
1
3
2
6
Initial

Sequence

55

<!-- page: 56 -->

Analyzing Merge-Sort

• How long does merge-sort take?
-- Bottleneck = merging (and copying).

>> merging two files of size n/2 requires n comparisons
-- T(n) = comparisons to merge sort n elements.

>>to make analysis cleaner, assume n is a power of 2

•Claim. T(n) = n log2n
-- Note: same number of comparisons for ANYfile.

>> even already sorted

56



$$
T(n)=\begin{cases}\Theta(1),&\text{if }n=1,\\\underbrace{2T(n/2)}_{\text{Sorting both halves}}+\underbrace{\Theta(n)}_{\text{merging}},&\text{otherwise.}\end{cases}
$$



<!-- page: 57 -->

57



**Recursion tree（递归树）**

Solve $T(n)=2T(n/2)+cn$, where $c>0$ is constant.



<!-- page: 58 -->

58



**Recursion tree（递归树）**

Solve $T(n)=2T(n/2)+cn$, where $c>0$ is constant.

递归树当前仅有根节点 $T(n)$。



<!-- page: 59 -->

59



**Recursion tree（递归树）**

Solve $T(n)=2T(n/2)+cn$, where $c>0$ is constant.

根节点自身开销 $cn$，分为两个子问题 $T(n/2)$。



<!-- page: 60 -->

60



**Recursion tree（递归树）**

Solve $T(n)=2T(n/2)+cn$, where $c>0$ is constant.

根节点开销 $cn$；两个子节点各开销 $cn/2$，每个继续分为两个 $T(n/4)$ 子问题（共四个）。



<!-- page: 61 -->

61



**Recursion tree（递归树）**

Solve $T(n)=2T(n/2)+cn$, where $c>0$ is constant.

根节点开销 $cn$；下一层两个节点各为 $cn/2$；第三层四个节点各为 $cn/4$。继续递归（省略号），底层单个叶节点开销 $\Theta(1)$。



<!-- page: 62 -->

62



**Recursion tree（递归树）**

Solve $T(n)=2T(n/2)+cn$, where $c>0$ is constant.

根节点开销 $cn$；下一层两个节点各为 $cn/2$；第三层四个节点各为 $cn/4$。继续递归（省略号），底层单个叶节点开销 $\Theta(1)$。

递归树高度 $h=\lg n$。



<!-- page: 63 -->

63



**Recursion tree（递归树）**

Solve $T(n)=2T(n/2)+cn$, where $c>0$ is constant.

根节点开销 $cn$；下一层两个节点各为 $cn/2$；第三层四个节点各为 $cn/4$。继续递归（省略号），底层单个叶节点开销 $\Theta(1)$。

递归树高度 $h=\lg n$。

各层总开销（图右）：根层为 $cn$。



<!-- page: 64 -->

64



**Recursion tree（递归树）**

Solve $T(n)=2T(n/2)+cn$, where $c>0$ is constant.

根节点开销 $cn$；下一层两个节点各为 $cn/2$；第三层四个节点各为 $cn/4$。继续递归（省略号），底层单个叶节点开销 $\Theta(1)$。

递归树高度 $h=\lg n$。

各层总开销（图右）：根层为 $cn$。 第二层为 $2\cdot cn/2=cn$。



<!-- page: 65 -->

65



**Recursion tree（递归树）**

Solve $T(n)=2T(n/2)+cn$, where $c>0$ is constant.

根节点开销 $cn$；下一层两个节点各为 $cn/2$；第三层四个节点各为 $cn/4$。继续递归（省略号），底层单个叶节点开销 $\Theta(1)$。

递归树高度 $h=\lg n$。

各层总开销（图右）：根层为 $cn$。 第二层为 $2\cdot cn/2=cn$。 第三层为 $4\cdot cn/4=cn$，后续各内部层亦为 $cn$（省略号）。



<!-- page: 66 -->

66



**Recursion tree（递归树）**

Solve $T(n)=2T(n/2)+cn$, where $c>0$ is constant.

根节点开销 $cn$；下一层两个节点各为 $cn/2$；第三层四个节点各为 $cn/4$。继续递归（省略号），底层单个叶节点开销 $\Theta(1)$。

递归树高度 $h=\lg n$。

各层总开销（图右）：根层为 $cn$。 第二层为 $2\cdot cn/2=cn$。 第三层为 $4\cdot cn/4=cn$，后续各内部层亦为 $cn$（省略号）。

叶子数 $\#\text{leaves}=n$，叶子层总开销 $\Theta(n)$。



<!-- page: 67 -->

67



**Recursion tree（递归树）**

Solve $T(n)=2T(n/2)+cn$, where $c>0$ is constant.

根节点开销 $cn$；下一层两个节点各为 $cn/2$；第三层四个节点各为 $cn/4$。继续递归（省略号），底层单个叶节点开销 $\Theta(1)$。

递归树高度 $h=\lg n$。

各层总开销（图右）：根层为 $cn$。 第二层为 $2\cdot cn/2=cn$。 第三层为 $4\cdot cn/4=cn$，后续各内部层亦为 $cn$（省略号）。

叶子数 $\#\text{leaves}=n$，叶子层总开销 $\Theta(n)$。

Total = $\Theta(n\lg n)$。



<!-- page: 68 -->

Conclusions

Θ(𝑛𝑙𝑔𝑛) grows more slowly than Θ(𝑛2).

Therefore, merge-sort asymptotically beats

insertion-sort in the worstcase.

In practice, merge-sort beats insertion-sortfor

n > 30 .

68
