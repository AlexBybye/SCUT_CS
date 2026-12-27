---
source_id: linear-algebra-024
course_id: linear_algebra
title: "习题"
original_file: "学科资料/线性代数/平时书后习题解答/习题1.docx"
document_role: note
year: 
locator_type: none
---

# 习题



# 习题一
1. 计算下列行列式：
(1) $\begin{vmatrix}\sin x&-\cos x\\\cos x&\sin x\end{vmatrix}=\sin^2x+\cos^2x=1$。
(2) $\begin{vmatrix}\sin x&\cos x\\\cos x&2\cos x\end{vmatrix}=2\sin x\cos x-\cos^2x=\sin2x-\cos^2x$。
(3) $\begin{vmatrix}1&2&3\\4&5&6\\7&8&9\end{vmatrix}=1\times5\times9+2\times6\times7+4\times8\times3-7\times5\times3-4\times2\times9-1\times6\times8=0$。
(4) $\begin{vmatrix}1&-1&-2\\2&0&5\\-3&-3&3\end{vmatrix}=1\times0\times3+(-1)\times5\times(-3)+(-2)\times2\times(-3)-(-2)\times0\times(-3)-2\times(-1)\times3-1\times5\times(-3)=48$。
(5) $\begin{vmatrix}x&y&y\\y&x&y\\y&y&x\end{vmatrix}=x^3+y^3+y^3-xy^2-xy^2-xy^2=x^3+2y^3-3xy^2$。
2. 证明下列等式：
(1) $\begin{vmatrix}a&b+x\\c&d+y\end{vmatrix}=a(d+y)-c(b+x)=ad-bc+ay-cx=\begin{vmatrix}a&b\\c&d\end{vmatrix}+\begin{vmatrix}a&x\\c&y\end{vmatrix}$。
(2) $\begin{vmatrix}0&b&a\\1&e&f\\0&d&c\end{vmatrix}=0\times e\times c+b\times f\times0+1\times d\times a-a\times e\times0-b\times1\times c-0\times d\times f=ad-bc=\begin{vmatrix}a&b\\c&d\end{vmatrix}$。
(3) 左=$\begin{vmatrix}a_{11}&a_{12}&a_{13}\\a_{21}&a_{22}&a_{23}\\a_{31}&a_{32}&a_{33}\end{vmatrix}=a_{11}a_{22}a_{33}+a_{12}a_{23}a_{31}+a_{13}a_{21}a_{32}-a_{13}a_{22}a_{31}-a_{12}a_{21}a_{33}-a_{11}a_{23}a_{32}$。
中=$\begin{vmatrix}a_{11}&a_{21}&a_{31}\\a_{12}&a_{22}&a_{32}\\a_{13}&a_{23}&a_{33}\end{vmatrix}=a_{11}a_{22}a_{33}+a_{21}a_{32}a_{13}+a_{31}a_{12}a_{23}-a_{31}a_{22}a_{13}-a_{21}a_{12}a_{33}-a_{11}a_{32}a_{23}=$左。
右=$-\begin{vmatrix}a_{11}&a_{12}&a_{13}\\a_{31}&a_{32}&a_{33}\\a_{21}&a_{22}&a_{23}\end{vmatrix}=-(a_{11}a_{32}a_{23}+a_{12}a_{33}a_{21}+a_{13}a_{31}a_{22}-a_{13}a_{32}a_{21}-a_{12}a_{31}a_{23}-a_{11}a_{33}a_{22})$
$=a_{11}a_{22}a_{33}+a_{12}a_{31}a_{23}+a_{13}a_{32}a_{21}-a_{11}a_{32}a_{23}-a_{12}a_{33}a_{21}-a_{13}a_{22}a_{31}$=左，故三者相等。





3. 解：
(1) $\begin{cases}3x_1+2x_2-4x_3=-6\\x_1+2x_2-x_3=3\\2x_1-x_2+x_3=17\end{cases}$
系数行列式$D=\begin{vmatrix}3&2&-4\\1&2&-1\\2&-1&1\end{vmatrix}=3\times2\times1+2\times(-1)\times2+1\times(-1)\times(-4)-2\times2\times(-4)-1\times2\times1-3\times(-1)\times(-1)=17$。
$D_1=\begin{vmatrix}-6&2&-4\\3&2&-1\\17&-1&1\end{vmatrix}=102$，$D_2=\begin{vmatrix}3&-6&-4\\1&3&-1\\2&17&1\end{vmatrix}=34$，$D_3=\begin{vmatrix}3&2&-6\\1&2&3\\2&-1&17\end{vmatrix}=119$。
于是$x_1=D_1/D=102/17=6,x_2=D_2/D=34/17=2,x_3=D_3/D=119/17=7$。
(2) $\begin{cases}2x_1-x_2=0\\5x_1-x_3=0\\-2x_2+x_3=3\end{cases}$
$D=\begin{vmatrix}2&-1&0\\5&0&-1\\0&-2&1\end{vmatrix}=2\times0\times1+(-1)\times(-1)\times0+5\times(-2)\times0-0\times0\times0-5\times(-1)\times1-2\times(-2)\times(-1)=1$。
$D_1=\begin{vmatrix}0&-1&0\\0&0&-1\\3&-2&1\end{vmatrix}=3$，$D_2=\begin{vmatrix}2&0&0\\5&0&-1\\0&3&1\end{vmatrix}=6$，$D_3=\begin{vmatrix}2&-1&0\\5&0&0\\0&-2&3\end{vmatrix}=15$。
所以$x_1=D_1/D=3,x_2=D_2/D=6,x_3=D_3/D=15$。
4. 解：
(1) 由于$\tau(1735246)=\tau(1)+\tau(2)+\tau(3)+\tau(4)+\tau(5)+\tau(6)+\tau(7)=0+3+1+2+1+1+0=8$，$\tau(1745236)=9$，因此$i=3,j=4$。
(2) 由于$\tau(246389157)=\tau(1)+\tau(2)+\cdots+\tau(9)=6+0+2+0+3+0+2+0+0=13$，因此$i=3,j=5$。
5. 解：已知$\tau(i_1i_2\cdots i_n)=m$，即$\tau(1)+\tau(2)+\cdots+\tau(n)=m$。在排列$i_1i_2\cdots i_n$中，排在1前面比1大的数有$\tau(1)$个，而$1,2,\cdots,n$中比1大的有$n-1$个数，因此排在1后面比1大的数有$n-1-\tau(1)$个；又排在2前面比2大的数有$\tau(2)$个，而$1,2,\cdots,n$中比2大的数有$n-2$个，因此排在2后面比2大的数有$n-2-\tau(2)$个，以此类推，排在$n-1$前面比$n-1$大的数有$\tau(n-1)$个，只有n比$n-1$大，因……（下页续）。





因此，排在$n-1$后面比$n-1$大的数有$1-\tau(n-1)$个，而$\tau(n)=0$。在排列$i_ni_{n-1}\cdots i_2i_1$中，排在某个数j前面比j大的数为排列$i_1i_2\cdots i_n$中排在j后面比j大的数，于是排列$i_ni_{n-1}\cdots i_2i_1$的逆序数为：
$$\tau(i_ni_{n-1}\cdots i_2i_1)=n-1-\tau(1)+n-2-\tau(2)+\cdots+1-\tau(n-1)+0=[1+2+\cdots+(n-1)]-(\tau(1)+\tau(2)+\cdots+\tau(n))=\tfrac12n(n-1)-m.$$
6. 解：
(1) $\tau(26538417)=\tau(1)+\tau(2)+\cdots+\tau(8)=6+0+2+3+1+0+1+0=13$，为奇排列。
(2) $\tau(n(n-1)\cdots21)=\tau(1)+\tau(2)+\cdots+\tau(n)=(n-1)+(n-2)+\cdots+1+0=\frac12n(n-1)$，当$n=4k$或$4k+1$时为偶排列，当$n=4k+2$或$4k+3$时为奇排列。
(3) $\tau(2n(2n-2)\cdots2(2n-1)(2n-3)\cdots1)=\tau(1)+\tau(2)+\cdots+\tau(2n)=[\tau(2n)+\tau(2n-2)+\cdots+\tau(2)]+[\tau(2n-1)+\tau(2n-3)+\cdots+\tau(1)]=[0+1+\cdots+(n-1)]+[1+3+\cdots+(2n-1)]=\frac12n(n-1)+\frac12n\times2n=\frac{n(3n-1)}2$，
当$n=4k$和$4k+3$时为偶排列，当$n=4k+1$和$4k+2$时为奇排列。
7. 解：含有因子$a_{12}a_{35}a_{41}$的项为$(-1)^{\tau(23514)}a_{12}a_{23}a_{35}a_{41}a_{54}$和$(-1)^{\tau(24513)}a_{12}a_{24}a_{35}a_{41}a_{53}$；
即$a_{12}a_{23}a_{35}a_{41}a_{54}$和$-a_{12}a_{24}a_{35}a_{41}a_{53}$。
8. 解：行列式中元素x为$|a_{ij}|$中的$a_{11},a_{23},a_{32}$，要求每项中的四个相乘因子$a_{1j_1}a_{2j_2}a_{3j_3}a_{4j_4}$中恰含有$a_{11},a_{23},a_{32}$中两个，共有以下3项：$a_{11}a_{23}a_{34}a_{42},a_{11}a_{24}a_{32}a_{43},a_{14}a_{23}a_{32}a_{41}$，于是$x^2$的系数为：
$(-1)^{\tau(1342)}a_{11}a_{23}a_{34}a_{42}+(-1)^{\tau(1423)}a_{11}a_{24}a_{32}a_{43}+(-1)^{\tau(4321)}a_{14}a_{23}a_{32}a_{41}=(-1)^2x^2\times5\times1+(-1)^2x^2\times0\times2+(-1)^6x^2\times(-1)\times2=3x^2$，故系数3。





9. 证明：由于n阶行列式中共有$n^2$个元素，已知有多于$n^2-n$个元素为0，则不为0的元素少于n个，D的展开式中每一项为n个元素乘积，至少有一元素为0，故每一项为0，从而D=0。
10. 解：
(1) $\begin{vmatrix}0&a&0&a\\b&0&0&0\\0&c&0&d\\0&0&e&0\end{vmatrix}=(-1)^{\tau(2143)}abde+(-1)^{\tau(4123)}abce=(-1)^2abde+(-1)^3abce=abe(d-c)$。
(2) $\begin{vmatrix}0&0&0&a\\0&0&0&b\\0&0&0&c\\g&f&e&d\end{vmatrix}=(-1)^{\tau(4i_1i_2i_3)}a\times0\times0\times t=0$（t为g,f,e之一）。
(3) $\begin{vmatrix}a&0&0&b\\0&a&b&0\\0&b&a&0\\b&0&0&a\end{vmatrix}=(-1)^{\tau(1234)}aaaa+(-1)^{\tau(1324)}abba+(-1)^{\tau(4231)}baab+(-1)^{\tau(4321)}bbbb=a^4-a^2b^2-a^2b^2+b^4=(a^2-b^2)^2$。
(4) $\begin{vmatrix}a_{11}&0&\cdots&0&0\\0&0&\cdots&0&a_{2n}\\\vdots&\vdots&&\vdots&\vdots\\0&0&\cdots&a_{n-1,n-1}&a_{n-1,n}\\0&a_{n2}&\cdots&a_{n,n-1}&a_{nn}\end{vmatrix}=(-1)^{\tau(1n(n-1)\cdots2)}a_{11}a_{2n}a_{3,n-1}\cdots a_{n2}=(-1)^{\frac12(n-1)(n-2)}a_{11}a_{2n}a_{3,n-1}\cdots a_{n2}$。
(5) $\begin{vmatrix}a_1&a_2&\cdots&a_{n-2}&a_{n-1}&a_n\\1&0&\cdots&0&0&0\\0&1&\cdots&0&0&0\\\vdots&\vdots&&\vdots&\vdots&\vdots\\0&0&\cdots&1&0&0\\0&0&\cdots&0&1&0\end{vmatrix}=(-1)^{\tau(n12\cdots(n-1))}a_n\times1\times1\times\cdots\times1=(-1)^{n-1}a_n$。





11. 解：
(1) $\begin{vmatrix}101&2&201\\325&6&525\\13&1&113\end{vmatrix}\xrightarrow{C_3-C_1}\begin{vmatrix}101&2&100\\325&6&200\\13&1&100\end{vmatrix}=100\begin{vmatrix}101&2&1\\325&6&2\\13&1&1\end{vmatrix}\xrightarrow{r_2-2r_1,\ r_3-r_1}100\begin{vmatrix}101&2&1\\123&2&0\\-88&-1&0\end{vmatrix}=(-1)^{1+3}100\begin{vmatrix}123&2\\-88&-1\end{vmatrix}=100(-123+176)=5300$。
(2) $\begin{vmatrix}1&2&3&4\\3&6&12&5\\0&1&3&5\\0&4&7&9\end{vmatrix}\xrightarrow{r_2-3r_1}\begin{vmatrix}1&2&3&4\\0&0&3&-7\\0&1&3&5\\0&4&7&9\end{vmatrix}=\begin{vmatrix}0&3&-7\\1&3&5\\4&7&9\end{vmatrix}\xrightarrow{r_3-4r_2}\begin{vmatrix}0&3&-7\\1&3&5\\0&-5&-11\end{vmatrix}=-\begin{vmatrix}3&-7\\-5&-11\end{vmatrix}=-(-33-35)=68$。
(3) $\begin{vmatrix}1&2&3&4\\2&3&4&1\\3&4&1&2\\4&1&2&3\end{vmatrix}\xrightarrow{r_1+r_2+r_3+r_4,\ r_1/10}10\begin{vmatrix}1&1&1&1\\2&3&4&1\\3&4&1&2\\4&1&2&3\end{vmatrix}\xrightarrow{r_2-2r_1,r_3-3r_1,r_4-4r_1}10\begin{vmatrix}1&1&1&1\\0&1&2&-1\\0&1&-2&-1\\0&-3&-2&-1\end{vmatrix}=10\begin{vmatrix}1&2&-1\\1&-2&-1\\-3&-2&-1\end{vmatrix}\xrightarrow{r_2-r_1,\ r_3+3r_1}10\begin{vmatrix}1&2&-1\\0&-4&0\\0&4&-4\end{vmatrix}=10\begin{vmatrix}-4&0\\4&-4\end{vmatrix}=160$。
(4) 设$S=1^3+2^3+3^3+4^3$（此处仅将原图反复出现的同一因子缩写为S）。
$\begin{vmatrix}1^3&2^3&3^3&4^3\\4^3&1^3&2^3&3^3\\3^3&4^3&1^3&2^3\\2^3&3^3&4^3&1^3\end{vmatrix}\xrightarrow{r_1+r_2+r_3+r_4,\ r_1/S}S\begin{vmatrix}1&1&1&1\\4^3&1^3&2^3&3^3\\3^3&4^3&1^3&2^3\\2^3&3^3&4^3&1^3\end{vmatrix}$
$\xrightarrow{r_2-4^3r_1,r_3-3^3r_1,r_4-2^3r_1}S\begin{vmatrix}1&1&1&1\\0&1^3-4^3&2^3-4^3&3^3-4^3\\0&4^3-3^3&1^3-3^3&2^3-3^3\\0&3^3-2^3&4^3-2^3&1^3-2^3\end{vmatrix}$
$=S\begin{vmatrix}1^3-4^3&2^3-4^3&3^3-4^3\\4^3-3^3&1^3-3^3&2^3-3^3\\3^3-2^3&4^3-2^3&1^3-2^3\end{vmatrix}\xrightarrow{r_1+r_3,\ C_3-C_1}S\begin{vmatrix}1^3-4^3+3^3-2^3&0&0\\4^3-3^3&1^3-3^3&2^3-4^3\\3^3-2^3&4^3-2^3&1^3-3^3\end{vmatrix}$
$=(1^3+3^3+2^3+4^3)(1^3+3^3-2^3-4^3)\begin{vmatrix}1^3-3^3&2^3-4^3\\4^3-2^3&1^3-3^3\end{vmatrix}$
$=[(1^3+3^3)^2-(2^3+4^3)^2][(1^3-3^3)^2+(2^3-4^3)^2]=(28^2-72^2)(26^2+56^2)=-16772800$。





11. (5) $\begin{vmatrix}x&x&\cdots&x&a\\x&x&\cdots&a&x\\\vdots&\vdots&&\vdots&\vdots\\x&a&\cdots&x&x\\a&x&\cdots&x&x\end{vmatrix}$，全部加到第一行，第一行各元素为$a+(n-1)x$；
$=[a+(n-1)x]\begin{vmatrix}1&1&\cdots&1&1\\x&x&\cdots&a&x\\\vdots&\vdots&&\vdots&\vdots\\x&a&\cdots&x&x\\a&x&\cdots&x&x\end{vmatrix}\xrightarrow{r_2-xr_1,r_3-xr_1,\ldots,r_n-xr_1}[a+(n-1)x]\begin{vmatrix}1&1&\cdots&1&1\\0&0&\cdots&a-x&0\\\vdots&\vdots&&\vdots&\vdots\\0&a-x&\cdots&0&0\\a-x&0&\cdots&0&0\end{vmatrix}=[a+(n-1)x](a-x)^{n-1}(-1)^{\tau(n(n-1)\cdots1)}=(-1)^{\frac12n(n-1)}(a+(n-1)x)(a-x)^{n-1}$。
(6) $D=\begin{vmatrix}x&x&\cdots&x&a\\0&0&\cdots&a&x\\\vdots&\vdots&&\vdots&\vdots\\0&a&\cdots&0&x\\a&0&\cdots&0&x\end{vmatrix}$，当$a=0$时为$\begin{vmatrix}x&x&\cdots&x&0\\0&0&\cdots&0&x\\\vdots&\vdots&&\vdots&\vdots\\0&0&\cdots&0&x\\0&0&\cdots&0&x\end{vmatrix}$（n阶）。
若$n=1,D=x$，若$n=2,D=\begin{vmatrix}x&0\\0&x\end{vmatrix}=x^2$，若$n\ge3,D=0$。
当$a\ne0$时，$D\xrightarrow{r_1-\frac xa r_2,\ r_1-\frac xa r_3,\ldots,r_1-\frac xa r_n}\begin{vmatrix}0&0&\cdots&0&a-(n-1)x^2/a\\0&0&\cdots&a&x\\\vdots&\vdots&&\vdots&\vdots\\0&a&\cdots&0&x\\a&0&\cdots&0&x\end{vmatrix}=(-1)^{\tau(n(n-1)\cdots2,1)}(a-(n-1)x^2/a)a^{n-1}=(-1)^{\frac12n(n-1)}a^{n-2}[a^2-(n-1)x^2]$。
12. 证明：
(1) $\begin{vmatrix}2&\lg4&2\lg5\\1&\cos^2\alpha&\sin^2\alpha\\-1&-\sqrt2&\frac1{\sqrt2+1}\end{vmatrix}\xrightarrow{C_2+C_3}\begin{vmatrix}2&\lg4+2\lg5&2\lg5\\1&\cos^2\alpha+\sin^2\alpha&\sin^2\alpha\\-1&-\sqrt2+\frac1{\sqrt2+1}&\frac1{\sqrt2+1}\end{vmatrix}=\begin{vmatrix}2&2&2\lg5\\1&1&\sin^2\alpha\\-1&-1&\frac1{\sqrt2+1}\end{vmatrix}=0$。





12. (2) 令三行向量$X=(x_1,x_2,x_3),Y=(y_1,y_2,y_3),Z=(z_1,z_2,z_3)$（以下行向量仅为原图逐元素相同三行矩阵的紧凑转写）。
$$\begin{vmatrix}X+Y\\Y+Z\\Z+X\end{vmatrix}\xrightarrow{r_1+r_2+r_3,r_1/2}2\begin{vmatrix}X+Y+Z\\Y+Z\\Z+X\end{vmatrix}\xrightarrow{r_2-r_1,r_3-r_1}2\begin{vmatrix}X+Y+Z\\-X\\-Y\end{vmatrix}\xrightarrow{r_1+r_2+r_3}2\begin{vmatrix}Z\\-X\\-Y\end{vmatrix}\xrightarrow{r_2/(-1),r_3/(-1),r_1\leftrightarrow r_2,r_2\leftrightarrow r_3}2\begin{vmatrix}x_1&x_2&x_3\\y_1&y_2&y_3\\z_1&z_2&z_3\end{vmatrix}.$$
(3) $\begin{vmatrix}a&2&3&\cdots&n\\1&a+1&3&\cdots&n\\1&2&a+2&\cdots&n\\\vdots&\vdots&\vdots&&\vdots\\1&2&3&\cdots&a+n-1\end{vmatrix}\xrightarrow{r_1-r_n,r_2-r_n,\ldots,r_{n-1}-r_n}\begin{vmatrix}a-1&0&0&\cdots&-(a-1)\\0&a-1&0&\cdots&-(a-1)\\0&0&a-1&\cdots&-(a-1)\\\vdots&\vdots&\vdots&&\vdots\\1&2&3&\cdots&a+n-1\end{vmatrix}\xrightarrow{C_n+C_1,C_n+C_2,\ldots,C_n+C_{n-1}}\begin{vmatrix}a-1&0&0&\cdots&0\\0&a-1&0&\cdots&0\\0&0&a-1&\cdots&0\\\vdots&\vdots&\vdots&&\vdots\\1&2&3&\cdots&a+n-1+1+2+\cdots+n-1\end{vmatrix}=(a-1)^{n-1}[a+n-1+\frac12 n(n-1)]=(a-1)^{n-1}[a+\frac{(n-1)(n+2)}2]$。
(4) 将行列式按第1列展开：
$$D_n=\begin{vmatrix}a+b&ab&0&\cdots&0&0\\1&a+b&ab&\cdots&0&0\\0&1&a+b&\cdots&0&0\\\vdots&\vdots&\vdots&&\vdots&\vdots\\0&0&0&\cdots&a+b&ab\\0&0&0&\cdots&1&a+b\end{vmatrix}=(a+b)\begin{vmatrix}a+b&ab&\cdots&0&0\\1&a+b&\cdots&0&0\\\vdots&\vdots&&\vdots&\vdots\\0&0&\cdots&a+b&ab\\0&0&\cdots&1&a+b\end{vmatrix}-\begin{vmatrix}ab&0&\cdots&0&0\\1&a+b&\cdots&0&0\\\vdots&\vdots&&\vdots&\vdots\\0&0&\cdots&a+b&ab\\0&0&\cdots&1&a+b\end{vmatrix}.$$





12. (4) $=(a+b)D_{n-1}-abD_{n-2}$，于是得递推公式：$D_n=(a+b)D_{n-1}-abD_{n-2}$。
$\Rightarrow D_n-aD_{n-1}=b(D_{n-1}-aD_{n-2})=b^2(D_{n-2}-aD_{n-3})=\cdots=b^{n-2}(D_2-aD_1)=b^{n-2}(\begin{vmatrix}a+b&ab\\1&a+b\end{vmatrix}-a(a+b))=b^n$。
$\Rightarrow D_n=aD_{n-1}+b^n=a(aD_{n-2}+b^{n-1})+b^n=a^2D_{n-2}+ab^{n-1}+b^n=\cdots=a^{n-1}D_1+\cdots+a^2b^{n-2}+ab^{n-1}+b^n=a^n+a^{n-1}b+\cdots+a^2b^{n-2}+ab^{n-1}+b^n=\sum_{i=0}^na^ib^{n-i}$。
13. 证明：(1) $a_{ji}=-a_{ij}$，取$j=i$，得$a_{ii}=-a_{ii}\Rightarrow a_{ii}=0(i=1,2,\cdots,n)$。
(2) 设n为奇数，$a_{ji}=-a_{ij}$。
$$D=\begin{vmatrix}a_{11}&a_{12}&\cdots&a_{1n}\\a_{21}&a_{22}&\cdots&a_{2n}\\\vdots&\vdots&&\vdots\\a_{n1}&a_{n2}&\cdots&a_{nn}\end{vmatrix}=\begin{vmatrix}a_{11}&a_{12}&\cdots&a_{1n}\\-a_{12}&a_{22}&\cdots&a_{2n}\\\vdots&\vdots&&\vdots\\-a_{1n}&-a_{2n}&\cdots&a_{nn}\end{vmatrix}=(-1)^n\begin{vmatrix}0&-a_{12}&\cdots&-a_{1n}\\a_{12}&0&\cdots&-a_{2n}\\\vdots&\vdots&&\vdots\\a_{1n}&a_{2n}&\cdots&0\end{vmatrix}=-\begin{vmatrix}0&a_{12}&\cdots&a_{1n}\\-a_{12}&0&\cdots&a_{2n}\\\vdots&\vdots&&\vdots\\-a_{1n}&-a_{2n}&\cdots&0\end{vmatrix}=-D\Rightarrow D=0.$$
14. 解：
(1) $\begin{vmatrix}7&49&1&1\\0&20&0&0\\-3&46&-1&5\\-2&11&-3&1\end{vmatrix}=(-1)^{2+2}20\begin{vmatrix}7&1&1\\-3&-1&5\\-2&-3&1\end{vmatrix}\xrightarrow{r_2+r_1,r_3+3r_1}20\begin{vmatrix}7&1&1\\4&0&6\\19&0&4\end{vmatrix}=-20\begin{vmatrix}4&6\\19&4\end{vmatrix}=-20(16-114)=1960$。
(2) 由拉普拉斯展开定理，
$$\begin{vmatrix}a_{11}&a_{12}&a_{13}&a_{14}\\a_{21}&a_{22}&a_{23}&a_{24}\\0&0&a_{33}&a_{34}\\0&0&a_{43}&a_{44}\end{vmatrix}=\begin{vmatrix}a_{11}&a_{12}\\a_{21}&a_{22}\end{vmatrix}(-1)^{1+2+1+2}\begin{vmatrix}a_{33}&a_{34}\\a_{43}&a_{44}\end{vmatrix}=(a_{11}a_{22}-a_{12}a_{21})(a_{33}a_{44}-a_{34}a_{43}).$$





14. (3) 将行列式按第1行展开，得：
$$\begin{vmatrix}x&0&0&\cdots&0&y\\y&x&0&\cdots&0&0\\0&y&x&\cdots&0&0\\\vdots&\vdots&\vdots&&\vdots&\vdots\\0&0&0&\cdots&x&0\\0&0&0&\cdots&y&x\end{vmatrix}=x\begin{vmatrix}x&0&\cdots&0&0\\y&x&\cdots&0&0\\\vdots&\vdots&&\vdots&\vdots\\0&0&\cdots&x&0\\0&0&\cdots&y&x\end{vmatrix}+(-1)^{1+n}y\begin{vmatrix}y&x&0&\cdots&0\\0&y&x&\cdots&0\\\vdots&\vdots&\vdots&&\vdots\\0&0&0&\cdots&x\\0&0&0&\cdots&y\end{vmatrix}=x^n+(-1)^{n+1}y^n.$$
(4) 记行列式为$D_n$，按第1列展开，得：
$$D_n=\begin{vmatrix}x&z&0&\cdots&0&0\\y&x&z&\cdots&0&0\\0&y&x&\cdots&0&0\\\vdots&\vdots&\vdots&&\vdots&\vdots\\0&0&0&\cdots&x&z\\0&0&0&\cdots&y&x\end{vmatrix}=x\begin{vmatrix}x&z&\cdots&0&0\\y&x&\cdots&0&0\\\vdots&\vdots&&\vdots&\vdots\\0&0&\cdots&x&z\\0&0&\cdots&y&x\end{vmatrix}+(-1)^{2+1}y\begin{vmatrix}z&0&\cdots&0&0\\y&x&\cdots&0&0\\\vdots&\vdots&&\vdots&\vdots\\0&0&\cdots&x&z\\0&0&\cdots&y&x\end{vmatrix}=xD_{n-1}-yzD_{n-2},$$
为递推公式。设$\alpha+\beta=x,\alpha\beta=yz$，可取$\alpha=\frac{x+\sqrt{x^2-4yz}}2,\beta=\frac{x-\sqrt{x^2-4yz}}2$，则递推公式为$D_n=(\alpha+\beta)D_{n-1}-\alpha\beta D_{n-2}$，即
$$D_n-\alpha D_{n-1}=\beta(D_{n-1}-\alpha D_{n-2})=\beta^2(D_{n-2}-\alpha D_{n-3})=\cdots=\beta^{n-2}(D_2-\alpha D_1)=\beta^{n-2}(\begin{vmatrix}x&z\\y&x\end{vmatrix}-\alpha x)=\beta^{n-2}(x^2-yz-\alpha x)=\beta^{n-2}[(\alpha+\beta)^2-\alpha\beta-\alpha(\alpha+\beta)]=\beta^n.$$
$\Rightarrow D_n=\alpha D_{n-1}+\beta^n=\alpha(\alpha D_{n-2}+\beta^{n-1})+\beta^n=\alpha^2D_{n-2}+\alpha\beta^{n-1}+\beta^n=\cdots=\alpha^{n-1}D_1+\alpha^{n-2}\beta^2+\alpha^{n-3}\beta^3+\cdots+\alpha\beta^{n-1}+\beta^n$。
当$\alpha\ne\beta$时，$D_n=\alpha^{n-1}(\alpha+\beta)+\frac{\alpha^{n-2}\beta^2}{1-\beta/\alpha}[1-(\beta/\alpha)^{n-1}]=\alpha^{n-1}(\alpha+\beta)+\frac{\alpha^{n-1}\beta^2}{\alpha-\beta}(1-\frac{\beta^{n-1}}{\alpha^{n-1}})=\frac1{\alpha-\beta}[\alpha^{n-1}(\alpha^2-\beta^2)+\alpha^{n-1}\beta^2-\beta^{n+1}]=\frac{\alpha^{n+1}-\beta^{n+1}}{\alpha-\beta}$。





代入$\alpha,\beta$的值，得：
$$D_n=\frac1{\sqrt{x^2-4yz}}\left[\left(\frac{x+\sqrt{x^2-4yz}}2\right)^{n+1}-\left(\frac{x-\sqrt{x^2-4yz}}2\right)^{n+1}\right].$$
当$\alpha=\beta$时，$D_n=\alpha^{n-1}\cdot2\alpha+(n-1)\alpha^n=(n+1)\alpha^n=(n+1)(\frac{x+\sqrt{x^2-4yz}}2)^n$。
由于$\alpha=\beta\iff x^2=4yz,\ \alpha\ne\beta\iff x^2\ne4yz$，于是：
当$x^2\ne4yz$时，$D_n=\frac1{2^{n+1}\sqrt{x^2-4yz}}[(x+\sqrt{x^2-4yz})^{n+1}-(x-\sqrt{x^2-4yz})^{n+1}]$。
当$x^2=4yz$时，$D_n=(n+1)(\frac x2)^n$。
15. 解：为范德蒙德行列式：
$$\begin{vmatrix}1&1&1&1&1\\-1&2&-3&\frac{\sqrt2}2&1\\1&4&9&\frac12&1\\-1&8&-27&\frac{\sqrt2}4&1\\1&16&81&\frac14&1\end{vmatrix}=[2-(-1)](-3-(-1))(\tfrac{\sqrt2}2-(-1))(1-(-1))(-3-2)(\tfrac{\sqrt2}2-2)(1-2)(\tfrac{\sqrt2}2-(-3))(1-(-3))(1-\tfrac{\sqrt2}2)=60(11-\sqrt2).$$
16. 解：左$\xrightarrow{C_2-C_1,C_3-C_1,C_4-C_1}\begin{vmatrix}a^2&2a+1&4a+4&6a+9\\b^2&2b+1&4b+4&6b+9\\c^2&2c+1&4c+4&6c+9\\d^2&2d+1&4d+4&6d+9\end{vmatrix}\xrightarrow{C_3-2C_2,C_4-3C_2}\begin{vmatrix}a^2&2a+1&2&6\\b^2&2b+1&2&6\\c^2&2c+1&2&6\\d^2&2d+1&2&6\end{vmatrix}=0$。
17. 解：将最后一列与前面各列依次交换，变为第1列。然后将新行列式的最后一列与前面各列依次交换，直到变为第2列，以此类推……，最后变为范德蒙德行列式
$$\begin{vmatrix}1&x&x^2&\cdots&x^{n-1}&x^n\\1&x+1&(x+1)^2&\cdots&(x+1)^{n-1}&(x+1)^n\\1&x+2&(x+2)^2&\cdots&(x+2)^{n-1}&(x+2)^n\\\vdots&\vdots&\vdots&&\vdots&\vdots\\1&x+n-1&(x+n-1)^2&\cdots&(x+n-1)^{n-1}&(x+n-1)^n\\1&x+n&(x+n)^2&\cdots&(x+n)^{n-1}&(x+n)^n\end{vmatrix}.$$
前面的符号为$(-1)^{(n-1)+(n-2)+\cdots+2+1}=(-1)^{\frac12n(n-1)}$，于是原行列式等于
$(-1)^{\frac12 n(n-1)}(x+1-x)(x+2-x)\cdots(x+n-x)(x+2-(x+1))\cdots(x+n-(x+1))\cdots(x+n-(x+n-1))$。





$$=(-1)^{\frac12n(n-1)}n!(n-1)!\cdots2!\,1!=(-1)^{\frac12n(n-1)}\prod_{i=1}^n i!.$$
18. 解：
(1) $D=\begin{vmatrix}1&3&2\\2&1&4\\3&2&1\end{vmatrix}\xrightarrow{r_2-2r_1,\ r_3-3r_1}\begin{vmatrix}1&3&2\\0&-5&0\\0&-7&-5\end{vmatrix}=\begin{vmatrix}-5&0\\-7&-5\end{vmatrix}=25$。
$D_1=\begin{vmatrix}7&3&2\\6&1&4\\4&2&1\end{vmatrix}=-3,\ D_2=\begin{vmatrix}1&7&2\\2&6&4\\3&4&1\end{vmatrix}=40,\ D_3=\begin{vmatrix}1&3&7\\2&1&6\\3&2&4\end{vmatrix}=29$。
$\Rightarrow x_1=D_1/D=-3/25,\ x_2=D_2/D=40/25=8/5,\ x_3=D_3/D=29/25$。
(2) $D=\begin{vmatrix}3&1&2&0\\0&5&1&4\\4&0&2&1\\2&1&0&1\end{vmatrix}\xrightarrow{r_3-r_4,\ r_2-4r_4}\begin{vmatrix}3&1&2&0\\-8&1&1&0\\2&-1&2&0\\2&1&0&1\end{vmatrix}=\begin{vmatrix}3&1&2\\-8&1&1\\2&-1&2\end{vmatrix}\xrightarrow{r_1+r_3,\ r_2+r_3}\begin{vmatrix}5&0&4\\-6&0&3\\2&-1&2\end{vmatrix}=(-1)^{3+2}(-1)\begin{vmatrix}5&4\\-6&3\end{vmatrix}=15-(-24)=39$。
$D_1=\begin{vmatrix}0&1&2&0\\1&5&1&4\\0&0&2&1\\1&1&0&1\end{vmatrix}=13,\ D_2=\begin{vmatrix}3&0&2&0\\0&1&1&4\\4&0&2&1\\2&1&0&1\end{vmatrix}=13,\ D_3=\begin{vmatrix}3&1&0&0\\0&5&1&4\\4&0&0&1\\2&1&1&1\end{vmatrix}=-26,\ D_4=\begin{vmatrix}3&1&2&0\\0&5&1&1\\4&0&2&0\\2&1&0&1\end{vmatrix}=0$。
于是 $x_1=D_1/D=13/39=1/3,\ x_2=D_2/D=13/39=1/3,\ x_3=D_3/D=-26/39=-2/3,\ x_4=D_4/D=0$。
(3) $D=\begin{vmatrix}1&6&2&-1&1\\1&-2&-1&0&0\\2&0&-3&1&3\\0&0&1&0&2\\0&1&1&-3&0\end{vmatrix}\xrightarrow{C_5-2C_3}\begin{vmatrix}1&6&2&-1&-3\\1&-2&-1&0&2\\2&0&-3&1&9\\0&0&1&0&0\\0&1&1&-3&-2\end{vmatrix}=(-1)^{4+3}\begin{vmatrix}1&6&-1&-3\\1&-2&0&2\\2&0&1&9\\0&1&-3&-2\end{vmatrix}\xrightarrow{r_2-r_1,\ r_3-2r_1}-\begin{vmatrix}1&6&-1&-3\\0&-8&1&5\\0&-12&3&15\\0&1&-3&-2\end{vmatrix}=-\begin{vmatrix}-8&1&5\\-12&3&15\\1&-3&-2\end{vmatrix}\xrightarrow{r_2-3r_1}-\begin{vmatrix}-8&1&5\\12&0&0\\1&-3&-2\end{vmatrix}=-12(-1)^{2+1}\begin{vmatrix}1&5\\-3&-2\end{vmatrix}=12(-2+15)=156\ne0$。
由于齐次线性方程组的系数行列式不为0，因此方程组只有零解，即 $x_1=x_2=x_3=x_4=x_5=0$。





19. 证明：对 n 用数学归纳法证明。
当 n=1 时，$\begin{vmatrix}a_{11}&0&\cdots&0\\c_{11}&b_{11}&\cdots&b_{1m}\\\vdots&\vdots&&\vdots\\c_{m1}&b_{m1}&\cdots&b_{mm}\end{vmatrix}=a_{11}\begin{vmatrix}b_{11}&\cdots&b_{1m}\\\vdots&&\vdots\\b_{m1}&\cdots&b_{mm}\end{vmatrix}$，结论成立。
设对 n-1 时成立，即左上角为 n-1 阶行列式成立。对 n，即左上角为 n 阶行列式时，
$$\begin{vmatrix}a_{11}&a_{12}&\cdots&a_{1n}&0&\cdots&0\\a_{21}&a_{22}&\cdots&a_{2n}&0&\cdots&0\\\vdots&\vdots&&\vdots&\vdots&&\vdots\\a_{n1}&a_{n2}&\cdots&a_{nn}&0&\cdots&0\\c_{11}&\cdots&&c_{1n}&b_{11}&\cdots&b_{1m}\\\vdots&&&\vdots&\vdots&&\vdots\\c_{m1}&\cdots&&c_{mn}&b_{m1}&\cdots&b_{mm}\end{vmatrix}$$
按第一行展开，等于
$$a_{11}\begin{vmatrix}a_{22}&\cdots&a_{2n}&0&\cdots&0\\\vdots&&\vdots&&&\\a_{n2}&\cdots&a_{nn}&0&\cdots&0\\c_{12}&\cdots&c_{1n}&b_{11}&\cdots&b_{1m}\\\vdots&&\vdots&\vdots&&\vdots\\c_{m2}&\cdots&c_{mn}&b_{m1}&\cdots&b_{mm}\end{vmatrix}$$
$$+a_{12}(-1)^{1+2}\begin{vmatrix}a_{21}&a_{23}&\cdots&a_{2n}&0&\cdots&0\\\vdots&\vdots&&\vdots&&&\\a_{n1}&a_{n3}&\cdots&a_{nn}&0&\cdots&0\\c_{11}&c_{13}&\cdots&c_{1n}&b_{11}&\cdots&b_{1m}\\\vdots&\vdots&&\vdots&\vdots&&\vdots\\c_{m1}&c_{m3}&\cdots&c_{mn}&b_{m1}&\cdots&b_{mm}\end{vmatrix}+\cdots$$
$$+a_{1n}(-1)^{1+n}\begin{vmatrix}a_{21}&\cdots&a_{2,n-1}&0&\cdots&0\\\vdots&&\vdots&\vdots&&\vdots\\a_{n1}&\cdots&a_{n,n-1}&0&\cdots&0\\c_{11}&\cdots&c_{1,n-1}&b_{11}&\cdots&b_{1m}\\\vdots&&\vdots&\vdots&&\vdots\\c_{m1}&\cdots&c_{m,n-1}&b_{m1}&\cdots&b_{mm}\end{vmatrix}.$$
由归纳假设，上式等于
$$a_{11}\begin{vmatrix}a_{22}&\cdots&a_{2n}\\\vdots&&\vdots\\a_{n2}&\cdots&a_{nn}\end{vmatrix}|B|+a_{12}(-1)^{1+2}\begin{vmatrix}a_{21}&a_{23}&\cdots&a_{2n}\\\vdots&\vdots&&\vdots\\a_{n1}&a_{n3}&\cdots&a_{nn}\end{vmatrix}|B|+\cdots+a_{1n}(-1)^{1+n}\begin{vmatrix}a_{21}&\cdots&a_{2,n-1}\\\vdots&&\vdots\\a_{n1}&\cdots&a_{n,n-1}\end{vmatrix}|B|$$
$$=\left[a_{11}\begin{vmatrix}a_{22}&\cdots&a_{2n}\\\vdots&&\vdots\\a_{n2}&\cdots&a_{nn}\end{vmatrix}+a_{12}(-1)^{1+2}\begin{vmatrix}a_{21}&a_{23}&\cdots&a_{2n}\\\vdots&\vdots&&\vdots\\a_{n1}&a_{n3}&\cdots&a_{nn}\end{vmatrix}+\cdots+a_{1n}(-1)^{1+n}\begin{vmatrix}a_{21}&\cdots&a_{2,n-1}\\\vdots&&\vdots\\a_{n1}&\cdots&a_{n,n-1}\end{vmatrix}\right]\begin{vmatrix}b_{11}&\cdots&b_{1m}\\\vdots&&\vdots\\b_{m1}&\cdots&b_{mm}\end{vmatrix}.$$





$$=\begin{vmatrix}a_{11}&a_{12}&\cdots&a_{1n}\\a_{21}&a_{22}&\cdots&a_{2n}\\\vdots&\vdots&&\vdots\\a_{n1}&a_{n2}&\cdots&a_{nn}\end{vmatrix}\begin{vmatrix}b_{11}&\cdots&b_{1m}\\\vdots&&\vdots\\b_{m1}&\cdots&b_{mm}\end{vmatrix},$$
得证。
20. 解：齐次线性方程组有非零解，则它的系数行列式 $D=\begin{vmatrix}\lambda&1&1\\1&\lambda&2\\\lambda^2&1&\lambda\end{vmatrix}=0$。
而 $D\xrightarrow{C_2-C_3,\ C_1-\lambda C_3}\begin{vmatrix}0&0&1\\1-2\lambda&\lambda-2&2\\0&1-\lambda&\lambda\end{vmatrix}=\begin{vmatrix}1-2\lambda&\lambda-2\\0&1-\lambda\end{vmatrix}=(1-2\lambda)(1-\lambda)$。
因此，当 $\lambda=1$ 或 $\lambda=1/2$ 时，方程组有非零解。
21. 证明：（题目改为存在唯一的次数为 n-1 的多项式）
设 n-1 次多项式 $f(x)=c_1+c_2x+c_3x^2+\cdots+c_nx^{n-1}$。
由 $f(a_i)=b_i\ (1\le i\le n)$，得关于 $c_1,c_2,\cdots,c_n$ 的线性方程组：
$$\begin{cases}c_1+c_2a_1+c_3a_1^2+\cdots+c_na_1^{n-1}=b_1,\\c_1+c_2a_2+c_3a_2^2+\cdots+c_na_2^{n-1}=b_2,\\\cdots\\c_1+c_2a_n+c_3a_n^2+\cdots+c_na_n^{n-1}=b_n.\end{cases}\tag{1}$$
其系数行列式 $D=\begin{vmatrix}1&a_1&a_1^2&\cdots&a_1^{n-1}\\1&a_2&a_2^2&\cdots&a_2^{n-1}\\\vdots&\vdots&\vdots&&\vdots\\1&a_n&a_n^2&\cdots&a_n^{n-1}\end{vmatrix}$（范德蒙德行列式）$=\prod_{1\le j<i\le n}(a_i-a_j)\ne0$，由克拉默法则知方程组(1)关于 $c_1,c_2,\cdots,c_n$ 有唯一解，于是存在唯一的 n-1 次多项式，使得 $f(a_i)=b_i\ (1\le i\le n)$。


