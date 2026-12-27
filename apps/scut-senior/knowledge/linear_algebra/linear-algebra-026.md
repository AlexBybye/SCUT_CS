---
source_id: linear-algebra-026
course_id: linear_algebra
title: "习题"
original_file: "学科资料/线性代数/平时书后习题解答/习题4.docx"
document_role: note
year: 
locator_type: none
---

# 习题



# 习题4
1. 解：(1) 增广矩阵
$$\tilde A=\begin{pmatrix}1&2&-5&4&1&4\\3&7&-1&-3&2&10\\0&-1&-13&-2&1&-14\\0&0&1&-16&2&-11\\0&0&0&2&5&12\end{pmatrix}\xrightarrow{r_2-3r_1,r_3+r_2}\begin{pmatrix}1&2&-5&4&1&4\\0&1&14&-15&-1&-2\\0&0&1&-17&0&-16\\0&0&1&-16&2&-11\\0&0&0&2&5&12\end{pmatrix}$$
$$\xrightarrow{r_4-r_3,r_5-2r_4}\begin{pmatrix}1&2&-5&4&1&4\\0&1&14&-15&-1&-2\\0&0&1&-17&0&-16\\0&0&0&1&2&5\\0&0&0&0&1&2\end{pmatrix}\xrightarrow{r_1-r_5,r_2+r_5,r_3+17r_4,r_4-2r_5}\begin{pmatrix}1&2&-5&4&0&2\\0&1&14&-15&0&0\\0&0&1&0&0&1\\0&0&0&1&0&1\\0&0&0&0&1&2\end{pmatrix}$$
$$\xrightarrow{r_2+15r_4,r_2-14r_3}\begin{pmatrix}1&2&-5&4&0&2\\0&1&0&0&0&1\\0&0&1&0&0&1\\0&0&0&1&0&1\\0&0&0&0&1&2\end{pmatrix}\xrightarrow{r_1-2r_2,r_1+5r_3,r_1-4r_4}\begin{pmatrix}1&0&0&0&0&1\\0&1&0&0&0&1\\0&0&1&0&0&1\\0&0&0&1&0&1\\0&0&0&0&1&2\end{pmatrix}.$$
（用行变换化为最简形式）同解方程组为 $x_1=1,x_2=1,x_3=1,x_4=1,x_5=2$，为原方程组的解。注：后面各题将省略初等行变换的中间过程。
(2) $\tilde A=\begin{pmatrix}1&2&3&4&0\\7&14&20&27&0\\5&10&16&19&-2\\3&5&6&13&5\end{pmatrix}\to\begin{pmatrix}1&0&0&0&1\\0&1&0&0&-1\\0&0&1&0&-1\\0&0&0&1&1\end{pmatrix}$。原方程组的解为 $(x_1,x_2,x_3,x_4)=(1,-1,1,1)$（原文如此）。
2. 解：设 $\beta=x_1\alpha_1+x_2\alpha_2+x_3\alpha_3+x_4\alpha_4$，则有 $(\alpha_1^T\ \alpha_2^T\ \alpha_3^T\ \alpha_4^T)(x_1,x_2,x_3,x_4)^T=\beta^T$。
增广矩阵 $\tilde A=(\alpha_1^T\ \alpha_2^T\ \alpha_3^T\ \alpha_4^T\ \beta^T)=\begin{pmatrix}1&1&1&1&1\\1&1&-1&-1&2\\1&-1&1&-1&1\\1&-1&-1&1&1\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&0&0&0&5/4\\0&1&0&0&1/4\\0&0&1&0&-1/4\\0&0&0&1&-1/4\end{pmatrix}$。
于是 $(x_1,x_2,x_3,x_4)=(5/4,1/4,-1/4,-1/4)$，$\beta=\frac54\alpha_1+\frac14\alpha_2-\frac14\alpha_3-\frac14\alpha_4$。



3. (1) 设 $x_1\alpha_1+x_2\alpha_2+x_3\alpha_3+x_4\alpha_4=0\Rightarrow(\alpha_1^T\ \alpha_2^T\ \alpha_3^T\ \alpha_4^T)(x_1,x_2,x_3,x_4)^T=0$。
增广矩阵 $\tilde A=\begin{pmatrix}3&1&1&4&0\\-1&1&-3&0&0\\1&2&-3&5&0\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&0&1&0&0\\0&1&-2&0&0\\0&0&0&1&0\end{pmatrix}$。
同解方程组为 $x_1+x_3=0,\ x_2-2x_3=0,\ x_4=0$，有非零解 $(-1,2,1,0)$，于是 $-\alpha_1+2\alpha_2+\alpha_3+0\alpha_4=0$，故 $\alpha_1,\alpha_2,\alpha_3,\alpha_4$ 线性相关。
(2) 设 $x_1\alpha_1+x_2\alpha_2+x_3\alpha_4=0$，即 $(\alpha_1^T\ \alpha_2^T\ \alpha_4^T)(x_1,x_2,x_3)^T=0$。系数行列式 $D=|(\alpha_1^T,\alpha_2^T,\alpha_4^T)|=\begin{vmatrix}3&1&4\\-1&1&0\\1&2&5\end{vmatrix}=8\ne0$，因此方程组只有零解，故 $\alpha_1,\alpha_2,\alpha_4$ 线性相关（原文如此）。
4. 证明：设有数 $k_1,k_2,k_3$ 使 $k_1\alpha_1+k_2(\alpha_1+\alpha_2)+k_3(\alpha_1+\alpha_2+\alpha_3)=0\Rightarrow(k_1+k_2+k_3)\alpha_1+(k_2+k_3)\alpha_2+k_3\alpha_3=0$。由 $\alpha_1,\alpha_2,\alpha_3$ 线性无关，知 $k_1+k_2+k_3=0,k_2+k_3=0,k_3=0\Rightarrow k_1=k_2=k_3=0$，故 $\alpha_1,\alpha_2,\alpha_3$ 线性无关。
5. 证明：显然 $\beta_1,\beta_2,\cdots,\beta_s$ 可由 $\alpha_1,\alpha_2,\cdots,\alpha_s$ 线性表示，下面证明 $\alpha_1,\alpha_2,\cdots,\alpha_s$ 可由 $\beta_1,\beta_2,\cdots,\beta_s$ 线性表示。
$\beta_1+\beta_2+\cdots+\beta_s=(s-1)(\alpha_1+\alpha_2+\cdots+\alpha_s)\Rightarrow\alpha_1+\cdots+\alpha_s=\frac1{s-1}(\beta_1+\cdots+\beta_s)$。
$\alpha_1=\frac1{s-1}(\beta_1+\cdots+\beta_s)-\beta_1,\alpha_2=\frac1{s-1}(\beta_1+\cdots+\beta_s)-\beta_2,\ldots,\alpha_s=\frac1{s-1}(\beta_1+\cdots+\beta_s)-\beta_s$。
于是 $\alpha_1,\alpha_2,\cdots,\alpha_s$ 可由 $\beta_1,\beta_2,\cdots,\beta_s$ 线性表出，故两向量组等价。



6. 解：设 $\beta_1=t_{11}\alpha_1+t_{21}\alpha_2+t_{31}\alpha_3,\ \beta_2=t_{12}\alpha_1+t_{22}\alpha_2+t_{32}\alpha_3,\ \beta_3=t_{13}\alpha_1+t_{23}\alpha_2+t_{33}\alpha_3$，则 $(\beta_1^T,\beta_2^T,\beta_3^T)=(\alpha_1^T,\alpha_2^T,\alpha_3^T)T$，过渡矩阵
$$T=\begin{pmatrix}t_{11}&t_{12}&t_{13}\\t_{21}&t_{22}&t_{23}\\t_{31}&t_{32}&t_{33}\end{pmatrix}=(\alpha_1^T,\alpha_2^T,\alpha_3^T)^{-1}(\beta_1^T,\beta_2^T,\beta_3^T)=A^{-1}B.$$
其中 $A=\begin{pmatrix}1&1&-1\\2&-1&2\\-1&1&1\end{pmatrix},B=\begin{pmatrix}2&0&1\\0&1&-1\\1&1&2\end{pmatrix}$。依初等行变换将 $(A,B)$ 化为 $(E,A^{-1}B)$。
$$(A,B)=\begin{pmatrix}1&1&-1&2&0&1\\2&-1&2&0&1&-1\\-1&1&1&1&1&2\end{pmatrix}\to\begin{pmatrix}1&0&0&5/8&1/8&-1/8\\0&1&0&3/2&1/2&3/2\\0&0&1&1/8&5/8&3/8\end{pmatrix}.$$
于是 $A^{-1}B=\begin{pmatrix}5/8&1/8&-1/8\\3/2&1/2&3/2\\1/8&5/8&3/8\end{pmatrix}$ 为从 $\alpha_1,\alpha_2,\alpha_3$ 到 $\beta_1,\beta_2,\beta_3$ 的过渡矩阵。
7. 解：(1) 设 $A=(\alpha_1^T,\alpha_2^T,\alpha_3^T)=\begin{pmatrix}1&1&1\\0&1&1\\0&0&1\end{pmatrix},B=(\beta_1^T,\beta_2^T,\beta_3^T)=\begin{pmatrix}1&2&3\\2&3&1\\3&1&2\end{pmatrix}$。
$$(A,B)=\begin{pmatrix}1&1&1&1&2&3\\0&1&1&2&3&1\\0&0&1&3&1&2\end{pmatrix}\xrightarrow{r_1-r_2,r_2-r_3}\begin{pmatrix}1&0&0&-1&-1&2\\0&1&0&-1&2&-1\\0&0&1&3&1&2\end{pmatrix}.$$
故 $A^{-1}B=\begin{pmatrix}-1&-1&2\\-1&2&-1\\3&1&2\end{pmatrix}$ 为过渡矩阵。
(2) 设 $\alpha=x_1\alpha_1+x_2\alpha_2+x_3\alpha_3=y_1\beta_1+y_2\beta_2+y_3\beta_3$，于是 $(\alpha_1^T,\alpha_2^T,\alpha_3^T)(x_1,x_2,x_3)^T=\alpha,\ (\beta_1^T,\beta_2^T,\beta_3^T)(y_1,y_2,y_3)^T=\alpha$。
两个方程组的增广矩阵：
$\tilde A=(\alpha_1^T,\alpha_2^T,\alpha_3^T,\alpha)=\begin{pmatrix}1&1&1&1\\0&1&1&0\\0&0&1&1\end{pmatrix}\xrightarrow{r_1-r_2,r_2-r_3}\begin{pmatrix}1&0&0&1\\0&1&0&-1\\0&0&1&1\end{pmatrix}$；
$\tilde B=(\beta_1^T,\beta_2^T,\beta_3^T,\alpha)=\begin{pmatrix}1&2&3&1\\2&3&1&0\\3&1&2&1\end{pmatrix}\xrightarrow{行变换}$（续）。



$$\to\begin{pmatrix}1&0&0&1/9\\0&1&0&-2/9\\0&0&1&4/9\end{pmatrix}.$$
于是 $(x_1,x_2,x_3)=(1,-1,1)$ 和 $(y_1,y_2,y_3)=(1/9,-2/9,4/9)$ 分别为 $\alpha$ 在基 $\alpha_1,\alpha_2,\alpha_3$ 和基 $\beta_1,\beta_2,\beta_3$ 下的坐标。
8. 解：设 $\alpha=x_1\alpha_1+x_2\alpha_2+x_3\alpha_3$，即 $(\alpha_1^T,\alpha_2^T,\alpha_3^T)(x_1,x_2,x_3)^T=\alpha^T$。
$\tilde A=(\alpha_1^T,\alpha_2^T,\alpha_3^T,\alpha^T)=\begin{pmatrix}1&6&3&3\\3&3&1&7\\5&2&0&1\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&0&0&33\\0&1&0&-82\\0&0&1&154\end{pmatrix}$。于是 $(x_1,x_2,x_3)=(33,-82,154)$ 为 $\alpha$ 在 $\alpha_1,\alpha_2,\alpha_3$ 下坐标。
9. 解：设 $\gamma=(x_1,x_2,x_3,x_4)$，则 $\gamma$ 在标准基下的坐标为 $(x_1,x_2,x_3,x_4)$，于是 $(x_1,x_2,x_3,x_4)=x_1\beta_1+x_2\beta_2+x_3\beta_3+x_4\beta_4$。
$\Rightarrow(\beta_1^T,\beta_2^T,\beta_3^T,\beta_4^T)(x_1,x_2,x_3,x_4)^T=(x_1,x_2,x_3,x_4)^T$，记 $B=(\beta_1^T,\beta_2^T,\beta_3^T,\beta_4^T)$。
即 $(B-E)(x_1,x_2,x_3,x_4)^T=0\Rightarrow\begin{pmatrix}1&0&5&6\\1&2&3&6\\-1&1&1&1\\1&0&1&2\end{pmatrix}(x_1,x_2,x_3,x_4)^T=0$。
增广矩阵 $\begin{pmatrix}1&0&5&6&0\\1&2&3&6&0\\-1&1&1&1&0\\1&0&1&2&0\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&0&0&1\\0&1&0&1\\0&0&1&1\\0&0&0&0\end{pmatrix}$。同解方程组 $x_1+x_4=0,x_2+x_4=0,x_3+x_4=0$，取 $x_4=k$（k 为任意常数），则向量 $\gamma=(-k,-k,-k,k)^T$。
10. 解：记 $A=(\varepsilon_1^T,\varepsilon_2^T,\varepsilon_3^T), B=(\eta_1^T,\eta_2^T,\eta_3^T)$。
$$(A,B)=\begin{pmatrix}1&1&1&1&2&0\\1&1&-1&1&1&1\\1&-1&1&0&3&-1\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&0&0&1/2&2&0\\0&1&0&1/2&-1/2&1/2\\0&0&1&0&1/2&-1/2\end{pmatrix}.$$



于是 $A^{-1}B=\begin{pmatrix}1/2&2&0\\1/2&-1/2&1/2\\0&1/2&-1/2\end{pmatrix}$ 为 $\varepsilon_1,\varepsilon_2,\varepsilon_3$ 到 $\eta_1,\eta_2,\eta_3$ 的过渡矩阵。
由 $\tilde B=(B,\xi)=\begin{pmatrix}1&2&0&3\\1&1&1&5\\0&3&-1&0\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&0&0&1\\0&1&0&1\\0&0&1&3\end{pmatrix}$，知 $\xi$ 在基 $\eta_1,\eta_2,\eta_3$ 下坐标为 $(1,1,3)$。
11. 解：对矩阵作初等行变换不改变列向量组的线性相关性，于是
$$(\xi_1^T,\xi_2^T,\xi_3^T,\xi_4^T,\xi_5^T)=\begin{pmatrix}1&0&3&1&2\\-1&3&0&-1&1\\2&1&7&2&5\\4&2&14&0&6\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&0&3&1&2\\0&1&1&0&1\\0&0&0&1&1\\0&0&0&0&0\end{pmatrix}=(\alpha_1^T,\alpha_2^T,\alpha_3^T,\alpha_4^T,\alpha_5^T),$$
秩为3。(1) 由 $\alpha_1^T,\alpha_2^T$ 线性无关 $\Rightarrow \xi_1^T,\xi_2^T$ 线性无关 $\Rightarrow \xi_1,\xi_2$ 线性无关。(2) $\alpha_1^T,\alpha_2^T,\alpha_4^T$ 线性无关 $\Rightarrow\xi_1,\xi_2,\xi_4$ 线性无关，秩为3，故 $\xi_1,\xi_2,\xi_4$ 为一个极大线性无关组。
12. 解：设 $A=(\alpha_1^T,\alpha_2^T,\alpha_3^T,\alpha_4^T,\alpha_5^T)$，则
$$A=\begin{pmatrix}2&1&0&-1&1\\1&1&1&-1&2\\2&-1&2&-1&1\\2&0&1&-1&1\\-4&2&-1&1&1\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&1&1&-1&2\\0&1&2&-1&3\\0&0&3&-1&3\\0&0&0&0&0\\0&0&0&0&0\end{pmatrix}=(\beta_1^T,\beta_2^T,\beta_3^T,\beta_4^T,\beta_5^T).$$
$r(A)=3$，$\beta_1^T,\beta_2^T,\beta_3^T$ 线性无关 $\Rightarrow \alpha_1,\alpha_2,\alpha_3,\alpha_4,\alpha_5$ 的秩为3，极大线性无关组为 $\alpha_1,\alpha_2,\alpha_3$。
13. 证明：设向量组(I)为 $\alpha_1,\alpha_2,\ldots,\alpha_m$，它的秩为 r，它的一个极大线性无关组为 $\alpha_{i_1},\ldots,\alpha_{i_r}$；向量组(II)为 $\beta_1,\beta_2,\ldots,\beta_n$，（续）





它的秩为 s，它的一个极大线性无关组为 $\beta_{j_1},\ldots,\beta_{j_s}$，则向量组 $\alpha_{i_1},\ldots,\alpha_{i_r}$ 可由向量组 $\beta_{j_1},\ldots,\beta_{j_s}$ 线性表示，又 $\alpha_{i_1},\ldots,\alpha_{i_r}$ 线性无关，由推论5.1知 $r\le s$，即(I)的秩不超过(II)的秩。
14. 证明：如果矩阵 A,B 有一个为零矩阵，结论显然成立。下设 A,B 皆非零矩阵。设 $r(A)=r,r(B)=s,\ A=(\alpha_1,\ldots,\alpha_m)^T,B=(\beta_1,\ldots,\beta_m)^T$，则 $A+B=(\alpha_1+\beta_1,\ldots,\alpha_m+\beta_m)^T$，向量组 $\alpha_1+\beta_1,\ldots,\alpha_m+\beta_m$ 可由向量组 $\alpha_1,\ldots,\alpha_m,\beta_1,\ldots,\beta_m$ 线性表出，由上题知
$r(\alpha_1+\beta_1,\ldots,\alpha_m+\beta_m)\le r(\alpha_1,\ldots,\alpha_m,\beta_1,\ldots,\beta_m)$。
设 $\alpha_{i_1},\ldots,\alpha_{i_r}$ 为 $\alpha_1,\ldots,\alpha_m$ 的极大线性无关组，$\beta_{j_1},\ldots,\beta_{j_s}$ 为 $\beta_1,\ldots,\beta_m$ 的极大线性无关组。于是 $\alpha_1,\ldots,\alpha_m,\beta_1,\ldots,\beta_m$ 可由 $\alpha_{i_1},\ldots,\alpha_{i_r},\beta_{j_1},\ldots,\beta_{j_s}$ 表示，
$\Rightarrow r(\alpha_1,\ldots,\alpha_m,\beta_1,\ldots,\beta_m)\le r(\alpha_{i_1},\ldots,\alpha_{i_r},\beta_{j_1},\ldots,\beta_{j_s})\le r+s$。
故 $r(\alpha_1+\beta_1,\ldots,\alpha_m+\beta_m)\le r+s=r(A)+r(B)\Rightarrow r(A+B)\le r(A)+r(B)$。
15. 题目如课件中例题。
16. 证明：如果 $r(A)=n$，则 A 可逆，由 $AB=0$ 可得 $B=0$，于是 $r(A+B)=r(A)=n$。下设 $r(A)<n$。设 $B=(\beta_1^T,\ldots,\beta_n^T)$，由 $AB=0\Rightarrow\beta_1,\ldots,\beta_n$ 为 $AX=0$ 的解。由于 $AX=0$ 的基础解系中向量个数为 $n-r(A)$，而 $\beta_1,\ldots,\beta_n$ 可由基础解系线性表示，于是 $r(\beta_1^T,\ldots,\beta_n^T)\le n-r(A)\Rightarrow r(B)\le n-r(A)$，故 $r(A)+r(B)\le n$。
17. 证明：$A^2=A\Rightarrow A(A-E)=0$，由上题结论知 $r(A)+r(A-E)\le n$，又由14题可得 $r(A)+r(A-E)=r(A)+r(E-A)\ge r(A+(E-A))=r(E)=n$，于是 $r(A)+r(A-E)=n$。





18. 证明：由基础解系的定义，需要证明三点：
(1) $\gamma_1,\gamma_2,\ldots,\gamma_{n-r}$ 为 $AX=0$ 的解；
(2) $\gamma_1,\gamma_2,\ldots,\gamma_{n-r}$ 线性无关；
(3) $AX=0$ 的任一解可由 $\gamma_1,\gamma_2,\ldots,\gamma_{n-r}$ 线性表示。
其中第(2)点为已知条件，下面证明(1),(3)两点。由于 $\gamma_1,\ldots,\gamma_{n-r}$ 与 $\eta_1,\ldots,\eta_{n-r}$ 等价，则可互相线性表示。设 $\gamma_i=k_{i1}\eta_1+k_{i2}\eta_2+\cdots+k_{i,n-r}\eta_{n-r}$，$(i=1,2,\ldots,n-r)$。利用 $\eta_1,\ldots,\eta_{n-r}$ 为 $AX=0$ 的解，可得 $A\eta_j=0$，$(j=1,\ldots,n-r)$。于是
$$A\gamma_i=A(k_{i1}\eta_1+\cdots+k_{i,n-r}\eta_{n-r})=k_{i1}A\eta_1+\cdots+k_{i,n-r}A\eta_{n-r}=0.$$
因此 $\gamma_1,\ldots,\gamma_{n-r}$ 为 $AX=0$ 的解，(1)成立。
设 $\gamma$ 为 $AX=0$ 的任一解，由于 $\eta_1,\ldots,\eta_{n-r}$ 为基础解系，存在 $a_1,\ldots,a_{n-r}$，使 $\gamma=a_1\eta_1+\cdots+a_{n-r}\eta_{n-r}$；又 $\eta_1,\ldots,\eta_{n-r}$ 可由 $\gamma_1,\ldots,\gamma_{n-r}$ 线性表示，可设 $\eta_i=c_{i1}\gamma_1+\cdots+c_{i,n-r}\gamma_{n-r}$。
于是 $\gamma=\sum_{i=1}^{n-r}a_i\eta_i=\sum_{i=1}^{n-r}a_i(\sum_{j=1}^{n-r}c_{ij}\gamma_j)=\sum_{i=1}^{n-r}\sum_{j=1}^{n-r}a_ic_{ij}\gamma_j=\sum_{j=1}^{n-r}(\sum_{i=1}^{n-r}a_ic_{ij})\gamma_j$。
说明 $\gamma$ 可由 $\gamma_1,\ldots,\gamma_{n-r}$ 线性表示，(3)成立。证毕。





19. 解：(1) 系数矩阵 $A=\begin{pmatrix}1&2&1&-1\\3&6&-1&-3\\5&10&1&-5\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&2&0&-1\\0&0&1&0\\0&0&0&0\end{pmatrix}$，$r(A)=2$。
同解方程组：$x_1+2x_2-x_4=0,x_3=0\Rightarrow(x_1,x_2,x_3,x_4)^T=(-2,1,0,0)^Tx_2+(1,0,0,1)^Tx_4$。
令 $x_2=k_1,x_4=k_2$，则基础解系为 $\eta_1=(-2,1,0,0),\eta_2=(1,0,0,1)$，通解 $\eta=k_1(-2,1,0,0)+k_2(1,0,0,1)$。
(2) 系数矩阵 $A=\begin{pmatrix}1&1&1&1&1\\3&2&1&1&-3\\0&1&2&2&6\\5&4&3&3&-1\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&0&-1&-1&-5\\0&1&2&2&6\\0&0&0&0&0\\0&0&0&0&0\end{pmatrix}$，$r(A)=2$。
同解方程组 $x_1-x_3-x_4-5x_5=0,x_2+2x_3+2x_4+6x_5=0\Rightarrow(x_1,x_2,x_3,x_4,x_5)^T=(1,-2,1,0,0)^Tx_3+(1,-2,0,1,0)^Tx_4+(5,-6,0,0,1)^Tx_5$。
于是基础解系为 $\eta_1=(1,-2,1,0,0),\eta_2=(1,-2,0,1,0),\eta_3=(5,-6,0,0,1)$，通解 $\eta=k_1(1,-2,1,0,0)+k_2(1,-2,0,1,0)+k_3(5,-6,0,0,1)$。
(3) 系数矩阵 $A=\begin{pmatrix}3&4&1&2&3\\5&7&1&3&4\\4&5&2&1&5\\7&10&1&6&5\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&0&3&0&5\\0&1&-2&0&-3\\0&0&0&1&0\\0&0&0&0&0\end{pmatrix}$，$\Rightarrow r(A)=3$。





同解方程组为 $x_1+3x_3+5x_5=0,x_2-2x_3-3x_5=0,x_4=0$。
$(x_1,x_2,x_3,x_4,x_5)^T=(-3,2,1,0,0)^Tx_3+(-5,3,0,0,1)^Tx_5$。于是基础解系为 $\eta_1=(-3,2,1,0,0),\eta_2=(-5,3,0,0,1)$，通解 $\eta=k_1(-3,2,1,0,0)+k_2(-5,3,0,0,1)$。
20. 解：增广矩阵 $\tilde A=\begin{pmatrix}2&-1&3&2&0\\9&-1&14&2&1\\3&2&5&-4&1\\4&5&7&-10&2\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&0&11/7&0&1/7\\0&1&1/7&-2&2/7\\0&0&0&0&0\\0&0&0&0&0\end{pmatrix}$，$r(A)=r(\tilde A)=2$。
同解方程组 $x_1+\frac{11}7x_3=\frac17,\ x_2+\frac17x_3-2x_4=\frac27$，
$\Rightarrow (x_1,x_2,x_3,x_4)^T=(-11/7,-1/7,1,0)^Tx_3+(0,2,0,1)^Tx_4+(1/7,2/7,0,0)^T$。基础解系为 $\eta_1=(-11/7,-1/7,1,0),\eta_2=(0,2,0,1)$，特解 $\gamma_0=(1/7,2/7,0,0)$，通解 $\eta=\gamma_0+k_1\eta_1+k_2\eta_2=(1/7,2/7,0,0)+k_1(-11/7,-1/7,1,0)+k_2(0,2,0,1)$。
21. 解：(1) 增广矩阵 $\tilde A=\begin{pmatrix}2&7&3&1&0&6\\3&5&2&2&0&4\\9&4&1&7&0&2\\1&1&1&1&1&7\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&0&0&6/7&1/7&5/7\\0&1&0&-2/7&-5/7&-25/7\\0&0&1&3/7&11/7&69/7\end{pmatrix}$。
$r(A)=r(\tilde A)=3,n-r(A)=2$，有两个自由未知量，取为 $x_4,x_5$。



同解方程组为 $x_1+\frac67x_4+\frac17x_5=\frac57,x_2-\frac27x_4-\frac57x_5=-\frac{25}7,x_3+\frac37x_4+\frac{11}7x_5=\frac{69}7$。
令 $x_4=k_1,x_5=k_2$，得所求通解：
$$X=(-6/7,2/7,-3/7,1,0)^Tx_4+(-1/7,5/7,-11/7,0,1)^Tx_5+(5/7,-25/7,69/7,0,0)^T$$
$$=(-6/7,2/7,-3/7,1,0)^Tk_1+(-1/7,5/7,-11/7,0,1)^Tk_2+(5/7,-25/7,69/7,0,0)^T,$$
$k_1,k_2$ 为任意常数。
(2) $\tilde A=\begin{pmatrix}3&2&1&1&-3&-2\\0&1&2&2&6&23\\5&4&3&3&-1&12\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&0&-1&-1&-5&-16\\0&1&2&2&6&23\\0&0&0&0&0&0\end{pmatrix}$。
$r(A)=2,n-r(A)=5-2=3$，自由未知量3个。同解方程组 $x_1-x_3-x_4-5x_5=-16,x_2+2x_3+2x_4+6x_5=23$。取 $x_3,x_4,x_5$ 为自由未知量，令 $x_3=k_1,x_4=k_2,x_5=k_3$。则所求通解为
$$X=(1,-2,1,0,0)^Tx_3+(1,-2,0,1,0)^Tx_4+(5,-6,0,0,1)^Tx_5+(-16,23,0,0,0)^T$$
$$=k_1(1,-2,1,0,0)^T+k_2(1,-2,0,1,0)^T+k_3(5,-6,0,0,1)^T+(-16,23,0,0,0)^T,$$
$k_1,k_2,k_3$ 为任意常数。
(3) $\tilde A=\begin{pmatrix}12&14&-15&23&27&5\\16&18&-22&29&37&8\\18&20&-21&32&41&9\\10&12&-16&20&23&4\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&0&0&-1&53/18&20/9\\0&1&0&5/2&-5/6&-5/3\\0&0&1&0&-2/9&-1/9\\0&0&0&0&0&0\end{pmatrix}$。
同解方程组为 $x_1-x_4+\frac{53}{18}x_5=\frac{20}9,x_2+\frac52x_4-\frac56x_5=-\frac53,x_3-\frac29x_5=-\frac19$。



$r(A)=3,n-r(A)=5-3=2$，有两个自由未知量，取为 $x_4,x_5$，令 $k_1=x_4,k_2=x_5$，则原方程通解为
$$X=k_1(1,-5/2,0,1,0)^T+k_2(-53/18,5/6,2/9,0,1)^T+(20/9,-5/3,-1/9,0,0)^T,$$
$k_1,k_2$ 为任意常数。
(4) $\tilde A=\begin{pmatrix}2&5&1&3&2\\4&6&3&5&4\\4&14&1&7&4\\2&-3&3&6&7\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&0&9/8&0&1/8\\0&1&-1/4&0&-1/4\\0&0&0&1&1\\0&0&0&0&0\end{pmatrix}$。
同解方程组为 $x_1+\frac98x_3=\frac18,x_2-\frac14x_3=-\frac14,x_4=1$。$r(A)=3,n-r(A)=4-3=1$，有一个自由未知量，取为 $x_3$，令 $x_3=k$，则原方程通解为 $X=(-9/8,1/4,1,0)^Tk+(1/8,-1/4,0,1)^T$，k 为任意常数。
22. 解：增广矩阵 $\tilde A=\begin{pmatrix}1&1&-2&3&0\\2&1&-6&4&-1\\3&2&p&7&-1\\1&-1&-6&-1&t\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&0&-4&1&-1\\0&1&2&2&1\\0&0&p+8&0&0\\0&0&0&0&t+2\end{pmatrix}$。
当 $t\ne-2$ 时，方程组无解；当 $t=-2$ 时，方程组有解。



若 $p\ne-8$，$\tilde A\to\begin{pmatrix}1&0&0&1&-1\\0&1&0&2&1\\0&0&1&0&0\\0&0&0&0&0\end{pmatrix}$，$r(A)=3,n-r(A)=4-3=1$。
令 $x_4$ 为自由未知量，则同解方程组为 $x_1+x_4=-1,x_2+2x_4=1,x_3=0$。令 $x_4=k$，则通解为 $(x_1,x_2,x_3,x_4)=k(-1,-2,0,1)+(-1,1,0,0)$。
若 $p=-8$，$\tilde A\to\begin{pmatrix}1&0&-4&1&-1\\0&1&2&2&1\\0&0&0&0&0\\0&0&0&0&0\end{pmatrix}$，同解方程组为 $x_1-4x_3+x_4=-1,x_2+2x_3+2x_4=1$。$r(A)=2,n-r(A)=4-2=2$，有两个自由未知量，取为 $x_3,x_4$，并令 $x_3=k_1,x_4=k_2$，则通解为 $(x_1,x_2,x_3,x_4)=k_1(-4,-2,1,0)+k_2(-1,-2,0,1)+(-1,1,0,0)$（原文如此），$k_1,k_2$ 为任意常数。
23. 解：$\beta_1,\beta_2,\ldots,\beta_s$ 也为 $AX=0$ 的解，只要它们线性无关，就是基础解系。由于
$$(\beta_1,\beta_2,\ldots,\beta_s)^T=t_1(\alpha_1,\alpha_2,\ldots,\alpha_{s-1},\alpha_s)^T+t_2(\alpha_2,\alpha_3,\ldots,\alpha_s,\alpha_1)^T$$
$$=\begin{pmatrix}t_1&t_2&0&\cdots&0&0\\0&t_1&t_2&\cdots&0&0\\\vdots&\vdots&\vdots&&\vdots&\vdots\\0&0&0&\cdots&t_1&t_2\\t_2&0&0&\cdots&0&t_1\end{pmatrix}(\alpha_1,\alpha_2,\ldots,\alpha_s)^T=T(\alpha_1,\ldots,\alpha_s)^T.$$
只要 T 可逆，有 $\beta_1,\ldots,\beta_s$ 线性无关。
$$\det T=\begin{vmatrix}t_1&t_2&0&\cdots&0&0\\0&t_1&t_2&\cdots&0&0\\\vdots&\vdots&\vdots&&\vdots&\vdots\\0&0&\cdots&&t_1&t_2\\t_2&0&\cdots&&0&t_1\end{vmatrix}=t_1\begin{vmatrix}t_1&t_2&\cdots&0&0\\0&t_1&\cdots&0&0\\\vdots&\vdots&&\vdots&\vdots\\0&0&\cdots&t_1&t_2\\0&0&\cdots&0&t_1\end{vmatrix}+t_2(-1)^{s+1}\begin{vmatrix}t_2&0&\cdots&0&0\\t_1&t_2&\cdots&0&0\\\vdots&\vdots&&\vdots&\vdots\\0&0&\cdots&t_1&t_2\end{vmatrix}.$$



$$=t_1^s+(-1)^{s+1}t_2^s.$$
当 $t_1^s+(-1)^{s+1}t_2^s\ne0$ 时，$\det T\ne0$，则 T 可逆，$\beta_1,\ldots,\beta_s$ 为 $AX=0$ 的一个基础解系，即当 s 为偶数时 $t_1\ne\pm t_2$，当 s 为奇数时 $t_1\ne-t_2$，有 $\beta_1,\ldots,\beta_s$ 为基础解系。
24. 证明：充分性：$|A|\ne0$，则 A 可逆，于是对任何 b，$X=EX=(A^{-1}A)X=A^{-1}(AX)=A^{-1}b$ 为 $AX=b$ 的解。
必要性：分别取 b 为 $\varepsilon_1^T,\varepsilon_2^T,\ldots,\varepsilon_n^T$，则存在 $X_1,X_2,\ldots,X_n$ 使 $AX_1=\varepsilon_1^T,AX_2=\varepsilon_2^T,\ldots,AX_n=\varepsilon_n^T$，$\Rightarrow A(X_1,X_2,\ldots,X_n)=(\varepsilon_1^T,\varepsilon_2^T,\ldots,\varepsilon_n^T)=E_n$。记 $X=(X_1,X_2,\ldots,X_n)$，则 $AX=E_n$，于是 A 可逆 $\Rightarrow |A|\ne0$。
25. 解：(1) $\tilde A=\begin{pmatrix}\lambda&1&1&1\\1&\lambda&1&1\\1&1&\lambda&1\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&1&\lambda&1\\0&\lambda-1&1-\lambda&0\\0&0&(1-\lambda)(\lambda+2)&1-\lambda\end{pmatrix}$。
当 $\lambda=1$ 时，$\tilde A\to\begin{pmatrix}1&1&1&1\\0&0&0&0\\0&0&0&0\end{pmatrix}$，$r(A)=r(\tilde A)=1<3$，方程组有无穷多解。同解方程组为 $x_1+x_2+x_3=1$，通解 $(x_1,x_2,x_3)=(-1,1,0)k_1+(-1,0,1)k_2+(1,0,0)$，$k_1,k_2$ 为任意常数。
当 $\lambda=-2$ 时，$\tilde A\to\begin{pmatrix}1&1&-2&1\\0&-3&3&0\\0&0&0&3\end{pmatrix}$，$r(A)=2<3=r(\tilde A)$，方程组无解。
当 $\lambda\ne1,\lambda\ne-2$ 时，$r(A)=r(\tilde A)=3$，方程组有唯一解。$\tilde A\to\begin{pmatrix}1&1&\lambda&1\\0&1&-1&0\\0&0&\lambda+2&1\end{pmatrix}\to\begin{pmatrix}1&0&0&1/(\lambda+2)\\0&1&0&1/(\lambda+2)\\0&0&1&1/(\lambda+2)\end{pmatrix}$，方程组解为 $x_1=x_2=x_3=1/(\lambda+2)$。



(2) $\tilde A=\begin{pmatrix}1+\lambda&1&1&1\\1&1+\lambda&1&\lambda\\1&1&1+\lambda&\lambda^2\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&1&1+\lambda&\lambda^2\\0&\lambda&-\lambda&\lambda(1-\lambda)\\0&0&-\lambda(\lambda+3)&1+\lambda-2\lambda^2-\lambda^3\end{pmatrix}$。
当 $\lambda=0$ 时，$\tilde A\to\begin{pmatrix}1&1&1&0\\0&0&0&1\\0&0&0&0\end{pmatrix}$，方程组无解。
当 $\lambda=-3$ 时，$\tilde A\to\begin{pmatrix}1&1&-2&9\\0&-3&3&-12\\0&0&0&7\end{pmatrix}\to\begin{pmatrix}1&0&-1&5\\0&1&-1&4\\0&0&0&1\end{pmatrix}$，方程组无解。
当 $\lambda\ne0$ 且 $\lambda\ne-3$ 时，$r(A)=r(\tilde A)=3$，方程组有唯一解。
$$\tilde A\to\begin{pmatrix}1&0&0&\frac{2-\lambda^2}{\lambda^2+3\lambda}\\0&1&0&\frac{2\lambda-1}{\lambda^2+3\lambda}\\0&0&1&\frac{\lambda^3+2\lambda^2-\lambda-1}{\lambda^2+3\lambda}\end{pmatrix}.$$
方程组的解为 $x_1=\frac{2-\lambda^2}{\lambda^2+3\lambda},x_2=\frac{2\lambda-1}{\lambda^2+3\lambda},x_3=\frac{\lambda^3+2\lambda^2-\lambda-1}{\lambda^2+3\lambda}$。
(3) $\tilde A=\begin{pmatrix}3-2\lambda&2-\lambda&1&\lambda\\2-\lambda&2-\lambda&1&1\\1&1&2-\lambda&1\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&1&2-\lambda&1\\0&\lambda-1&(5-2\lambda)(\lambda-1)&3(\lambda-1)\\0&0&(3-\lambda)(\lambda-1)&\lambda-1\end{pmatrix}$。
当 $\lambda=1$ 时，$\tilde A\to\begin{pmatrix}1&1&1&1\\0&0&0&0\\0&0&0&0\end{pmatrix}$，方程组有无穷多解，$(x_1,x_2,x_3)^T=k_1(-1,1,0)^T+k_2(-1,0,1)^T+(1,0,0)^T$，$k_1,k_2$ 为任意常数。
当 $\lambda=3$ 时，$\tilde A\to\begin{pmatrix}1&1&-1&1\\0&2&-2&6\\0&0&0&2\end{pmatrix}$，方程组无解。



当 $\lambda\ne1$ 且 $\lambda\ne3$ 时，
$$\tilde A\to\begin{pmatrix}1&1&2-\lambda&1\\0&1&5-2\lambda&3\\0&0&3-\lambda&1\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&0&0&-1\\0&1&0&\frac{4-\lambda}{3-\lambda}\\0&0&1&\frac1{3-\lambda}\end{pmatrix},$$
方程组有唯一解：$x_1=-1,x_2=(4-\lambda)/(3-\lambda),x_3=1/(3-\lambda)$。
26. 证明：分别取 $X=\varepsilon_1^T,\varepsilon_2^T,\ldots,\varepsilon_n^T$，得 $A\varepsilon_1^T=0,A\varepsilon_2^T=0,\ldots,A\varepsilon_n^T=0\Rightarrow A(\varepsilon_1^T,\varepsilon_2^T,\ldots,\varepsilon_n^T)=0$，即 $AE_n=0\Rightarrow A=0$。
27. 证明：
$$\tilde A=\begin{pmatrix}1&-1&0&0&0&a_1\\0&1&-1&0&0&a_2\\0&0&1&-1&0&a_3\\0&0&0&1&-1&a_4\\-1&0&0&0&1&a_5\end{pmatrix}\to\begin{pmatrix}1&-1&0&0&0&a_1\\0&1&-1&0&0&a_2\\0&0&1&-1&0&a_3\\0&0&0&1&-1&a_4\\0&0&0&0&0&\sum_{i=1}^5a_i\end{pmatrix}$$
（将第1、2、3、4行加到第5行）。于是方程组有解的充要条件为 $\sum_{i=1}^5 a_i=0$。
有解时，
$$\tilde A\to\begin{pmatrix}1&-1&0&0&0&a_1\\0&1&-1&0&0&a_2\\0&0&1&-1&0&a_3\\0&0&0&1&-1&a_4\\0&0&0&0&0&0\end{pmatrix}\xrightarrow{r_3+r_4,r_2+r_3,r_1+r_2}\begin{pmatrix}1&0&0&0&-1&a_1+a_2+a_3+a_4\\0&1&0&0&-1&a_2+a_3+a_4\\0&0&1&0&-1&a_3+a_4\\0&0&0&1&-1&a_4\\0&0&0&0&0&0\end{pmatrix}.$$
取 $x_5=k$ 为自由变量，则通解为 $(x_1,x_2,x_3,x_4,x_5)=k(1,1,1,1,1)+(a_1+a_2+a_3+a_4,a_2+a_3+a_4,a_3+a_4,a_4,0)$，k 为任意常数。



28. 证明：$k_1\eta_1+k_2\eta_2+\cdots+k_t\eta_t$ 为 $AX=b$ 的一个解
$$\iff A(k_1\eta_1+k_2\eta_2+\cdots+k_t\eta_t)=b\iff k_1A\eta_1+k_2A\eta_2+\cdots+k_tA\eta_t=b\iff(k_1+k_2+\cdots+k_t)b=b\iff k_1+k_2+\cdots+k_t=1.$$


