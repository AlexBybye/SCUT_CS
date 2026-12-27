---
source_id: algorithm-design-and-analysis-016
course_id: algorithm_design_and_analysis
title: 4-divideConquer
original_file: "学科资料/算法设计与分析/PPT-英文版/4-divideConquer-2.pdf"
document_role: note
year: 
locator_type: page
---

# 4-divideConquer

<!-- page: 1 -->

Design and Analysis ofAlgorithms

Divide-and-Conquer

Si  Wu

School of CSE, SCUT

cswusi@scut.edu.cn

TA: 1684350406@qq.com

<!-- page: 2 -->

Topics

• Counting Inversions
• Matrix Multiplication
• Randomized Quick-Sort

<!-- page: 3 -->

Counting Inversions

Music site tries to match your song preferences with others.
• You rank n songs.
• Music site consults database to find people with similar tastes.

Similarity metric: number of inversions between two rankings.
• My rank: 1, 2, …, n.
• Your rank: 𝑎1, 𝑎2, … , 𝑎𝑛.
• Songs 𝑖and 𝑗are inverted if 𝑖< 𝑗, but 𝑎𝑖> 𝑎𝑗.

Brute force: check all Θ(𝑛2) pairs.

<!-- page: 4 -->

Counting Inversions: divide-and-conquer

• Divide: separate list into two halves A and B.
• Conquer: ？
• Combine: ？

<!-- page: 5 -->

Counting Inversions: divide-and-conquer

• Divide: separate list into two halves A and B.
• Conquer: recursively count inversions in each list.
• Combine: count inversions (a, b) with 𝑎∈𝐴and 𝑏∈𝐵.
• Return sum of three counts.

<!-- page: 6 -->

Counting Inversions: how to combine two
sub-problems?

Q. How to count inversions (a, b) with 𝑎∈𝐴and 𝑏∈𝐵?
A. Easy if A and B are sorted!

Algorithm:
•
Sort A and B.
•
For each element 𝑏∈𝐵,
- Binary search in A to find the elements in A greater than b.

<!-- page: 7 -->

Counting Inversions: how to combine two
sub-problems?

Count inversions (a, b) with 𝑎∈𝐴and 𝑏∈𝐵, assuming A and B
are sorted.
• Scan A and B from left to right.
• Compare 𝑎𝑖and 𝑏𝑗.
• If 𝑎𝑖< 𝑏𝑗, then 𝑎𝑖is not inverted with any element left in B.
• If 𝑎𝑖> 𝑏𝑗, then 𝑏𝑗is inverted with every element left in A.
• Append smaller element to sorted list C.



**count inversions $(a,b)$ with $a\in A$ and $b\in B$**

- 列表 A：$3,\ 7,\ 10,\ a_i,\ 18$（箭头指向当前元素 $a_i$）。
- 列表 B：$2,\ 11,\ b_j,\ 20,\ 23$（箭头指向当前元素 $b_j$）。
- A 中已处理元素 3、7、10 及 B 中已处理元素 2、11 显示为灰色。
- B 中元素 2、11 下分别标出 5、2（已归入逆序计数）。

**merge to form sorted list C**：$2,\ 3,\ 7,\ 10,\ 11$，箭头指向下一个待写入的位置。



<!-- page: 8 -->

Counting Inversions: Merge-and-Count

How about the running time?



**Merge-and-Count(A,B)**

```text
Maintain a Current pointer into each list, initialized to
    point to the front elements
Maintain a variable Count for the number of inversions,
    initialized to 0
While both lists are nonempty:
    Let a_i and b_j be the elements pointed to by the Current pointer
    Append the smaller of these two to the output list
    If b_j is the smaller element then
        Increment Count by the number of elements remaining in A
    Endif
    Advance the Current pointer in the list from which the
        smaller element was selected.
EndWhile
Once one list is empty, append the remainder of the other list
    to the output
Return Count and the merged list
```



<!-- page: 9 -->

Counting Inversions: algorithm implementation

Input. List L.
Output. Number of inversions in L, and L in sorted order.

Sort-and-Count(L)
----------------------------------------------------
If (list L has one element)

How about the
running time T(n)?

Return (0, L).

Divide the list into two halves A and B.
(𝑟𝐴, 𝐴) ←Sort-and-Count(A).
(𝑟𝐵, 𝐵) ←Sort-and-Count(B).
(𝑟𝐴𝐵, 𝐿) ←Merge-and-Count(A, B).

Return (𝑟𝐴+𝑟𝐵+𝑟𝐴𝐵, L).

<!-- page: 10 -->

Counting Inversions: algorithm analysis

The worst-case running time T(n) satisfies the recurrence:

𝑇𝑛= ？

<!-- page: 11 -->

Counting Inversions: algorithm analysis

The worst-case running time T(n) satisfies the recurrence:

𝑇𝑛= ቊΘ(1),
𝑖𝑓𝑛= 1
𝑇𝑛/2
+ 𝑇𝑛/2
+ Θ(𝑛),
𝑜𝑡ℎ𝑒𝑟𝑤𝑖𝑠𝑒

Proposition. The Sort-and-Count algorithm counts the
number of inversions in a permutation of size n in 𝑂(𝑛𝑙𝑜𝑔𝑛)
time.

<!-- page: 12 -->

Merge-and-Count Demo

Given two sorted lists A and B,
• Count number of inversions (a, b) with 𝑎∈𝐴and 𝑏∈𝐵.
• Merge A and B into sorted list C.



sorted list A：3, 7, 10, 14, 18

sorted list B：2, 11, 16, 20, 23



<!-- page: 13 -->

Merge-and-Count Demo

Given two sorted lists A and B,
• Count number of inversions (a, b) with 𝑎∈𝐴and 𝑏∈𝐵.
• Merge A and B into sorted list C.



sorted list A：[3, 7, 10, 14, 18]（当前指针 3）；sorted list B：[2, 11, 16, 20, 23]（当前指针 2）；sorted list C：[]（写入位置为首位）。

compare minimum entry in each list: copy 2 and add x to inversion count（比较两列表最小元素，复制 2，逆序计数增加 x）。

$x=5$（number of elements remaining in A），inversions = 0（操作前状态）。



<!-- page: 14 -->

Merge-and-Count Demo

Given two sorted lists A and B,
• Count number of inversions (a, b) with 𝑎∈𝐴and 𝑏∈𝐵.
• Merge A and B into sorted list C.



sorted list A 剩余 [3, 7, 10, 14, 18]，指针 3；sorted list B 剩余 [11, 16, 20, 23]，指针 11（2 已取出，贡献 5 个逆序）；sorted list C：[2]。

compare minimum entry in each list: copy 3 and decrement x（复制 3 并使 x 减一）。

操作前：$x=5$，inversions = 5。



<!-- page: 15 -->

Merge-and-Count Demo

Given two sorted lists A and B,
• Count number of inversions (a, b) with 𝑎∈𝐴and 𝑏∈𝐵.
• Merge A and B into sorted list C.



sorted list A 剩余 [7, 10, 14, 18]，指针 7；sorted list B 剩余 [11, 16, 20, 23]，指针 11（2 已取出，贡献 5 个逆序）；sorted list C：[2, 3]。

compare minimum entry in each list: copy 7 and decrement x（复制 7 并使 x 减一）。

操作前：$x=4$，inversions = 5。



<!-- page: 16 -->

Merge-and-Count Demo

Given two sorted lists A and B,
• Count number of inversions (a, b) with 𝑎∈𝐴and 𝑏∈𝐵.
• Merge A and B into sorted list C.



sorted list A 剩余 [10, 14, 18]，指针 10；sorted list B 剩余 [11, 16, 20, 23]，指针 11（2 已取出，贡献 5 个逆序）；sorted list C：[2, 3, 7]。

compare minimum entry in each list: copy 10 and decrement x（复制 10 并使 x 减一）。

操作前：$x=3$，inversions = 5。



<!-- page: 17 -->

Merge-and-Count Demo

Given two sorted lists A and B,
• Count number of inversions (a, b) with 𝑎∈𝐴and 𝑏∈𝐵.
• Merge A and B into sorted list C.



sorted list A 剩余 [14, 18]，指针 14；sorted list B 剩余 [11, 16, 20, 23]，指针 11（2 已取出，贡献 5 个逆序）；sorted list C：[2, 3, 7, 10]。

compare minimum entry in each list: copy 11 and add x to increment count（复制 11，并给计数加 x）。

操作前：$x=2$，inversions = 5。



<!-- page: 18 -->

Merge-and-Count Demo

Given two sorted lists A and B,
• Count number of inversions (a, b) with 𝑎∈𝐴and 𝑏∈𝐵.
• Merge A and B into sorted list C.



sorted list A 剩余 [14, 18]，指针 14；sorted list B 剩余 [16, 20, 23]，指针 16（2、11 已取出，逆序贡献分别为 5、2）；sorted list C：[2, 3, 7, 10, 11]。

compare minimum entry in each list: copy 14 and decrement x（复制 14 并使 x 减一）。

操作前：$x=2$，inversions = 7。



<!-- page: 19 -->

Merge-and-Count Demo

Given two sorted lists A and B,
• Count number of inversions (a, b) with 𝑎∈𝐴and 𝑏∈𝐵.
• Merge A and B into sorted list C.



sorted list A 剩余 [18]，指针 18；sorted list B 剩余 [16, 20, 23]，指针 16（2、11 已取出，逆序贡献分别为 5、2）；sorted list C：[2, 3, 7, 10, 11, 14]。

compare minimum entry in each list: copy 16 and add x to increment count（复制 16，并给计数加 x）。

操作前：$x=1$，inversions = 7。



<!-- page: 20 -->

Merge-and-Count Demo

Given two sorted lists A and B,
• Count number of inversions (a, b) with 𝑎∈𝐴and 𝑏∈𝐵.
• Merge A and B into sorted list C.



sorted list A 剩余 [18]，指针 18；sorted list B 剩余 [20, 23]，指针 20（2、11、16 已取出，逆序贡献分别为 5、2、1）；sorted list C：[2, 3, 7, 10, 11, 14, 16]。

compare minimum entry in each list: copy 18 and decrement x（复制 18 并使 x 减一）。

操作前：$x=1$，inversions = 8。



<!-- page: 21 -->

Merge-and-Count Demo

Given two sorted lists A and B,
• Count number of inversions (a, b) with 𝑎∈𝐴and 𝑏∈𝐵.
• Merge A and B into sorted list C.



sorted list A 已耗尽；sorted list B 剩余 [20, 23]，指针 20（2、11、16 已取出，逆序贡献分别为 5、2、1）；sorted list C：[2, 3, 7, 10, 11, 14, 16, 18]。

list A exhausted: copy 20（A 已耗尽，复制 20）。

$x=0$，inversions = 8。



<!-- page: 22 -->

Merge-and-Count Demo

Given two sorted lists A and B,
• Count number of inversions (a, b) with 𝑎∈𝐴and 𝑏∈𝐵.
• Merge A and B into sorted list C.



sorted list A 已耗尽；sorted list B 剩余 [23]，指针 23（2、11、16、20 已取出，逆序贡献分别为 5、2、1、0）；sorted list C：[2, 3, 7, 10, 11, 14, 16, 18, 20]。

list A exhausted: copy 23（A 已耗尽，复制 23）。

$x=0$，inversions = 8。



<!-- page: 23 -->

Merge-and-Count Demo

Given two sorted lists A and B,
• Count number of inversions (a, b) with 𝑎∈𝐴and 𝑏∈𝐵.
• Merge A and B into sorted list C.



sorted list A：[3, 7, 10, 14, 18] 已耗尽；sorted list B：[2, 11, 16, 20, 23] 已耗尽。B 各元素对应的逆序数贡献依次为 5、2、1、0、0。

sorted list C：[2, 3, 7, 10, 11, 14, 16, 18, 20, 23]。

$x=0$，inversions = 8。

**done: return 8 inversions**（完成，返回 8 个逆序对）。



<!-- page: 24 -->

Matrix Multiplication

Matrix multiplication. Given two 𝑛-by-𝑛matrices 𝐴and 𝐵,
compute 𝐶= 𝐴𝐵.

𝑛

𝑐𝑖𝑗= ෍

𝑎𝑖𝑘𝑏𝑘𝑗

𝑘=1

<!-- page: 25 -->

Block Matrix Multiplication



$$
C=
\begin{bmatrix}
152&158&164&170\\
504&526&548&570\\
856&894&932&970\\
1208&1262&1316&1370
\end{bmatrix}
=
\begin{bmatrix}
0&1&2&3\\
4&5&6&7\\
8&9&10&11\\
12&13&14&15
\end{bmatrix}
\times
\begin{bmatrix}
16&17&18&19\\
20&21&22&23\\
24&25&26&27\\
28&29&30&31
\end{bmatrix}
=A\times B.
$$

三个矩阵均按 $2\times2$ 子矩阵分块。图中标出 $C_{11}$（结果左上）、$A_{11}$（左矩阵左上）、$A_{12}$（左矩阵右上）、$B_{11}$（右矩阵左上）、$B_{21}$（右矩阵左下）。

$$
C_{11}=A_{11}\times B_{11}+A_{12}\times B_{21}
=\begin{bmatrix}0&1\\4&5\end{bmatrix}
\times\begin{bmatrix}16&17\\20&21\end{bmatrix}
+\begin{bmatrix}2&3\\6&7\end{bmatrix}
\times\begin{bmatrix}24&25\\28&29\end{bmatrix}
=\begin{bmatrix}152&158\\504&526\end{bmatrix}.
$$



<!-- page: 26 -->

Block Matrix Multiplication: Warmup

To multiply two 𝑛-by-𝑛matrices 𝐴and 𝐵:
• Divide: partition 𝐴and 𝐵into
𝑛

2-by-
𝑛

2 blocks.

• Conquer: multiply 8 pairs of
𝑛

2-by-
𝑛

2 matrices, recursively.
• Combine: add appropriate products using 4 matrix
additions.

8 matrix multiplications

𝑛-by-𝑛matrices

𝑛
2-by-𝑛
2 matrices

4 matrix additions
Running time. 𝑇𝑛= ？



$$
C=A\times B
$$
$$
\begin{bmatrix}C_{11}&C_{12}\\C_{21}&C_{22}\end{bmatrix}
=\begin{bmatrix}A_{11}&A_{12}\\A_{21}&A_{22}\end{bmatrix}
\times\begin{bmatrix}B_{11}&B_{12}\\B_{21}&B_{22}\end{bmatrix}
$$
$$
\begin{aligned}
C_{11}&=(A_{11}\times B_{11})+(A_{12}\times B_{21})\\
C_{12}&=(A_{11}\times B_{12})+(A_{12}\times B_{22})\\
C_{21}&=(A_{21}\times B_{11})+(A_{22}\times B_{21})\\
C_{22}&=(A_{21}\times B_{12})+(A_{22}\times B_{22})
\end{aligned}
$$



<!-- page: 27 -->

Block Matrix Multiplication: Warmup

To multiply two 𝑛-by-𝑛matrices 𝐴and 𝐵:
• Divide: partition 𝐴and 𝐵into
𝑛

2-by-
𝑛

2 blocks.

• Conquer: multiply 8 pairs of
𝑛

2-by-
𝑛

2 matrices, recursively.
• Combine: add appropriate products using 4 matrix
additions.

8 matrix multiplications

𝑛-by-𝑛matrices

𝑛
2-by-𝑛
2 matrices

4 matrix additions
Running time. 𝑇𝑛= 8𝑇

𝑛

2 + Θ 𝑛2
⇒
𝑇𝑛=?



$$
C=A\times B
$$
$$
\begin{bmatrix}C_{11}&C_{12}\\C_{21}&C_{22}\end{bmatrix}
=\begin{bmatrix}A_{11}&A_{12}\\A_{21}&A_{22}\end{bmatrix}
\times\begin{bmatrix}B_{11}&B_{12}\\B_{21}&B_{22}\end{bmatrix}
$$
$$
\begin{aligned}
C_{11}&=(A_{11}\times B_{11})+(A_{12}\times B_{21})\\
C_{12}&=(A_{11}\times B_{12})+(A_{12}\times B_{22})\\
C_{21}&=(A_{21}\times B_{11})+(A_{22}\times B_{21})\\
C_{22}&=(A_{21}\times B_{12})+(A_{22}\times B_{22})
\end{aligned}
$$



<!-- page: 28 -->

Block Matrix Multiplication: Warmup

To multiply two 𝑛-by-𝑛matrices 𝐴and 𝐵:
• Divide: partition 𝐴and 𝐵into
𝑛

2-by-
𝑛

2 blocks.

• Conquer: multiply 8 pairs of
𝑛

2-by-
𝑛

2 matrices, recursively.
• Combine: add appropriate products using 4 matrix
additions.

8 matrix multiplications

𝑛-by-𝑛matrices

𝑛
2-by-𝑛
2 matrices

4 matrix additions
Running time. Apply Case 1 of the master theorem.

𝑇𝑛= 8𝑇𝑛

2 + Θ 𝑛2
⇒
𝑇𝑛= Θ 𝑛3



$$
C=A\times B
$$
$$
\begin{bmatrix}C_{11}&C_{12}\\C_{21}&C_{22}\end{bmatrix}
=\begin{bmatrix}A_{11}&A_{12}\\A_{21}&A_{22}\end{bmatrix}
\times\begin{bmatrix}B_{11}&B_{12}\\B_{21}&B_{22}\end{bmatrix}
$$
$$
\begin{aligned}
C_{11}&=(A_{11}\times B_{11})+(A_{12}\times B_{21})\\
C_{12}&=(A_{11}\times B_{12})+(A_{12}\times B_{22})\\
C_{21}&=(A_{21}\times B_{11})+(A_{22}\times B_{21})\\
C_{22}&=(A_{21}\times B_{12})+(A_{22}\times B_{22})
\end{aligned}
$$



<!-- page: 29 -->

Strassen’s Trick

Key idea. Can multiply two 2-by-2 matrices via 7 scalar
matrix multiplications (plus 11 additions and 7 subtractions).



scalars（箭头指向 $A_{11}$ 与 $A_{12}$）

$$\begin{bmatrix} C_{11}&C_{12}\\ C_{21}&C_{22}\end{bmatrix}=\begin{bmatrix} A_{11}&A_{12}\\ A_{21}&A_{22}\end{bmatrix}\times\begin{bmatrix} B_{11}&B_{12}\\ B_{21}&B_{22}\end{bmatrix}$$

$$\begin{aligned}C_{11}&=P_5+P_4-P_2+P_6\\C_{12}&=P_1+P_2\\C_{21}&=P_3+P_4\\C_{22}&=P_1+P_5-P_3-P_7\end{aligned}$$

$$\begin{aligned}P_1&\leftarrow A_{11}\times(B_{12}-B_{22})\\P_2&\leftarrow(A_{11}+A_{12})\times B_{22}\\P_3&\leftarrow(A_{21}+A_{22})\times B_{11}\\P_4&\leftarrow A_{22}\times(B_{21}-B_{11})\\P_5&\leftarrow(A_{11}+A_{22})\times(B_{11}+B_{22})\\P_6&\leftarrow(A_{12}-A_{22})\times(B_{21}+B_{22})\\P_7&\leftarrow(A_{11}-A_{21})\times(B_{11}+B_{12})\end{aligned}$$

Pf.
$$\begin{aligned}C_{12}&=P_1+P_2\\&=A_{11}\times(B_{12}-B_{22})+(A_{11}+A_{12})\times B_{22}\\&=A_{11}\times B_{12}+A_{12}\times B_{22}.\end{aligned}$$

7 scalar multiplications



<!-- page: 30 -->

Strassen’s Trick

𝑛

2-by-
𝑛

Key idea. Can multiply two n-by-n matrices via 7

2
multiplications (plus 11 additions and 7 subtractions).



$\tfrac12n$-by-$\tfrac12n$ matrices（箭头指向 $A_{11}$ 与 $A_{12}$）

$$\begin{bmatrix} C_{11}&C_{12}\\ C_{21}&C_{22}\end{bmatrix}=\begin{bmatrix} A_{11}&A_{12}\\ A_{21}&A_{22}\end{bmatrix}\times\begin{bmatrix} B_{11}&B_{12}\\ B_{21}&B_{22}\end{bmatrix}$$

$$\begin{aligned}C_{11}&=P_5+P_4-P_2+P_6\\C_{12}&=P_1+P_2\\C_{21}&=P_3+P_4\\C_{22}&=P_1+P_5-P_3-P_7\end{aligned}$$

$$\begin{aligned}P_1&\leftarrow A_{11}\times(B_{12}-B_{22})\\P_2&\leftarrow(A_{11}+A_{12})\times B_{22}\\P_3&\leftarrow(A_{21}+A_{22})\times B_{11}\\P_4&\leftarrow A_{22}\times(B_{21}-B_{11})\\P_5&\leftarrow(A_{11}+A_{22})\times(B_{11}+B_{22})\\P_6&\leftarrow(A_{12}-A_{22})\times(B_{21}+B_{22})\\P_7&\leftarrow(A_{11}-A_{21})\times(B_{11}+B_{12})\end{aligned}$$

Pf.
$$\begin{aligned}C_{12}&=P_1+P_2\\&=A_{11}\times(B_{12}-B_{22})+(A_{11}+A_{12})\times B_{22}\\&=A_{11}\times B_{12}+A_{12}\times B_{22}.\end{aligned}$$

7 matrix multiplications (of $\tfrac12n$-by-$\tfrac12n$ matrices)



<!-- page: 31 -->

Strassen’s Algorithm

Strassen (𝑛, 𝐴, 𝐵)
If (𝑛= 1)  Return 𝐴× 𝐵.
Partition 𝐴and 𝐵into

𝑛

2-by-
𝑛

2 blocks.
𝑃1 ←Strassen (n/2, 𝐴11, 𝐵12 −𝐵22).
𝑃2 ←Strassen (n/2, 𝐴11 + 𝐴12, 𝐵22).
𝑃3 ←Strassen (n/2, 𝐴21 + 𝐴22, 𝐵11).
𝑃4 ←Strassen (n/2, 𝐴22, 𝐵21 −𝐵11).
𝑃5 ←Strassen (n/2, 𝐴11 + 𝐴22, 𝐵11 + 𝐵22).
𝑃6 ←Strassen (n/2, 𝐴12 −𝐴22, 𝐵21 + 𝐵22).
𝑃7 ←Strassen (n/2, 𝐴11 −𝐴21, 𝐵11 + 𝐵12).
𝐶11 = 𝑃5 + 𝑃4 −𝑃2 + 𝑃6 .
𝐶12 = 𝑃1 + 𝑃1 .
𝐶21 = 𝑃3 + 𝑃4 .
𝐶22 = 𝑃1 + 𝑃5 −𝑃3 −𝑃7 .
Return 𝐶.

<!-- page: 32 -->

Analysis of Strassen’s Algorithm

Theorem. Strassen’s algorithm requires 𝑂(𝑛2.81) arithmetic
operations to multiply two n-by-n matrices.

Pf.
Apply Case 1 of the master theorem to the recurrence:

𝑇𝑛= 7𝑇𝑛

2 + Θ(𝑛2)

⇒𝑇𝑛= Θ(𝑛log2 7)

If n is not a power of 2, could pad matrices with zeros.

<!-- page: 33 -->

Randomized Quick-Sort

3-way partition array so that:
•
Pivot element p is in place.
•
Smaller elements in left subarray L.
•
Equal elements in middle subarray M.
•
Larger elements in right subarray R.

Recur in both left and right subarrays.

Randomized-Quick-Sort (𝐴)
if list 𝐴has zero or one element

Return.
Pick pivot 𝑝∈𝐴uniformly at random.
(𝐿, 𝑀, 𝑅) ←Partition-3-Way (𝐴, 𝑝).
Randomized-Quick-Sort (𝐿).
Randomized-Quick-Sort (𝑅).

3-way partitioning
can be done in-place
(using n compares)

<!-- page: 34 -->

Analysis of Randomized Quick-Sort

Proposition. The expected number of compares to Quick-
Sort an array of n distinct elements is 𝑂(𝑛𝑙𝑜𝑔𝑛).

Randomized-Quick-Sort (𝐴)
if list 𝐴has zero or one element

Return.
Pick pivot 𝑝∈𝐴uniformly at random.
(𝐿, 𝑀, 𝑅) ←Partition-3-Way (𝐴, 𝑝).
Randomized-Quick-Sort (𝐿).
Randomized-Quick-Sort (𝑅).

<!-- page: 35 -->

Analysis of Randomized Quick-Sort

Proposition. The expected number of compares to Quick-
Sort an array of n distinct elements is 𝑂(𝑛𝑙𝑜𝑔𝑛).

Pf. Consider BST representation of partitioning elements.



the original array of elements A: $7,6,12,3,11,8,9,1,4,10,2,13,5$（9 为淡红色高亮元素）。

树结构（L/R 表示左/右子节点，空缺表示无子节点）：

| 节点 | L | R |
|---|---|---|
| 9 | 3 | 11 |
| 3 | 1 | 8 |
| 1 | — | 2 |
| 8 | 4 | — |
| 4 | — | 6 |
| 6 | 5 | 7 |
| 11 | 10 | 13 |
| 13 | 12 | — |

叶节点：2, 5, 7, 10, 12。

first partitioning element (chosen uniformly at random): 9

first partitioning element in left subarray: 3

根节点 9 为淡红色高亮。



<!-- page: 36 -->

Analysis of Randomized Quick-Sort

Proposition. The expected number of compares to Quick-
Sort an array of n distinct elements is 𝑂(𝑛𝑙𝑜𝑔𝑛).

Pf. Consider BST representation of partitioning elements.
• An element is compared with only its ancestors and
descendants.



树结构（L/R 表示左/右子节点，空缺表示无子节点）：

| 节点 | L | R |
|---|---|---|
| 9 | 3 | 11 |
| 3 | 1 | 8 |
| 1 | — | 2 |
| 8 | 4 | — |
| 4 | — | 6 |
| 6 | 5 | 7 |
| 11 | 10 | 13 |
| 13 | 12 | — |

叶节点：2, 5, 7, 10, 12。

first partitioning element (chosen uniformly at random): 9

first partitioning element in left subarray: 3

节点 3 和 6 为蓝色高亮。

3 and 6 are compared (when 3 is partitioning element)



<!-- page: 37 -->

Analysis of Randomized Quick-Sort

Proposition. The expected number of compares to Quick-
Sort an array of n distinct elements is 𝑂(𝑛𝑙𝑜𝑔𝑛).

Pf. Consider BST representation of partitioning elements.
• An element is compared with only its ancestors and
descendants.



树结构（L/R 表示左/右子节点，空缺表示无子节点）：

| 节点 | L | R |
|---|---|---|
| 9 | 3 | 11 |
| 3 | 1 | 8 |
| 1 | — | 2 |
| 8 | 4 | — |
| 4 | — | 6 |
| 6 | 5 | 7 |
| 11 | 10 | 13 |
| 13 | 12 | — |

叶节点：2, 5, 7, 10, 12。

first partitioning element (chosen uniformly at random): 9

first partitioning element in left subarray: 3

节点 3 为淡红色高亮，2 和 8 为蓝色高亮。

2 and 8 are not compared (because 3 partitions them)



<!-- page: 38 -->

Analysis of Randomized Quick-Sort

Proposition. The expected number of compares to Quick-
Sort an array of n distinct elements is 𝑂(𝑛𝑙𝑜𝑔𝑛).

Pf. Consider BST representation of partitioning elements.
• An element is compared with only its ancestors and
descendants.
• Pr[𝑎𝑖and 𝑎𝑗are compared] = 2/(j-i+1), where i<j.



树结构（L/R 表示左/右子节点，空缺表示无子节点）：

| 节点 | L | R |
|---|---|---|
| 9 | 3 | 11 |
| 3 | 1 | 8 |
| 1 | — | 2 |
| 8 | 4 | — |
| 4 | — | 6 |
| 6 | 5 | 7 |
| 11 | 10 | 13 |
| 13 | 12 | — |

叶节点：2, 5, 7, 10, 12。

first partitioning element (chosen uniformly at random): 9

first partitioning element in left subarray: 3

节点 2 和 8 为蓝色高亮。

Pr[2 and 8 compared] = 2/7 (compared if either 2 or 8 are chosen as partition before 3, 4, 5, 6 or 7)



<!-- page: 39 -->

Analysis of Randomized Quick-Sort

Proposition. The expected number of compares to Quick-
Sort an array of n distinct elements is 𝑂(𝑛𝑙𝑜𝑔𝑛).

Pf. Consider BST representation of partitioning elements.
• An element is compared with only its ancestors and
descendants.
• Pr[𝑎𝑖and 𝑎𝑗are compared] = 2/(j-i+1), where i<j.

𝑛
2
𝑗−𝑖+1
= 2 σ𝑖

• Expected number of compares = σ𝑖
𝑛σ𝑗=𝑖+1

𝑛−𝑖+1 1

𝑛σ𝑗=2

𝑗
≤2𝑛σ𝑗=1

𝑛
1
𝑗
~2𝑛׬𝑥=1

𝑛
1
𝑥𝑑𝑥= 2𝑛𝑙𝑛𝑛
