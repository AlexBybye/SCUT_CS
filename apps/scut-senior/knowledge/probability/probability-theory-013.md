---
source_id: probability-theory-013
course_id: probability_theory
title: "2015答案"
original_file: "学科资料/概率论/往年卷/2015答案.pdf"
document_role: past_exam_answer
year: 2015
locator_type: page
---

# 2015答案

<!-- page: 1 -->

'P( A-/JB),?ttl).r4lfi):0.y -l\$B)=o,b ; PUtb) =o-}
*.I P(A-A)

* P11t0)'= 0't'f 0'*-0') = 0'l.
I DX = nf tr-(t :lo (4 -'f')= + * 4f'*qf +l =o s t\$'f -ct e I ={

.'. F lhut))=Pta) t ?

,(B)

7 X* lr.lt>',, o'li ,Y * N'()'
't'L) 'E-x'Yy'AL ' "'

x'- 2I O nAl*AEt'&'

.}X) : 2 . D[X-rl) = IhDrrY) = DX++]Y=o ]-] \$xo'l'l

,'. Z-l'\-lY ^ lvl>,|):a g = Z:l:9

= Er{ ,-li{t,l}

l), Ztt + Z' U -l

x,,\tr'|,i,

?t2
rli=f.if=l



一、
1. $P(A-B)=P(A-AB)=P(A)-P(AB)=0.5-P(AB)=0.3\Rightarrow P(AB)=0.2$。
故 $P(A\cup B)=P(A)+P(B)-P(AB)=0.5+0.4-0.2=0.7$。
2. $DX=np(1-p)=10(p-p^2)=5/2\Rightarrow4p^2-4p+1=0\Rightarrow(2p-1)^2=0\Rightarrow p=1/2$。
3. $X\sim N(2,0.2),Y\sim N(2,0.2)$，且 $X,Y$ 独立，故 $X-2Y$ 也服从正态分布。
$E(X-2Y)=EX-2EY=2-2\times2=-2$，$D(X-2Y)=DX+D(2Y)=DX+4DY=0.2+4\times0.2=1$。
$Z-1=X-2Y\sim N(-2,1)\Rightarrow U=\frac{Z-1-(-2)}1=Z+1\sim N(0,1)$，$U=Z+1\Rightarrow Z=U-1$。
解一：设 Z 的分布函数为 F(z)，密度函数为 f(z)，则
$$F(z)=P(Z\le z)=P(U-1\le z)=P(U\le z+1)=\int_{-\infty}^{z+1}\frac1{\sqrt{2\pi}}e^{-u^2/2}du$$
$$f(z)=F'(z)=\frac1{\sqrt{2\pi}}e^{-(z+1)^2/2}.$$
解二：已知结论：若 $Y=aX+b$，$f_Y(y)=\frac1{|a|}f_X(\frac{y-b}{a})$。
$Z=U-1\Rightarrow a=1,b=-1$，故 $f(z)=\varphi(\frac{z-(-1)}1)=\varphi(z+1)=\frac1{\sqrt{2\pi}}e^{-(z+1)^2/2}$。
4. $F(10,5)$。
5. $p=P(X\le1/2)=\int_0^{1/2}2x\,dx=x^2|_0^{1/2}=1/4$。
$P(Y=2)=b(2;3,p)=C_3^2p^2(1-p)=3\times1/16\times3/4=9/64$。
6. $X\sim N(0,4)\Rightarrow\bar X\sim N(0,2/5)$，$Y\sim N(0,9)\Rightarrow\bar Y\sim N(0,3/5)$，又 X,Y 独立，故 $\bar X-\bar Y$ 服从正态分布，$E(\bar X-\bar Y)=E\bar X-E\bar Y=0-0=0$，$D(\bar X-\bar Y)=D\bar X+D\bar Y=2/5+3/5=1$。
故 $\bar X-\bar Y\sim N(0,1)$，令 $\bar X-\bar Y=T$，则
$$E|\bar X-\bar Y|=E|T|=\int_{-\infty}^{+\infty}|t|\frac1{\sqrt{2\pi}}e^{-t^2/2}dt=\frac2{\sqrt{2\pi}}\int_0^{+\infty}te^{-t^2/2}dt=-\frac2{\sqrt{2\pi}}e^{-t^2/2}\bigg|_0^{+\infty}=\sqrt{\frac2\pi}.$$

二、
1. (A) A、B、C 两两独立时，A、B、C 相互独立 $\Leftrightarrow P(ABC)=P(A)P(B)P(C)$。若 A 与 BC 独立，则 $P(A(BC))=P(A)P(BC)\Rightarrow P(ABC)=P(A)P(B)P(C)$。反之，$P(ABC)=P(A(BC))=P(A)P(B)P(C)=P(A)(P(B)P(C))=P(A)P(BC)$，故 A 与 BC 独立。
2. $P(\bar AB)=P(\bar A)P(B\mid\bar A)=(1-P(A))P(B\mid\bar A)=\frac35\cdot\frac56=\frac12$。
$P(\bar A\mid B)=\frac{P(\bar AB)}{P(B)}=\frac{1/2}{4/5}=5/8$，选 C。
3. (D)



<!-- page: 2 -->

*r,* -{li
'.
g#, trr,u,t+ Jrcrl finl , t. X 5Y Ttt^L
O f r x+r .z) =j,t, 6,',,o dtdl , )id*)*l +tl= +Jl Q-o olr' =

= +, + -z-, + ll = / 2
.'. Pf xtl 272) = l- P(x+Y'D = i



4. (A) 设取出的黑球数为 X，则所求概率为 $P(X\ge1)=1-P(X=0)=1-\frac{C_4^3}{C_6^3}=\frac45$。
5. (A) $P(|X-\mu_1|<1)>P(|Y-\mu_2|<1)\Rightarrow P(|\frac{X-\mu_1}{\sigma_1}|<1/\sigma_1)>P(|\frac{Y-\mu_2}{\sigma_2}|<1/\sigma_2)$。
$X\sim N(\mu_1,\sigma_1^2)\Rightarrow\frac{X-\mu_1}{\sigma_1}\sim N(0,1)$，$Y\sim N(\mu_2,\sigma_2^2)\Rightarrow\frac{Y-\mu_2}{\sigma_2}\sim N(0,1)$。
故 $1/\sigma_1>1/\sigma_2\Rightarrow\sigma_1<\sigma_2$。
6. (D) $E(\sum_{i=1}^9X_i)=\sum_{i=1}^9EX_i=9$，$D(\sum_{i=1}^9X_i)=\sum_{i=1}^9DX_i=9$。
由切比雪夫不等式得
$$P(|\sum_{i=1}^9X_i-E(\sum_{i=1}^9X_i)|\ge\varepsilon)\le\frac{D(\sum_{i=1}^9X_i)}{\varepsilon^2}$$
即 $P(|\sum_{i=1}^9X_i-9|\ge\varepsilon)\le9/\varepsilon^2$，故 $1-P(|\sum_{i=1}^9X_i-9|<\varepsilon)\le9/\varepsilon^2\Rightarrow P(|\sum_{i=1}^9X_i-9|<\varepsilon)\ge1-9\varepsilon^{-2}$。

三、设 $A_i=\{\text{乙在第i次投篮中投中}\},B_i=\{\text{甲在第i次投篮中投中}\}$，$i=1,2$。
(1) $P(A_1)=P(B_1)P(A_1\mid B_1)+P(\bar B_1)P(A_1\mid\bar B_1)=0.7\times0.5+0.3\times0.6=0.53$。
(2) $P(B_2)=P(A_1)P(B_2\mid A_1)+P(\bar A_1)P(B_2\mid\bar A_1)=0.53\times0.4+0.47\times0.7=0.541$。

四、设所围区域为 D，则 $S_D=\int_1^{e^2}\frac1x\,dx=\ln x|_1^{e^2}=2$。
故 (X,Y) 的联合概率密度函数为
$$f(x,y)=\begin{cases}1/2,&(x,y)\in D\\0,&(x,y)\notin D\end{cases}$$
图示：坐标 x、y，曲线 $y=1/x$，直线 $y=2-x$，标记 x=1、2、e²。
(1) 当 $x\in[1,e^2]$，$f_X(x)=\int_0^{1/x}(1/2)\,dy=1/(2x)$；$x\notin[1,e^2]$，$f_X(x)=0$。
当 $y\in[0,e^{-2}]$，$f_Y(y)=\int_1^{e^2}(1/2)\,dx=\frac12(e^2-1)$；
$y\in[e^{-2},1]$，$f_Y(y)=\int_1^{1/y}(1/2)\,dx=\frac1{2y}-\frac12$；$y\notin[0,1]$，$f_Y(y)=0$。
显然 $f(x,y)\ne f_X(x)f_Y(y)$，故 X 与 Y 不独立。
(2)
$$\begin{aligned} P(X+Y<2)&=\iint_{X+Y<2}f(x,y)\,dx\,dy=\int_1^2 dx\int_0^{2-x}(1/2)\,dy\\&=\frac12\int_1^2(2-x)dx=\frac12(2x-x^2/2)\bigg|_1^2\\&=\frac12(4-2-2+1/2)=1/4\end{aligned}$$
因此 $P(X+Y\ge2)=1-P(X+Y<2)=3/4$。



<!-- page: 3 -->

h- &.#, u= l*'1, Y= tilt -

IU=t) = [X=|, y=l)

(0,D = (\=l ,'hL) 0 (X4,Y,l) V(v>,T))

( V=l) " ( X=l , '(,1) U ( X=1, Y=>) U (X4 ,Y=l)

tVrD : (X=) .Y=>)

.''. Pf l) =l ,V =l) = ?tx=l , Y'l) = ; i = +

?rurt ,V=D ' lC{) = o

I U,l, Vrt) . P ( (x=l ,Y=L)U( x --) ,Y --D) = lt x=LY) + lr x=t' Y'l)

: l(x;tl(bt) + ?tx,2Prl=ll ' ixi -t +'i = +

l(u ),14) =7( y"=) ,y=L) >llx=>)l{Y=D =* x + = +

tt) ,V 1/) WtiRq€f*,T,

Ptv= l)

J

I
q
!

Ll
1
I

(

1

)

0

?
9J
17

= r*# * rxf = f
EV: tri *rr; = +
>, +, Pil)V=D' P(U=:'V=O = +'

= P( tu=1. v=>)t)(tJ=),/=l) =l,1)=l,v=))lllr)=1,U)= o*f =f

.,.&u(t),v)=E[UV)-6U.6V= i f*f,= # -,
r, )* ff>/s*\$\$rlo\$trt t,'^loooo ,1 xr =f | *, ni?r&ln++':s , i-- / ). /oooo

Fl X a&iAbtrlZtttp\$)./. oetfrfiifit&t, ftX;=l) = ''i'l x''7 =o'7r['fiX;,.o)>o't'(9

; Ti, l" urroooo, oti() , ffr t+tf"4A P('E;" xtz.soo)

t.l

rrr-- roooo ta+, A q ff6 *thh ^ *L **Lfu AflL4?fr'iil'lh,'fr uf' l'oi'x"'7s I
W"=
,ti.,X,:
r:"
:716"

.', F( E l;,v7soo) =l-?({-Xt'7s")-- '-"'EU!;''i-"t' '4#l

= l- Qt-t.V") =\$(l.h)=o.Xz



五、显然 U=1或2，V=1或2。
$(U=1)=(X=1,Y=1)$；
$(U=2)=(X=1,Y=2)\cup(X=2,Y=1)\cup(X=2,Y=2)$；
$(V=1)=(X=1,Y=1)\cup(X=1,Y=2)\cup(X=2,Y=1)$；
$(V=2)=(X=2,Y=2)$。
$P(U=1,V=1)=P(X=1,Y=1)=\frac23\cdot\frac23=4/9$。
$P(U=1,V=2)=P(\varnothing)=0$。
$$\begin{aligned}P(U=2,V=1)&=P((X=1,Y=2)\cup(X=2,Y=1))\\&=P(X=1,Y=2)+P(X=2,Y=1)\\&=P(X=1)P(Y=2)+P(X=2)P(Y=1)\\&=\frac23\times\frac13+\frac13\times\frac23=4/9\end{aligned}$$
$P(U=2,V=2)=P(X=2,Y=2)=P(X=2)P(Y=2)=\frac13\times\frac13=1/9$。
(U,V) 的联合概率分布如下：

|V＼U|1|2|$P(V=i)$|
|---|---:|---:|---:|
|1|4/9|4/9|8/9|
|2|0|1/9|1/9|
|$P(U=i)$|4/9|5/9||

$EU=1\times4/9+2\times5/9=14/9$，$EV=1\times8/9+2\times1/9=10/9$。
$UV=1,2,4$，$P(UV=1)=P(U=1,V=1)=4/9$。
$P(UV=2)=P((U=1,V=2)\cup(U=2,V=1))=P(U=1,V=2)+P(U=2,V=1)=0+4/9=4/9$。
$P(UV=4)=P(U=2,V=2)=1/9$，故 $E(UV)=1\times4/9+2\times4/9+4\times1/9=16/9$。
$\operatorname{Cov}(U,V)=E(UV)-EU\cdot EV=16/9-14/9\times10/9=4/81$。

六、将1万个鸡蛋编号为1,2,…,10000。令 $X_i=\begin{cases}1&\text{第i号鸡蛋育成种鸡}\\0&\text{否则}\end{cases}$，i=1,2,…,10000。
则 $X_i$ 是相互独立的服从0-1分布的随机变量，$P(X_i=1)=0.84\times0.9=0.756$，$P(X_i=0)=0.244$，且 $\sum_{i=1}^{10000}X_i\sim B(10000,0.756)$，所求概率为 $P(\sum_{i=1}^{10000}X_i\ge7500)$。
n=10000 较大，故可据棣莫弗-拉普拉斯定理作近似计算。由于 $np=10000\times0.756=7560$，$\sqrt{np(1-p)}=\sqrt{7560\times0.244}\approx42.95$，
$$\begin{aligned}P(\sum_{i=1}^{10000}X_i\ge7500)&=1-P(\sum_{i=1}^{10000}X_i<7500)\\&=1-P(\frac{\sum_{i=1}^{10000}X_i-7560}{42.95}<\frac{7500-7560}{42.95})\\&=1-\Phi(-1.40)=\Phi(1.40)=0.92.\end{aligned}$$



<!-- page: 4 -->

dll
=l#
l"
*..t,)i Q;Pt = frrr,Yl

>{.zl

.,Eixl'JI ^#dt=#-'uf =k + P= #ffi

.'.p4tWtt,$+l$ P=#
(L) qre.#,tAh,tA L&,---1, )p),?' !,7'-t'P+tt

w+D tl"*

\,*lh,
l.*{*,

t^L = nl^F
d6f-L
dP- P

tlrXt =o a

p=./l,,-i

t'=l

lE{

,' p 1h tet<iil..*{6n+-b\,

* hx.
tll

,\, ( r) 6' e+,,.;^t,[S6ktlA +4\$f"gAil, LX - Ur *fi ' f I ilr+fr]

g*r[r lf, O --:.7/ , [=7 ,
l- d--0.! + d.o./ + l-* = ,,F , blo.J\=l'6Y

s'_
-.-
Uh

tlp

t r-*

!',

l.6J

t 6?l= [ r*'

rt

)l , n0,blJ

&t

rfrt

tlrS

EA

t.

tai

Tft

.

tlh il, =0

fi,,

,lu

li ,
tp
,4

tr)

S,t=
\$r

=)

Yt, ,

Ho,
,,M

+

i:l " ^ 4rtt

re/rtrf;|fi*4*nb,

u

w

{fr,4

t?v

,*

A

*| J.o.,r , ,lhPrr lL ar* > (o.fzs

=l,l\$
',' U'?'7r >l'ru

aw\$ u=)H#4?s

: , tstt, H, .

elht t?txffi0 hqh&h?,4



七、
(1) $f(x;\beta)=F'(x;\beta)=\begin{cases}\beta/x^{\beta+1},&x>1\\0,&x\le1\end{cases}$。
$$E[X]=\int_1^{+\infty}x\frac\beta{x^{\beta+1}}dx=\frac{\beta}{1-\beta}x^{1-\beta}\bigg|_1^{+\infty}=\frac\beta{1-\beta}\Rightarrow \beta=\frac{E[X]}{E[X]+1}$$
故 β 的矩法估计量 $\hat\beta=\bar X/(\bar X+1)$。（原稿计算照录。）
(2) 构造似然函数 $L(x_1,\ldots,x_n;\beta)=\beta^n\prod_{i=1}^nx_i^{-(\beta+1)}$。
取对数：$\ln L=n\ln\beta-(\beta+1)\sum_{i=1}^n\ln x_i$。
求导得：$\frac{d\ln L}{d\beta}=\frac n\beta-\sum_{i=1}^n\ln x_i=0\Rightarrow\beta=\frac n{\sum_{i=1}^n\ln x_i}$。
故 β 的极大似然估计量为 $\hat\beta=\frac n{\sum_{i=1}^n\ln X_i}$。

八、
(1) $\sigma^2$ 已知，μ 的置信度为 $1-\alpha$ 的置信区间为 $[\bar X-u_{1-\alpha/2}\frac{\sigma}{\sqrt n},\bar X+u_{1-\alpha/2}\frac{\sigma}{\sqrt n}]$。
已知 $\bar X=125,\sigma=2.71,n=7,1-\alpha=0.9\Rightarrow\alpha=0.1\Rightarrow1-\alpha/2=0.95$，$u_{0.95}=1.65$。
故 $u_{1-\alpha/2}\frac{\sigma}{\sqrt n}=1.65\cdot\frac{2.71}{\sqrt7}\approx1.69$。
所求置信区间为 $[125-1.69,125+1.69]=[123.31,126.69]$。
(2) 已知 $\sigma_1^2=84^2,\sigma_2^2=96^2$，假设 $H_0:\mu_1-\mu_2=0$。
取统计量 $U=\frac{\bar X-\bar Y-(\mu_1-\mu_2)}{\sqrt{\sigma_1^2/m+\sigma_2^2/n}}\sim N(0,1)$，其中 m,n 分别为两个样本的样本容量。
对 $\alpha=0.05$，临界值 $u_{1-\alpha/2}=u_{0.975}=1.96$。
观察值 $U=\frac{1295-1230-0}{\sqrt{84^2/60+96^2/60}}=3.95$，$U=3.95>1.96$，故拒绝 $H_0$。即两厂生产的灯泡寿命有显著差异。（原稿统计量数值照录。）


