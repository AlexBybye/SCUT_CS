---
source_id: linear-algebra-011
course_id: linear_algebra
title: "2018-2019年度线性代数期末卷B答案"
original_file: "学科资料/线性代数/往年卷/2018-2019年度线性代数期末卷B答案.pdf"
document_role: past_exam_answer
year: 2018
locator_type: page
---

# 2018-2019年度线性代数期末卷B答案

<!-- page: 1 -->



# 《线性代数与解析几何》（B）试卷（18-19年度第1学期）
一、（15分）填空题：
1. $(1+(-1)^{n-1})d$；2. $\frac{27}8\begin{pmatrix}1&1/2&0\\1&1/2&0\\1&1/2&0\end{pmatrix}$；3. $\begin{pmatrix}0&0\\0&0\end{pmatrix}$；4. $\begin{pmatrix}1&k\\0&1\end{pmatrix}$；5. 1。
二、（18分）选择题：1.A 2.B 3.D 4.D 5.D 6.D。
三、（7分）
$$D_n=7D_{n-1}-10D_{n-2}\quad(+3分)$$
$$D_n-2D_{n-1}=5(D_{n-1}-2D_{n-2})=\cdots=5^{n-2}(D_2-2D_1)=5^n\quad(+2分)$$
$$D_n=2D_{n-1}+5^n=2(2D_{n-2}+5^{n-1})+5^n=2^2D_{n-2}+2\cdot5^{n-1}+5^n=\cdots$$
$$=2^{n-2}(2D_1+5^2)+2^{n-3}\cdot5^3+\cdots+2\cdot5^{n-1}+5^n=\sum_{i=0}^n2^i5^{n-i}=\frac{5^{n+1}-2^{n+1}}3\quad(+2分).$$
四、（15分）
$$\tilde A=\left(\begin{array}{ccccc|c}1&1&0&-3&-1&1\\1&-1&2&-1&0&1\\4&-2&6&3&-4&4\\2&4&-2&4&-7&2\end{array}\right)\to\left(\begin{array}{ccccc|c}1&0&1&0&-7/6&1\\0&1&-1&0&-5/6&0\\0&0&0&1&-1/3&0\\0&0&0&0&0&0\end{array}\right).$$
$x_1+x_3-\frac76x_5=1,\ x_2-x_3-\frac56x_5=0,\ x_4-\frac13x_5=0$。
得 $x_1=-k_1+\frac76k_2+1,\ x_2=k_1+\frac56k_2,\ x_3=k_1,\ x_4=\frac13k_2,\ x_5=k_2$。
通解：$(x_1,x_2,x_3,x_4,x_5)^T=k_1(-1,1,1,0,0)^T+k_2(7/6,5/6,0,1/3,1)^T+(1,0,0,0,0)^T$，$k_1,k_2$ 是任意常数。



<!-- page: 2 -->



五、（15分）
设 $\alpha$ 的坐标为 $(x_1,x_2,x_3)$，则有 $x_1\alpha_1+x_2\alpha_2+x_3\alpha_3=\alpha$。（+5分）
$$(\alpha_1^T\ \alpha_2^T\ \alpha_3^T|\alpha^T)=\left(\begin{array}{ccc|c}1&6&3&3\\3&3&1&7\\5&2&0&1\end{array}\right)\quad(+3分)$$
$$\xrightarrow{若干初等行变换}\left(\begin{array}{ccc|c}1&0&0&33\\0&1&0&-82\\0&0&1&154\end{array}\right).$$
坐标 $(x_1,x_2,x_3)=(33,-82,154)$。（+7分）
六、（9分）
设所求平面的法向量为 $\vec n$，则 $\vec n\perp(2,1,-1),\vec n\perp(2,1,-2)$。
$$\vec n=\begin{vmatrix}\vec i&\vec j&\vec k\\2&1&-1\\2&1&-2\end{vmatrix}=-i+2j\quad(+5分).$$
点 $(1,0,0)$ 在所求平面上。所求平面：$-(x-1)+2y=0$，即 $x-2y-1=0$。（+4分）
七、（15分）
(1) $|\lambda E-A|=\begin{vmatrix}\lambda-4&1&1&-1\\1&\lambda-4&-1&1\\1&-1&\lambda-4&1\\-1&1&1&\lambda-4\end{vmatrix}=(\lambda-3)^3(\lambda-7)$。（+5分）
A 的特征值为 $\lambda_1=\lambda_2=\lambda_3=3,\lambda_4=7$。
齐次线性方程组 $(3E-A)X=0$ 的一个基础解系为 $\alpha_1=(1,1,0,0)^T,\alpha_2=(1,0,1,0)^T,\alpha_3=(-1,0,0,1)^T$。
A 的特征值3的特征向量为 $k_1\alpha_1+k_2\alpha_2+k_3\alpha_3$（其中 $k_1,k_2,k_3$ 不全为0）。
齐次线性方程组 $(7E-A)X=0$ 的一个基础解系为 $\alpha_4=(-1,1,1,-1)^T$。
A 的特征值3的特征向量为 $k_4\alpha_4$（其中 $k_4$ 不为0；原文如此）。（+5分）



<!-- page: 3 -->



(2) 由于 $\alpha_1,\alpha_2,\alpha_3$ 不正交，对它们做斯密特正交化并单位化，得：
$\beta_1=(\sqrt2/2,\sqrt2/2,0,0)^T,\beta_2=(\sqrt6/6,-\sqrt6/6,\sqrt6/3,0)^T,\beta_3=(-\sqrt3/6,\sqrt3/6,\sqrt3/6,\sqrt3/2)^T$。
对 $\alpha_4$ 单位化得：$\beta_4=\alpha_4/|\alpha_4|=(-1/2,1/2,1/2,-1/2)^T$。
$$T=\begin{pmatrix}\sqrt2/2&\sqrt6/6&-\sqrt3/6&-1/2\\\sqrt2/2&-\sqrt6/6&\sqrt3/6&1/2\\0&\sqrt6/3&\sqrt3/6&1/2\\0&0&\sqrt3/2&-1/2\end{pmatrix},\quad T^{-1}AT=\operatorname{diag}(3,3,3,7).$$
（+5分）
八、（6分）证明：
充分性：若 $A=aE$，则 A 是对角矩阵，显然 A 可以对角化。
必要性：若 A 可对角化，由于 A 有 n 个特征值 a，则存在可逆矩阵 P，使得 $P^{-1}AP=aE$，$A=P\cdot aE\cdot P^{-1}=aP\cdot P^{-1}=aE$。



