---
source_id: information-security-mathematics-001
course_id: information_security_mathematics
title: "05信安A"
original_file: "学科资料/信息安全数学基础/05信安A.pdf"
document_role: note
year: 
locator_type: page
---

# 05信安A

<!-- page: 1 -->



# 华南理工大学期末考试：《信息安全数学基础》试卷A—答案
诚信应考，考试作弊将带来严重后果！
注意事项：1. 考前请将密封线内填写清楚；2. 所有答案请直接答在试卷上；3. 考试形式：闭卷；4. 本试卷共四大题，满分100分，考试时间120分钟。

## 一、选择题（每题2分，共20分）
1.(2)；2.(3)；3.(1)；4.(3)；5.(2)；6.(3)；7.(4)；8.(3)；9.(4)；10.(3)。
## 二、填空题（每题2分，共20分）
1. 设 $m$ 是正整数，$a$ 是满足 $a\mid m$ 的整数，则一次同余式 $ax\equiv b\pmod m$ 有解的充分必要条件是 $(a,m)\mid b$。当同余式有解时，其解数为 $d=(a,m)$。
2. 设 $m$ 是正整数，则 $m$ 个数 $0,1,2,\dots,m-1$ 中与 $m$ 互素的整数的个数叫做 $m$ 的欧拉(Euler)函数，记做 $\varphi(m)$。
3. 设 $m$ 是正整数，若同余式 $x^2\equiv a\pmod m,\ (a,m)=1$ 有解，则 $a$ 叫模 $m$ 的平方剩余。
4. 设 $a,b$ 是正整数，且有素因数分解 $a=p_1^{\alpha_1}p_2^{\alpha_2}\cdots p_s^{\alpha_s},\alpha_i\ge0,i=1,2,\dots,s$，
《信息安全数学基础》试卷第1页共6页。



<!-- page: 2 -->



$b=p_1^{\beta_1}p_2^{\beta_2}\cdots p_s^{\beta_s},\beta_i\ge0,i=1,2,\dots,s$，则
$$(a,b)=p_1^{\min(\alpha_1,\beta_1)}p_2^{\min(\alpha_2,\beta_2)}\cdots p_s^{\min(\alpha_s,\beta_s)},$$
$$[a,b]=p_1^{\max(\alpha_1,\beta_1)}p_2^{\max(\alpha_2,\beta_2)}\cdots p_s^{\max(\alpha_s,\beta_s)}.$$
5. 如果 $a$ 对模 $m$ 的指数是 $\varphi(m)$，则 $a$ 叫做模 $m$ 的原根。
6. 设 $m$ 是一个正整数，若 $r_1,r_2,\dots,r_{\varphi(m)}$ 是 $\varphi(m)$ 个与 $m$ 互素的整数，并且两两模 $m$ 不同余，则它们是模 $m$ 的一个简化剩余系。
7. Wilson定理：设 $p$ 是一个素数，则 $(p-1)!\equiv-1\pmod p$。
8. 2007年1月18日是星期四，第 $2^{20070118}$ 天是星期三。
9. （中国剩余定理）设 $m_1,\dots,m_k$ 是 $k$ 个两两互素的正整数，则对任意的整数 $b_1,\dots,b_k$ 同余式组
$$\begin{cases}x\equiv b_1\pmod{m_1}\\\cdots\\x\equiv b_k\pmod{m_k}\end{cases}$$
有唯一解。令 $m=m_1\cdots m_k,\ m=m_iM_i,\ i=1,\dots,k$，则同余式组的解为
$$x\equiv M_1'M_1b_1+\cdots+M_k'M_kb_k\pmod m,$$
其中 $M_i'M_i\equiv1\pmod{m_i},\ i=1,2,\dots,k$。
10. 正整数 $n$ 有标准因数分解式为 $n=p_1^{\alpha_1}\cdots p_k^{\alpha_k}$，则 $n$ 的欧拉函数
$$\varphi(n)=n\prod_{p\mid n}(1-\frac1p)=n(1-\frac1{p_1})(1-\frac1{p_2})\cdots(1-\frac1{p_k}).$$
## 三、证明题（写出详细证明过程）：（共30分）
1. 设 $m$ 是一个正整数，$a\equiv b\pmod m$，如果整数 $d\mid(a,b,m)$ 证明：$\frac ad\equiv\frac bd\pmod{m/d}$。（6分）
证明 因为 $d\mid(a,b,m)$，所以存在整数 $a',b',m'$ 使得 $a=da',b=db',m=dm'$。由 $a\equiv b\pmod m$，知存在整数 $k$ 使得 $a=b+mk$，即 $da'=db'+dm'k$，因此 $a'=b'+m'k$，这就是 $a'\equiv b'\pmod{m'}$，或者 $\frac ad\equiv\frac bd\pmod{m/d}$。



<!-- page: 3 -->



3. 设 $m$ 是一个正整数，$a$ 满足 $(a,m)=1$，则存在整数 $a'，1\le a'<m$ 使得 $aa'\equiv1\pmod m$。（6分）
证法一：（存在性证明）因为 $(a,m)=1$，根据定理3，$x$ 遍历模 $m$ 的一个最小简化剩余系时，$ax$ 也遍历模 $m$ 的一个简化剩余系。因此，存在整数 $x=a'，1\le a'<m$ 使得 $aa'$ 属于1的剩余类，即 $aa'\equiv1\pmod m$。
证法二：（构造性证明）因为 $(a,m)=1$，根据1.3定理5，运用广义欧几里得除法，存在整数 $s,t$ 使得 $sa+tm=(a,m)=1$。因此，令 $a'=s\pmod m$ 满足 $(sa+tm)\equiv(aa'+tm)\equiv aa'\equiv1\pmod m$。

3. 证明Euler定理：设 $m$ 是大于1的正整数，如果 $a$ 是满足 $(a,m)=1$ 的整数，则 $a^{\varphi(m)}\equiv1\pmod m$。（12分）
证明：取 $r_1,\dots,r_{\varphi(m)}$ 为模 $m$ 的简化剩余系，则当整数 $a$ 满足 $(a,m)=1$ 时，根据2.3定理3，$ar_1,\dots,ar_{\varphi(m)}$ 也为模 $m$ 的一个简化剩余系，即其中之一必与且仅与 $r_1,\dots,r_{\varphi(m)}$ 中之一必模 $m$ 同余。
根据2.1定理4，有
$$(ar_1)\cdots(ar_{\varphi(m)})\equiv r_1\cdots r_{\varphi(m)}\pmod m.$$
因此，$r_1\cdots r_{\varphi(m)}(a^{\varphi(m)}-1)\equiv0\pmod m$。
又从 $(r_1,m)=1,(r_2,m)=1,\dots,(r_{\varphi(m)},m)=1$ 及1.4定理3，可以推出 $(r_1\cdots r_{\varphi(m)},m)=1$。
从而，根据2.1定理8，得到



<!-- page: 4 -->



$a^{\varphi(m)}-1\equiv0\pmod m$，即 $a^{\varphi(m)}\equiv1\pmod m$。
4. 证明：设 $p$ 和 $q$ 是两个不相等的素数，证明：$p^{q-1}+q^{p-1}\equiv1\pmod{pq}$。（6分）
证明：因为 $p$ 和 $q$ 是两个不相等的素数，由Euler定理，$q^{p-1}\equiv1\pmod p,\ p^{q-1}\equiv1\pmod q$，所以 $p^{q-1}+q^{p-1}\equiv1\pmod p,\ p^{q-1}+q^{p-1}\equiv1\pmod q$，而 $(p,q)=1$，因此 $p^{q-1}+q^{p-1}\equiv1\pmod{pq}$。
## 四、计算题（写出详细计算过程）：（共30分）
1. 设 $m=737,a=635$，利用广义欧几里得除法求整数 $a'，1\le a'<m$ 使得 $aa'\equiv1\pmod m$。（6分）
由广义欧几里得除法，可找到整数 $s=-224,t=193$ 使得
$$(-224)\cdot635+193\cdot737=1.$$
因此，$a'=-224\equiv513\pmod{737}$，使得 $635\cdot513\equiv1\pmod{737}$。
2. 设 $a=-1859,b=1573$，运用广义欧几里得除法（1）计算 $(a,b)$；（2）求整数 $s,t$ 使得 $sa+tb=(a,b)$。（8分）
$$
\begin{aligned}
737&=1\cdot635+102,&102&=737-1\cdot635\\
635&=6\cdot102+23,&23&=635-6\cdot102\\
102&=4\cdot23+10,&10&=102-4\cdot23\\
23&=2\cdot10+3,&3&=23-2\cdot10\\
10&=3\cdot3+1,&1&=10-3\cdot3
\end{aligned}
$$
$1=10-3\cdot3$（原题计算与题设不一致，照录）。



<!-- page: 5 -->



$$
\begin{aligned}
&=(102-4\cdot23)-3(23-2\cdot10)\\
&=102-7\cdot23+6\cdot10\\
&=102-7\cdot23+6(102-4\cdot23)\\
&=7\cdot102-31\cdot23\\
&=7\cdot102-31\cdot(635-6\cdot103)\\
&=193\cdot102-31\cdot635\\
&=193\cdot(737-1\cdot635)-31\cdot635\\
&=193\cdot737-224\cdot635.
\end{aligned}
$$
所以 $s=193,t=-224$，使得 $193\cdot737+(-224)\cdot635=1$。（按原式，103为原文。）
3. 运用中国剩余定理和模重复平方法计算 $312^{13}\pmod{667}$。（16分）
运用中国剩余定理及模重复平方法。令 $x=312^{13}$，因为 $667=23\cdot29$，所以计算 $x\pmod{667}$ 等价于求解同余式组
$$x\equiv b_1\pmod{23},\quad x\equiv b_2\pmod{29}.$$
由模重复平方法，计算 $b_1\equiv312^{13}\pmod{23}$，$n=23,b=312$，令 $a=1$。将13写成二进制，$13=1+2^2+2^3$。运用模重复平方法，依次计算如下：
(1) $n_0=1,\ a_0=a\cdot b\equiv13,\ b_1\equiv b^2\equiv8\pmod{23}$。
(2) $n_1=0,\ a_1=a_0\equiv13,\ b_2\equiv b_1^2\equiv18\pmod{23}$。
(3) $n_2=1,\ a_2=a_1\cdot b_2\equiv4,\ b_3\equiv b_2^2\equiv2\pmod{23}$。



<!-- page: 6 -->



(4) $n_3=1,\ a_3=a_2\cdot b_3\equiv8\pmod{23}$。
所以 $b_1\equiv312^{13}\equiv8\pmod{23}$。
类似的计算 $b_2\equiv312^{13}\pmod{29}$。
$n=29,b=312$，令 $a=1$。将13写成二进制，$13=1+2^2+2^3$。
运用模重复平方法，依次计算如下：
(1) $n_0=1,\ a_0=a\cdot b\equiv22,\ b_1\equiv b^2\equiv20\pmod{29}$。
(2) $n_1=0,\ a_1=a_0\equiv22,\ b_2\equiv b_1^2\equiv23\pmod{29}$。
(3) $n_2=1,\ a_2=a_1\cdot b_2\equiv13,\ b_3\equiv b_2^2\equiv7\pmod{29}$。
(4) $n_3=1,\ a_3=a_2\cdot b_3\equiv4\pmod{29}$。
所以 $b_2\equiv312^{13}\equiv4\pmod{29}$。
求解同余式组 $x\equiv8\pmod{23},\ x\equiv4\pmod{29}$。
令 $m_1=23,m_2=29,m=m_1m_2=667$；$M_1=m_2=29,M_2=m_1=23$。
分别求解同余式 $29M_1'\equiv1\pmod{23},23M_2'\equiv1\pmod{29}$。
由 $29=1\cdot23+6,\ 23=4\cdot6-1$ 得
$$1=-23+4\cdot6=(-1)\cdot23+4\cdot(29-1\cdot23)=4\cdot29+(-5)\cdot23.$$
所以 $M_1'=4,M_2'=-5$。
故 $x\equiv4\cdot29\cdot8+(-5)\cdot23\cdot4\equiv468\pmod{667}$。
因此 $312^{13}\equiv468\pmod{667}$。
《信息安全数学基础》试卷第6页共6页。


