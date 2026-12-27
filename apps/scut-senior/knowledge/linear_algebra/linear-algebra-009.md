---
source_id: linear-algebra-009
course_id: linear_algebra
title: "2017-2018年度线性代数期末卷A答案"
original_file: "学科资料/线性代数/往年卷/2017-2018年度线性代数期末卷A答案.pdf"
document_role: past_exam_answer
year: 2017
locator_type: page
---

# 2017-2018年度线性代数期末卷A答案

<!-- page: 1 -->



# 《线性代数与解析几何》（A）试卷（17-18年度第1学期）
一、（15分）填空题：1. d；2. $\begin{pmatrix}0&B^{-1}\\A^{-1}&0\end{pmatrix}$；3. $\begin{pmatrix}1&n&0&0\\0&1&0&0\\0&0&2^n&0\\0&0&0&3^n\end{pmatrix}$；4. $\begin{pmatrix}a&b\\0&a\end{pmatrix}$；5. 任意实数。
二、（18分）选择题：1.A 2.D 3.D 4.A 5.C 6.C。
三、（7分）计算行列式：
$$D=\begin{vmatrix}a+\frac{(n-1)(n+2)}2&2&3&\cdots&n\\a+\frac{(n-1)(n+2)}2&a+1&3&\cdots&n\\a+\frac{(n-1)(n+2)}2&2&a+2&\cdots&n\\\vdots&\vdots&\vdots&&\vdots\\a+\frac{(n-1)(n+2)}2&2&3&\cdots&a+n-1\end{vmatrix}\quad(+3分)$$
$$=\begin{vmatrix}a+\frac{(n-1)(n+2)}2&2&3&\cdots&n\\0&a-1&0&\cdots&0\\0&0&a-1&\cdots&0\\\vdots&\vdots&\vdots&&\vdots\\0&0&0&\cdots&a-1\end{vmatrix}\quad(+3分)$$
$$=\left[a+\frac{(n-1)(n+2)}2\right](a-1)^{n-1}\quad(+1分).$$
四、（15分）
$$\left(\begin{array}{ccccc|c}1&1&1&1&1&7\\3&2&1&1&-3&-2\\0&1&2&2&6&23\\5&4&3&3&-1&12\end{array}\right)\to\left(\begin{array}{ccccc|c}1&1&1&1&1&7\\0&1&2&2&6&23\\0&0&0&0&0&0\\0&0&0&0&0&0\end{array}\right)\to\left(\begin{array}{ccccc|c}1&0&-1&-1&-5&-16\\0&1&2&2&6&23\\0&0&0&0&0&0\\0&0&0&0&0&0\end{array}\right).$$
$x_1-x_3-x_4-5x_5=-16,\ x_2+2x_3+2x_4+6x_5=-2$（原文如此）
$\Rightarrow x_1=k_1+k_2+5k_3-16,\ x_2=-2k_1-2k_2-6k_3+23,\ x_3=k_1,\ x_4=k_2,\ x_5=k_3$。
通解：$(x_1,x_2,x_3,x_4,x_5)^T=k_1(1,-2,1,0,0)^T+k_2(1,-2,0,1,0)^T+k_3(5,-6,0,0,1)^T+(-16,23,0,0,0)^T$。



<!-- page: 2 -->



五、（15分）
$$(\varepsilon_1^T\ \varepsilon_2^T\ \varepsilon_3^T|\eta_1^T\ \eta_2^T\ \eta_3^T)=\left(\begin{array}{ccc|ccc}1&1&1&1&2&3\\0&1&1&2&3&1\\0&0&0&3&1&2\end{array}\right)\to\left(\begin{array}{ccc|ccc}1&0&0&-1&-1&2\\0&1&0&-1&2&-1\\0&0&1&3&1&2\end{array}\right).$$
（+5分）从基 $\varepsilon_1,\varepsilon_2,\varepsilon_3$ 到基 $\eta_1,\eta_2,\eta_3$ 的过渡矩阵 $P=\begin{pmatrix}-1&-1&2\\-1&2&-1\\3&1&2\end{pmatrix}$。
设 $\xi$ 在基 $\varepsilon_1,\varepsilon_2,\varepsilon_3$ 的坐标为 $(x_1,x_2,x_3)$，$x_1\varepsilon_1+x_2\varepsilon_2+x_3\varepsilon_3=\xi$。
$$(\varepsilon_1^T,\varepsilon_2^T,\varepsilon_3^T,\xi^T)=\left(\begin{array}{ccc|c}1&1&1&1\\0&1&1&0\\0&0&1&1\end{array}\right)\to\left(\begin{array}{ccc|c}1&0&0&1\\0&1&0&-1\\0&0&1&1\end{array}\right).$$
（+5分）$(x_1,x_2,x_3)=(1,-1,1)$；所以 $\xi$ 在基 $\varepsilon_1,\varepsilon_2,\varepsilon_3$ 的坐标为 $(1,-1,1)$。
设 $\xi$ 在基 $\eta_1,\eta_2,\eta_3$ 的坐标为 $(y_1,y_2,y_3)$，$y_1\eta_1+y_2\eta_2+y_3\eta_3=\xi$。
$$(\eta_1^T,\eta_2^T,\eta_3^T,\xi^T)=\left(\begin{array}{ccc|c}1&2&3&1\\2&3&1&0\\3&1&2&1\end{array}\right)\to\left(\begin{array}{ccc|c}1&0&0&1/9\\0&1&0&-2/9\\0&0&1&4/9\end{array}\right).$$
（+5分）$(y_1,y_2,y_3)=(1/9,-2/9,4/9)$；所以 $\xi$ 在基 $\eta_1,\eta_2,\eta_3$ 的坐标为 $(1/9,-2/9,4/9)$。
六、（10分）
$$\vec n=\begin{vmatrix}\vec i&\vec j&\vec k\\1&-1&1\\3&2&-12\end{vmatrix}=10\vec i+15\vec j+5\vec k$$
（+6分）$10(x-1)+15(y-1)+5(z-1)=0$。平面方程：$2(x-1)+3(y-1)+(z-1)=0$，即 $2x+3y+z-6=0$。（+4分）



<!-- page: 3 -->



七、（15分）
(1) $|\lambda E-A|=\begin{vmatrix}\lambda-6&-2&-4\\-2&\lambda-3&-2\\-4&-2&\lambda-6\end{vmatrix}=(\lambda-2)^2(\lambda-11)=0$。
特征值：$\lambda_1=\lambda_2=2,\lambda_3=11$。
对 $\lambda=2$：
$$(\lambda E-A)=\begin{pmatrix}-4&-2&-4\\-2&-1&-2\\-4&-2&-4\end{pmatrix}\to\begin{pmatrix}2&1&2\\0&0&0\\0&0&0\end{pmatrix}.$$
$(\lambda E-A)X=0$ 的基础解系：$\alpha_1=(-1,2,0)^T,\alpha_2=(-1,0,1)^T$；对应 $\lambda=2$ 的特征向量为 $\alpha_1,\alpha_2$。
对 $\lambda=11$：
$$(11E-A)=\begin{pmatrix}5&-2&-4\\-2&8&-2\\-4&-2&5\end{pmatrix}\to\begin{pmatrix}1&-4&-1\\0&2&-1\\0&0&0\end{pmatrix}.$$
$(11E-A)X=0$ 的基础解系，也是对应 $\lambda=11$ 的特征向量：$\alpha_3=(2,1,2)^T$。
(2) $\alpha_1,\alpha_2$ 正交化：$\beta_1=(-1,2,0)^T,\ \beta_2=(-1,0,1)^T-\frac15(-1,2,0)^T=(-4/5,-2/5,1)^T$。
$\beta_1,\beta_2,\alpha_3$ 单位化：$(-1/\sqrt5,2/\sqrt5,0)^T,\ (-4/(3\sqrt5),-2/(3\sqrt5),\sqrt5/3)^T,\ (2/3,1/3,2/3)^T$。
得正交矩阵 $T=\begin{pmatrix}-1/\sqrt5&-4/(3\sqrt5)&2/3\\2/\sqrt5&-2/(3\sqrt5)&1/3\\0&\sqrt5/3&2/3\end{pmatrix}$，使得 $T^{-1}AT=\operatorname{diag}(2,2,11)$。



<!-- page: 4 -->



八、（5分）
证明：因为 $r(A,\beta_i)=r(A)$，$\beta_i$ 可以表示为 $\alpha_1,\alpha_2,\cdots,\alpha_n$ 的线性组合，$i=1,2,\cdots,k$。
则 $\beta_1,\beta_2,\cdots,\beta_k,\alpha_1,\alpha_2,\cdots,\alpha_n$ 可以由 $\alpha_1,\alpha_2,\cdots,\alpha_n$ 线性表示。
所以 $r(A,B)\le r(A)$，又 $r(A,B)\ge r(A)$，因此 $r(C)=r(A,B)=r(A)$。



