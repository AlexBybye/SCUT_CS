---
source_id: university-physics-lab-2-089
course_id: university_physics_lab_2
title: "大物实验备考笔记"
original_file: "学科资料/大物下实验合辑/备考笔记（开源）/大物实验备考笔记.pdf"
document_role: note
year: 
locator_type: page
---

# 大物实验备考笔记

<!-- page: 1 -->



# 大学物理实验：基础篇

## 误差
1. A类（统计）误差：$u_A=\sqrt{\frac{\sum_{i=1}^{n}(x_i-\bar x)^2}{n(n-1)}}=\frac{\sigma}{\sqrt n}$。
2. B类（非统计）误差：$u_B=\frac{\Delta_{\text{仪}}}{\sqrt3}$。仪器误差一般取仪器分度值一半。
3. 合成误差（标准不确定度）：$u=\sqrt{u_A^2+u_B^2}$；测量结果 $x_{\text{测}}=\bar x\pm u$。

## 估算
1. 四舍六入五凑偶：1.26453→1.264；1.26153→1.262（手写示例，第一项疑有笔误，照录）。
2. 测量结果有效数字：①误差保留1位，多余采用“只进不舍”；②间接测量有效值应与误差对齐，舍多余。
3. 格拉布斯准则：①算 $\bar x$ 和 $\sigma$：
$$\sigma=\sqrt{\frac{\sum_{i=1}^{n}(x_i-\bar x)^2}{n-1}}$$
②选 $g_0(n,\alpha)$ 临界值，$\alpha$ 为显著水平。
③$g_i=|x_i-\bar x|/\sigma$，$g_i<g_0$ 正常；$g_i\ge g_0$ 剔除。
④重新对剔除后数据求 $\bar x,\sigma$，再判断。

## 间接测量的算术平均误差
①对函数求全微分（可先取对数）；②合并同一变量系数；③将微分号改为误差号，各项均取绝对值相加。
例：$g=\frac{4\pi^2L}{T^2}$；$\ln g=\ln4+2\ln\pi+\ln L-2\ln T$；
$$\frac{dg}{g}=\frac{dL}{L}-\frac{2dT}{T}$$
$$\frac{u_g}{g}=\sqrt{(u_L/L)^2+(2u_T/T)^2}$$
结果 $g\pm u_g$，$E=|u_g/g|\times100\%$。
原页末句：“完全无关各项据”（字迹略不清），$u_N=E\cdot\bar N$？（原笔记带问号）。

## 有效数字
1. 单位变换时，有效数位不变；20.0 cm=0.0200 m（原笔记单位换算疑有错误，照录）。
2. $\Delta_{\text{仪}}$（仪器误差）取最小分度值一半，则数值可多读一位；或 $a\%\cdot量程$（a为电表级数）。
3. 有效数字从左第一非零开数，一直到最右位。
4. 科学计数法 $a\times10^n$，精确度以a最后一位在原数数位为准。



<!-- page: 2 -->



## 有效数字运算
加减：常识走，$a\pm b$ 与“±”后单位的末位对齐（手写旁注不甚清晰）；乘除：常识走，保留最少位。但可能会因进退位而多少1位。

## 图像
① 最小二乘法拟合：
$$a=\frac{\overline{xy}-\bar x\bar y}{\overline{x^2}-(\bar x)^2},\qquad b=\bar y-a\bar x$$
$$R=\frac{\overline{xy}-\bar x\bar y}{\sqrt{[\overline{x^2}-(\bar x)^2][\overline{y^2}-(\bar y)^2]}}$$
R检验拟合。
② 逐差法：条件：1.偶数组；2.等间距；3.线性变化。
$$\Delta x=\frac1{4\times4}[(x_5-x_1)+(x_6-x_2)+\cdots+(x_8-x_4)].$$


