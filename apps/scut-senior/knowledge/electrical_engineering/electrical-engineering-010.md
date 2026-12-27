---
source_id: electrical-engineering-010
course_id: electrical_engineering
title: "电工学原卷答案"
original_file: "学科资料/电工学/往年卷/电工学原卷答案.docx"
document_role: note
year: 
locator_type: none
---

# 电工学原卷答案

![image](../_visuals/2cc740d4e7570bd5462ebc81ad1fd6e4da81dd3f224fb9da750775d5bec224c2.png)

华南理工大学《电子技术》（机械类）期末考试试卷答案及评分标准 第1页（共4页）

# 华南理工大学《电工学》期末考试试卷 答案及评分标准

考试时间：150分钟；考试日期：年 月 日

|一|二|三|四|五|六|七|八|九|十|总分|
|---|---|---|---|---|---|---|---|---|---|---|
|22|10|10|11|8|5|10|10|8|6|100|

一、选择题（每小题2分，共22分）

1(a)；2(b)；3(b)；4(c)；5(a)；6(b)；7(a)；8(a)；9(c)；10(b)；11(b)。

二、（10分）解：

(1) $U_B\approx\frac{U_{CC}}{R_{B1}+R_{B2}}\cdot R_{B2}=\frac{20}{150+47}\times47\,V=4.8\,V$

$I_B\approx\frac{U_B-0.6}{35.8+(1+\beta)(1.3+0.2)}=\frac{4.8-0.6}{35.8+81\times1.5}\,mA=0.027\,mA$

$I_C\approx\beta I_B=2.16\,mA$；$U_{CE}=20-I_C(R_C+R_{E1}+R_{E2})=9.6V$（2分）

(2) $R_B=R_{B1}//R_{B2}=150//47\approx35.8\,k\Omega$

小信号等效电路见图（3分）。

(3) $r_i=R_B//[r_{be}+(1+\beta)R_{E1}]=11.75\,k\Omega$；$r_o=R_C=3.3\,k\Omega$（2分）

(4) $A_u=-\beta\frac{R_C//R_L}{r_{be}+(1+\beta)R_{E1}}=-80\frac{3.3//5.1}{1.3+81\times0.2}=-9.16$（2分）




《电子技术》（机械类）答案及评分标准 第2页（共4页）

(5) $R_{E1}$是交、直流电流串联负反馈，$R_{E2}$是直流电流串联负反馈（1分）。

三、（10分）解：
(1) 开关K断开时，无电容滤波。
$U_A=0.9U_2=0.9\times10=9V$（2分）
$U_B=U_Z=6V$

由 $\frac{U_A-U_B}{I_{Zmax}+I_{Rmin}}\le R\le\frac{U_A-U_B}{I_Z+I_{Rmax}}$

可得 $\frac{9-6}{10+0}\le R\le\frac{9-6}{2+5}\to0.3K\Omega\le R\le0.43K\Omega$

题给限流电阻 R=320KΩ，所以是合适的。（4分）

(2) 开关K闭合时，有电容滤波。
$U_A=1.2U_2=12V$（3分）
$U_B=U_Z=6V$

由 $\frac{U_A-U_B}{I_{Zmax}+I_{Rmin}}\le R\le\frac{U_A-U_B}{I_Z+I_{Rmax}}$

可得 $\frac{12-6}{10+0}\le R\le\frac{12-6}{2+5}\to0.6K\Omega\le R\le0.86K\Omega$

题给限流电阻 R=320KΩ，所以是不合适的。（1分）

四、（11分）解：
$A_1:u_{O1}=u_I+\frac{u_I}{R_1}R_1=2u_I$（4分）

$A_2:\frac{u_{O1}-u_I}{R_2}=C\frac{d(u_I-u_O)}{dt}=C\frac{du_I}{dt}-C\frac{du_O}{dt}$（5分）

$\frac{2u_I-u_I}{R_2}=C\frac{du_I}{dt}-C\frac{du_O}{dt}$

故 $u_I=CR_2\frac{du_I}{dt}-CR_2\frac{du_O}{dt}$

$\therefore u_O=u_I-\frac{1}{CR_2}\int u_Idt$（2分）

五、（8分）


![image](../_visuals/c908ede50a2cea2bb5f3f54422cdd3f4ed6c4390ac65c7c5a510028db1fe3163.png)

《电子技术》（机械类）答案及评分标准 第3页（共4页）

解：$S=\overline{\overline{\overline{AB}A}\cdot\overline{\overline{AB}B}}=\overline{AB}A+\overline{AB}B=(A+B)\overline{AB}=(A+B)(\bar A+\bar B)=A\bar B+\bar AB$（4分）

$C=\overline{\overline{AB}}=AB$（1分）

|A|B|C|S|
|---|---|---|---|
|0|0|0|0|
|0|1|0|1|
|1|0|0|1|
|1|1|1|0|

（2分）是半加器。（1分）

六、（5分）解：电路见图。接地点连接1分，其它两个点连接各2分。

七、（10分）
$F_1=A\bar B=\overline{\overline{A\bar B}}$（3分）
$F_2=\bar AB=\overline{\overline{\bar AB}}$（3分）
逻辑连接图（4分）。

八、（10分）解：功能：异步五进制加法计数器（3分）。


![image](../_visuals/a07569faf892452705a8805cb2959cfeb90c2000e86fbdd6330da243670c0271.png)

《电子技术》（机械类）答案及评分标准 第4页（共4页）

八、波形图（C、Q0、Q1、Q2），7分。

九、（8分）解：由555集成定时器和R、C组成的是单稳态触发电路。（3分）
暂稳态时间 $t_W=1.1RC$（3分）
由$u_O$的波形可知$t_W=6s$，因此
$R=\frac{t_W}{1.1C}=\frac{6}{1.1\times100\times10^{-6}}\Omega=54.5k\Omega$（2分）。

十、（6分）解：$u_O$的波形如下图所示。正、负半周波形各3分。


