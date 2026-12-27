---
source_id: linear-algebra-028
course_id: linear_algebra
title: "习题"
original_file: "学科资料/线性代数/平时书后习题解答/习题6.docx"
document_role: note
year: 
locator_type: none
---

# 习题



# 习题6
1. 解：令 $X=(x_1,x_2,x_3)^T$ 或 $X=(x_1,x_2,x_3,x_4)^T$。
(1) $f(x_1,x_2,x_3)=[(x_1,x_2,x_3)(a,b,c)^T][(a,b,c)(x_1,x_2,x_3)^T]=(x_1,x_2,x_3)[(a,b,c)^T(a,b,c)]X=X^T\begin{pmatrix}a^2&ab&ac\\ba&b^2&bc\\ca&cb&c^2\end{pmatrix}X$。
(2) $f(x_1,x_2,x_3)=X^T\begin{pmatrix}1&-1&-2\\-1&-1&3/2\\-2&3/2&-7\end{pmatrix}X$。
(3) $f(x_1,x_2,x_3,x_4)=X^T\begin{pmatrix}0&0&-1&0\\0&0&3&0\\-1&3&0&0\\0&0&0&2\end{pmatrix}X$。
(4) $f(x_1,x_2,x_3,x_4)=X^T\begin{pmatrix}1&-1&2&3\\-1&2&-2&0\\2&-2&3&-1\\3&0&-1&4\end{pmatrix}X$。
2. 解：(1) $f(x_1,x_2,x_3)=X^T\begin{pmatrix}1&0&2\\0&2&3\\2&3&-3\end{pmatrix}X=x_1^2+2x_2^2-3x_3^2+4x_1x_3+6x_2x_3$。(2) $f(x_1,x_2,x_3)=X^T\begin{pmatrix}-4&3&2\\3&0&6\\2&6&2\end{pmatrix}X=-4x_1^2+2x_3^2+6x_1x_2+4x_1x_3+12x_2x_3$。
3. 解：(1) $f=x_1^2+x_2^2+3x_3^2+4x_1x_2+2x_1x_3+2x_2x_3=(x_1+2x_2+x_3)^2-3(x_2+\frac13x_3)^2+\frac73x_3^2$。令 $y_1=x_1+2x_2+x_3,y_2=x_2+\frac13x_3,y_3=x_3$，则 $f=y_1^2-3y_2^2+\frac73y_3^2$。
(2) $f=x_1^2-2x_2^2+3x_3^2+2x_1x_2+4x_1x_3+2x_2x_3=(x_1+x_2+2x_3)^2-3x_2^2-x_3^2-2x_2x_3=(x_1+x_2+2x_3)^2-3(x_2+\frac13x_3)^2-\frac23x_3^2$。



令 $y_1=x_1+x_2+x_3,y_2=x_2+\frac13x_3,y_3=x_3$（原稿），则 $f=y_1^2-3y_2^2-\frac23y_3^2$。
(3) $f=x_1x_2+x_1x_3+x_1x_4+x_2x_4=x_1x_3+x_2x_4+x_1x_2+x_1x_4$。令 $x_1=y_1-y_3,x_3=y_1+y_3,x_2=y_2-y_4,x_4=y_2+y_4$，即 $X=\begin{pmatrix}1&0&-1&0\\0&1&0&-1\\1&0&1&0\\0&1&0&1\end{pmatrix}Y$。矩阵可逆，变换为非退化线性变换。二次型变为 $f=y_1^2-y_3^2+y_2^2-y_4^2+2y_1y_2-2y_2y_3=(y_1+y_2)^2+y_2^2-(y_2+y_3)^2-y_4^2$。令 $z_1=y_1+y_2,z_2=y_2,z_3=y_2+y_3,z_4=y_4$，即 $Z=\begin{pmatrix}1&1&0&0\\0&1&0&0\\0&1&1&0\\0&0&0&1\end{pmatrix}Y$。由于矩阵可逆，所以此变换为非退化变换，二次型变为标准型：$f=z_1^2+z_2^2-z_3^2-z_4^2$。
4. 解：(1) 二次型的矩阵为 $A=\begin{pmatrix}0&0&1\\0&1&0\\1&0&0\end{pmatrix}$。由 $|\lambda E-A|=\begin{vmatrix}\lambda&0&-1\\0&\lambda-1&0\\-1&0&\lambda\end{vmatrix}=(\lambda+1)(\lambda-1)^2$，$\lambda_1=-1,\lambda_2=1$（2重）为特征值。属于 $\lambda_1=-1$ 的特征向量 $\alpha_1=(1,0,-1)^T$；属于 $\lambda_2=1$ 的 $\alpha_2=(0,1,0)^T,\alpha_3=(1,0,1)^T$。$\alpha_1,\alpha_2,\alpha_3$ 两两正交，单位化，取 $T=\begin{pmatrix}1/\sqrt2&0&1/\sqrt2\\0&1&0\\-1/\sqrt2&0&1/\sqrt2\end{pmatrix}$，$T$ 为正交矩阵，$T^{-1}AT=\operatorname{diag}(-1,1,1)$，正交变换 $X=TY$ 将二次型化为标准型：$f=-y_1^2+y_2^2+y_3^2$。



(2) 设 $f=X^TAX$，其中 $A=\begin{pmatrix}6&-2&2\\-2&5&0\\2&0&7\end{pmatrix}$。$|\lambda E-A|=\begin{vmatrix}\lambda-6&2&-2\\2&\lambda-5&0\\-2&0&\lambda-7\end{vmatrix}=(\lambda-3)(\lambda-6)(\lambda-9)$。属于 $\lambda_1=3$，由 $3E-A\to\begin{pmatrix}1&0&2\\0&1&2\\0&0&0\end{pmatrix}$ 知特征向量 $\alpha_1=(2,2,-1)^T$；对 $\lambda_2=6$，由 $6E-A\to\begin{pmatrix}2&0&1\\0&1&-1\\0&0&0\end{pmatrix}$ 知有 $\alpha_2=(-1,2,2)^T$；对 $\lambda_3=9$，由 $9E-A\to\begin{pmatrix}1&0&-2\\0&2&1\\0&0&0\end{pmatrix}$ 知有 $\alpha_3=(2,-1,2)^T$。$\alpha_1,\alpha_2,\alpha_3$ 为正交向量组，单位化取 $T=\frac13\begin{pmatrix}2&-1&2\\2&2&-1\\-1&2&2\end{pmatrix}$，则 $T$ 为正交矩阵，$T^{-1}AT=\operatorname{diag}(3,6,9)$。正交变换 $X=TY$ 将二次型 $f$ 化为标准型 $f=3y_1^2+6y_2^2+9y_3^2$。
(3) 设 $f=X^TAX$，其中 $A=\begin{pmatrix}1&-1&0&0\\-1&1&0&0\\0&0&1&-2\\0&0&-2&-2\end{pmatrix}$，$|\lambda E-A|=\begin{vmatrix}\lambda-1&1&0&0\\1&\lambda-1&0&0\\0&0&\lambda-1&2\\0&0&2&\lambda+2\end{vmatrix}=\lambda(\lambda+3)(\lambda-2)^2$，特征值 $\lambda_1=0,\lambda_2=-3,\lambda_3=\lambda_4=2$。对0，$-A\to\begin{pmatrix}1&-1&0&0\\0&0&1&0\\0&0&0&1\\0&0&0&0\end{pmatrix}$，特征向量 $\alpha_1=(1,1,0,0)^T$；对−3，$-3E-A\to\begin{pmatrix}1&0&0&0\\0&1&0&0\\0&0&2&-1\\0&0&0&0\end{pmatrix}$，$\alpha_2=(0,0,1,2)^T$；对2，$2E-A\to\begin{pmatrix}1&1&0&0\\0&0&1&2\\0&0&0&0\\0&0&0&0\end{pmatrix}$，$\alpha_3=(-1,1,0,0)^T,\alpha_4=(0,0,-2,1)^T$。$\alpha_1,\ldots,\alpha_4$ 为正交向量组，单位化后取为矩阵 $T$ 的列，得 $T=\begin{pmatrix}1/\sqrt2&0&-1/\sqrt2&0\\1/\sqrt2&0&1/\sqrt2&0\\0&1/\sqrt5&0&-2/\sqrt5\\0&2/\sqrt5&0&1/\sqrt5\end{pmatrix}$，且 $T^{-1}AT=\operatorname{diag}(0,-3,2,2)$。



正交变换 $X=TY$ 将二次型 $f$ 化为标准型：$f=-3y_2^2+2y_3^2+2y_4^2$。
5. 解：正、负惯性指数等于二次型的矩阵的正、负特征值个数。
(1) 二次型的矩阵为 $A=\begin{pmatrix}1&2&1\\2&1&1\\1&1&3\end{pmatrix}$；$|\lambda E-A|=\begin{vmatrix}\lambda-1&-2&-1\\-2&\lambda-1&-1\\-1&-1&\lambda-3\end{vmatrix}=(\lambda+1)(\lambda^2-6\lambda+7)=0\Rightarrow\lambda_1=-1,\lambda_{2,3}=3\pm\sqrt2$，因为正惯性指数为2，负惯性指数为1。
(2) 二次型的矩阵为 $A=\begin{pmatrix}1&2&2\\2&2&2\\2&2&1\end{pmatrix}$；$|\lambda E-A|=\begin{vmatrix}\lambda-1&-2&-2\\-2&\lambda-2&-2\\-2&-2&\lambda-1\end{vmatrix}=\lambda^3-4\lambda^2-7\lambda-2\triangleq f(\lambda)$。由于 $f'(\lambda)=3\lambda^2-8\lambda-7=3(\lambda-\frac{4+\sqrt{37}}3)(\lambda-\frac{4-\sqrt{37}}3)$，当 $\lambda\le(4-\sqrt{37})/3$ 或 $\lambda\ge(4+\sqrt{37})/3$ 时非负，中间负。$f(0)=-2<0$，记 $\lambda_1=(4-\sqrt{37})/3,\lambda_2=(4+\sqrt{37})/3$，$f(\lambda_1)>0$。图示三次曲线：左侧局部极大值在横轴上方，右侧局部极小值在横轴下方，横轴三交点，两个负根、一个正根。于是 $A$ 有两个负特征根、一个正特征根，二次型正惯性指数为1、负惯性指数为2。
(3) 二次型矩阵为 $A=\begin{pmatrix}1&-1/2&0&0&0&0\\-1/2&0&0&0&0&0\\0&0&1&1/2&0&0\\0&0&1/2&0&0&0\\0&0&0&0&0&1/2\\0&0&0&0&1/2&0\end{pmatrix}$。$|\lambda E-A|=(\lambda-\lambda_1)^2(\lambda-\lambda_2)^2(\lambda+\frac12)(\lambda-\frac12)$，其中 $\lambda_{1,2}=(1\pm\sqrt2)/2$；特征值为 $\frac12,-\frac12,\frac{1+\sqrt2}{2},\frac{1+\sqrt2}{2},\frac{1-\sqrt2}{2},\frac{1-\sqrt2}{2}$。于是二次型正惯性指数为3，负惯性指数为3。





6. 解：考查各阶顺序主子式。
(1) $f$ 的矩阵为 $A=\begin{pmatrix}3&0&2&0\\0&3&1&1\\2&1&7&-2\\0&1&-2&2\end{pmatrix}$，顺序主子式 $3>0,\begin{vmatrix}3&0\\0&3\end{vmatrix}=9>0,\begin{vmatrix}3&0&2\\0&3&1\\2&1&7\end{vmatrix}=48>0,|A|=31>0$。所以 $f$ 正定。
(2) $f$ 的矩阵为 $A=\begin{pmatrix}1&0&\lambda-1\\0&1&2\\\lambda-1&2&5\end{pmatrix}$，它的顺序主子式 $1>0,\begin{vmatrix}1&0\\0&1\end{vmatrix}>0,|A|=\lambda(2-\lambda)$，当 $0<\lambda<2$ 时 $|A|>0$，$f$ 正定。
(3) $f$ 的矩阵为 $A=\begin{pmatrix}1&\lambda&5\\\lambda&4&3\\5&3&1\end{pmatrix}$，顺序主子式 $1>0,\begin{vmatrix}1&\lambda\\\lambda&4\end{vmatrix}=(2+\lambda)(2-\lambda),|A|=120-(\lambda-15)^2$。当 $-2<\lambda<2$ 时二阶子式大于0；当 $15-2\sqrt{30}<\lambda<15+2\sqrt{30}$ 时 $|A|>0$。因此要使二、三阶顺序主子式同时大于0不可能，即 $f$ 不为正定二次型。
(4) $f$ 的矩阵 $A=\begin{pmatrix}1&1/2&\cdots&1/2\\1/2&1&\cdots&1/2\\\vdots&\vdots&\ddots&\vdots\\1/2&1/2&\cdots&1\end{pmatrix}$，考查 $A$ 的特征值。由 $|\lambda E-A|=\begin{vmatrix}\lambda-1&-1/2&\cdots&-1/2\\-1/2&\lambda-1&\cdots&-1/2\\\vdots&\vdots&\ddots&\vdots\\-1/2&-1/2&\cdots&\lambda-1\end{vmatrix}=(\lambda-1-\frac{n-1}2)\begin{vmatrix}1&1&\cdots&1\\0&\lambda-1/2&\cdots&0\\\vdots&\vdots&\ddots&\vdots\\0&0&\cdots&\lambda-1/2\end{vmatrix}=(\lambda-\frac{n+1}2)(\lambda-\frac12)^{n-1}=0$，得特征值 $\lambda_1=(n+1)/2>0,\lambda_2=1/2>0$（$n-1$重），于是 $f$ 为正定二次型。
7. 解：是正定矩阵。因为 $C$ 的特征多项式 $|\lambda E-C|=\begin{vmatrix}\lambda E-A&0\\0&\lambda E-B\end{vmatrix}=|\lambda E-A||\lambda E-B|$，$A,B$ 的所有特征值……





构成 $C$ 的所有特征值，$A,B$ 正定，它们的所有特征值为正，于是 $C$ 的所有特征值为正，因此 $C$ 为正定矩阵。
8. 证明：$f(X)=X^TAX$ 负定 $\Leftrightarrow\forall X\ne0,f(X)<0\Leftrightarrow\forall X\ne0,g(X)=-f(X)=-X^TAX=X^T(-A)X>0\Leftrightarrow g(X)$ 正定 $\Leftrightarrow -A$ 的所有顺序主子式大于0 $\Leftrightarrow$ 对 $k=1,2,\ldots,n$，$-A$ 的 $k$ 阶顺序主子式 $\begin{vmatrix}-a_{11}&\cdots&-a_{1k}\\\vdots&\ddots&\vdots\\-a_{k1}&\cdots&-a_{kk}\end{vmatrix}=(-1)^k\begin{vmatrix}a_{11}&\cdots&a_{1k}\\\vdots&\ddots&\vdots\\a_{k1}&\cdots&a_{kk}\end{vmatrix}>0$，等价于 $k$ 为奇数时对应 $A$ 的主子式小于0，$k$ 为偶数时大于0，即 $A$ 的奇数阶顺序主子式全小于0，偶数阶全大于0。
9. 解：$f$ 的矩阵为 $A=\begin{pmatrix}a&1&1\\1&a&-1\\1&-1&a\end{pmatrix}$，一阶顺序主子式 $a$，二阶 $\begin{vmatrix}a&1\\1&a\end{vmatrix}=a^2-1$，三阶 $\begin{vmatrix}a&1&1\\1&a&-1\\1&-1&a\end{vmatrix}=(a-2)(a+1)^2$。(1) $f$ 正定 $\Leftrightarrow a>0,a^2-1>0,(a-2)(a+1)^2>0\Leftrightarrow a>2$。(2) $f$ 负定（上题知）$\Leftrightarrow a<0,a^2-1>0,(a-2)(a+1)^2<0\Leftrightarrow a<-1$。
10. 证明：$f=X^TAX$ 正定 $\Rightarrow A$ 可逆，$(A^{-1})^T=(A^T)^{-1}=A^{-1}$。对 $\forall X\ne0$ 有 $A^{-1}X\ne0$，$g=X^TA^{-1}X=X^TA^{-1}(AA^{-1})X=(X^TA^{-1})A(A^{-1}X)=[(A^{-1})^TX]^TA(A^{-1}X)=(A^{-1}X)^TA(A^{-1}X)>0\Rightarrow g$ 正定。
11. 证明：$A,B$ 正定，则 $\forall X\ne0$ 有 $X^TAX>0,X^TBX>0\Rightarrow X^T(A+B)X=X^TAX+X^TBX>0\Rightarrow A+B$ 正定。



12. 证明：(1) $A$ 正定 $\Rightarrow A$ 对称 $\Rightarrow A^T=A$ 正定。(2) 由10题知 $A$ 正定 $\Rightarrow A^{-1}$ 正定，又 $|A|>0$，对 $\forall X\ne0$，有 $X^TA^{-1}X>0\Rightarrow X^TA^*X=X^T|A|A^{-1}X=|A|X^TA^{-1}X>0$，于是 $A^*$ 正定。
13. 证明：$A$ 为正定矩阵 $\Rightarrow A$ 的所有特征值 $\lambda_1,\ldots,\lambda_n>0$，存在正交矩阵 $T$ 使 $T^{-1}AT=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)=[\operatorname{diag}(\sqrt{\lambda_1},\ldots,\sqrt{\lambda_n})]^2$。于是 $A=T\operatorname{diag}(\sqrt{\lambda_1},\ldots,\sqrt{\lambda_n})T^{-1}T\operatorname{diag}(\sqrt{\lambda_1},\ldots,\sqrt{\lambda_n})T^{-1}$。记 $B=T\operatorname{diag}(\sqrt{\lambda_1},\ldots,\sqrt{\lambda_n})T^{-1}$，有 $A=B^2$，$B$ 的特征值全大于0，故 $B$ 为正定阵。
14. 证明：设 $A$ 的特征值为 $\lambda_1,\lambda_2,\ldots,\lambda_n$，则 $\lambda_1\lambda_2\cdots\lambda_n=|A|<0$，于是其中至少有一个小于0，不妨设 $\lambda_1<0$。存在 $n$ 阶正交矩阵 $T$，使 $T^{-1}AT=\operatorname{diag}(\lambda_1,\ldots,\lambda_n)$，取 $Y_0=(1,0,\ldots,0)^T$，则 $Y_0^TT^{-1}ATY_0=(1,0,\ldots,0)\operatorname{diag}(\lambda_1,\ldots,\lambda_n)(1,0,\ldots,0)^T=\lambda_1<0$。由于 $T^{-1}=T^T$，有 $(TY_0)^TA(TY_0)=Y_0^TT^{-1}ATY_0=\lambda_1<0$，取 $X_0=TY_0$，则 $X_0\ne0$ 且 $X_0^TAX_0<0$。
15. 证明：$A$ 为正定矩阵时，取 $X=\xi_i=(0,\ldots,1,\ldots,0)^T\ne0$（第$i$项为1），则 $X^TAX=\xi_i^TA\xi_i=(0,\ldots,1,\ldots,0)A(0,\ldots,1,\ldots,0)^T=a_{ii}>0$（$i=1,\ldots,n$）。同理，$A$ 为负定矩阵时，对 $X\ne0,X^TAX<0$，取 $X=\xi_i\ne0$，则 $\xi_i^TA\xi_i=a_{ii}<0$。
16. 证明：由 $X^T(kA+lB)X=kX^TAX+lX^TBX>0$（$\forall X\ne0$）易知。



17. 证明：$A$ 为正定 $\Rightarrow A$ 的所有特征值 $\lambda_i>0$（$i=1,2,\ldots,n$）$\Rightarrow A^m$ 的所有特征值 $\lambda_i^m>0$（$i=1,2,\ldots,n$）$\Rightarrow A^m$ 正定。
18. 证明：$A$ 为正定 $\Leftrightarrow A$ 的各阶顺序主子式 $\begin{vmatrix}a_{11}&\cdots&a_{1k}\\\vdots&\ddots&\vdots\\a_{k1}&\cdots&a_{kk}\end{vmatrix}>0$（$k=1,2,\ldots,n$）。$B=(a_{ij}b_ib_j)_{nn}$ 的 $k$ 阶顺序主子式 $\begin{vmatrix}a_{11}b_1^2&a_{12}b_1b_2&\cdots&a_{1k}b_1b_k\\a_{21}b_2b_1&a_{22}b_2^2&\cdots&a_{2k}b_2b_k\\\vdots&\vdots&\ddots&\vdots\\a_{k1}b_kb_1&a_{k2}b_kb_2&\cdots&a_{kk}b_k^2\end{vmatrix}=(b_1b_2\cdots b_k)\begin{vmatrix}a_{11}b_1&a_{12}b_1&\cdots&a_{1k}b_1\\a_{21}b_2&a_{22}b_2&\cdots&a_{2k}b_2\\\vdots&\vdots&\ddots&\vdots\\a_{k1}b_k&a_{k2}b_k&\cdots&a_{kk}b_k\end{vmatrix}=(b_1b_2\cdots b_k)^2\begin{vmatrix}a_{11}&\cdots&a_{1k}\\\vdots&\ddots&\vdots\\a_{k1}&\cdots&a_{kk}\end{vmatrix}>0$（$k=1,2,\ldots,n$）。于是 $B$ 为正定矩阵。
19. 解：$x^2+y^2+z^2-2x+4y-4=(x-1)^2+(y+2)^2+z^2-9=0\Rightarrow(x-1)^2+(y+2)^2+z^2=3^2$，于是球心为 $(1,-2,0)$，半径为3。
20. 解：(1) $9x^2+y^2=1$：母线平行于 $z$ 轴的椭圆柱面；(2) $y^2-z^2=1$：母线平行于 $x$ 轴的双曲柱面；(3) $x^2=3y$：母线平行于 $z$ 轴的抛物柱面。
21. 解：(1) 将 $y$ 用 $\pm\sqrt{y^2+z^2}$ 代替，得绕 $x$ 轴的旋转面方程 $y^2+z^2=2x$。(2) 将 $x$ 用 $\pm\sqrt{x^2+z^2}$ 代替，得绕 $y$ 轴旋转的旋转面方程为 $\frac{x^2}9+\frac{z^2}9+\frac{y^2}4=1$。
22. 解：$\begin{cases}x^2/4+y^2/9=1\\y=3\end{cases}\Rightarrow\begin{cases}x=0\\y=3\end{cases}$，表示过点 $(0,3,0)$、平行于 $z$ 轴的直线。



23. 解：$\begin{cases}x^2+y^2+z^2=6\\x+z=1\end{cases}\Rightarrow\begin{cases}x^2+y^2+(1-x)^2=6\\x+z=1\end{cases}$。由于 $x^2+y^2+(1-x)^2-6=2(x-1/2)^2+y^2-11/2$，因此在 $xoy$ 面投影为 $\begin{cases}2(x-1/2)^2+y^2=11/2\\z=0\end{cases}$。
24. (1) $\frac{x^2}9+\frac{y^2}{36}+\frac{z^2}4=1$ 为椭球面。(2) $\frac{x^2}9-\frac{y^2}9+\frac{z^2}4=1$ 为单叶双曲面。(3) $x^2-2y^2-z^2=0$ 为二次锥面。(4) $4x^2-9y^2=72z$ 为双曲抛物面。(5) $5x^2+z^2=2y$ 为椭圆抛物面。
25. 解：(1) 令 $A=\begin{pmatrix}4&0&0\\0&-6&-2\\0&-2&-6\end{pmatrix}$，$b=(-4,4,4)^T,u=(x,y,z)^T$，则原方程可写为 $u^TAu+b^Tu-5=0$。$|\lambda E-A|=\begin{vmatrix}\lambda-4&0&0\\0&\lambda+6&2\\0&2&\lambda+6\end{vmatrix}=(\lambda-4)(\lambda+4)(\lambda+8)$，$A$ 的特征值 $\lambda_1=4,\lambda_2=-4,\lambda_3=-8$。属于4的特征向量 $(1,0,0)^T$，属于−4的 $(0,1,-1)^T$，属于−8的 $(0,1,1)^T$。于是取正交矩阵 $Q=\begin{pmatrix}1&0&0\\0&1/\sqrt2&1/\sqrt2\\0&-1/\sqrt2&1/\sqrt2\end{pmatrix}$，则 $Q^TAQ=\operatorname{diag}(4,-4,-8)$，$b^TQ=(-4,4,4)Q=(-4,0,8/\sqrt2)$。作正交变换 $u=QV,V=(x_1,y_1,z_1)^T$，变为 $4x_1^2-4y_1^2-8z_1^2-4x_1+\frac8{\sqrt2}z_1-5=0\Rightarrow4(x_1-1/2)^2-4y_1^2-8(z_1-\frac1{2\sqrt2})^2-5=0$。



作平移变换 $\begin{cases}x_2=x_1-1/2\\y_2=y_1\\z_2=z_1-1/(2\sqrt2)\end{cases}$，可得 $4x_2^2-4y_2^2-8z_2^2=5$，为双叶双曲面。
(2) 令 $A=\begin{pmatrix}1&0&2\\0&-1&-2\\2&-2&0\end{pmatrix}$，$u=(x,y,z)^T$，$|\lambda E-A|=\begin{vmatrix}\lambda-1&0&-2\\0&\lambda+1&2\\-2&2&\lambda\end{vmatrix}=\lambda(\lambda+3)(\lambda-3)$，特征值 $\lambda_1=0,\lambda_2=3,\lambda_3=-3$。对应0的特征向量 $\alpha_1=(2,2,-1)^T$；对应3的 $\alpha_2=(2,-1,2)^T$；对应−3的 $\alpha_3=(-1,2,2)^T$。$\alpha_1,\alpha_2,\alpha_3$ 正交，取 $Q=\frac13\begin{pmatrix}2&2&-1\\2&-1&2\\-1&2&2\end{pmatrix}$，则 $Q^TAQ=\operatorname{diag}(0,3,-3)$。作正交变换 $u=QV,V=(x_1,y_1,z_1)^T$，变为 $3y_1^2-3z_1^2=3\Rightarrow y_1^2-z_1^2=1$，为双曲柱面。
(3) 令 $A=\begin{pmatrix}0&1&1\\1&0&1\\1&1&0\end{pmatrix}$，$u=(x,y,z)^T$，$|\lambda E-A|=\begin{vmatrix}\lambda&-1&-1\\-1&\lambda&-1\\-1&-1&\lambda\end{vmatrix}=(\lambda-2)(\lambda+1)^2$，$A$ 的特征值 $\lambda_1=2,\lambda_2=-1$（二重）。属于2的特征向量 $\alpha_1=(1,1,1)^T$，属于−1的线性无关特征向量 $\alpha_2=(-1,1,0)^T,\alpha_3=(-1,0,1)^T$。将 $\alpha_2,\alpha_3$ 正交化：$\beta_2=\alpha_2,\beta_3=\alpha_3-\frac{(\alpha_3,\beta_2)}{(\beta_2,\beta_2)}\beta_2=(-1,0,1)^T-\frac12(-1,1,0)^T=(-1/2,-1/2,1)^T$。取 $Q=\begin{pmatrix}1/\sqrt3&-1/\sqrt2&-1/\sqrt6\\1/\sqrt3&1/\sqrt2&-1/\sqrt6\\1/\sqrt3&0&2/\sqrt6\end{pmatrix}$，则 $Q^TAQ=\operatorname{diag}(2,-1,-1)$。作正交变换 $u=QV,V=(x_1,y_1,z_1)^T$，方程变为 $2x_1^2-y_1^2-z_1^2=-1\Rightarrow-2x_1^2+y_1^2+z_1^2=1$，为单叶双曲面。



(4) 令 $A=\begin{pmatrix}4&0&0\\0&3&1\\0&1&3\end{pmatrix}$，$u=(x,y,z)^T$。
$$|\lambda E-A|=\begin{vmatrix}\lambda-4&0&0\\0&\lambda-3&-1\\0&-1&\lambda-3\end{vmatrix}=(\lambda-2)(\lambda-4)^2=0$$
得特征值 $\lambda_1=2,\lambda_2=4$（二重）。
属于 $\lambda_1=2$ 的特征向量 $\begin{pmatrix}0\\1\\-1\end{pmatrix}$；属于 $\lambda_2=4$ 的线性无关特征向量：$\begin{pmatrix}1\\0\\0\end{pmatrix},\begin{pmatrix}0\\1\\1\end{pmatrix}$。
取 $Q=\begin{pmatrix}0&1&0\\1/\sqrt2&0&1/\sqrt2\\-1/\sqrt2&0&1/\sqrt2\end{pmatrix}$，则 $Q^TAQ=\operatorname{diag}(2,4,4)$。
作正交变换 $u=Qv$，$v=(x_1,y_1,z_1)^T$，方程变为 $2x_1^2+4y_1^2+4z_1^2=1$，为椭球面。


