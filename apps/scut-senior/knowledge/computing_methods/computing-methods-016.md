---
source_id: computing-methods-016
course_id: computing_methods
title: "数值分析模拟试题"
original_file: "学科资料/计算方法/大纲+试卷/paper/数值分析模拟试题.doc"
document_role: past_exam
year: 
locator_type: none
---

# 数值分析模拟试题



# 计算方法模拟试题
1. 设原始数据的下列近似值每位都有有效数字：
$$a_1=1.1021,\ a_2=0.031,\ a_3=385.6,\ a_4=56.430.$$
试计算（1）$a_1+a_2+a_4$和（2）$a_1a_2a_3$并估计它们的相对误差界。（10分）

2. 要使$\sqrt{11}$的近似值的相对误差限不超过0.1%，应取几位有效数字？（10分）

3. 已知方程组
$$\begin{pmatrix}1&2&-2\\1&1&1\\2&2&1\end{pmatrix}\begin{pmatrix}x_1\\x_2\\x_3\end{pmatrix}=\begin{pmatrix}1\\2\\3\end{pmatrix}.$$
分别讨论用Jacobi迭代法和Gauss-Seidel迭代法求解的收敛性。（15分）

4. 求一个次数不高于3的多项式$P_3(x)$，满足下列插值条件：
$$P_3(1)=2,\ P_3(2)=4,\ P_3(3)=12,\ P'_3(2)=3.$$
（15分）

5. 应用牛顿法于方程$x^3-a=0$，导出求立方根$\sqrt[3]{a}$的迭代公式，并讨论其收敛性。（15分）

6. 用Gauss列主元消去法求矩阵A的行列式值。其中
$$A=\begin{pmatrix}2&3&-1&2\\5&1&3&3\\6&4&-1&1\\1&4&0&5\end{pmatrix}.$$
（10分）

7. 给定求积公式
$$\int_{-2h}^{2h}f(x)dx\approx Af(-h)+Bf(0)+Cf(h).$$
试确定A,B,C，使它的代数精度尽可能提高，并指明所构造出的求积公式所具有的代数精度。（10分）

8. 用梯形方法解初值问题
$$\begin{cases}y'+y=0\\y(0)=1\end{cases}$$
证明其近似解为$y_n=\left(\frac{2-h}{2+h}\right)^n$，并证明h趋近于0时，它收敛于原初值问题的准确解$y=e^{-x}$。（15分）


