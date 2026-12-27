---
source_id: information-security-mathematics-010
course_id: information_security_mathematics
title: "试卷答案"
original_file: "学科资料/信息安全数学基础/试卷答案.pdf"
document_role: past_exam_answer
year: 
locator_type: page
---

# 试卷答案

<!-- page: 1 -->



# 华南理工大学期末考试《信息安全数学基础》试卷参考答案
诚信应考，考试作弊将带来严重后果！
注意事项：1. 考前请将密封线内填写清楚；2. 所有答案请直接答在试卷上；3. 考试形式：闭卷；4. 本试卷共四大题，满分100分，考试时间120分钟。
|题号|一|二|三|四|总分|
|---|---|---|---|---|---|
|得分||||||
|评卷人||||||
## 一、选择题（在每小题的备选答案中只有一个正确答案，将正确答案序号填入下列叙述中的括号内，多选不给分）（每题2分，共20分）
1.(2) 2.(4) 3.(3) 4.(2) 5.(3) 6.(3) 7.(4) 8.(1) 9.(1) 10.(4)。
## 二、填空题（按题目要求，将正确描述填在____上）（每题2分，共20分）
1. 设a,b是正整数，且有素因数分解 $a=p_1^{\alpha_1}p_2^{\alpha_2}\cdots p_s^{\alpha_s},\alpha_i\ge0,i=1,2,\ldots,s$，$b=p_1^{\beta_1}p_2^{\beta_2}\cdots p_s^{\beta_s},\beta_i\ge0,i=1,2,\ldots,s$，则 $(a,b)=p_1^{\min(\alpha_1,\beta_1)}p_2^{\min(\alpha_2,\beta_2)}\cdots p_s^{\min(\alpha_s,\beta_s)}$，$[a,b]=p_1^{\max(\alpha_1,\beta_1)}p_2^{\max(\alpha_2,\beta_2)}\cdots p_s^{\max(\alpha_s,\beta_s)}$。
2. 模5的3的剩余类 $C_3(\bmod5)$ 写成模15的剩余类的并为：$C_3(\bmod5)=C_3(\bmod15)\cup C_8(\bmod15)\cup C_{13}(\bmod15)$。
3. 整数a,b满足 $(a,b)=1$，那么对任意正整数n，都有 $(a^n,b^n)=1$。
4. 120,150,210,35的最小公倍数 $[120,150,210,35]=4200$。
5. 模8的绝对值最小完全剩余系是 −4,−3,−2,−1,0,1,2,3；或 −3,−2,−1,0,1,2,3,4。
6. 设n是一个正整数，整数e满足 $1<e<\varphi(n)$ 且 $(e,\varphi(n))=1$，则〔续下页〕



<!-- page: 2 -->



〔续上页〕存在整数d，$1\le d<\varphi(n)$，使得 $ed\equiv1\pmod{\varphi(n)}$。
7. Wilson定理：设p是一个素数，则 $(p-1)!\equiv-1\pmod p$。
8. $P(A)=\{U\mid U是A的子集\}$ 是集合A的幂集，“⊕”为集合的对称差运算。P(A)对于运算“⊕”的单位元是 $\phi$（空集），A的逆元是A。
9. 设m,n是互素的两个正整数，则 $\varphi(m,n)=\varphi(m)\varphi(n)$。
10. 设集合A有n个元素，则集合 $A\times A$ 有 $n^2$ 个元素，集合A上的不同运算有 $n^{n^2}$ 种。
## 三、证明题（写出详细证明过程，共4小题，30分）
1. 证明：形如 $6k+5$ 的素数有无穷多个。（10分）
证明：分两步证明。
先证明形如 $6k+5$ 的正整数必含 $6k+5$ 形式的素因数。
由于任一整数均可以写成 $6n,6n+1,6n+2,6n+3,6n+4,6n+5$ 的形式，而形如 $6n,6n+2,6n+3,6n+4(n\ne0)$ 的整数必为合数。所以，任一奇素数只能写成 $6n+1$ 或 $6n+5$ 的形式，而
$$(6n_1+1)(6n_2+1)=36n_1n_2+6n_1+6n_2+1=6(6n_1n_2+n_1+n_2)+1,$$
即把形如 $6n+1$ 的数相乘的积仍为 $6n+1$ 形式的数。
因此，把形如 $6k+5$ 的整数分解成素数的乘积时，这些素因数不可能都是 $6n+1$ 的形式的素数，一定含有 $6n+5$ 形式的素数。
其次，设N是任一正整数，并设 $p_1,p_2,\ldots,p_s$ 是不超过N的形如 $6k+5$ 的所有素数。令 $q=6p_1p_2\cdots p_s-1$。显然，每个 $p_i(i=1,2,\ldots,s)$ 都不是q的素因数，否则将会导致 $p_i\mid1$，得到矛盾。
如果q是素数，由于 $q=6p_1p_2\cdots p_s-1=6(p_1p_2\cdots p_s-1)+5$，即q也是形如 $6k+5$ 的素数，并且显然 $q\ne p_i(i=1,2,\ldots,s)$，从而 $q>N$。即q是形如 $6k+5$ 的大于N的素数。
如果q不是素数，由第一步证明知q含有形如 $6k+5$ 的素因数p，同样可证 $p\ne p_i(i=1,2,\ldots,s)$，从而 $p>N$。即p是形如 $6k+5$ 的大于N的素数。



<!-- page: 3 -->



由于N是任意的正整数，因此证明了形如 $6k+5$ 的素数有无穷多个。
2. 设a,b是任意两个不全为零的整数，证明：
（1）若m是任一正整数，则 $(am,bm)=(a,b)m$。
（2）若非零整数d满足 $d\mid a,d\mid b$，则 $(a/d,b/d)=(a,b)/|d|$。（8分）
证 设 $d=(a,b),d'=(am,bm)$。由定理5，存在整数s,t使得 $sa+tb=d$。两端同乘m，得到 $s(am)+t(bm)=dm$。因此 $d'\mid dm$。又显然有 $dm\mid am,dm\mid bm$。根据定理7(ii)，有 $dm\mid d'$。故 $d'=(am,bm)$，即(i)成立。再根据(i)，当 $d\mid a,d\mid b$ 时，我们有
$$(a,b)=(\frac a{|d|}|d|,\frac b{|d|}|d|)=(\frac a{|d|},\frac b{|d|})|d|=(\frac ad,\frac bd)|d|.$$
因此 $(a/d,b/d)=(a,b)/|d|$。
3. 设m是正整数，$a\equiv b\pmod m$，如果整数d满足 $d\mid(a,b,m)$，则有 $\frac ad\equiv\frac bd\pmod{\frac md}$。（6分）
证 因为 $d\mid(a,b,m)$，所以存在整数 $a',b',m'$ 使得 $a=da',b=db',m=dm'$。由 $a\equiv b\pmod m$，知存在整数k使得 $a=b+mk$，即 $da'=db'+dm'k$。因此 $a'=b'+m'k$。这就是 $a'\equiv b'\pmod{m'}$，或者 $a/d\equiv b/d\pmod{m/d}$。
4. 证明：如果m和n是互素的大于1的整数，则 $m^{\varphi(n)}+n^{\varphi(m)}\equiv1\pmod{mn}$。（6分）
证明 根据欧拉定理 $m^{\varphi(n)}\equiv1\pmod n$，〔下页续〕



<!-- page: 4 -->



又 $n^{\varphi(m)}\equiv0\pmod n$，根据2.1节定理4，$m^{\varphi(n)}+n^{\varphi(m)}\equiv1\pmod n$（1）。
类似的，根据欧拉定理 $n^{\varphi(m)}\equiv1\pmod m$，又 $m^{\varphi(n)}\equiv0\pmod m$，根据2.1节定理4，$m^{\varphi(n)}+n^{\varphi(m)}\equiv1\pmod m$（2）。
由(1)和(2)，m和n是互素，以及根据2.1节定理12得 $m^{\varphi(n)}+n^{\varphi(m)}\equiv1\pmod{[n,m]}$，即 $m^{\varphi(n)}+n^{\varphi(m)}\equiv1\pmod{nm}$。
## 四、计算题（写出详细计算过程，共2小题，30分）
1. 设 $a=8142,b=11766$，运用广义欧几里得除法：（1）计算 $(a,b)$；（2）求整数s,t使得 $sa+tb=(a,b)$。（15分）
解：$11766=1\times8142+3624$；$8142=2\times3624+894$；$3624=4\times894+48$；$894=18\times48+30$；$48=1\times30+18$；$30=1\times18+12$；$18=1\times12+6$。
所以 $(8142,11766)=6$。
$$\begin{aligned}6&=18-1\times12\\&=18-1(30-1\times18)\\&=2\times18-1\times30\\&=2(48-1\times30)-1\times30\\&=2\times48-3\times30\\&=2\times48-3(894-18\times48)\\&=56\times48-3\times894.\end{aligned}$$



<!-- page: 5 -->



$$\begin{aligned}&=56(3624-4\times894)-3\times894\\&=56\times3624-227\times894\\&=56\times3624-227(8142-2\times3624)\\&=510\times3624-227\times8142\\&=510(11766-1\times8142)-227\times8142\\&=510\times11766-737\times8142.\end{aligned}$$
所以 $s=-737,t=510$。
2. 计算 $3^{1000000}(\bmod1771)$。（15分）
解：令 $x=3^{1000000}$，因为 $1771=7\cdot11\cdot23$，所以计算 $x(\bmod1771)$ 等价于求解同余式组(1)：
$x=3^{1000000}\equiv b_1\pmod7$；
$x=3^{1000000}\equiv b_2\pmod{11}$；
$x=3^{1000000}\equiv b_3\pmod{23}$。
因为Euler定理给出 $3^{\varphi(7)}=3^6\equiv1\pmod7$，以及 $1000000=166666\times6+4$，所以 $b_1\equiv3^{1000000}=(3^6)^{166666}\times3^4\equiv4\pmod7$。
类似地，$3^{\varphi(11)}=3^{10}\equiv1\pmod{11}$，以及 $1000000=100000\times10$，所以 $b_2\equiv3^{1000000}=(3^{10})^{100000}\equiv1\pmod{11}$。
又 $3^{\varphi(23)}=3^{22}\equiv1\pmod{23}$，以及 $1000000=45454\times22+12$，所以 $b_3\equiv3^{1000000}\equiv(3^{22})^{45454}\times3^{12}\equiv3^{12}\equiv3\pmod{23}$。
下面用模重复平方法计算 $3^{12}(\bmod23)$。（10分）
设 $m=23,b=3$，令 $a=1$，将12写成二进制，$12=2^2+2^3$。运用模重复平方法，依次计算如下：
（1）$n_0=0$，计算〔续下页〕



<!-- page: 6 -->



$a_0=a=1,b_1\equiv b^2\equiv9\pmod{23}$。
（2）$n_1=0$，计算 $a_1=a_0=1,b_2\equiv b_1^2\equiv12\pmod{23}$。
（3）$n_2=1$，计算 $a_2=a_1\times b_2\equiv12,b_3\equiv b_2^2\equiv6\pmod{23}$。
（4）$n_3=1$，计算 $a_3=a_2\times b_3\equiv3\pmod{23}$，即 $b_3\equiv3\pmod{23}$。
所以同余式组(1)为 $x\equiv4\pmod7,x\equiv1\pmod{11},x\equiv3\pmod{23}$。
由中国剩余定理，令 $m_1=7,m_2=11,m_3=23,m=m_1m_2m_3=1771$；
$M_1=m_2m_3=253,M_2=m_1m_3=161,M_3=m_1m_2=77$。
分别求解同余式 $M'_1\times253\equiv1\pmod7,M'_2\times161\equiv1\pmod{11},M'_3\times77\equiv1\pmod{23}$。
得到 $M'_1=1,M'_2=8,M'_3=3$。
故 $x\equiv4\times253\times1+1\times161\times8+3\times77\times3=2993\equiv1222\pmod{1771}$。
因此 $3^{1000000}\equiv1222\pmod{1771}$。


