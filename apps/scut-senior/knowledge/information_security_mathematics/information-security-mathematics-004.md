---
source_id: information-security-mathematics-004
course_id: information_security_mathematics
title: "07信安A"
original_file: "学科资料/信息安全数学基础/07信安A.pdf"
document_role: note
year: 
locator_type: page
---

# 07信安A

<!-- page: 1 -->



# 华南理工大学期末考试《信息安全数学基础》试卷A—答案
诚信应考，考试作弊将带来严重后果！
注意事项：1. 考前请将密封线内填写清楚；2. 所有答案请直接答在试卷上；3. 考试形式：闭卷；4. 本试卷共四大题，满分100分，考试时间120分钟。
|题号|一|二|三|四|总分|
|---|---|---|---|---|---|
|得分||||||
|评卷人||||||
## 一、选择题（每题2分，共20分）
1.(4) 2.(3) 3.(3) 4.(2) 5.(4) 6.(1) 7.(1) 8.(1) 9.(4) 10.(3)。
2. 42897/18644=2…5609，18644/5609=3…1817，5609/1717=3…158，1817/158=11…79，158/79=2…0，到79时除尽，因此最大公约数为79。
## 二、填空题（每题2分，共20分）
1. 设m是正整数，a是满足 $a\mid m$ 的整数，则一次同余式 $ax\equiv b\pmod m$ 有解的充分必要条件是 $(a,m)\mid b$。当同余式有解时，其解数为 $d=(a,m)$。
2. 设m是正整数，则m个数0,1,2,…,m−1中与m互素的整数的个数叫做m的欧拉（Euler）函数，记做 $\varphi(m)$。
3. 整数 $2t+1$ 和 $2t-1$ 的最大公因数 $(2t+1,2t-1)=1$。
4. 设a,b是正整数，且有素因数分解 $a=p_1^{\alpha_1}p_2^{\alpha_2}\cdots p_s^{\alpha_s},\alpha_i\ge0,i=1,2,\ldots,s$，$b=p_1^{\beta_1}p_2^{\beta_2}\cdots p_s^{\beta_s},\beta_i\ge0,i=1,2,\ldots,s$，则 $(a,b)=p_1^{\min(\alpha_1,\beta_1)}p_2^{\min(\alpha_2,\beta_2)}\cdots p_s^{\min(\alpha_s,\beta_s)}$，$[a,b]=p_1^{\max(\alpha_1,\beta_1)}p_2^{\max(\alpha_2,\beta_2)}\cdots p_s^{\max(\alpha_s,\beta_s)}$。
5. 设n是正整数，$\varphi(d)$ 是d的欧拉函数。则 $\sum_{d\mid n}\varphi(d)=n$。
6. 设m是一个正整数，a是满足 $(a,m)=1$ 的整数，则存在整数 $a',1\le a'<m$，使得 $aa'\equiv1\pmod m$。
7. $7^{222}$ 的个位数（即 $7^{222}\bmod(10)$）是9。



<!-- page: 2 -->



8. （中国剩余定理）设 $m_1,\ldots,m_k$ 是k个两两互素的正整数，则对任意的整数 $b_1,\ldots,b_k$ 同余式组
$$\begin{cases}x\equiv b_1\pmod{m_1}\\\vdots\\x\equiv b_k\pmod{m_k}\end{cases}$$
有唯一解。令 $m=m_1\cdots m_k,m=m_iM_i,i=1,\ldots,k$，则同余式组的解为 $x\equiv M'_1M_1b_1+\cdots+M'_kM_kb_k\pmod m$，其中 $M'_iM_i\equiv1\pmod{m_i},i=1,2,\ldots,k$。
9. 正整数n有标准因数分解式为 $n=p_1^{\alpha_1}\cdots p_k^{\alpha_k}$，则n的欧拉函数 $\varphi(n)=n\prod_{p\mid n}(1-1/p)=n(1-1/p_1)(1-1/p_2)\cdots(1-1/p_k)$。
10. 设m是一个正整数，$ad\equiv bd\pmod m$。如果 $(d,m)=1$，则 $a\equiv b\pmod m$。
## 三、证明题（写出详细证明过程）（共30分）
1. 证明：如果m和n是互素的大于1的整数，则 $m^{\varphi(n)}+n^{\varphi(m)}\equiv1\pmod{mn}$。（7分）
证明 根据欧拉定理 $m^{\varphi(n)}\equiv1\pmod n$，又 $n^{\varphi(m)}\equiv0\pmod n$，根据2.1节定理4，$m^{\varphi(n)}+n^{\varphi(m)}\equiv1\pmod n$（1）。
类似的，根据欧拉定理 $n^{\varphi(m)}\equiv1\pmod m$，又 $m^{\varphi(n)}\equiv0\pmod m$，根据2.1节定理4，$m^{\varphi(n)}+n^{\varphi(m)}\equiv1\pmod m$（2）。
由(1)和(2)，m和n是互素，以及根据2.1节定理12得 $m^{\varphi(n)}+n^{\varphi(m)}\equiv1\pmod{[n,m]}$，即 $m^{\varphi(n)}+n^{\varphi(m)}\equiv1\pmod{nm}$。
2. 证明：如果 $a^k\equiv b^k\pmod m,a^{k+1}\equiv b^{k+1}\pmod m$，a,b,k,m是整数，$k>$〔续下页，原图高亮〕



<!-- page: 3 -->



〔续上页，原图高亮〕$0$，并且 $(a,m)=1$，那么 $a\equiv b\pmod m$。（7分）
证明：由 $a^k\equiv b^k\pmod m$ 得 $b^k=a^k+cm$。两边同时乘以b得 $b^{k+1}=(a^k+cm)b=a^kb+cmb$（1）。
由已知条件 $a^{k+1}\equiv b^{k+1}\pmod m$ 得 $b^{k+1}=a^{k+1}+dm$（2）。
由(1)和(2)得 $a^{k+1}+dm=a^kb+cmb$，即 $a^{k+1}-a^kb=cmb-dm=(cb-d)m$，$a^k(a-b)=(cb-d)m$。
由 $(a,m)=1$ 知 $(a^k,m)=1$，所以必有 $m\mid(a-b)$，即 $a\equiv b\pmod m$。
3. 设a和b是整数，n是正整数，证明 $(a\times b)\bmod n=((a\bmod n)\times(b\bmod n))\bmod n$。（7分）
证明：令 $a\bmod n=r_1,0\le r_1<n,b\bmod n=r_2,0\le r_2<n$，则存在整数 $q_1,q_2$ 使得 $a=nq_1+r_1,b=nq_2+r_2$。令 $((a\bmod n)\times(b\bmod n))\bmod n=r,0\le r<n$，则存在整数q使得 $(a\bmod n)\times(b\bmod n)=nq+r$，即 $r_1\times r_2=nq+r$。所以
$$\begin{aligned}a\times b&=(nq_1+r_1)(nq_2+r_2)\\&=nq_1\times nq_2+nq_1\times r_1+nq_2\times r_2+r_1\times r_2\\&=(q_1\times nq_2+q_1\times r_1+q_2\times r_2+q)n+r,\quad0\le r<m.\end{aligned}$$
由此知 $(a\times b)\bmod n=r=((a\bmod n)\times(b\bmod n))\bmod n$。（上式按原图）
4. 设p,q是两个不同的奇素数，$n=pq$，a是与pq互素的整数。整数e和d满足 $(e,\varphi(n))=1,ed\equiv1\pmod{\varphi(n)},1<e<\varphi(n),1\le d<\varphi(n)$。
证明：对任意整数c，$1\le c<n$，若 $a^e\equiv c\pmod n$，则有 $c^d\equiv a\pmod n$。（12分）
证明：〔下页续〕



<!-- page: 4 -->



因为 $(e,\varphi(n))=1$，根据2.3定理4，存在整数d，$1\le d<\varphi(n)$，使得 $ed\equiv1\pmod{\varphi(n)}$。因此，存在一个正整数k使得 $ed=1+k\varphi(n)$。
由a与 $n=pq$ 互素知，$(a,p)=1$，根据Euler定理，$a^{\varphi(p)}\equiv1\pmod p$。两端作 $k(\varphi(n)/\varphi(p))$ 次幂得 $a^{k\varphi(n)}\equiv1\pmod p$。两端乘以a得到 $a^{1+k\varphi(n)}\equiv a\pmod p$，即 $a^{ed}\equiv a\pmod p$。
同理 $a^{ed}\equiv a\pmod q$。因为p和q是不同的素数，根据2.1定理12，$a^{ed}\equiv a\pmod n$。因此 $c^d\equiv(a^e)^d\equiv a\pmod n$。
5. 在整数集Z上定义运算 $a\circ b=a+b-2,\forall a,b\in Z$，证明：整数集Z关于运算“∘”构成群。（7分）
证明：（1）$\forall a,b\in Z,a\circ b=a+b-2\in Z$，∘是Z上的代数运算。
（2）$\forall a,b,z\in Z,(a\circ b)\circ z=(a+b-2)\circ z=(a+b-2)+z-2=a+b+z-4$。同理 $(a\circ b)\circ z=a\circ(b\circ z)$，结合律成立。
（3）设e是单位元，$\forall a\in Z,a\circ e=e\circ a=a$，即 $a+e-2=e+a-2=a,e=2$。
（4）$\forall a\in Z$，设a的逆元是b，$a\circ b=b\circ a=e$，即 $a+b-2=b+a-2=2$。所以 $a^{-1}=b=4-a$。所以 $\langle Z,\circ\rangle$ 构成群。
## 四、计算题（写出详细计算过程）（共30分）
1. 用中国剩余定理及模重复平方法计算 $312^{13}(\bmod667)$。（10分）
解：运用中国剩余定理及模重复平方法。



<!-- page: 5 -->



令 $x=312^{13}$，因为 $667=23\cdot29$，所以计算 $x(\bmod667)$ 等价于求解同余式组 $x\equiv b_1\pmod{23},x\equiv b_2\pmod{29}$。
由模重复平方法，计算 $b_1\equiv312^{13}\pmod{23}$，$n=23,b=312$，令 $a=1$。将13写成二进制 $13=1+2^2+2^3$。
运用模重复平方法，依次计算如下：
（1）$n_0=1$，$a_0=ab\equiv13,b_1\equiv b^2\equiv8\pmod{23}$；
（2）$n_1=0$，$a_1=a_0=13,b_2\equiv b_1^2\equiv18\pmod{23}$；
（3）$n_2=1$，$a_2\equiv a_1b_2\equiv4,b_3\equiv b_2^2\equiv2\pmod{23}$；
（4）$n_3=1$，$a_3\equiv a_2b_3\equiv8\pmod{23}$。
所以 $b_1\equiv312^{13}\equiv8\pmod{23}$。
类似的计算 $b_2\equiv312^{13}\pmod{29}$，$n=29,b=312$，令 $a=1$。将13写成二进制 $13=1+2^2+2^3$。
运用模重复平方法，依次计算如下：
（1）$n_0=1$，$a_0=ab\equiv22,b_1\equiv b^2\equiv20\pmod{29}$；
（2）$n_1=0$，$a_1=a_0=22,b_2\equiv b_1^2\equiv23\pmod{29}$；
（3）$n_2=1$，$a_2\equiv a_1b_2\equiv13,b_3\equiv b_2^2\equiv7\pmod{29}$；
（4）$n_3=1$，$a_3\equiv a_2b_3\equiv4\pmod{29}$。
所以 $b_2\equiv312^{13}\equiv4\pmod{29}$。
求解同余式组 $x\equiv8\pmod{23},x\equiv4\pmod{29}$。令 $m_1=23,m_2=29,m=m_1m_2=667$。



<!-- page: 6 -->



$M_1=m_2=29,M_2=m_1=23$。
分别求解同余式 $29M'_1\equiv1\pmod{23},23M'_2\equiv1\pmod{29}$。
由 $29=1\cdot23+6,23=4\cdot6-1$ 得
$1=-23+4\cdot6=(-1)\cdot23+4(29-1\cdot23)=4\cdot29+(-5)\cdot23$。
所以 $M'_1=4,M'_2=-5$。
故 $x\equiv4\cdot29\cdot8+(-5)\cdot23\cdot4\equiv468\pmod{667}$。
因此 $312^{13}\equiv468\pmod{667}$。
2. 设 $a=822916,b=1107$，运用广义欧几里得除法计算 $(a,b)$ 并求整数s和t，使得 $sa+tb=(a,b)$。（10分）
解：
$882916=743\times1107+415$；
$1107=2\times415+277$；
$415=1\times277+138$；
$277=2\times138+1$。
所以 $(822916,1107)=1$。
$$\begin{aligned}1&=277-2\times138\\&=277-2(415-1\times277)\\&=3\times277-2\times415\\&=3(1107-2\times415)-2\times415\\&=3\times1107-8\times415\\&=3\times1107-8(822916-743\times1107)\\&=-8\times822916+5945\times1107.\end{aligned}$$
所以 $s=-8,t=5947$。（原图首式、末式数字有出入。）


