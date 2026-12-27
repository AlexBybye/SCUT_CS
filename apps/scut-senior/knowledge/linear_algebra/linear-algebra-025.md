---
source_id: linear-algebra-025
course_id: linear_algebra
title: "习题"
original_file: "学科资料/线性代数/平时书后习题解答/习题3.docx"
document_role: note
year: 
locator_type: none
---

# 习题



# 习题3
1. (1) $\vec a\perp\vec b$；(2) $\vec a$ 与 $\vec b$ 同向。
2. 证明：因为 $\overrightarrow{OM}=\overrightarrow{OA}+\overrightarrow{AM},\overrightarrow{OM}=\overrightarrow{OB}+\overrightarrow{BM}$；M 为 AB 中点 $\Rightarrow\overrightarrow{AM}=-\overrightarrow{BM}$，所以 $2\overrightarrow{OM}=\overrightarrow{OA}+\overrightarrow{AM}+\overrightarrow{OB}+\overrightarrow{BM}=\overrightarrow{OA}+\overrightarrow{OB}$，故 $\overrightarrow{OM}=\frac12(\overrightarrow{OA}+\overrightarrow{OB})$。图：三角形 OAB，M 在 AB 中点，OM 连线。
3. 解：图中 A(2,4,-1)，B(-2,4,1)；A 关于 xoy 平面的对称点坐标为 (2,4,1)，B 关于 y 轴对称点坐标为 (2,4,-1)。
4. 解：$2\vec a+3\vec b+4\vec c=2(3\vec i+5\vec j+4\vec k)+3(-6\vec i+\vec j+2\vec k)+4(4\vec i-3\vec j-4\vec k)=4\vec i+\vec j-2\vec k$。
5. 解：$\vec a=\vec i+2\vec j-2\vec k$ 的长度为 $|\vec a|=\sqrt{1^2+2^2+(-2)^2}=3$，方向余弦：$\cos\alpha=1/3,\cos\beta=2/3,\cos\gamma=-2/3$。
6. 解：(1) $\vec a\cdot\vec b=|\vec a||\vec b|\cos\langle\vec a,\vec b\rangle=8\times5\cos(\pi/3)=20$；(2) $\vec a\cdot\vec b=|\vec a||\vec b|\cos\langle\vec a,\vec b\rangle=3\times2\cos\pi=-6$。
7. 解：取 $\vec a=\vec i,\vec b=\vec j,\vec c=\vec k$，则 $|\vec r|=|n\vec i+l\vec j+m\vec k|=\sqrt{n^2+l^2+m^2}$。
8. 解：$\vec a\cdot\vec b=(3\vec i-6\vec k)\cdot(2\vec i-4\vec j)=(3,0,-6)(2,-4,0)^T=6$。
$\langle\vec a,\vec b\rangle=\arccos\frac{\vec a\cdot\vec b}{|\vec a||\vec b|}=\arccos\frac6{\sqrt{3^2+(-6)^2}\sqrt{2^2+(-4)^2}}=\arccos(1/5)$。
9. 解：(1) $(\vec a+\vec b)\times(\vec a-2\vec b)=\vec a\times\vec a+\vec a\times(-2\vec b)+\vec b\times\vec a+\vec b\times(-2\vec b)=2\vec b\times\vec a+\vec b\times\vec a=3\vec b\times\vec a$。



(2) $(2\vec a+\vec b)\times(3\vec a-2\vec b)=2\vec a\times(3\vec a)+2\vec a\times(-2\vec b)+\vec b\times(3\vec a)+\vec b\times(-2\vec b)=-4\vec a\times\vec b+3\vec b\times\vec a=7\vec b\times\vec a$。
10. 解：平行四边形 ABCD 的面积，$S=|\overrightarrow{AB}\times\overrightarrow{AD}|=|(\vec a-2\vec b)\times(\vec a-3\vec b)|=|\vec b\times\vec a|=||\vec a||\vec b|\sin\langle\vec a,\vec b\rangle|=|5\times3\sin(\pi/6)|=15/2$。
11. 解：设 $\vec x=x_1\vec i+x_2\vec j+x_3\vec k$，由 $\vec x\cdot\vec a=0,\vec x\cdot\vec b=0,\vec x\cdot\vec c=-10$，可得 $\begin{cases}2x_1+3x_2+x_3=0\\x_1-x_2+3x_3=0\\2x_1+2x_3=-10\end{cases}$。解出 $x_1=-10,x_2=5,x_3=5$，于是 $\vec x=-10\vec i+5\vec j+5\vec k$。
12. 解：$(\vec a,\vec b,\vec c)=\begin{vmatrix}1&-1&2\\1&1&0\\1&2&1\end{vmatrix}=4$。
13. 解：(1) 由于 $\overrightarrow{AB}=(0-1)\vec i+(3-2)\vec j+(7-3)\vec k=-\vec i+\vec j+4\vec k$，$\overrightarrow{AC}=(3-1)\vec i+(5-2)\vec j+(11-3)\vec k=2\vec i+3\vec j+8\vec k$，得到 AB 与 AC 不平行，故 A,B,C 不共线。
(2) 由于 $\overrightarrow{AB}=\vec i+2\vec j-\vec k,\overrightarrow{AC}=3\vec i+6\vec j-3\vec k=3\overrightarrow{AB}$，得到 AB∥AC，故 A,B,C 共线。
14. 证明：$\overrightarrow{AB}=\vec i+4\vec j+5\vec k,\overrightarrow{AC}=2\vec i-\vec j+\vec k,\overrightarrow{AD}=5\vec i+2\vec j+7\vec k$，由于 $(\overrightarrow{AB},\overrightarrow{AC},\overrightarrow{AD})=\begin{vmatrix}1&4&5\\2&-1&1\\5&2&7\end{vmatrix}=0$，所以 A,B,C,D 共面。
15. 解：(1) 法向量为 $3\vec i-2\vec j+5\vec k$；(2) 法向量为 $\vec i-\vec j$。
16. 解：平面的法向量为 $\overrightarrow{OM_0}=2\vec i+9\vec j-6\vec k$，由点法式方程得所求平面方程为 $2(x-2)+9(y-9)-6(z+6)=0$，即 $2x+9y-6z-121=0$。
17. 解：由平面的三点式方程，得，



$$\begin{vmatrix}x-1&y-1&z+1\\-3&-3&3\\0&-2&3\end{vmatrix}=0\Rightarrow x-3y-2z=0$$ 为所求方程。
18. 解：平面法向量为 $3\vec i-7\vec j+5\vec k$，由点法式得所求方程 $3(x-3)-7(y-0)+5(z+1)=0$，即 $3x-7y+5z-4=0$。
19. 解：平面法向量为 $\vec a\times\vec b=\begin{vmatrix}\vec i&\vec j&\vec k\\2&1&1\\1&-1&0\end{vmatrix}=\vec i+\vec j-3\vec k$，由点法式得所求方程 $1(x-1)+1(y-0)-3(z+1)=0$，即 $x+y-3z-4=0$。
20. 解：由平面平行于 x 轴，可设平面方程为 $By+Cz+D=0$（B,C,D 待定常数）。分别代入 $(4,0,-2)$ 和 $(5,1,7)$，可得 $-2C+D=0,\ B+7C+D=0\Rightarrow C=\frac12D,B=-\frac92D$。于是 $-\frac92Dy+\frac12Dz+D=0\Rightarrow9y-z-2=0$ 为所求平面。
21. 解：设平面方程为 $Ax+By=0$，代入 $(1,2,1)$ 得 $A+2B=0\Rightarrow A=-2B\Rightarrow-2Bx+By=0\Rightarrow2x-y=0$ 为所求方程。
22. 解：当 $\frac{-2}1=\frac4{-2}=\frac C3=\frac6D$ 时，即 C=-6,D=-3 时，两平面重合。当 C=-6,D≠-3 时，两平面平行。
23. 解：两平面的法向量分别为 $\vec n_1=\vec i-\vec j+\vec k,\vec n_2=3\vec i+2\vec j-12\vec k$，所求平面法向量为 $\vec n=\vec n_1\times\vec n_2=\begin{vmatrix}\vec i&\vec j&\vec k\\1&-1&1\\3&2&-12\end{vmatrix}=10\vec i+15\vec j+5\vec k$。
所求平面方程为 $10(x-1)+15(y-1)+5(z-1)=0$，即 $2x+3y+z-6=0$。



24. 证明：由平面的三点式方程，得过 $(x_i,y_i,z_i), i=1,2,3$ 的平面方程为 $\begin{vmatrix}x-x_1&y-y_1&z-z_1\\x_2-x_1&y_2-y_1&z_2-z_1\\x_3-x_1&y_3-y_1&z_3-z_1\end{vmatrix}=0$。
而 $\begin{vmatrix}1&x&y&z\\1&x_1&y_1&z_1\\1&x_2&y_2&z_2\\1&x_3&y_3&z_3\end{vmatrix}\xrightarrow{r_1-r_2,r_3-r_2,r_4-r_2}\begin{vmatrix}0&x-x_1&y-y_1&z-z_1\\1&x_1&y_1&z_1\\0&x_2-x_1&y_2-y_1&z_2-z_1\\0&x_3-x_1&y_3-y_1&z_3-z_1\end{vmatrix}=-\begin{vmatrix}x-x_1&y-y_1&z-z_1\\x_2-x_1&y_2-y_1&z_2-z_1\\x_3-x_1&y_3-y_1&z_3-z_1\end{vmatrix}$。
故平面方程为 $\begin{vmatrix}1&x&y&z\\1&x_1&y_1&z_1\\1&x_2&y_2&z_2\\1&x_3&y_3&z_3\end{vmatrix}=0$。
25. 解：(1) 直线的方向向量为 $3\vec i+\vec j+2\vec k$，由对称式得方程 $(x-1)/3=y/1=(z+2)/2$。
(2) 直线方向向量为 $\overrightarrow{AB}=\vec j+4\vec k$，对称式方程为 $(x-1)/0=y/1=(z+1)/4$。
(3) 直线的方向向量为 $-\vec i+3\vec j+4\vec k$，对称式方程为 $(x-2)/(-1)=(y-3)/3=(z+5)/4$。
(4) 直线的方向向量为 $\vec n_1\times\vec n_2$，其中 $\vec n_1,\vec n_2$ 为两平面的法向量，于是 $\vec n_1\times\vec n_2=\begin{vmatrix}\vec i&\vec j&\vec k\\1&1&1\\0&1&-1\end{vmatrix}=-2\vec i+\vec j+\vec k$。对称式方程为 $(x-3)/(-2)=(y-1)/1=(z-2)/1$。
26. 解：(1) 直线方向向量 $\vec n_1=2\vec i-2\vec j+3\vec k$，平面法向量 $\vec n_2=\vec i+2\vec j-5\vec k$，由于 $\vec n_1\cdot\vec n_2=2\times1+(-2)\times2+3\times(-5)=-17\ne0$，所以直线与平面相交。解方程组 $\begin{cases}(x-5)/2=(y+3)/(-2)=(z-1)/3\\x+2y-5z-11=0\end{cases}$ 得 x=3,y=-1,z=-2，于是交点坐标为 (3,-1,-2)。





(2) 直线的方向向量为 $\vec n_1=8\vec i+2\vec j+3\vec k$，平面法向量 $\vec n_2=\vec i+2\vec j-4\vec k$，由于 $\vec n_1\cdot\vec n_2=8\times1+2\times2+3\times(-4)=0$，所以直线与平面平行。将直线上点 (13,1,4) 代入平面方程 $13+2\times1-4\times4+1=0$，知点在平面上，因而直线在平面上。
27. 解：(1) 直线过点 (2,2,1)，方向向量 $\vec n_1=3\vec i+\vec j+2\vec k$，过点 (1,2,-1),(2,2,1) 的向量 $\vec n_2=\vec i+2\vec k$，于是所求平面法向量为 $\vec n=\vec n_1\times\vec n_2=\begin{vmatrix}\vec i&\vec j&\vec k\\3&1&2\\1&0&2\end{vmatrix}=2\vec i-4\vec j-\vec k$。由点法式得平面方程 $2(x-1)-4(y-2)-[z-(-1)]=0$，即 $2x-4y-z+5=0$。
(2) 直线 $\begin{cases}2x+y+z=3\\2x+3y-z=1\end{cases}$ 的方向向量为 $\begin{vmatrix}\vec i&\vec j&\vec k\\2&1&1\\2&3&-1\end{vmatrix}=-4\vec i+4\vec j+4\vec k$。由点法式得平面方程为 $-4(x-1)+4(y-1)+4(z-1)=0$，即 $x-y-z+1=0$。
(3) 由平面束方程知识，可设所求平面方程为 $\lambda_1(x+3y-z)+\lambda_2(x-y+z+1)=0$，即 $(\lambda_1+\lambda_2)x+(3\lambda_1-\lambda_2)y+(\lambda_2-\lambda_1)z+\lambda_2=0$ (3.1)。
(3.1) 有法向量 $\vec n_1=(\lambda_1+\lambda_2,3\lambda_1-\lambda_2,\lambda_2-\lambda_1)$。平面 $x+2z=1$ 的法向量为 $\vec n_2=(1,0,2)$。由条件知 $\vec n_1\perp\vec n_2\Rightarrow\vec n_1\cdot\vec n_2=0\Rightarrow\lambda_1+\lambda_2+2(\lambda_2-\lambda_1)=0\Rightarrow3\lambda_2-\lambda_1=0$。
取 $\lambda_1=3,\lambda_2=1$，代入(3.1)，得所求平面方程为 $4x+8y-2z+1=0$。





28. 证明：直线 $l_1$ 过点 $P_1(7,2,1)$，方向向量 $\vec n_1=3\vec i+2\vec j-2\vec k$；直线 $l_2$ 过点 $P_2(1,-2,5)$，方向向量 $\vec n_2=2\vec i-3\vec j+4\vec k$。由于 $(\vec n_1,\vec n_2,\overrightarrow{P_1P_2})=\begin{vmatrix}3&2&-2\\2&-3&4\\-6&-4&4\end{vmatrix}=0$，于是 $l_1,l_2$ 共面。
所求平面的法向量 $\vec n=\vec n_1\times\vec n_2=\begin{vmatrix}\vec i&\vec j&\vec k\\3&2&-2\\2&-3&4\end{vmatrix}=2\vec i-16\vec j-13\vec k$，又平面过点 $(1,-2,5)$，由点法式得 $2(x-1)+(-16)(y+2)-13(z-5)=0$，即 $2x-16y-13z+31=0$ 为所求平面方程。
29. 解：直线的方向向量 $\vec s=\begin{vmatrix}\vec i&\vec j&\vec k\\1&1&3\\1&-1&-1\end{vmatrix}=2\vec i+4\vec j-2\vec k$，平面法向量为 $\vec n=\vec i-\vec j-\vec k$，设夹角为 $\varphi$，则 $\sin\varphi=|\vec s\cdot\vec n|/(|\vec s||\vec n|)=|2\times1+4\times(-1)-2\times(-1)|/(|\vec s||\vec n|)=0\Rightarrow\varphi=0$，即直线与平面平行，夹角为0。
30. 解：由距离公式得 $d=\frac{|1\times1+2\times2+2\times1-10|}{\sqrt{1^2+2^2+2^2}}=1$。
31. 解：(1) 在平面 $\pi_1$ 上取一点 $P(12,0,0)$，则 $d(\pi_1,\pi_2)=d(P,\pi_2)=\frac{|12\times1-6|}{\sqrt{1^2+(-2)^2+(-2)^2}}=2$。
(2) 在 $\pi_1$ 上取一点 $P(14/3,0,0)$，则 $d(\pi_1,\pi_2)=d(P,\pi_2)=\frac{|4\times14/3-7|}{\sqrt{4^2+(-12)^2+(-6)^2}}=5/6$。
32. 解：可设平面方程为 $\pi:x+2y-2z=d$，在 $x+2y-2z=1$ 上取一点 $P(1,0,0)$，则 $d(P,\pi)=\frac{|1-d|}{\sqrt{1^2+2^2+(-2)^2}}=\frac{|1-d|}3=2\Rightarrow d=7$ 或 $d=-5$。
于是所求平面方程为 $x+2y-2z-7=0$ 或 $x+2y-2z+5=0$。


