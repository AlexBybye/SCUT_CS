---
source_id: information-security-mathematics-005
course_id: information_security_mathematics
title: "07信安B"
original_file: "学科资料/信息安全数学基础/07信安B.pdf"
document_role: note
year: 
locator_type: page
---

# 07信安B

<!-- page: 1 -->



# 华南理工大学期末考试《信息安全数学基础》试卷B—答案
诚信应考，考试作弊将带来严重后果！
注意事项：1. 考前请将密封线内填写清楚；2. 所有答案请直接答在试卷上；3. 考试形式：闭卷；4. 本试卷共四大题，满分100分，考试时间120分钟。
|题号|一|二|三|四|总分|
|---|---|---|---|---|---|
|得分||||||
|评卷人||||||
## 一、选择题（每题2分，共20分）
1.(1) 2.(4) 3.(3) 4.(2) 5.(2) 6.(3) 7.(2) 8.(4) 9.(4) 10.(3)。
## 二、填空题（每题2分，共20分）
1. 设m是正整数，a是满足 $a\mid m$ 的整数，则一次同余式 $ax\equiv b\pmod m$ 有解的充分必要条件是 $(a,m)\mid b$。当同余式有解时，其解数为 $d=(a,m)$。
2. 设m是正整数，则m个数0,1,2,…,m−1中与m互素的整数的个数叫做m的欧拉（Euler）函数，记做 $\varphi(m)$。
3. 整数 $2t+1$ 和 $2t-1$ 的最大公因数 $(2t+1,2t-1)=1$。
4. 设a,b是正整数，且有素因数分解 $a=p_1^{\alpha_1}p_2^{\alpha_2}\cdots p_s^{\alpha_s},\alpha_i\ge0,i=1,2,\ldots,s$，$b=p_1^{\beta_1}p_2^{\beta_2}\cdots p_s^{\beta_s},\beta_i\ge0,i=1,2,\ldots,s$，则 $(a,b)=p_1^{\min(\alpha_1,\beta_1)}p_2^{\min(\alpha_2,\beta_2)}\cdots p_s^{\min(\alpha_s,\beta_s)}$，$[a,b]=p_1^{\max(\alpha_1,\beta_1)}p_2^{\max(\alpha_2,\beta_2)}\cdots p_s^{\max(\alpha_s,\beta_s)}$。
5. 如果a对模m的指数是 $\varphi(m)$，则a叫做模m的原根。
6. 设m是一个正整数，a是满足 $(a,m)=1$ 的整数，则存在整数 $a',1\le a'<m$，使得 $aa'\equiv1\pmod m$。
7. Wilson定理：设p是一个素数，则 $(p-1)!\equiv-1\pmod p$。
8. （中国剩余定理）设 $m_1,\ldots,m_k$ 是k个两两互素的正整数，则对任意的整数 $b_1,\ldots,b_k$，同余式组 $x\equiv b_1\pmod{m_1},\ldots$〔下页续〕



<!-- page: 2 -->



$x\equiv b_k\pmod{m_k}$。
有唯一解。令 $m=m_1\cdots m_k,\ m=m_iM_i,\ i=1,\dots,k$，则同余式组的解为
$$x\equiv M_1'M_1b_1+\cdots+M_k'M_kb_k\pmod m,$$
其中 $M_i'M_i\equiv1\pmod{m_i},\ i=1,2,\dots,k$。
9. 正整数 $n$ 有标准因数分解式为 $n=p_1^{\alpha_1}\cdots p_k^{\alpha_k}$，则 $n$ 的欧拉函数
$$\varphi(n)=n\prod_{p\mid n}(1-\frac1p)=n(1-\frac1{p_1})(1-\frac1{p_2})\cdots(1-\frac1{p_k}).$$
10. 设 $G$ 和 $G'$ 是两个群，$f$ 是 $G$ 到 $G'$ 的一个映射。如果对任意的 $a,b\in G$，都有 $f(ab)=f(a)f(b)$，那么，$f$ 叫做 $G$ 到 $G'$ 的一个同态。
## 三、证明题（写出详细证明过程）：（共30分）
1. 证明：形如 $4k+3$ 的素数有无穷多个。（6分）
证明 分两步证明。先证形如 $4k+3$ 的正整数必含形如 $4k+3$ 的素因数。由于任一奇素数只能写成 $4n+1$ 或 $4n+3$ 的形式，而
$$(4n_1+1)(4n_2+1)=16n_1n_2+4n_1+4n_2+1=4(4n_1n_2+n_1+n_2)+1,$$
所以把形如 $4n+1$ 的数相乘的积仍为 $4n+1$ 形式的数。因此，把形如 $4k+3$ 的整数分解成素数的乘积时，这些素因数不可能都是 $4n+1$ 的形式的素数，一定含有 $4n+3$ 形式的素数。
其次，设 $N$ 是任一正整数，并设 $p_1,p_2,\dots,p_s$ 是不超过 $N$ 的形如 $4k+3$ 的所有素数。令 $q=4p_1p_2\cdots p_s-1$。显然，每个 $p_i(i=1,2,\dots,s)$ 都不是 $q$ 的素因数，否则将会导致 $p_i\mid1$，得到矛盾。如果 $q$ 是素数，由于 $q=4p_1p_2\cdots p_s-1=4(p_1p_2\cdots p_s-1)+3$，即 $q$ 也是
《信息安全数学基础》试卷第2页共7页。



<!-- page: 3 -->



形如 $4k+3$ 的素数，并且显然 $q\ne p_i(i=1,2,\dots,s)$，从而 $q>N$。即 $q$ 是形如 $4k+3$ 的大于 $N$ 的素数。
如果 $q$ 不是素数，由第一步证明知 $q$ 含有形如 $4k+3$ 的素因数 $p$，同样可证 $p\ne p_i(i=1,2,\dots,s)$，从而 $p>N$。
即 $p$ 是形如 $4k+3$ 的大于 $N$ 的素数。由于 $N$ 是任意的正整数，因此证明了形如 $4k+3$ 的素数有无穷多个。
2. 设 $a,b$ 是两个整数，其中 $b>0$。则存在唯一一对整数 $q,r$ 使得 $a=bq+r,\ 0\le r<b$。（6分）
证明：存在性。考虑整数序列：$\dots,-3b,-2b,-b,0,b,2b,3b,\dots$。
序列的各项把实数轴划分成长度为 $b$ 的区间，$a$ 一定落在其中的一个区间中。因此，存在一个整数 $q$ 使得 $qb\le a<(q+1)b$，即 $0\le a-bq<b$。
令 $r=a-bq$，则有 $a=bq+r,\ 0\le r<b$。
唯一性。假设还有一对整数 $q_1,r_1$ 也满足：
$$a=bq_1+r_1,\ 0\le r_1<b\quad(2).$$
(1)和(2)两式相减得 $b(q-q_1)=-(r-r_1)$（3）。
当 $q\ne q_1$ 时，(3)式左边的绝对值大于等于 $b$，而右边的绝对值小于 $b$，得到矛盾。故 $q=q_1,r=r_1$。
3. 设 $p,q$ 是两个不同的奇素数，$n=pq$，$a$ 是与 $pq$ 互素的整数。整数 $e$ 和 $d$ 满足 $(e,\varphi(n))=1,\ ed\equiv1\pmod{\varphi(n)},\ 1<e<\varphi(n),\ 1\le d<\varphi(n)$。
证明：对任意整数 $c,1\le c<n$，若 $a^e\equiv c\pmod n$，则有 $c^d\equiv a\pmod n$。（12分）
《信息安全数学基础》试卷第3页共7页。



<!-- page: 4 -->



证明：因为 $(e,\varphi(n))=1$，根据2.3定理4，存在整数 $d,1\le d<\varphi(n)$，使得 $ed\equiv1\pmod{\varphi(n)}$。
因此，存在一个正整数 $k$ 使得 $ed=1+k\varphi(n)$。
由 $a$ 与 $n=pq$ 互素知，$(a,p)=1$，根据Euler定理，$a^{\varphi(p)}\equiv1\pmod p$。
两端作 $k(\varphi(n)/\varphi(p))$ 次幂得，$a^{k\varphi(n)}\equiv1\pmod p$。
两端乘以 $a$ 得到 $a^{1+k\varphi(n)}\equiv a\pmod p$，即 $a^{ed}\equiv a\pmod p$。
同理，$a^{ed}\equiv a\pmod q$。
因为 $p$ 和 $q$ 是不同的素数，根据2.1定理12，$a^{ed}\equiv a\pmod n$。
因此，$c^d\equiv(a^e)^d\equiv a\pmod n$。
4. 证明：设 $p$ 和 $q$ 是两个不相等的素数，证明：$p^{q-1}+q^{p-1}\equiv1\pmod{pq}$。（6分）
证明：因为 $p$ 和 $q$ 是两个不相等的素数，由Euler定理，$q^{p-1}\equiv1\pmod p,\ p^{q-1}\equiv1\pmod q$，所以 $p^{q-1}+q^{p-1}\equiv1\pmod p,\ p^{q-1}+q^{p-1}\equiv1\pmod q$，而 $(p,q)=1$，因此 $p^{q-1}+q^{p-1}\equiv1\pmod{pq}$。
## 四、计算题（写出详细计算过程）：（共30分）
1. 用模重复平方法计算 $12996^{227}\pmod{37909}$。（6分）
设 $m=37909,b=12996$，令 $a=1$。将227写成二进制，$227=1+2+2^5+2^6+2^7$。
运用模重复平方法，我们依次计算如下：
(1) $n_0=1$，计算 $a_0=a\times b\equiv12996,\ b_1\equiv b^2\equiv11421\pmod{37909}$。



<!-- page: 5 -->



(2) $n_1=1$，计算 $a_1=a_0\times b_1\equiv13581,\ b_2\equiv b_1^2\equiv32281\pmod{37909}$。
(3) $n_2=0$，计算 $a_2=a_1\equiv13581,\ b_3\equiv b_2^2\equiv20369\pmod{37909}$。
(4) $n_3=0$，计算 $a_3=a_2\equiv13581,\ b_4\equiv b_3^2\equiv20065\pmod{37909}$。
(5) $n_4=0$，计算 $a_4=a_3\equiv13581,\ b_5\equiv b_4^2\equiv10645\pmod{37909}$。
(6) $n_5=1$，计算 $a_5=a_4\times b_5\equiv22728,\ b_6\equiv b_5^2\equiv6024\pmod{37909}$。
(7) $n_6=1$，计算 $a_6=a_5\times b_6\equiv24073,\ b_7\equiv b_6^2\equiv9663\pmod{37909}$。
(8) $n_7=1$，计算 $a_7=a_6\times b_7\equiv7775\pmod{37909}$。
最后，计算出 $12996^{227}\equiv7775\pmod{37909}$。
2. 设 $a=-1859,b=1573$，运用广义欧几里得除法（1）计算 $(a,b)$；（2）求整数 $s,t$ 使得 $sa+tb=(a,b)$。（8分）
$$
\begin{aligned}
737&=1\cdot635+102,&102&=737-1\cdot635\\
635&=6\cdot102+23,&23&=635-6\cdot102\\
102&=4\cdot23+10,&10&=102-4\cdot23
\end{aligned}
$$
（原答案的数字与题设不一致，照录。）
《信息安全数学基础》试卷第5页共7页。



<!-- page: 6 -->



$23=2\cdot10+3,\quad 3=23-2\cdot10$；
$10=3\cdot3+1,\quad1=10-3\cdot3$。
$$\begin{aligned}1&=10-3\cdot3\\&=(102-4\cdot23)-3(23-2\cdot10)\\&=102-7\cdot23+6\cdot10\\&=102-7\cdot23+6(102-4\cdot23)\\&=7\cdot102-31\cdot23\\&=7\cdot102-31(635-6\cdot103)\\&=193\cdot102-31\cdot635\\&=193(737-1\cdot635)-31\cdot635\\&=193\cdot737-224\cdot635.\end{aligned}$$
所以 $s=193,t=-224$，使得 $193\cdot737+(-224)\cdot635=1$。
3. 运用中国剩余定理和欧拉定理计算 $2^{1000000}(\bmod77)$。（16分）
利用2.4定理1（Euler定理）及中国剩余定理计算。
令 $x=2^{1000000}$，因为 $77=7\cdot11$，所以，计算 $x=2^{1000000}(\bmod77)$ 等价于求解同余式组
$$x=2^{1000000}\equiv b_1\pmod7,\quad x=2^{1000000}\equiv b_2\pmod{11}.$$
因为Euler定理给出 $2^{\varphi(7)}=2^6\equiv1\pmod7$，以及 $1000000=166666\cdot6+4$，所以 $b_1\equiv2^{1000000}=(2^6)^{166666}\cdot2^4\equiv2\pmod7$。



<!-- page: 7 -->



类似地，因为 $2^{\varphi(11)}=2^{10}\equiv1\pmod{11}$，$1000000=100000\cdot10$，所以
$b_2\equiv2^{1000000}=(2^{10})^{1000000}\equiv1\pmod{11}$。
$$x\equiv2\pmod7,\quad x\equiv1\pmod{11}.$$
令 $m_1=7,m_2=11,m=m_1m_2=77$；$M_1=m_2=11,M_2=m_1=7$。
分别求解同余式 $M'_1\cdot11\equiv1\pmod7,\ M'_2\cdot7\equiv1\pmod{11}$。
得到 $M'_1=2,M'_2=8$。
故 $x\equiv2\cdot11\cdot2+8\cdot7\cdot1=100\equiv23\pmod{77}$。
因此 $2^{100000000}\equiv23\pmod{77}$（最后指数按原图）。


