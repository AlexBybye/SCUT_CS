---
source_id: linear-algebra-027
course_id: linear_algebra
title: "习题"
original_file: "学科资料/线性代数/平时书后习题解答/习题5.docx"
document_role: note
year: 
locator_type: none
---

# 习题



# 习题5
1. 解：(1) 特征多项式 $|\lambda E-A|=\begin{vmatrix}\lambda-2&0&0\\-1&\lambda-2&1\\-1&0&\lambda-1\end{vmatrix}=(\lambda-2)^2(\lambda-1)$，特征值为 $\lambda_1=1,\lambda_2=2$（二重）。
对 $\lambda_1=1$：$\lambda_1E-A=E-A=\begin{pmatrix}-1&0&0\\-1&-1&1\\-1&0&0\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}0&1&-1\\1&0&0\\0&0&0\end{pmatrix}$。同解方程组 $x_1=0,x_2-x_3=0$，它的一个基础解系为 $(0,1,1)^T$。
对 $\lambda_2=2$：$\lambda_2E-A=2E-A=\begin{pmatrix}0&0&0\\-1&0&1\\-1&0&1\end{pmatrix}\to\begin{pmatrix}1&0&-1\\0&0&0\\0&0&0\end{pmatrix}$。同解方程组为 $x_1-x_3=0$，取基础解系 $(1,0,1)^T,(0,1,0)^T$。属于特征值1的全部特征向量为 $k_1(0,1,1)^T$（$k_1\ne0$）；属于2的全部特征向量为 $k_2(1,0,1)^T+k_3(0,1,0)^T$，$k_2,k_3$不全为0。
(2) 特征多项式 $|\lambda E-A|=\begin{vmatrix}\lambda-3&-2&1\\2&\lambda+2&-2\\-3&-6&\lambda+1\end{vmatrix}=(\lambda+4)(\lambda-2)^2$，特征值 $\lambda_1=-4,\lambda_2=2$（二重）。
对 $\lambda_1=-4$：$-4E-A=\begin{pmatrix}-7&-2&1\\2&-2&-2\\-3&-6&-3\end{pmatrix}\to\begin{pmatrix}1&0&-1/3\\0&1&2/3\\0&0&0\end{pmatrix}$。$x_1-\frac13x_3=0,x_2+\frac23x_3=0$，基础解系 $(1,-2,3)^T$。
对 $\lambda_2=2$：$2E-A=\begin{pmatrix}-1&-2&1\\2&4&-2\\-3&-6&3\end{pmatrix}\to\begin{pmatrix}1&2&-1\\0&0&0\\0&0&0\end{pmatrix}$。同解方程组 $x_1+2x_2-x_3=0$，基础解系 $(-2,1,0)^T,(1,0,1)^T$。对应 $\lambda_1=-4$ 的全部特征向量为 $k_1(1,-2,3)^T,k_1\ne0$；对应 $\lambda_2=2$ 的全部特征向量为 $k_2(-2,1,0)^T+k_3(1,0,1)^T$，$k_2,k_3$不全为0。



(3) $|\lambda E-A|=\begin{vmatrix}\lambda+12&-37&-11\\5&\lambda-15&-4\\-3&8&\lambda+1\end{vmatrix}=\lambda(\lambda-1)^2$，特征值为 $\lambda_1=0,\lambda_2=1$（二重）。对 $\lambda_1=0$，$-A=\begin{pmatrix}12&-37&-11\\5&-15&-4\\-3&8&1\end{pmatrix}\to\begin{pmatrix}1&0&17/5\\0&1&7/5\\0&0&0\end{pmatrix}$，同解方程组 $x_1+\frac{17}5x_3=0,x_2+\frac75x_3=0$，基础解系 $(-17,-7,5)^T$。对 $\lambda_2=1$，$E-A=\begin{pmatrix}13&-37&-11\\5&-14&-4\\-3&8&2\end{pmatrix}\to\begin{pmatrix}1&0&2\\0&1&1\\0&0&0\end{pmatrix}$，$(E-A)X=0$ 的一个基础解系为 $(2,1,-1)^T$。属于0的全部特征向量为 $k_1(-17,-7,5)^T$（$k_1\ne0$），属于1的为 $k_2(2,1,-1)^T$（$k_2\ne0$）。
(4) $|\lambda E-A|=\begin{vmatrix}\lambda&0&0&-1\\0&\lambda&-1&0\\0&-1&\lambda&0\\-1&0&0&\lambda\end{vmatrix}=(\lambda-1)^2(\lambda+1)^2$，特征值 $\lambda_1=1$、$\lambda_2=-1$，均二重。对 $\lambda_1=1$，$E-A=\begin{pmatrix}1&0&0&-1\\0&1&-1&0\\0&-1&1&0\\-1&0&0&1\end{pmatrix}\to\begin{pmatrix}1&0&0&-1\\0&1&-1&0\\0&0&0&0\\0&0&0&0\end{pmatrix}$，$(E-A)X=0$ 有基础解系 $(0,1,1,0)^T,(1,0,0,1)^T$。对 $\lambda_2=-1$，$-E-A=\begin{pmatrix}-1&0&0&-1\\0&-1&-1&0\\0&-1&-1&0\\-1&0&0&-1\end{pmatrix}\to\begin{pmatrix}1&0&0&1\\0&1&1&0\\0&0&0&0\\0&0&0&0\end{pmatrix}$，基础解系 $(0,-1,1,0)^T,(-1,0,0,1)^T$。属于1的全部特征向量为 $k_1(0,1,1,0)^T+k_2(1,0,0,1)^T$；属于−1的为 $k_3(0,-1,1,0)^T+k_4(-1,0,0,1)^T$，各组系数不全为0。



2. 解：
(1) $|\lambda E-A|=\begin{vmatrix}\lambda&-1&-1&\cdots&-1\\-1&\lambda&-1&\cdots&-1\\-1&-1&\lambda&\cdots&-1\\\vdots&\vdots&\vdots&\ddots&\vdots\\-1&-1&-1&\cdots&\lambda\end{vmatrix}=[\lambda-(n-1)]\begin{vmatrix}1&1&1&\cdots&1\\0&\lambda+1&0&\cdots&0\\0&0&\lambda+1&\cdots&0\\\vdots&\vdots&\vdots&\ddots&\vdots\\0&0&0&\cdots&\lambda+1\end{vmatrix}=[\lambda-(n-1)](\lambda+1)^{n-1}$。特征值 $\lambda_1=n-1,\lambda_2=-1$（$n-1$重）。
对 $\lambda_1=n-1$，$\lambda_1E-A$ 为对角 $n-1$、其余−1的矩阵，行变换为 $\begin{pmatrix}I_{n-1}&-\mathbf1\\0&0\end{pmatrix}$。同解方程组 $x_i-x_n=0$（$i=1,\ldots,n-1$），得 $(\lambda_1E-A)X=0$ 的基础解系 $(1,\ldots,1)^T$。
对 $\lambda_2=-1$，$\lambda_2E-A$ 全部为−1，行变换为第一行全1、其余全0。$(\lambda_2E-A)X=0$ 的基础解系 $(1,-1,0,\ldots,0)^T,(1,0,-1,\ldots,0)^T,\ldots,(1,0,\ldots,0,-1)^T$。属于特征值 $n-1$ 的特征向量为 $k_1(1,\ldots,1)^T$（$k_1\ne0$）；属于−1的为上述后 $n-1$ 个向量以 $k_2,k_3,\ldots,k_n$ 为系数的线性组合，系数不全0。
(2) $|\lambda E-A|$ 为对角 $\lambda-1$、其余−1的行列式，变换为 $(\lambda-n)\begin{vmatrix}1&1&\cdots&1\\0&\lambda&\cdots&0\\\vdots&\vdots&\ddots&\vdots\\0&0&\cdots&\lambda\end{vmatrix}=(\lambda-n)\lambda^{n-1}$。特征值 $\lambda_1=n,\lambda_2=0$（$n-1$重）。对 $\lambda_1=n$，$\lambda_1E-A$ 对角为 $n-1$、其余−1，化为 $\begin{pmatrix}I_{n-1}&-\mathbf1\\0&0\end{pmatrix}$；$(\lambda_1E-A)X=0$ 的基础解系 $(1,\ldots,1)^T$。



对 $\lambda_2=0$，$\lambda_2E-A=-A$，行变换为第一行全1、其余全0。$-AX=0$ 有基础解系 $(1,-1,0,\ldots,0)^T,(1,0,-1,\ldots,0)^T,\ldots,(1,0,\ldots,0,-1)^T$。属于特征值 $n$ 的全部特征向量为 $k_1(1,\ldots,1)^T,k_1\ne0$；属于0的全部特征向量为 $k_2(1,-1,0,\ldots,0)^T+k_3(1,0,-1,\ldots,0)^T+\cdots+k_n(1,0,\ldots,-1)^T$，$k_2,k_3,\ldots,k_n$ 不全为0。
3. 证明：$A\alpha=\lambda\alpha$，由于 $A^*A=|A|E$，所以 $A^*A\alpha=\lambda A^*\alpha$ 且 $A^*A\alpha=|A|\alpha\Rightarrow\lambda A^*\alpha=|A|\alpha\Rightarrow A^*\alpha=\frac{|A|}{\lambda}\alpha$（设 $A$ 可逆，$\lambda\ne0$）。于是 $|A|/\lambda$ 为特征值，$\alpha$ 为属于此特征值的一个特征向量。
4. 解：先求 $A$ 的特征值和特征向量。$|\lambda E-A|=\begin{vmatrix}\lambda-1&-4&-2\\0&\lambda+3&-4\\0&-4&\lambda-3\end{vmatrix}=(\lambda-1)(\lambda-5)(\lambda+5)$。属于 $\lambda_1=1$ 的特征向量为 $\eta_1=(1,0,0)^T$；属于 $\lambda_2=5$ 的为 $\eta_2=(2,1,2)^T$；属于 $\lambda_3=-5$ 的为 $\eta_3=(1,-2,1)^T$。取 $P=(\eta_1,\eta_2,\eta_3)=\begin{pmatrix}1&2&1\\0&1&-2\\0&2&1\end{pmatrix}$，则 $P^{-1}AP=\operatorname{diag}(1,5,-5)$；$A=P\operatorname{diag}(1,5,-5)P^{-1}$，可求出 $P^{-1}=\begin{pmatrix}1&0&-1\\0&1/5&2/5\\0&-2/5&1/5\end{pmatrix}$。$A^k=P\operatorname{diag}(1,5,-5)P^{-1}\cdot\ldots\cdot P\operatorname{diag}(1,5,-5)P^{-1}$（$k$个），$=P\operatorname{diag}(1,5,-5)^kP^{-1}$。



上式续：$=\begin{pmatrix}1&2&1\\0&1&-2\\0&2&1\end{pmatrix}\operatorname{diag}(1,5^k,(-5)^k)\begin{pmatrix}1&0&-1\\0&1/5&2/5\\0&-2/5&1/5\end{pmatrix}$。结果矩阵各项：第一行 $1,2\cdot5^{k-1}(1+(-1)^{k+1}),5^{k-1}(4+(-1)^k)-1$；第二行 $0,5^k[1+4(-1)^k],2\cdot5^{k-1}(1+(-1)^{k+1})$；第三行 $0,2\cdot5^{k-1}[1+(-1)^{k-1}],5^{k-1}(4+(-1)^k)$（按原手稿）。
5. 证明：由条件知 $A\alpha_1=\lambda_1\alpha_1,A\alpha_2=\lambda_2\alpha_2$，则 $A(\alpha_1+\alpha_2)=\lambda_1\alpha_1+\lambda_2\alpha_2$。若 $\alpha_1+\alpha_2$ 为 $A$ 的特征向量，则存在 $k$ 使 $A(\alpha_1+\alpha_2)=k(\alpha_1+\alpha_2)$。于是 $k(\alpha_1+\alpha_2)=\lambda_1\alpha_1+\lambda_2\alpha_2$，$\Rightarrow(k-\lambda_1)\alpha_1+(k-\lambda_2)\alpha_2=0$。由于不同特征值 $\lambda_1,\lambda_2$ 对应的特征向量 $\alpha_1,\alpha_2$ 线性无关，得 $k-\lambda_1=k-\lambda_2=0\Rightarrow\lambda_1=\lambda_2=k$，矛盾。故 $\alpha_1+\alpha_2$ 不是 $A$ 的特征向量。
6. 解：设 $D=A+2E$，则 $D=C^{-1}B^*C+2E=C^{-1}(|B|B^{-1}+2E)C$。由 $(B\ E)=\begin{pmatrix}3&2&2&1&0&0\\2&3&2&0&1&0\\2&2&3&0&0&1\end{pmatrix}\xrightarrow{行变换}\begin{pmatrix}1&0&0&5/7&-2/7&-2/7\\0&1&0&-2/7&5/7&-2/7\\0&0&1&-2/7&-2/7&5/7\end{pmatrix}$，得 $B^{-1}=\frac17\begin{pmatrix}5&-2&-2\\-2&5&-2\\-2&-2&5\end{pmatrix}$，而 $|B|=\begin{vmatrix}3&2&2\\2&3&2\\2&2&3\end{vmatrix}=5$（原稿值）。由 $(C\ E)=\begin{pmatrix}0&1&0&1&0&0\\1&0&1&0&1&0\\0&0&1&0&0&1\end{pmatrix}\to\begin{pmatrix}1&0&0&0&1&-1\\0&1&0&1&0&0\\0&0&1&0&0&1\end{pmatrix}$，得 $C^{-1}=\begin{pmatrix}0&1&-1\\1&0&0\\0&0&1\end{pmatrix}$。于是 $D=C^{-1}(|B|B^{-1}+2E)C=\begin{pmatrix}0&1&-1\\1&0&0\\0&0&1\end{pmatrix}[\frac57\begin{pmatrix}5&-2&-2\\-2&5&-2\\-2&-2&5\end{pmatrix}+2E]\begin{pmatrix}0&1&0\\1&0&1\\0&0&1\end{pmatrix}=\begin{pmatrix}7&0&0\\-10/7&39/7&-20/7\\-10/7&-10/7&29/7\end{pmatrix}$。
$|\lambda E-D|=\begin{vmatrix}\lambda-7&0&0\\10/7&\lambda-39/7&20/7\\10/7&10/7&\lambda-29/7\end{vmatrix}=(\lambda-7)^2(\lambda-19/7)$。



特征值 $\lambda_1=19/7,\lambda_2=7$（二重）。对 $\lambda_1=19/7$，$\lambda_1E-D=\begin{pmatrix}19/7-7&0&0\\10/7&19/7-39/7&20/7\\10/7&10/7&19/7-29/7\end{pmatrix}\to\begin{pmatrix}1&0&0\\0&1&-1\\0&0&0\end{pmatrix}$，基础解系 $(0,1,-1)^T$。对 $\lambda_2=7$，$\lambda_2E-D=\begin{pmatrix}0&0&0\\10/7&7-39/7&20/7\\10/7&10/7&7-29/7\end{pmatrix}\to\begin{pmatrix}1&1&2\\0&0&0\\0&0&0\end{pmatrix}$，基础解系 $(1,-1,0)^T,(2,0,-1)^T$。故 $A+2E$ 的特征值为 $19/7,7$，属于 $19/7$ 的所有特征向量为 $k_1(0,1,-1)^T,k_1\ne0$，属于7的为 $k_2(1,-1,0)^T+k_3(2,0,-1)^T$，$k_2,k_3$ 不全为0。（原稿首个约化矩阵与所写向量有符号不一致，保留原文。）
7. 证明：由 $AB=(B^{-1}B)AB=B^{-1}(BA)B$ 知 $AB\sim BA$。
8. 对任意可逆矩阵 $P$，有 $P^{-1}AP=A\Rightarrow PA=AP$，由习题2第6题知 $A=kE$，$k$ 为常数。
9. 解：(1) $|\lambda E-A|=\begin{vmatrix}\lambda-1&1&-1\\-1&\lambda-3&1\\-1&-1&\lambda-1\end{vmatrix}=(\lambda-1)(\lambda-2)^2=0\Rightarrow\lambda_1=1,\lambda_2=2$（二重）。属于1的特征向量 $(-1,1,1)^T$，属于2的线性无关的特征向量 $(-1,1,0)^T,(1,0,1)^T$。于是 $A$ 有3个线性无关特征向量，可对角化。取 $P=\begin{pmatrix}-1&-1&1\\1&1&0\\1&0&1\end{pmatrix}$，$P^{-1}AP=\operatorname{diag}(1,2,2)$。
(2) $|\lambda E-A|=\begin{vmatrix}\lambda&0&-1\\0&\lambda-1&0\\-1&0&\lambda\end{vmatrix}=(\lambda+1)(\lambda-1)^2$，特征值 $\lambda_1=-1,\lambda_2=1$（二重）。



对于 $\lambda_1=-1$ 的特征向量为 $(1,0,-1)^T$，属于 $\lambda_2=1$ 的线性无关特征向量为 $(0,1,0)^T,(1,0,1)^T$，所以 $A$ 有3个线性无关的特征向量，可对角化。取 $T=\begin{pmatrix}1&0&1\\0&1&0\\-1&0&1\end{pmatrix}$，则 $T^{-1}AT=\operatorname{diag}(-1,1,1)$。
(3) $|\lambda E-A|=\begin{vmatrix}\lambda-2&-5&1\\1&\lambda+3&0\\-2&-3&\lambda+2\end{vmatrix}=(\lambda+1)^3=0\Rightarrow\lambda=-1$（三重）。属于−1的线性无关特征向量只有一个 $(2,-1,1)^T$，因此 $A$ 不能对角化。
(4) $|\lambda E-A|=\begin{vmatrix}\lambda-3&2&4\\-7&\lambda+5&10\\3&-2&\lambda-3\end{vmatrix}=(\lambda-1)(\lambda^2+1)$，特征值为 $\lambda_1=1,\lambda_{2,3}=\pm i$。对 $\lambda_1=1$ 的一个特征向量 $(2,4,-1)^T$，属于 $\lambda_2=i$ 的 $(1+i,3i+2,-i)^T$，属于 $\lambda_3=-i$ 的 $(1-i,2-3i,i)^T$。$A$ 有3个线性无关特征向量，故可对角化。取 $T=\begin{pmatrix}2&1+i&1-i\\4&3i+2&2-3i\\-1&-i&i\end{pmatrix}$，则 $T^{-1}AT=\operatorname{diag}(1,i,-i)$。
10. 解：$A$ 与 $B$ 相似，则它们的特征多项式相同，即 $|\lambda E-A|=|\lambda E-B|$。由于 $|\lambda E-A|=\begin{vmatrix}\lambda-1&2&0\\-2&\lambda-a&0\\-7&-9&\lambda-2\end{vmatrix}=(\lambda-2)[\lambda^2-(a+1)\lambda+a+4]$、$|\lambda E-B|=(\lambda-2)(\lambda-b)(\lambda-3)$，于是 $\lambda^2-(a+1)\lambda+a+4=(\lambda-b)(\lambda-3)=\lambda^2-(b+3)\lambda+3b$，即 $a+1=b+3,a+4=3b\Rightarrow a=5,b=3$。



11. 解：$|\lambda E-A|=|E-A|=0\Rightarrow\begin{vmatrix}-1&-1&-1\\-1&-1&-t\\-1&-t&-t\end{vmatrix}=-(t-1)^2\Rightarrow t=1$，此时 $A=\begin{pmatrix}2&1&1\\1&2&1\\1&1&2\end{pmatrix}$。$|\lambda E-A|=\begin{vmatrix}\lambda-2&-1&-1\\-1&\lambda-2&-1\\-1&-1&\lambda-2\end{vmatrix}=(\lambda-4)(\lambda-1)^2$，特征值 $\lambda_1=4,\lambda_2=1$（二重）。对 $\lambda_1=4$，$(4E-A)X=0$ 的基础解系 $(1,1,1)^T$；对 $\lambda_2=1$，$(E-A)X=0$ 基础解系 $(1,-1,0)^T,(1,0,-1)^T$。存在可逆阵 $T=\begin{pmatrix}1&1&1\\1&-1&0\\1&0&-1\end{pmatrix}$，使 $T^{-1}AT=\operatorname{diag}(4,1,1)$。
12. 证明（反证法）：若 $A$ 可对角化，即存在可逆矩阵 $T$，使 $T^{-1}AT=\operatorname{diag}(\lambda_1,\lambda_2,\lambda_3)$。由于 $A$ 不为0，可知 $\lambda_1,\lambda_2,\lambda_3$ 不全为0。又 $(T^{-1}AT)^3=T^{-1}A^3T=\operatorname{diag}(\lambda_1^3,\lambda_2^3,\lambda_3^3)=0$，故 $\lambda_1=\lambda_2=\lambda_3=0$，矛盾，故 $A$ 不可对角化。
13. 解：$A,B$ 皆有相同特征值4、2（二重）。$A$ 属于特征值2只有一个线性无关特征向量 $(1,0,0)^T$，$B$ 属于特征值2有两个线性无关特征向量 $(1,0,0)^T,(0,3,-1)^T$，故 $A$ 不能对角化，$B$ 可对角化。
14. 解：(1) $|\lambda E-A|=\begin{vmatrix}\lambda-6&-2&-4\\-2&\lambda-3&-2\\-4&-2&\lambda-6\end{vmatrix}=(\lambda-11)(\lambda-2)^2$，$\lambda_1=11,\lambda_2=2$（二重）。对 $\lambda_1=11$，$11E-A=\begin{pmatrix}5&-2&-4\\-2&8&-2\\-4&-2&5\end{pmatrix}\to\begin{pmatrix}1&0&-1\\0&2&-1\\0&0&0\end{pmatrix}$，$(11E-A)X=0$ 有基础解系 $\alpha_1=(2,1,2)^T$。



对 $\lambda_2=2$，$2E-A=\begin{pmatrix}-4&-2&-4\\-2&-1&-2\\-4&-2&-4\end{pmatrix}\to\begin{pmatrix}2&1&2\\0&0&0\\0&0&0\end{pmatrix}$，$(2E-A)X=0$ 有基础解系 $\alpha_2=(1,0,-1)^T,\alpha_3=(1,-2,0)^T$。对 $\alpha_2,\alpha_3$ 正交化，令 $\beta_2=\alpha_2$，$\beta_3=\alpha_3-\frac{(\alpha_3,\alpha_2)}{(\alpha_2,\alpha_2)}\beta_2=(1,-2,0)^T-\frac12(1,0,-1)^T=(1/2,-2,1/2)^T$。单位化，取 $\eta_1=(2/3,1/3,2/3)^T,\eta_2=(1/\sqrt2,0,-1/\sqrt2)^T,\eta_3=(\sqrt2/6,-2\sqrt2/3,\sqrt2/6)^T$。令 $T=(\eta_1,\eta_2,\eta_3)$，则 $T$ 为正交矩阵，且 $T^{-1}AT=\operatorname{diag}(11,2,2)$。
(2) $|\lambda E-A|=\begin{vmatrix}\lambda-2&-2&2\\-2&\lambda-5&4\\2&4&\lambda-5\end{vmatrix}=(\lambda-10)(\lambda-1)^2$，特征值 $\lambda_1=10,\lambda_2=1$（二重）。对 $\lambda_1=10$，$10E-A\to\begin{pmatrix}2&0&1\\0&1&1\\0&0&0\end{pmatrix}$，$A$ 有特征向量 $(1,2,-2)^T$。对 $\lambda_2=1$，$E-A\to\begin{pmatrix}1&2&-2\\0&0&0\\0&0&0\end{pmatrix}$，$A$ 有两个线性无关特征向量 $\alpha_1=(0,1,1)^T,\alpha_2=(2,0,1)^T$。正交化，$\beta_1=\alpha_1,\beta_2=\alpha_2-\frac{(\alpha_2,\beta_1)}{(\beta_1,\beta_1)}\beta_1=(2,0,1)^T-\frac12(0,1,1)^T=(2,-1/2,1/2)^T$。再单位化后取 $T=\begin{pmatrix}1/3&0&2\sqrt2/3\\2/3&1/\sqrt2&-\sqrt2/6\\-2/3&1/\sqrt2&\sqrt2/6\end{pmatrix}$，则 $T$ 为正交矩阵，$T^{-1}AT=\operatorname{diag}(10,1,1)$。
(3) $|\lambda E-A|=\begin{vmatrix}\lambda-4&1&1&-1\\1&\lambda-4&-1&1\\1&-1&\lambda-4&1\\-1&1&1&\lambda-4\end{vmatrix}=(\lambda-7)(\lambda-3)^3$，特征值 $\lambda_1=7,\lambda_2=3$（三重）。对 $\lambda_1=7$，$7E-A\to\begin{pmatrix}1&0&0&-1\\0&1&0&1\\0&0&1&1\\0&0&0&0\end{pmatrix}$，$A$ 有特征向量 $(1,-1,-1,1)^T\triangleq\alpha_0$。



对 $\lambda_2=3$，$3E-A\to\begin{pmatrix}1&-1&-1&1\\0&0&0&0\\0&0&0&0\\0&0&0&0\end{pmatrix}$，$A$ 有3个线性无关特征向量 $\alpha_1=(1,1,0,0)^T,\alpha_2=(1,0,1,0)^T,\alpha_3=(1,0,0,-1)^T$，将它们正交化。取 $\beta_1=\alpha_1$，$\beta_2=\alpha_2-\frac{(\alpha_2,\beta_1)}{(\beta_1,\beta_1)}\beta_1=(1,0,1,0)^T-\frac12(1,1,0,0)^T=(1/2,-1/2,1,0)^T$；$\beta_3=\alpha_3-\frac{(\alpha_3,\beta_2)}{(\beta_2,\beta_2)}\beta_2-\frac{(\alpha_3,\beta_1)}{(\beta_1,\beta_1)}\beta_1=(1,0,0,-1)^T-\frac{1/2}{3/2}(1/2,-1/2,1,0)^T-\frac12(1,1,0,0)^T=(1/3,-1/3,-1/3,-1)^T$。将向量单位化，得正交矩阵 $T=\begin{pmatrix}1/2&1/\sqrt2&1/\sqrt6&\sqrt3/6\\-1/2&1/\sqrt2&-1/\sqrt6&-\sqrt3/6\\-1/2&0&2/\sqrt6&-\sqrt3/6\\1/2&0&0&-\sqrt3/2\end{pmatrix}$，且 $T^{-1}AT=\operatorname{diag}(7,3,3,3)$。
(4) $|\lambda E-A|=\begin{vmatrix}\lambda-1&1&-3&2\\1&\lambda-1&2&-3\\-3&2&\lambda-1&1\\2&-3&1&\lambda-1\end{vmatrix}=(\lambda+3)(\lambda-7)(\lambda^2-1)$，$A$ 有特征值 $1,-1,-3,7$。
对特征值1，$E-A\to\begin{pmatrix}1&0&0&-1\\0&1&0&-1\\0&0&1&-1\\0&0&0&0\end{pmatrix}$，特征向量 $\alpha_1=(1,1,1,1)^T$；对−1，$-E-A\to\begin{pmatrix}1&0&0&1\\0&1&0&1\\0&0&1&-1\\0&0&0&0\end{pmatrix}$，特征向量 $\alpha_2=(1,1,-1,-1)^T$；对−3，$-3E-A\to\begin{pmatrix}1&0&0&-1\\0&1&0&1\\0&0&1&1\\0&0&0&0\end{pmatrix}$，特征向量 $\alpha_3=(1,-1,-1,1)^T$；对7，$7E-A\to\begin{pmatrix}1&0&0&1\\0&1&0&-1\\0&0&1&1\\0&0&0&0\end{pmatrix}$，特征向量 $\alpha_4=(1,-1,1,-1)^T$。由于 $\alpha_1,\alpha_2,\alpha_3,\alpha_4$ 已是正交向量组，再单位化后的向量作为正交矩阵的列向量。



续：为正交矩阵 $T$ 的列向量，即 $T=\frac12\begin{pmatrix}1&1&1&1\\1&1&-1&-1\\1&-1&-1&1\\1&-1&1&-1\end{pmatrix}$，有 $T^{-1}AT=\operatorname{diag}(1,-1,-3,7)$。
15. 证明：由于 $r(A)=r$，则存在正交矩阵 $T$ 使 $T^{-1}AT=\operatorname{diag}(\lambda_1,\lambda_2,\ldots,\lambda_r,0,\ldots,0)$，其中 $\lambda_1,\ldots,\lambda_r$ 为 $A$ 的非零特征值。由于 $A\alpha_i=\lambda_i\alpha_i,i=1,\ldots,r$（$\alpha_i$ 为对应特征向量），则 $\lambda_i\alpha_i=A\alpha_i=A^2\alpha_i=A(A\alpha_i)=\lambda_iA\alpha_i=\lambda_i^2\alpha_i\Rightarrow(\lambda_i-\lambda_i^2)\alpha_i=0$。由于 $\alpha_i\ne0$，所以 $\lambda_i-\lambda_i^2=0$；又 $\lambda_i\ne0$，于是 $\lambda_i=1,i=1,2,\ldots,r$。故 $T^{-1}AT=\operatorname{diag}(1,\ldots,1,0,\ldots,0)=\begin{pmatrix}E_r&0\\0&0\end{pmatrix}$。
16. 解：$AX=\alpha$ 的解不唯一，则 $|A|=0$，即 $|A|=\begin{vmatrix}1&1&a\\1&a&1\\a&1&1\end{vmatrix}=-(a-1)^2(a+2)=0\Rightarrow a=1$ 或 $a=-2$。当 $a=1$ 时，$\widetilde A\to\begin{pmatrix}1&1&1&1\\0&0&0&3\\0&0&0&0\end{pmatrix}$，方程组无解。故 $a=-2$。此时 $|\lambda E-A|=\begin{vmatrix}\lambda-1&-1&2\\-1&\lambda+2&-1\\2&-1&\lambda-1\end{vmatrix}=\lambda(\lambda+3)(\lambda-3)$，得 $A$ 的特征值为 $\lambda_1=0,\lambda_2=3,\lambda_3=-3$。对 $\lambda_1=0$，$-A\to\begin{pmatrix}1&0&-1\\0&1&-1\\0&0&0\end{pmatrix}$，特征向量 $(1,1,1)^T\triangleq\alpha_1$。对 $\lambda_2=3$，$3E-A\to\begin{pmatrix}1&0&1\\0&1&0\\0&0&0\end{pmatrix}$，特征向量 $(1,0,-1)^T\triangleq\alpha_2$。



对 $\lambda_3=-3$，$-3E-A\to\begin{pmatrix}1&0&-1\\0&1&2\\0&0&0\end{pmatrix}$，特征向量 $\alpha_3=(1,-2,1)^T$。$\alpha_1,\alpha_2,\alpha_3$ 已为正交向量组，再单位化，得到正交矩阵 $T=\begin{pmatrix}1/\sqrt3&1/\sqrt2&1/\sqrt6\\1/\sqrt3&0&-2/\sqrt6\\1/\sqrt3&-1/\sqrt2&1/\sqrt6\end{pmatrix}$，使 $T^{-1}AT=\operatorname{diag}(0,3,-3)$。
17. 证明：$A\alpha=\lambda\alpha\Rightarrow A^2\alpha=\lambda A\alpha=\lambda^2\alpha\Rightarrow(\lambda-\lambda^2)\alpha=0$。$\alpha\ne0\Rightarrow\lambda(\lambda-1)=0\Rightarrow\lambda=0$ 或1。
18. 证明：设 $A\alpha=\lambda\alpha$（$\alpha\ne0$），则 $A^k\alpha=\lambda^k\alpha=0$，于是 $\lambda^k=0\Rightarrow\lambda=0$。
19. 解：$A$ 的特征多项式 $|\lambda E-A|=\lambda^2-\operatorname{tr}(A)\lambda+|A|=\lambda^2-8\lambda+12$。由 $\lambda^2-8\lambda+12=(\lambda-2)(\lambda-6)=0$ 得 $\lambda_1=2,\lambda_2=6$ 为 $A$ 的特征值。
20. 证明：$A$ 为正交矩阵，则 $A^TA=E$。(1) 设 $A\alpha=\lambda\alpha$（$\alpha\ne0$），则 $\alpha^TA^TA\alpha=(A\alpha)^T(A\alpha)=\lambda\alpha^T\cdot\lambda\alpha=\lambda^2\alpha^T\alpha$，故 $\alpha^T\alpha=\alpha^TE\alpha=\alpha^TA^TA\alpha=\lambda^2\alpha^T\alpha\Rightarrow(\lambda^2-1)\alpha^T\alpha=0$。由于 $\alpha\ne0$，则 $\alpha^T\alpha\ne0$，于是 $\lambda^2=1\Rightarrow|\lambda|=1$。(2) 由 $|A^TA|=|E|\Rightarrow|A^T||A|=1\Rightarrow|A|^2=1\Rightarrow|A|=\pm1$。
21. 证明：(1) 题目有误。(2) 设 $\alpha\ne0$ 为 $A$ 对应于0的特征向量，即 $A\alpha=0\alpha=0$。于是 $(BA)\alpha=B(A\alpha)=B\cdot0=0=0\cdot\alpha$，所以 $\lambda=0$ 为 $BA$ 的特征值。



22. 证明：设 $A=(a_{ij})_{n\times n}$，则 $|\lambda E-A|=\begin{vmatrix}\lambda-a_{11}&-a_{12}&\cdots&-a_{1n}\\-a_{21}&\lambda-a_{22}&\cdots&-a_{2n}\\\vdots&\vdots&\ddots&\vdots\\-a_{n1}&-a_{n2}&\cdots&\lambda-a_{nn}\end{vmatrix}$（将第2到$n$行加到第1行）$=\begin{vmatrix}\lambda-\delta&\lambda-\delta&\cdots&\lambda-\delta\\-a_{21}&\lambda-a_{22}&\cdots&-a_{2n}\\\vdots&\vdots&\ddots&\vdots\\-a_{n1}&-a_{n2}&\cdots&\lambda-a_{nn}\end{vmatrix}=(\lambda-\delta)\begin{vmatrix}1&1&\cdots&1\\-a_{21}&\lambda-a_{22}&\cdots&-a_{2n}\\\vdots&\vdots&\ddots&\vdots\\-a_{n1}&-a_{n2}&\cdots&\lambda-a_{nn}\end{vmatrix}$。于是 $\delta$ 为 $A$ 的特征值。
23. 证明：由题意知，存在可逆矩阵 $P$，使 $P^{-1}AP=\operatorname{diag}(\lambda_1,\lambda_2,\ldots,\lambda_n)$，$P^{-1}BP=\operatorname{diag}(\mu_1,\mu_2,\ldots,\mu_n)$。于是 $P^{-1}(AB)P=(P^{-1}AP)(P^{-1}BP)=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)\operatorname{diag}(\mu_1,\ldots,\mu_n)=\operatorname{diag}(\lambda_1\mu_1,\lambda_2\mu_2,\ldots,\lambda_n\mu_n)=\operatorname{diag}(\mu_1,\ldots,\mu_n)\operatorname{diag}(\lambda_1,\ldots,\lambda_n)=(P^{-1}BP)(P^{-1}AP)=P^{-1}(BA)P\Rightarrow AB=BA$。
24. 证明：充分性：$A=aE$，取 $T=E$，则 $T^{-1}AT=E^{-1}AE=A=\operatorname{diag}(a,a,\ldots,a)$，$A$ 可对角化。必要性：$A$ 可以对角化，即存在可逆阵 $P$，使 $P^{-1}AP=\operatorname{diag}(\lambda_1,\lambda_2,\ldots,\lambda_n)$，$\lambda_1,\ldots,\lambda_n$ 为 $A$ 的 $n$ 个特征值，由已知条件 $\lambda_1=\lambda_2=\cdots=\lambda_n=a$，于是 $P^{-1}AP=\operatorname{diag}(a,a,\ldots,a)=aE\Rightarrow A=P(aE)P^{-1}=aE$。


