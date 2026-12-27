---
source_id: information-security-mathematics-003
course_id: information_security_mathematics
title: "06信安B"
original_file: "学科资料/信息安全数学基础/06信安B.pdf"
document_role: note
year: 
locator_type: page
---

# 06信安B

<!-- page: 1 -->



# 华南理工大学期末考试《信息安全数学基础》试卷B
诚信应考，考试作弊将带来严重后果！
注意事项：1. 考前请将密封线内填写清楚；2. 所有答案请直接答在试卷上；3. 考试形式：闭卷；4. 本试卷共四大题，满分100分，考试时间120分钟。
|题号|一|二|三|四|总分|
|---|---|---|---|---|---|
|得分||||||
|评卷人||||||
## 一、选择题（每题2分，共20分）
1.(2) 2.(3) 3.(3) 4.(3) 5.(2) 6.(2) 7.(4) 8.(3) 9.(4) 10.(2)
## 二、填空题（每题2分，共20分）
1. 设m是正整数，a是满足 $a\mid m$ 的整数，则一次同余式 $ax\equiv b\pmod m$ 有解的充分必要条件是 $(a,m)\mid b$。当同余式 $ax\equiv b\pmod m$ 有解时，其解数为 $d=(a,m)$。
2. 设m是正整数，则m个数0,1,2,…,m−1中与m互素的整数的个数叫做m的欧拉（Euler）函数，记做 $\varphi(m)$。
3. 设m是正整数，若同余式 $x^2\equiv a\pmod m,\ (a,m)=1$ 有解，则a叫模m的平方剩余。
4. 设a,b是正整数，且有素因数分解 $a=p_1^{\alpha_1}p_2^{\alpha_2}\cdots p_s^{\alpha_s},\alpha_i\ge0,i=1,2,\ldots,s$，$b=p_1^{\beta_1}p_2^{\beta_2}\cdots p_s^{\beta_s},\beta_i\ge0,i=1,2,\ldots,s$，则 $(a,b)=p_1^{\min(\alpha_1,\beta_1)}p_2^{\min(\alpha_2,\beta_2)}\cdots p_s^{\min(\alpha_s,\beta_s)}$，$[a,b]=p_1^{\max(\alpha_1,\beta_1)}p_2^{\max(\alpha_2,\beta_2)}\cdots p_s^{\max(\alpha_s,\beta_s)}$。
5. 如果a对模m的指数是 $\varphi(m)$，则a叫做模m的原根。
6. 设m是一个正整数，若 $r_1,r_2,\ldots,r_{\varphi(m)}$ 是 $\varphi(m)$ 个与m互素的整数，并且两两模m不同余，则 $r_1,r_2,\ldots,r_{\varphi(m)}$ 是模m的一个简化剩余系。
7. Wilson定理：设p是一个素数，则 $(p-1)!\equiv-1\pmod p$。
8. 2007年1月18日是星期四，第 $2^{20070118}$ 天是星期三。
9. （中国剩余定理）设 $m_1,\ldots,m_k$ 是k个两两互素的正整数，则对任意的整〔续下页〕



<!-- page: 2 -->



〔续上页〕数 $b_1,\ldots,b_k$ 同余式组 $x\equiv b_1\pmod{m_1},\ldots,x\equiv b_k\pmod{m_k}$ 有唯一解。令 $m=m_1\cdots m_k,m=m_iM_i,i=1,\ldots,k$，则同余式组的解为 $x\equiv M'_1M_1b_1+\cdots+M'_kM_kb_k\pmod m$，其中 $M'_iM_i\equiv1\pmod{m_i},i=1,2,\ldots,k$。
10. 正整数n有标准因数分解式为 $n=p_1^{\alpha_1}\cdots p_k^{\alpha_k}$，则n的欧拉函数
$$\varphi(n)=n\prod_{p\mid n}(1-\frac1p)=n(1-\frac1{p_1})(1-\frac1{p_2})\cdots(1-\frac1{p_k}).$$
## 三、证明题（写出详细证明过程）（每题5分，共20分）
1. 证明：如果正整数a,b满足 $(a,b)=1$，则 $(a^n,b^n)=1$。
证明：(i)由1.4节定理1：若 $(a,c)=1$，则 $(ab,c)=(b,c)$。从而 $(a^2,b)=(aa,b)=(a,b)=1$，以此类推
$$(a^n,b)=(aa^{n-1},b)=(a^{n-1},b)=(aa^{n-2},b)=(a^{n-2},b)=\cdots=(a^2,b)=(aa,b)=(a,b)=1.$$
$(b,a^n)=(a^n,b)=1$，类似的
$$(b^n,a^n)=(bb^{n-1},a^n)=(b^{n-1},a^n)=(bb^{n-2},a^n)=(b^{n-2},a^n)=\cdots=(b^2,a^n)=(bb,a^n)=(b,a^n)=1.$$
2. 证明：设m是一个正整数，$a\equiv b\pmod m$，则 $(a,m)=(b,m)$。
证 设 $a\equiv b\pmod m$，则存在整数k使得 $a=b+mk$，根据1.3定理3，有 $(a,m)=(b,m)$。
3. 设m是一个正整数，a满足 $(a,m)=1$，则存在整数 $a'$，$1\le a'<m$ 使〔续下页〕



<!-- page: 3 -->



〔续上页〕得 $aa'\equiv1\pmod m$。
证法一：（存在性证明）因为 $(a,m)=1$，根据定理3，x遍历模m的一个最小简化剩余系时，ax也遍历模m的一个简化剩余系。因此，存在整数 $x=a',1\le a'<m$ 使得 $aa'$ 属于1的剩余类，即 $aa'\equiv1\pmod m$。
证法二：（构造性证明）因为 $(a,m)=1$，根据1.3定理5，运用广义欧几里得除法，存在整数s,t使得 $sa+tm=(a,m)=1$。因此，令 $a'\equiv s\pmod m$ 满足 $(sa+tm)\equiv(aa'+tm)\equiv aa'\equiv1\pmod m$。
4. 设p,q是两个不同的奇素数，$n=pq$，a是与pq互素的整数。整数e和d满足 $(e,\varphi(n))=1,ed\equiv1\pmod{\varphi(n)},1<e<\varphi(n),1\le d<\varphi(n)$。
证明：对任意整数c，$1\le c<n$，若 $a^e\equiv c\pmod n$，则有 $c^d\equiv a\pmod n$。
证明 因为 $(e,\varphi(n))=1$，根据2.3定理4，存在整数d，$1\le d<\varphi(n)$，使得 $ed\equiv1\pmod{\varphi(n)}$。因此，存在一个正整数k使得 $ed=1+k\varphi(n)$。现在，根据定理1，得到 $a^{\varphi(p)}\equiv1\pmod p$；两端作 $k(\varphi(n)/\varphi(p))$ 次幂，并乘以a得到 $a^{1+k\varphi(n)}\equiv a\pmod p$，即 $a^{ed}\equiv a\pmod p$。同理，$a^{ed}\equiv a\pmod q$。因为p和q是不同的素数，根据2.1定理12，$a^{ed}\equiv a\pmod n$。因此，$c^d\equiv(a^e)^d\equiv a\pmod n$。



<!-- page: 4 -->



## 四、计算题（写出详细计算过程）（每题5分，共20分）
1. 计算整数120,150,210,35的最大公因数和最小公倍数：[120,150,210,35]和(120,150,210,35)。
解 $[120,150,210,35]=4200$；$(120,150,210,35)=5$。
2. 设 $a=-1859,b=1573$，运用广义欧几里得除法：（1）计算 $(a,b)$；（2）求整数s,t使得 $sa+tb=(a,b)$。
（下列为原图给出的计算，所用数与题目不一致。）
$737=1\cdot635+102,\quad102=737-1\cdot635$；
$635=6\cdot102+23,\quad23=635-6\cdot102$；
$102=4\cdot23+10,\quad10=102-4\cdot23$；
$23=2\cdot10+3,\quad3=23-2\cdot10$；
$10=3\cdot3+1,\quad1=10-3\cdot3$。
$$\begin{aligned}1&=10-3\cdot3\\&=(102-4\cdot23)-3(23-2\cdot10)\\&=102-7\cdot23+6\cdot10\\&=102-7\cdot23+6(102-4\cdot23)\\&=7\cdot102-31\cdot23\\&=7\cdot102-31(635-6\cdot103)\\&=193\cdot102-31\cdot635.\end{aligned}$$



<!-- page: 5 -->



$=193(737-1\cdot635)-31\cdot635=193\cdot737-224\cdot635$。
所以 $s=193,t=-224$，使得 $193\cdot737+(-224)\cdot635=1$。
3. 用欧拉定理和模重复平方计算法计算 $2^{1000000}(\bmod77)$。
解法一：利用2.4定理1（Euler定理）及模重复平方计算法直接计算。因为 $77=7\cdot11,\varphi(77)=\varphi(7)\varphi(11)=60$，所以由2.4定理1（Euler定理），$2^{60}\equiv1\pmod{77}$。又 $1000000=16666\cdot60+40$，所以 $2^{1000000}=(2^{60})^{16666}\cdot2^{40}\equiv2^{40}\pmod{77}$。
设 $m=77,b=2$，令 $a=1$，将40写成二进制，$40=2^3+2^5$。
运用模重复平方法，依次计算如下：
（1）$n_0=0$，计算 $a_0=a=1,b_1\equiv b^2\equiv4\pmod{77}$。
（2）$n_1=0$，计算 $a_1=a_0=1,b_2\equiv b_1^2\equiv16\pmod{77}$。
（3）$n_2=0$，计算 $a_2=a_1=1,b_3\equiv b_2^2\equiv25\pmod{77}$。
（4）$n_3=1$，计算 $a_3\equiv a_2b_3\equiv25,b_4\equiv b_3^2\equiv9\pmod{77}$。
（5）$n_4=0$，计算 $a_4=a_3\equiv25,b_5\equiv b_4^2\equiv4\pmod{77}$。



<!-- page: 6 -->



（6）$n_5=1$，计算 $a_5\equiv a_4b_5\equiv23\pmod{77}$。最后，计算出 $2^{1000000}\equiv23\pmod{77}$。
解法二：令 $x=2^{1000000}$，因为 $77=7\cdot11$，所以，计算 $x=2^{1000000}(\bmod77)$ 等价于求解同余式组 $x\equiv b_1\pmod7,x\equiv b_2\pmod{11}$。
因为Euler定理给出 $2^{\varphi(7)}=2^6\equiv1\pmod7$，以及 $1000000=166666\cdot6+4$，所以 $b_1\equiv2^{1000000}=(2^6)^{166666}\cdot2^4\equiv2\pmod7$。
类似地，因为 $2^{\varphi(11)}=2^{10}\equiv1\pmod{11}$，$1000000=100000\cdot10$，所以 $b_2\equiv2^{1000000}=(2^{10})^{1000000}\equiv1\pmod{11}$。
$x\equiv2\pmod7,x\equiv1\pmod{11}$。
令 $m_1=7,m_2=11,m=m_1m_2=77$，$M_1=m_2=11,M_2=m_1=7$。
分别求解同余式 $M'_1\cdot11\equiv1\pmod7,M'_2\cdot7\equiv1\pmod{11}$，得到 $M'_1=2,M'_2=8$。
故 $x\equiv2\cdot11\cdot2+8\cdot7\cdot1=100\equiv23\pmod{77}$。
因此 $2^{100000000}\equiv23\pmod{77}$（末指数原图如此）。


