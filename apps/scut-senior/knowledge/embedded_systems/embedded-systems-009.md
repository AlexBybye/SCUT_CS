---
source_id: embedded-systems-009
course_id: embedded_systems
title: ch5GPIO
original_file: "学科资料/嵌入式/课程PPT讲义/ch5GPIO.ppt"
document_role: note
year: 
locator_type: slide
---

# ch5GPIO

<!-- slide: 1 -->

## 第5章 GPIO

- 嵌入式微控制器原理及设计
- —基于STM32及Proteus仿真开发
- 配套PPT

<!-- slide: 2 -->



《嵌入式微控制器原理及设计——基于STM32及Proteus仿真开发》，电子信息科学与工程类专业系列教材。毕盛、赖晓铮、汪秀敏、冼进 编著，中国工信出版集团、电子工业出版社。责任编辑：凌毅，封面设计：徐海燕。

本书基于STM32芯片及Proteus仿真开发来讲述嵌入式微控制器原理与设计，主要内容包括：嵌入式系统开发的相关背景；嵌入式ARM芯片体系结构及汇编语言；嵌入式系统开发环境、工具、编程语言及库函数；嵌入式芯片基本组成、最小系统、下载方式和低功耗模式；嵌入式芯片接口和嵌入式操作系统。本书分别对微控制器常见的GPIO、中断、异步串行通信、同步串行通信、高级定时器、通用定时器、滴答时钟、ADC、DMA、总线及USB接口进行了讲解；同时对嵌入式物联网操作系统进行了介绍，基于μC/OS-II展开并说明嵌入式操作系统的核心内容和功能；最后通过一个小车的实例说明嵌入式系统综合实例的实现过程。本书在讲解各个知识点的同时设计了Proteus仿真开发实例，从而有助于读者对各个知识点的理解。
本书可作为高等院校电子工程、自动化、计算机科学及技术和电气工程等专业教材和参考书，也可供相关工程技术人员参考。教学资源：http://www.hxedu.com.cn；华信SPOC：http://www.hxspoc.cn；出版社：http://www.phei.com.cn。




|书名|书号|作者|出版社|
|---|---|---|---|
|嵌入式微控制器原理及设计|ISBN 978-7-121-42503-5|毕盛、赖晓铮、汪秀敏、冼进|电子工业出版社|



<!-- slide: 3 -->

- 第5章 GPIO
- 5.1 GPIO结构及特点
- 5.2 GPIO寄存器开发方式
- 5.3 GPIO标准库开发方式
- 5.4 GPIO HAL库开发方式
- 5.5 GPIO LL库开发方式
- 5.6 GPIO应用开发实例

<!-- slide: 4 -->

- 5.1 GPIO结构及特点
- STM32F103R6芯片通用GPIO有PA、PB、PC和PD端口，端口一般包括有15个引脚，具体引脚可表示为Px0~Px15。


LQFP64 引脚排列（俯视；左侧自上而下1–16，下侧自左向右17–32，右侧自下而上33–48，上侧自右向左49–64）。

|引脚号|名称|引脚号|名称|引脚号|名称|引脚号|名称|
|---|---|---|---|---|---|---|---|
|1|VBAT|17|PA3|33|PB12|49|PA14|
|2|PC13-TAMPER-RTC|18|VSS_4|34|PB13|50|PA15|
|3|PC14-OSC32_IN|19|VDD_4|35|PB14|51|PC10|
|4|PC15-OSC32_OUT|20|PA4|36|PB15|52|PC11|
|5|PD0 OSC_IN|21|PA5|37|PC6|53|PC12|
|6|PD1 OSC_OUT|22|PA6|38|PC7|54|PD2|
|7|NRST|23|PA7|39|PC8|55|PB3|
|8|PC0|24|PC4|40|PC9|56|PB4|
|9|PC1|25|PC5|41|PA8|57|PB5|
|10|PC2|26|PB0|42|PA9|58|PB6|
|11|PC3|27|PB1|43|PA10|59|PB7|
|12|VSSA|28|PB2|44|PA11|60|BOOT0|
|13|VDDA|29|PB10|45|PA12|61|PB8|
|14|PA0-WKUP|30|PB11|46|PA13|62|PB9|
|15|PA1|31|VSS_1|47|VSS_2|63|VSS_3|
|16|PA2|32|VDD_1|48|VDD_2|64|VDD_3|


STM32F103RCT6 微控制器实物：方形封装，四边各16个引脚。芯片丝印：ARM、STM32F103、RCT6、GH20M 93、CHN GH 310，以及ST标志。

<!-- slide: 5 -->

- 5.1.1 GPIO功能模式
- GPIO结构如下功能：
- （1）数字输入模式
- （2）模拟输入模式
- （3）推挽输出模式
- （4）开漏输出模式
- （5）GPIO输出速度设定
- （6）钳位功能
- （7）GPIO复用功能
![image](../_visuals/17b9c2d823e9aab669ef8a73dfef3c075cbd7aef8e80f56541821cdabddfb861.png)

GPIO内部结构示意：输入驱动器含上拉/下拉电阻和开关、TTL肖特基触发器及开关、模拟输入、复用功能输入、输入数据寄存器。输出驱动器含位设置/清除寄存器、输出数据寄存器、复用功能输出、输出控制、P-MOS、N-MOS（推挽、开漏或关闭）。I/O引脚含至VDD_FT和VSS的保护二极管。


- 输入驱动器部分，I/O引脚连接可配置的上拉电阻和下拉电阻，并连接到模拟输入，通过肖基特触发器连接复用功能输入；在输出驱动器部分，I/O引脚连接上拉PMOS管和下拉NMOS，并且复用功能通过输出控制连接I/O引脚，在I/O引脚分别上拉和下拉一个保护二极管，对I/O引脚起着保护作用。

<!-- slide: 6 -->

- 5.1.2 GPIO特点及操作
- （1）I/O口电平兼容性，模拟口最大承受3.6V，数字口承受5V。
- （2）I/O口驱动能力，GPIO口最大可以吸收25mA电流，但是总吸收电流不能超过150mA。
- （3）I/O口可内部上拉/下拉设置，简化外部输入电路设计。
- （4）I/O口可配置为外部中断口。
- （5）具有独立的唤醒I/O口，例如一个从待机模式中唤醒的专用引脚PA0。
- （6）I/O口具有锁存功能。
- （7）具有侵入检测引脚。

<!-- slide: 7 -->

- STM32F103R6芯片的每个引脚可以由软件配置输入和输出模式


## GPIO 输出模式
|输出模式|输出信号来源|推挽或开漏|输出带宽|
|---|---|---|---|
|通用开漏输出|输出数据寄存器|开漏|可选2MHz、10MHz、50MHz|
|通用推挽输出|输出数据寄存器|推挽|同上|
|复用开漏输出|片上外设|开漏|同上|
|复用推挽输出|片上外设|推挽|同上|




## GPIO 输入模式
|输入模式|输入信号去向|上拉或下拉|施密特触发器|
|---|---|---|---|
|模拟输入|片上模拟外设 ADC|无|关闭|
|浮空输入|输入数据寄存器或片上外设|无|激活|
|下拉输入|输入数据寄存器或片上外设|下拉|激活|
|上拉输入|输入数据寄存器或片上外设|上拉|激活|



<!-- slide: 8 -->

- 5.1.3 GPIO开发实例
- 设计一个通过按钮控制LED亮、灭的实例，按钮连接PA0，当按下时产生低电平，弹开时产生高电平；LED正端连接3.3V，负端连接限流电阻到PB0，如图所示。
![image](../_visuals/d3c2e5a169901161ab0679fe821cb682e56f71b7101509486d0818b4393280b5.gif)

STM32F103R6 GPIO输入输出示例。左侧S1按键SW-PB与R3 10kΩ上拉至+3.3V并接PA0；D1 LED-GREEN串R2 100Ω接+3.3V和PB0。右侧R1 10kΩ、BTN1、C3 0.1μF构成复位电路；X1 8M配C1/C2 15pF；VBAT接+3.3V，BOOT0接地。动画展示电路仿真。



<!-- slide: 9 -->

- 5.2 GPIO寄存器开发方式


## GPIO 寄存器功能表
|寄存器|功能|
|---|---|
|端口配置低寄存器(GPIO_CRL)|配置端口低8位I/O口 Px0–Px7|
|端口配置高寄存器(GPIO_CRH)|配置端口高8位I/O口 Px7–Px15（原图如此，标准高8位从Px8开始）|
|端口输入数据寄存器(GPIO_IDR)|获取16个I/O口上的输入数据|
|端口输出数据寄存器(GPIO_ODR)|控制16个I/O口输出数据|
|端口位设置/清除寄存器(GPIO_BSRR)|高16位，用于清除Px0–Px15对应的位为0；低16位，用于设置Px0–Px15对应的位为1|
|端口位清除寄存器(GPIO_BRR)|低16位，用于清除Px0–Px15对应的位为0|
|端口配置锁定寄存器(GPIO_LCKR)|第16位，配置端口锁键；15–0位，配置Px0–Px15对应的锁键|


- GPIO有两个32位配置寄存器(GPIOx_CRL和GPIOx_CRH)，两个32位数据寄存器（GPIOx_IDR和GPIOx_ODR），一个32位置位/复位寄存器（GPIO_BSRR），一个16位复位寄存器（GPIOx_BRR）和一个32位锁定寄存器（GPIOx_LCKR）。
- 5.2.1 GPIO寄存器说明

<!-- slide: 10 -->



## GPIO 寄存器地址映像和复位值
|偏移|寄存器|位域|复位值|
|---|---|---|---|
|000h|GPIOx_CRL|各y=0–7，位4y+3:4y+2 CNFy[1:0]；4y+1:4y MODEy[1:0]|0x44444444|
|004h|GPIOx_CRH|各y=8–15，令n=y−8，位4n+3:4n+2 CNFy[1:0]；4n+1:4n MODEy[1:0]|0x44444444|
|008h|GPIOx_IDR|31:16 保留；15:0 IDR[15:0]|低16位均0（原图表）|
|00Ch|GPIOx_ODR|31:16 保留；15:0 ODR[15:0]|低16位均0|
|010h|GPIOx_BSRR|31:16 BR[15:0]；15:0 BSR[15:0]|全部0|
|014h|GPIOx_BRR|31:16 保留；15:0 BR[15:0]|低16位均0|
|018h|GPIOx_LCKR|31:17 保留；16 LCKK；15:0 LCK[15:0]|低17位均0|



<!-- slide: 11 -->

- 5.2.2 GPIO寄存器实现应用实例
- 寄存器的描述参见《STM32F10xxx系列芯片开发手册》


# RM0008 Reference manual
STM32F101xx, STM32F102xx, STM32F103xx, STM32F105xx and STM32F107xx advanced Arm®-based 32-bit MCUs

## Introduction
This reference manual is addressed to application developers.

It provides complete information on how to use the STM32F101xx, STM32F102xx, STM32F103xx and STM32F105xx/STM32F107xx microcontroller memory and peripherals. These devices, featuring different memory sizes, packages and peripherals, are referred to as STM32F10xxx throughout the document, unless otherwise specified.

For ordering information, mechanical and electrical device characteristics refer to the low-, medium-, high- and XL-density STM32F101xx and STM32F103xx datasheets, to the low- and medium-density STM32F102xx datasheets and to the STM32F105xx/STM32F107xx connectivity line datasheet.

For information on programming, erasing and protection of the internal Flash memory refer to:
- PM0075 for low-, medium-, high-density and connectivity line STM32F10xxx devices
- PM0068 for XL-density STM32F10xxx devices.

For information on the Arm® Cortex®-M3 core, refer to PM0056, STM32F10xxx Cortex®-M3 programming manual.

## Related documents
Available from www.st.com:
- STM32F101xx, STM32F102xx, STM32F103xx and STM32F105xx/STM32F107xx datasheets
- STM32F10xxx Cortex®-M3 programming manual (PM0056)
- STM32F10xxx Flash memory programming manual (PM0075)
- STM32F10xxx XL-density Flash memory programming manual (PM0068)




STM32F10xxx参考手册
# 文档使用说明
本手册是STM32微控制器产品的技术参考手册，技术参考手册是有关如何使用该产品的具体信息，包含各个功能模块的内部结构、所有可能的功能描述、各种工作模式的使用和寄存器配置等详细信息。

技术参考手册不包含有关产品技术特征的说明，这些内容在数据手册中。数据手册中的内容包括：产品的基本配置(如内置Flash和RAM的容量、外设模块的种类和数量等)，管脚的数量和分配，电气特性，封装信息，和定购代码等。

STM32是一个微控制器产品系列的总称，目前这个系列中已经包含了多个子系列，分别是：STM32小容量产品、STM32中容量产品、STM32大容量产品和STM32互联型产品；按照功能上的划分，又可分为STM32F101xx、STM32F102xx和STM32F103xx系列；因此STM32产品系列有以下这些数据手册：
- 小容量STM32F101xx：http://www.st.com/stonline/products/literature/ds/15058.pdf
- 中容量STM32F101xx：http://www.st.com/stonline/products/literature/ds/13586.pdf
- 大容量STM32F101xx：http://www.st.com/stonline/products/literature/ds/14610.pdf
- 小容量STM32F102xx：http://www.st.com/stonline/products/literature/ds/15057.pdf
- 中容量STM32F102xx：http://www.st.com/stonline/products/literature/ds/15056.pdf
- 小容量STM32F103xx：http://www.st.com/stonline/products/literature/ds/15060.pdf
- 中容量STM32F103xx：http://www.st.com/stonline/products/literature/ds/13587.pdf
- 大容量STM32F103xx：http://www.st.com/stonline/products/literature/ds/14611.pdf
- 互联型STM32F105xx/STM32F107xx：http://www.st.com/stonline/products/literature/ds/15274.pdf

STM32微控制器产品中大多数功能模块都是在多个产品(或所有产品)中共有的并且是相同的，因此只有一份STM32微控制器产品的技术参考手册对应所有这些产品。技术参考手册对每种功能模块都有专门的一个章节对应，每章的开始申明了这个功能模块的适用范围；例如第5章“备份寄存器”适用于整个STM32微控制器系列，第27章“以太网”只适用于STM32F107xx互联型产品。
为了方便阅读，下一页的表格列出了每个产品子系列所对应功能模块在技术参考手册中的章节一览。

通常在芯片选型的初期，首先要看数据手册以评估该产品是否能够满足设计上的功能需求；在基本选定所需产品后，需要察看技术参考手册以确定各功能模块的工作模式是否符合要求；在确定选型进入编程设计阶段时，需要详细阅读技术参考手册获知各项功能的具体实现方式和寄存器的配置使用。在设计硬件时还需参考数据手册以获得电压、电流、管脚分配、驱动能力等信息。

关于Cortex-M3核心、SysTick定时器和NVIC的详细说明，请参考另一篇ST的文档和一篇ARM的文档：《STM32F10xxx Cortex-M3编程手册》和《Cortex™-M3技术参考手册》。


- 英文版
- 中文版

<!-- slide: 12 -->

- （1）端口配置低寄存器(GPIOx_CRL)，用于配置引脚的功能模式。


偏移地址：0x00；复位值：0x4444 4444。
|位|字段|权限|
|---|---|---|
|31:30|CNF7[1:0]|rw|
|29:28|MODE7[1:0]|rw|
|27:26|CNF6[1:0]|rw|
|25:24|MODE6[1:0]|rw|
|23:22|CNF5[1:0]|rw|
|21:20|MODE5[1:0]|rw|
|19:18|CNF4[1:0]|rw|
|17:16|MODE4[1:0]|rw|
|15:14|CNF3[1:0]|rw|
|13:12|MODE3[1:0]|rw|
|11:10|CNF2[1:0]|rw|
|9:8|MODE2[1:0]|rw|
|7:6|CNF1[1:0]|rw|
|5:4|MODE1[1:0]|rw|
|3:2|CNF0[1:0]|rw|
|1:0|MODE0[1:0]|rw|




位31:30、27:26、23:22、19:18、15:14、11:10、7:6、3:2

CNFy[1:0]：端口x配置位(y=0…7) (Port x configuration bits)

软件通过这些位配置相应的I/O端口，请参考表17端口位配置表。

在输入模式(MODE[1:0]=00)：
- 00：模拟输入模式
- 01：浮空输入模式(复位后的状态)
- 10：上拉/下拉输入模式
- 11：保留

在输出模式(MODE[1:0]>00)：
- 00：通用推挽输出模式
- 01：通用开漏输出模式
- 10：复用功能推挽输出模式
- 11：复用功能开漏输出模式

位29:28、25:24、21:20、17:16、13:12、9:8、5:4、1:0

MODEy[1:0]：端口x的模式位(y=0…7) (Port x mode bits)

软件通过这些位配置相应的I/O端口，请参考表17端口位配置表。
- 00：输入模式(复位后的状态)
- 01：输出模式，最大速度10MHz
- 10：输出模式，最大速度2MHz
- 11：输出模式，最大速度50MHz


- /*设置PA0为输入,配置上拉电阻,
- CNF0=10，MODE0=00*/
- GPIOA->CRL |= 0x00000008;
- GPIOA->CRL &= ~(0x00000007);
- (书中勘误：书中8错误，应该为7）
- /*设置PB0为输出,最大速度10MHz , CNF1=00，MODE1=01*/
- GPIOA->CRL |= 0x00000001;
- GPIOA->CRL &= ~(0x0000000E);

<!-- slide: 13 -->

- （2）端口输入数据寄存器(GPIOx_IDR)，用于读取输入口状态。


地址偏移：0x08；复位值：0x0000 XXXX。
位31:16：保留。
位15至0依次为IDR15、IDR14、IDR13、IDR12、IDR11、IDR10、IDR9、IDR8、IDR7、IDR6、IDR5、IDR4、IDR3、IDR2、IDR1、IDR0，均为r（只读）。




|位|说明|
|---|---|
|31:16|保留，始终读为0。|
|15:0|IDRy[15:0]：端口输入数据(y=0…15) (Port input data)。这些位为只读并只能以字(16位)的形式读出。读出的值为对应I/O口的状态。|


- /*检测PA0的状态*/
- if((GPIOA->IDR & 0x01)== 0)
- /*如果检测为低电平，即按钮按下*/

<!-- slide: 14 -->

- （3）端口输出数据寄存器(GPIOx_ODR)，用于控制引脚的输出。


地址偏移：0Ch；复位值：0x0000 0000。
位31:16：保留。
位15至0依次为ODR15、ODR14、ODR13、ODR12、ODR11、ODR10、ODR9、ODR8、ODR7、ODR6、ODR5、ODR4、ODR3、ODR2、ODR1、ODR0，均为rw。


- GPIOB->ODR &= ~(0x0001);   /*控制PA1输出为低电平，LED亮*/
- GPIOB->ODR |= 0x0001;       /*控制PA1输出为高电平，LED灭*/

<!-- slide: 15 -->

- 5.3 GPIO标准库开发方式
- 5.3.1 GPIO标准库函数说明
- 准库函数手册


# UM0427 用户手册
32位基于ARM微控制器STM32F101xx与STM32F103xx固件函数库

## 介绍
本手册介绍了32位基于ARM微控制器STM32F101xx与STM32F103xx的固件函数库。

该函数库是一个固件函数包，它由程序、数据结构和宏组成，包括了微控制器所有外设的性能特征。该函数库还包括每一个外设的驱动描述和应用实例。通过使用本固件函数库，无需深入掌握细节，用户也可以轻松应用每一个外设。因此，使用本固态函数库可以大大减少用户的程序编写时间，进而降低开发成本。

每个外设驱动都由一组函数组成，这组函数覆盖了该外设所有功能。每个器件的开发都由一个通用API (application programming interface 应用编程界面)驱动，API对该驱动程序的结构，函数和参数名称都进行了标准化。

所有的驱动源代码都符合“Strict ANSI-C”标准（项目于范例文件符合扩充ANSI-C标准）。我们已经把驱动源代码文档化，他们同时兼容MISRA-C 2004标准（根据需要，我们可以提供兼容矩阵）。由于整个固态函数库按照“Strict ANSI-C”标准编写，它不受不同开发环境的影响。仅对话启动文件取决于开发环境。

该固态函数库通过校验所有库函数的输入值来实现实时错误检测。该动态校验提高了软件的鲁棒性。实时检测适合于用户应用程序的开发和调试。但这会增加了成本，可以在最终应用程序代码中移去，以优化代码大小和执行速度。想要了解更多细节，请参阅Section 2.5。

因为该固件库是通用的，并且包括了所有外设的功能，所以应用程序代码的大小和执行速度可能不是最优的。对大多数应用程序来说，用户可以直接使用之，对于那些在代码大小和执行速度方面有严格要求的应用程序，该固件库驱动程序可以作为如何设置外设的一份参考资料，根据实际需求对其进行调整。

此份固件库用户手册的整体架构如下：
- 定义，文档约定和固态函数库规则。
- 固态函数库概述（包的内容，库的架构），安装指南，库使用实例。
- 固件库具体描述：设置架构和每个外设的函数。

STM32F101xx和STM32F103xx在整个文档中被写作STM32F101x。


- STM32标准库提供GPIO库函数，这些函数的声明都包含在头文件“stm_32f10x_gpio.h”文件中。
- STM32的标准库函数对于程序开发人员来说应用非常方便，只需要通过标准库函数手册了解函数的功能和输入参数。


项目结构：
```
Target 1
├── core
│   └── startup_stm32f10x_md.s
├── user
│   ├── main.c
│   ├── system_stm32f10x.c
│   ├── led.c
│   └── key.c
└── lib
    ├── stm32f10x_gpio.c
    └── stm32f10x_rcc.c
```



<!-- slide: 16 -->

- （1）GPIO_init函数


|项目|内容|
|---|---|
|函数名|GPIO_Init|
|函数原形|void GPIO_Init(GPIO_TypeDef* GPIOx, GPIO_InitTypeDef* GPIO_InitStruct)|
|功能描述|根据GPIO_InitStruct中指定的参数初始化外设GPIOx寄存器|
|输入参数1|GPIOx：x可以是A，B，C，D或者E，来选择GPIO外设|
|输入参数2|GPIO_InitStruct：指向结构GPIO_InitTypeDef的指针，包含了外设GPIO的配置信息；参阅Section：GPIO_InitTypeDef查阅更多该参数允许取值范围|
|输出参数|无|
|返回值|无|
|先决条件|无|
|被调用函数|无|


- GPIO_InitTypeDef 结构描述：
- typedef struct
- {
- u16 GPIO_Pin;
- GPIOSpeed_TypeDef GPIO_Speed;
- GPIOMode_TypeDef GPIO_Mode;
- } GPIO_InitTypeDef;


## GPIO_Mode 值
|GPIO_Mode|描述|GPIO_Mode|描述|
|---|---|---|---|
|GPIO_Mode_AIN|模拟输入|GPIO_Mode_Out_OD|开漏输出|
|GPIO_Mode_IN_FLOATING|浮空输入|GPIO_Mode_Out_PP|推挽输出|
|GPIO_Mode_IPD|下拉输入|GPIO_Mode_AF_OD|复用开漏输出|
|GPIO_Mode_IPU|上拉输入|GPIO_Mode_AF_PP|复用推挽输出|




```c
//初始化 LED 控制相关的 GPIO，这是一个私有函数
static void gpio_init(void){
    GPIO_InitTypeDef gpio_init;
    //将 PB0 设置为推挽输出
    gpio_init.GPIO_Mode=GPIO_Mode_Out_PP;
    gpio_init.GPIO_Pin=GPIO_Pin_0;
    gpio_init.GPIO_Speed=GPIO_Speed_50MHz;
    GPIO_Init(GPIOB,&gpio_init);
}
```




```c
//初始化与按钮检测相关的 GPIO，这是一个私有函数
static void gpio_init(void){
    GPIO_InitTypeDef gpio_init;
    //设置 PA0 为上拉输入
    gpio_init.GPIO_Mode=GPIO_Mode_IPU;
    gpio_init.GPIO_Pin=GPIO_Pin_0;
    GPIO_Init(GPIOA,&gpio_init);
```



<!-- slide: 17 -->

- （2）GPIO_SetBits函数


|项目|内容|
|---|---|
|函数名|GPIO_SetBits|
|函数原形|void GPIO_SetBits(GPIO_TypeDef* GPIOx, u16 GPIO_Pin)|
|功能描述|设置指定的数据端口位|
|输入参数1|GPIOx：x可以是A，B，C，D或者E，来选择GPIO外设|
|输入参数2|GPIO_Pin：待设置的端口位；该参数可以取GPIO_Pin_x(x可以是0-15)的任意组合；参阅Section：GPIO_Pin查阅更多该参数允许取值范围|
|输出参数|无|
|返回值|无|
|先决条件|无|
|被调用函数|无|




```c
//通过置高电平熄灭 LED
void led_dark(void){
    GPIO_SetBits(GPIOA,GPIO_Pin_1);
}
```



<!-- slide: 18 -->

- （3）GPIO_ResetBits函数


|项目|内容|
|---|---|
|函数名|GPIO_ResetBits|
|函数原形|void GPIO_ResetBits(GPIO_TypeDef* GPIOx, u16 GPIO_Pin)|
|功能描述|清除指定的数据端口位|
|输入参数1|GPIOx：x可以是A，B，C，D或者E，来选择GPIO外设|
|输入参数2|GPIO_Pin：待清除的端口位；该参数可以取GPIO_Pin_x(x可以是0-15)的任意组合；参阅Section：GPIO_Pin查阅更多该参数允许取值范围|
|输出参数|无|
|返回值|无|
|先决条件|无|
|被调用函数|无|




```c
//通过置低电平点亮LED
void led_light(void){
    GPIO_ResetBits(GPIOB,GPIO_Pin_0);
}
```



<!-- slide: 19 -->

- （4）GPIO_ReadInputDataBit函数


|条目|内容|
|--|--|
|函数名|GPIO_ReadInputDataBit|
|函数原形|u8 GPIO_ReadInputDataBit(GPIO_TypeDef* GPIOx, u16 GPIO_Pin)|
|功能描述|读取指定端口管脚的输入|
|输入参数1|GPIOx：x可以是A、B、C、D或者E，来选择GPIO外设|
|输入参数2|GPIO_Pin：待读取的端口位。参阅Section: GPIO_Pin查阅更多该参数允许取值范围|
|输出参数|无|
|返回值|输入端口管脚值|
|先决条件|无|
|被调用函数|无|




```c
//按钮检测，1-按钮按下；0-按钮松开
char key_press(void){
    return !GPIO_ReadInputDataBit(GPIOA, GPIO_Pin_0);
}
```



<!-- slide: 20 -->

- 5.3.2 GPIO标准库应用实例


main.c 文件
```c
//按钮控制LED的亮、灭。
//如果按下，则点亮LED；否则熄灭LED
#include "stm32f10x.h"
#include "stm32f10x_gpio.h"
#include "led.h"
#include "key.h"
int main(void){
    led_init(); //初始化LED
    key_init(); //初始化按键
    while(1){
        if(key_press()){ //按钮按下
            led_light(); //点亮LED
        }else{ //按钮松开
            led_dark(); //熄灭LED
        }
    }
    return 0;
}
```




key.c 文件
```c
//实现与按钮检测相关的接口 key.c
#include "stm32f10x_rcc.h"
#include "stm32f10x_gpio.h"
static void rcc_init(void);
static void gpio_init(void);
//初始化与按钮检测相关的时钟和 GPIO
void key_init(void){
    rcc_init();
    gpio_init();
}
//按钮检测，1-按钮按下；0-按钮松开
char key_press(void){
    return !GPIO_ReadInputDataBit(GPIOA,GPIO_Pin_0);
}
//初始化与按钮检测相关的时钟，这是一个私有函数
static void rcc_init(void){
    RCC_APB2PeriphClockCmd(RCC_APB2Periph_GPIOA,ENABLE);
}
//初始化与按钮检测相关的GPIO，这是一个私有函数
static void gpio_init(void){
    GPIO_InitTypeDef gpio_init;
    //设置PA0为上拉输入
    gpio_init.GPIO_Mode=GPIO_Mode_IPU;
    gpio_init.GPIO_Pin=GPIO_Pin_0;
    GPIO_Init(GPIOA,&gpio_init);
}
```




led.c 文件
```c
#include "stm32f10x_rcc.h"
#include "stm32f10x_gpio.h"
static void rcc_init(void);
static void gpio_init(void);
//初始化与LED控制相关的时钟和GPIO
void led_init(void){
    rcc_init();
    gpio_init();
}
//通过置低电平点亮LED
void led_light(void){
    GPIO_ResetBits(GPIOB,GPIO_Pin_0);
}
//通过置高电平熄灭LED
void led_dark(void){
    GPIO_SetBits(GPIOA,GPIO_Pin_1);
}
//初始化与LED(PB0)相关的时钟，这是一个私有函数
static void rcc_init(void){
    //Port B口时钟使能
    RCC_APB2PeriphClockCmd(RCC_APB2Periph_GPIOB,ENABLE);
}
//初始化LED控制相关的GPIO，这是一个私有函数
static void gpio_init(void){
    GPIO_InitTypeDef gpio_init;
    //将PB0设置为推挽输出
    gpio_init.GPIO_Mode=GPIO_Mode_Out_PP;
    gpio_init.GPIO_Pin=GPIO_Pin_0;
    gpio_init.GPIO_Speed=GPIO_Speed_50MHz;
    GPIO_Init(GPIOB,&gpio_init);
}
```



<!-- slide: 21 -->

- 5.4 GPIO HAL库开发方式


UM1850 User manual — Description of STM32F1 HAL and Low-layer drivers

## Introduction

STM32Cube™ is an STMicroelectronics original initiative to make developers' lives easier by reducing development efforts, time and cost. STM32Cube covers the whole STM32 portfolio.

STM32Cube Version 1.x includes:
- STM32CubeMX, a graphical software configuration tool that allows the generation of C initialization code using graphical wizards.
- A comprehensive embedded software platform, delivered per series (such as STM32CubeF1 for STM32F1 series)
  - The STM32Cube HAL, STM32 abstraction layer embedded software ensuring maximized portability across the STM32 portfolio
  - Low Layer APIs (LL) offering a fast light-weight expert-oriented layer which is closer to the hardware than the HAL. LL APIs are available only for a set of peripherals.
  - A consistent set of middleware components such as RTOS, USB, TCP/IP, Graphics
  - All embedded software utilities delivered with a full set of examples.

The HAL driver layer provides a generic multi-instance simple set of APIs (application programming interfaces) to interact with the upper layer (application, libraries and stacks).

The HAL driver APIs are split into two categories: generic APIs which provide common and generic functions for all the STM32 series and extension APIs which include specific and customized functions for a given line or part number. The HAL drivers include a complete set of ready-to-use APIs which simplify the user application implementation. As an example, the communication peripherals contain APIs to initialize and configure the peripheral, manage data transfers in polling mode, handle interrupts or DMA, and manage communication errors.

The HAL drivers are feature-oriented instead of IP-oriented. As an example, the timer APIs are split into several categories following the IP functions: basic timer, capture, pulse width modulation (PWM), etc.. The HAL driver layer implements run-time failure detection by checking the input values of all functions. Such dynamic checking contributes to enhance the firmware robustness. Run-time detection is also suitable for user application development and debugging.

The LL drivers offer hardware services based on the available features of the STM32 peripherals. These services reflect exactly the hardware capabilities and provide atomic operations that must be called following the programming model described in the product line reference manual. As a result, the LL services are not based on standalone processes and do not require any additional memory resources to save their states, counter or data pointers: all operations are performed by changing the associated peripheral registers content. Contrary to the HAL, the LL APIs are not provided for peripherals for which optimized access is not a key feature, or for those requiring heavy software configuration and/or complex upper level stack (such as FSMC, USB, SDMMC).

The HAL and LL are complementary and cover a wide range of applications requirements:
- The HAL offers high-level and feature-oriented APIs, with a high-portability level. They hide the [原图截断]


- HAL库函数手册

<!-- slide: 22 -->

- 5.4.1 GPIO HAL函数说明
- STM32固件库提供GPIO HAL库函数，这些函数的声明都包含在头文件“stm32f1xx_hal_gpio.h”文件中，GPIO HAL库函数说明。
- GPIO_TypeDef结构体


```c
typedef struct
{
    __IO uint32_t CRL; //端口配置低寄存器（32位）
    __IO uint32_t CRH; //端口配置高寄存器（32位）
    __IO uint32_t IDR; //端口输入寄存器（32位）
    __IO uint32_t ODR; //端口输出寄存器（32位）
    __IO uint32_t BSRR; //端口位设置/清除寄存器（32位）
    __IO uint32_t BRR; //端口位清除寄存器（16位）
    __IO uint32_t LCKR; //端口配置锁存寄存器（32位）
} GPIO_TypeDef;
```




GPIO_InitTypeDef结构体：定义端口的引脚号、引脚模式、是否上拉和速度。
```c
typedef struct
{
    uint32_t Pin; //选择引脚号
    uint32_t Mode; //设置引脚工作模式
    uint32_t Pull; //引脚是否上拉或下拉
    uint32_t Speed; //设置引脚速度
} GPIO_InitTypeDef;
```



<!-- slide: 23 -->

- 初始化


（1）`void HAL_GPIO_Init(GPIO_TypeDef *GPIOx, GPIO_InitTypeDef *GPIO_Init)`
功能：GPIO初始化。
实例：其中在GPIO_InitStruct结构体中，设定好引脚号、引脚工作模式、上拉或下拉和输出速度。
```c
GPIO_InitStruct.Pin = GPIO_PIN_0; //引脚0
GPIO_InitStruct.Mode = GPIO_MODE_OUTPUT_PP; //推挽输出
GPIO_InitStruct.Pull = GPIO_NOPULL; //不用上拉和下拉
GPIO_InitStruct.Speed = GPIO_SPEED_FREQ_HIGH; //输出速度高速
//实现设置 PB0
HAL_GPIO_Init(GPIOB, &GPIO_InitStruct);
```
（2）`void HAL_GPIO_DeInit(GPIO_TypeDef *GPIOx, uint32_t GPIO_Pin)`
功能：在函数初始化之后的引脚恢复成默认的状态，即各个寄存器复位时的值。
实例：`HAL_GPIO_Init(GPIOB, GPIO_PIN_0);`（原文）。



<!-- slide: 24 -->



（1）`GPIO_PinState HAL_GPIO_ReadPin(GPIO_TypeDef* GPIOx, uint16_t GPIO_Pin)`
功能：读取引脚的电平状态、函数返回值为0或1。
实例：`HAL_GPIO_ReadPin(GPIOA, GPIO_PIN_0)`。
`void HAL_GPIO_WritePin(GPIO_TypeDef* GPIOx, uint16_t GPIO_Pin, GPIO_PinState PinState)`
功能：引脚写0或1。
实例：`HAL_GPIO_WritePin(GPIOB, GPIO_PIN_0,0);`
（2）`void HAL_GPIO_TogglePin(GPIO_TypeDef* GPIOx, uint16_t GPIO_Pin)`
功能：翻转引脚的电平状态。
实例：`HAL_GPIO_TogglePin(GPIOB, GPIO_PIN_0);` //常用在LED上
（3）`HAL_StatusTypeDef HAL_GPIO_LockPin(GPIO_TypeDef* GPIOx, uint16_t GPIO_Pin)`
功能：锁住引脚电平，比如说一个引脚的当前状态是1，当这个引脚电平变化时保持锁定时的值。
实例：`HAL_GPIO_LockPin(GPIOB, GPIO_PIN_0);`


- 操作说明

<!-- slide: 25 -->



（4）`void HAL_GPIO_EXTI_IRQHandler(uint16_t GPIO_Pin)`
功能：外部中断服务函数，清除中断标志位。
实例：`HAL_GPIO_EXTI_IRQHandler(GPIO_PIN_0);`
（5）`void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin)`
功能：中断回调函数，可以理解为中断函数具体要响应的动作。
实例：`HAL_GPIO_EXTI_Callback(GPIO_PIN_0);`
注意：在引入pin引脚时，实例都只对单个引脚操作，例如GPIO_PIN_0；也可以对多个引脚同时操作，例如同时操作引脚0和引脚1，可写为：`GPIO_PIN_0 | GPIO_PIN_1`。



<!-- slide: 26 -->

- 5.4.2 GPIO HAL库应用实例
- 首先利用配合HAL库使用的STM32CubeMX软件对芯片中的外设和时钟进行配置，并产生出HAL库初始的程序。
- （1）利用STM32CubeMX进行外设配置。主要是配置PA0配置为输入，PB0配置为输出；以及外部时钟引脚配置（由于系统中采用外部时钟）。
![必要图示](../_visuals/702d3daaf6d928bc20d0d7792339676362ba06291a7064bf99a9c255f88b8d82.png)

STM32F103R6Tx LQFP64 引脚配置：PD0→RCC_OSC_IN；PD1→RCC_OSC_OUT；PA0→GPIO_Input；PB0→GPIO_Output；NRST、BOOT0、VBAT、VDD、VSS、VDDA、VSSA等。


STM32CubeMX GPIO Configuration，Group By Peripherals，System Core > GPIO。GPIO、RCC标签。PA0-WKUP：Input mode、No pull-up and no pull-down、Maximum n/a；PB0：GPIO output level Low，Output Push Pull（列表截断），No pull-up/down，速度 High。Modified均勾选。PA0-WKUP Configuration：GPIO mode Input mode，GPIO Pull-up/Pull-down No pull-up and no pull-down；User Label空。
- GPIO引脚设置：

<!-- slide: 27 -->

- （2）对时钟进行配置。可对芯片各外设的时钟模块进行配置，本实例用到了PORTA和PORTB，都属于APB2外设总线，被配置为72MHz。
![必要图示](../_visuals/f274586ac75a866d369b1ad3f109847681df79ecdedc35acfa40e53a8006ca46.png)

Clock Configuration：LSE输入32.768kHz（0–1000kHz），LSI RC 40kHz→RTC 40kHz与IWDG 40kHz；HSI RC 8MHz→FLITFCLK 8MHz；HSE输入8MHz（4–16MHz），预分频/1→PLL Source Mux HSE，PLL 8MHz×9→PLLCLK；System Clock Mux选PLLCLK→SYSCLK 72MHz，AHB Prescaler /1→HCLK 72MHz（上限72MHz）→AHB bus/core/memory/DMA 72MHz、Cortex System timer /1→72MHz、FCLK 72MHz。APB1 Prescaler /2→PCLK1 36MHz（上限36MHz），APB1 timer clocks ×2=72MHz；APB2 Prescaler /1→PCLK2 72MHz（上限72MHz），APB2 timer clocks ×1=72MHz，ADC Prescaler /2→ADC1,2 36MHz。USB Prescaler /1→USB 72MHz（未启用显示灰色）。Enable CSS。


Pinout & Configuration > System Core > RCC Mode and Configuration > Mode。High Speed Clock(HSE)：Crystal/Ceramic Resonator；Low Speed Clock(LSE)：Disable；Master Clock Output未勾选。
- 时钟引脚设置：

<!-- slide: 28 -->

- （3）产生出代码。本实例采用IDE MDK-ARMv5开发环境，其他默认配置。


Project Manager > Project Settings
- Project Name: keyled_hal
- Project Location: `D:\STM32Proteus\bookzhengli\GPIO\HALlib\`
- Application Structure: Basic（Do not generate the main() 未选）
- Toolchain Folder Location: 同Project Location
- Toolchain/IDE: MDK-ARM，Min Version: V5，Generate Under Root 未选。
Linker Settings：Minimum Heap Size 0x200、Minimum Stack Size 0x400。
Mcu and Firmware Package：Mcu Reference STM32F103R6Tx；Firmware Package Name and Version STM32Cube FW_F1 V1.8.3；Use latest available version、Use Default Firmware Location 已勾选。


Project Manager > Advanced Settings > Driver Selector。RCC、GPIO的驱动选择为HAL，GPIO下拉菜单可选HAL或LL。

<!-- slide: 29 -->

- 配置完成后，按下“GENERATE CODE”按钮，就会生成基本程序。同时根据实例添加key.c、key.h和led.c、led.h代码，最后得到程序代码结构如下：


MDK工程 keyled_hal：Application/MDK-ARM/startup_stm32f103x6.s；Application/User/main.c、gpio.c、stm32f1xx_it.c、stm32f1xx_hal_msp.c、key.c、led.c。Drivers/STM32F1xx_HAL_Driver 下 stm32f1xx_hal_gpio_ex.c、stm32f1xx_hal_tim.c、stm32f1xx_hal_tim_ex.c、stm32f1xx_hal.c、stm32f1xx_hal_rcc.c、stm32f1xx_hal_rcc_ex.c、stm32f1xx_hal_gpio.c、stm32f1xx_hal_dma.c、stm32f1xx_hal_cortex.c、stm32f1xx_hal_pwr.c。
main.c:
```c
/* Initialize all configured peripherals */
MX_GPIO_Init();
/* USER CODE BEGIN 2 */

/* USER CODE END 2 */

/* Infinite loop */
/* USER CODE BEGIN WHILE */
while (1)
{
    if(key_press()){
        led_light();
    }else{
        led_dark();
    }
}
/* USER CODE END WHILE */
/* USER CODE BEGIN 3 */
/* USER CODE END 3 */
```



<!-- slide: 30 -->

- 其中，在Application/User文件夹中自动会生成main.c、gpio.c、stm32flxx_it.c和stm32f1xx_hal_msp.c代码。但需要在main.c中添加代码如下：


```c
int main(void)
{
    /* USER CODE BEGIN 1 */
    /* USER CODE END 1 */
    /* MCU Configuration-------------------------------------------------*/
    /* Reset of all peripherals, Initializes the Flash interface and the Systick. */
    HAL_Init();
    /* USER CODE BEGIN Init */
    /* USER CODE END Init */
    /* Configure the system clock */
    SystemClock_Config();
    /* USER CODE BEGIN SysInit */
    /* USER CODE END SysInit */
    /* Initialize all configured peripherals */
    MX_GPIO_Init();
    /* USER CODE BEGIN 2 */
    /* USER CODE END 2 */
    /* Infinite loop */
    /* USER CODE BEGIN WHILE */
    while (1)
    {
        if(key_press()){
            led_light();
        }else{
            led_dark();
        }
    }
    /* USER CODE END WHILE */
    /* USER CODE BEGIN 3 */
    /* USER CODE END 3 */
}
```




编写led.c代码如下：
```c
#include "led.h"
//通过置低电平点亮LED
void led_light(void){
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_0, GPIO_PIN_RESET);
}
//通过置高电平熄灭LED
void led_dark(void){
    HAL_GPIO_WritePin(GPIOB, GPIO_PIN_0, GPIO_PIN_SET);
}
```




编写key.c代码如下：
```c
#include "key.h"
//KEY 按键读取，1-按钮按下；0-按钮松开
char key_press(void){
    //KEY 按键读取
    return !HAL_GPIO_ReadPin(GPIOA,GPIO_PIN_0);
}
```



<!-- slide: 31 -->

- 5.5 GPIO LL库开发方式
- 5.5.1 GPIO LL函数说明


PDF书签（1/1166，75%）：
52 LL EXTI Generic Driver；53 LL GPIO Generic Driver；54 LL I2C Generic Driver；55 LL I2S Generic Driver；56 LL IWDG Generic Driver；57 LL PWR Generic Driver；58 LL RCC Generic Driver；59 LL RTC Generic Driver；60 LL SPI Generic Driver；61 LL SYSTEM Generic Driver；62 LL TIM Generic Driver；63 LL USART Generic Driver；64 LL UTILS Generic Driver；65 LL WWDG Generic Driver；66 Correspondence between API registers and API low-layer driver functions。
UM1850 User manual — Description of STM32F1 HAL and Low-layer drivers

## Introduction

STM32Cube™ is an STMicroelectronics original initiative to make developers' lives easier by reducing development efforts, time and cost. STM32Cube covers the whole STM32 portfolio.

STM32Cube Version 1.x includes:
- STM32CubeMX, a graphical software configuration tool that allows the generation of C initialization code using graphical wizards.
- A comprehensive embedded software platform, delivered per series (such as STM32CubeF1 for STM32F1 series)
  - The STM32Cube HAL, STM32 abstraction layer embedded software ensuring maximized portability across the STM32 portfolio
  - Low Layer APIs (LL) offering a fast light-weight expert-oriented layer which is closer to the hardware than the HAL. LL APIs are available only for a set of peripherals.
  - A consistent set of middleware components such as RTOS, USB, TCP/IP, Graphics
  - All embedded software utilities delivered with a full set of examples.

The HAL driver layer provides a generic multi-instance simple set of APIs (application programming interfaces) to interact with the upper layer (application, libraries and stacks).

The HAL driver APIs are split into two categories: generic APIs which provide common and generic functions for all the STM32 series and extension APIs which include specific and customized functions for a given line or part number. The HAL drivers include a complete set of ready-to-use APIs which simplify the user application implementation. As an example, the communication peripherals contain APIs to initialize and configure the peripheral, manage data transfers in polling mode, handle interrupts or DMA, and manage communication errors.

The HAL drivers are feature-oriented instead of IP-oriented. As an example, the timer APIs are split into several categories following the IP functions: basic timer, capture, pulse width modulation (PWM), etc.. The HAL driver layer implements run-time failure detection by checking the input values of all functions. Such dynamic checking contributes to enhance the firmware robustness. Run-time detection is also suitable for user application development and debugging.

The LL drivers offer hardware services based on the available features of the STM32 peripherals. These services reflect exactly the hardware capabilities and provide atomic operations that must be called following the programming model described in the product line reference manual. As a result, the LL services are not based on standalone processes and do not require any additional memory resources to save their states, counter or data pointers: all operations are performed by changing the associated peripheral registers content. Contrary to the HAL, the LL APIs are not provided for peripherals for which optimized access is not a key feature, or for those requiring heavy software configuration and/or complex upper level stack (such as FSMC, USB, SDMMC).

The HAL and LL are complementary and cover a wide range of applications requirements:
- The HAL offers high-level and feature-oriented APIs, with a high-portability level. They hide the MCU and peripheral complexity to end-user.
- The LL offers low-level APIs at registers level, with better optimization but less portability. They [原图截断]



<!-- slide: 32 -->

- STM32固件库提供GPIO LL库函数，这些函数的声明和实现主要包含在头文件“stm32f1xx_ll_gpio.h”文件中，LL库的一大特点就是巧妙运用C语言的静态、内联函数来直接操作寄存器。LL绝大多数函数在.h文件中并且都是静态内联函数。在LL库中，只有少数函数接口是放在.c文件中的。
- 例如在“stm32f1xx_ll_gpio.h”文件中实现LL_GPIO_SetOutputPin内联函数的写法如下：
- __STATIC_INLINE void LL_GPIO_SetOutputPin(GPIO_TypeDef *GPIOx, uint32_t PinMask)
- {
- WRITE_REG(GPIOx->BSRR, (PinMask >> GPIO_PIN_MASK_POS) & 0x0000FFFFU);
- }

<!-- slide: 33 -->

- 5.5.2 GPIO LL应用实例
- 首先利用配合LL库使用的STM32CubeMX软件对芯片中的外设和时钟进行配置，并产生出LL库初始的程序。


MDK工程 keyled_ll。Application/MDK-ARM；Application/User/main.c、gpio.c、stm32f1xx_it.c、key.c、led.c；Drivers/STM32F1xx_HAL_Driver/stm32f1xx_ll_gpio.c、stm32f1xx_ll_pwr.c、stm32f1xx_ll_exti.c、stm32f1xx_ll_rcc.c、stm32f1xx_ll_utils.c；Drivers/CMSIS/system_stm32f1xx.c；CMSIS。
main.c:
```c
/* Initialize all configured peripherals */
MX_GPIO_Init();
/* USER CODE BEGIN 2 */

/* USER CODE END 2 */

/* Infinite loop */
/* USER CODE BEGIN WHILE */
while (1)
{
    if(key_press()){
        led_light();
    }else{
        led_dark();
    }
}
/* USER CODE END WHILE */
/* USER CODE BEGIN 3 */
/* USER CODE END 3 */
```



<!-- slide: 34 -->

- 在Application/User文件夹中自动会生成main.c、gpio.c、stm32flxx_it.c和stm32f1xx_hal_msp.c代码。但需要在main.c中添加代码，这部分和HAL库一样。


编写 led.c 代码如下：
```c
#include "led.h"
//通过置低电平点亮LED
void led_light(void){
    LL_GPIO_ResetOutputPin(GPIOB,LL_GPIO_PIN_0);
}
//通过置高电平熄灭LED
void led_dark(void){
    LL_GPIO_SetOutputPin(GPIOB,LL_GPIO_PIN_0);
}
```




编写 key.c 代码如下：
```c
#include "key.h"
//KEY 按键读取，1按钮按下；0按钮松开
char key_press(void){
    if ((LL_GPIO_ReadInputPort(GPIOA) & 0x00000001) == 0)
        return 1;
    else
        return 0;
}
```



<!-- slide: 35 -->

- 5.6 GPIO应用开发实例
- GPIO可常用于输出控制各种设备，例如数码管；也可以用于输入检测，例如行列式键盘输入等。

<!-- slide: 36 -->

- LED数码管（LED Segment Displays）是由多个发光二极管封装在一起组成“8”字型的器件，引线已在内部连接完成，只需引出它们的各个笔划，公共电极。LED数码管常用段数一般为7段，有的另加一个小数点，所以此时会称为8段，LED数码管根据LED的接法不同分为共阴和共阳两类。
七段数码管段位：A=顶部横段，B=右上竖段，C=右下竖段，D=底部横段，E=左下竖段，F=左上竖段，G=中部横段，DP=右下角小数点。
七段数码管共阴极与共阳极连接方式：共阴极方案中a、b、c、d、e、f、g、dp分别串接限流电阻和LED，各LED阴极并接GND；共阳极方案中各LED阳极并接+5V，阴极分别经串联限流电阻引出至a–g及dp。
- 5.6.1数码管显示实例
- 例如，针对一个共阴极8段数码管，公共端接地，段码A,B,C,D,E,F,G,DP分别连接11011010，显示数字“2”。
七段数码管显示数字2：A、B、G、E、D段点亮（红色）；F、C和DP不亮。

<!-- slide: 37 -->

- 静态显示驱动:
- 静态驱动也称直流驱动。静态驱动是指每个数码管的每一个段码都由单片机的一个I/O口进行驱动，或者使用如BCD码计数器进行驱动。静态驱动的优点是编程简单，显示亮度高，缺点是占用I/O口多，如驱动5个数码管静态显示则需要5×8＝40根I/O口来驱动，故实际应用时必须增加驱动器进行驱动，增加了硬体电路的复杂性。
![image](../_visuals/879ad334e9e2de2175c30728776f37d0ce18828e54e96d770dd8790a2f076db3.png)

LED1、LED2均为DPY型号数码管，端子1–8对应a、b、c、d、e、f、g、dp，每个段端子串联一个电阻；端子9为com，两个数码管的com均连接地。



<!-- slide: 38 -->

- 动态显示驱动
- 动态驱动是将所有数码管的8个显示笔画"a,b,c,d,e,f,g,dp "的同名端连在一起，另外为每个数码管的公共极COM增加位元选通控制电路，位元选通由各自独立的I/O线控制，当单片机输出字形码时，所有数码管都接收到相同的字形码，但究竟是哪个数码管会显示出字形，取决于单片机对位元选通COM端电路的控制，所以我们只要将需要显示的数码管的选通控制打开，该位元就显示出字形，没有选通的数码管就不会亮。
![image](../_visuals/c987716b4ebd4228af52db56ee25d1ce4ccd3d3e2de32a2286f9e56169e33b3c.gif)

Proteus四位数码管D1动态显示示例，首帧可见“123”及第四位未点亮。段口A、B、C、D、E、F、G、DP，位选择端1234。


- HAL_Delay(1);
- HAL_Delay(50);
![image](../_visuals/cfe52550775360eb6a7b39996ef9f37f85c377e131432b0b3119bc6c0d20a397.gif)

Proteus四位数码管D1扫描显示示例，首帧可见第二位显示数字2，其余位未点亮。



> 备注：透过分时轮流控制各个LED数码管的COM端，就使各个数码管轮流受控显示，这就是动态驱动。在轮流显示过程中，每位元数码管的点亮时间为1～2ms，由于人的视觉暂留现象及发光二极管的余辉效应，尽管实际上各位数码管并非同时点亮，但只要扫描的速度足够快，给人的印象就是一组稳定的显示，不会有闪烁感，动态显示的效果和静态显示是一样的，能够节省大量的I/O口，而且功耗更低。

<!-- slide: 39 -->

- 【例5.5】 利用动态显示驱动方式，在4个LED数码管上显示“2021”数字。
![image](../_visuals/85ab45b6e29ba2959c37653fbb3da03cff9b2d55a4f1084b98d44ab098fb70ef.gif)

四位七段数码管动态显示电路，段选端通过限流电阻连接至微控制器GPIO，位选1至4通过四路晶体管驱动，微控制器为STM32。首帧数码管前两位显示20。



<!-- slide: 40 -->

- 使用STM32CubeMX工具配置PA0,PA1,PA2,PA3,PA4, PA5,PA6,PA7和PB0,PB1,PB3,PB4为输出。
STM32CubeMX STM32F103R6Tx（LQFP64）GPIO配置图：PA0、PA1、PA2、PA3、PA4、PA5、PA6、PA7、PB0、PB1、PB3、PB4配置为GPIO_Output；PD0为RCC_OSC_IN，PD1为RCC_OSC_OUT；BOOT0与NRST为专用引脚。其余未配置引脚保持灰色。

<!-- slide: 41 -->



```c
/* USER CODE BEGIN WHILE */
while (1)
{
    /* USER CODE END WHILE */
    DISPLAY_Buffer[0]=2;
    DISPLAY_Buffer[1]=0;
    DISPLAY_Buffer[2]=2;
    DISPLAY_Buffer[3]=1;

    GPIOSetMutiValue(GPIOB,0XFF,0x1); //字符显示
    GPIOSetMutiValue(DSPORT,0XFF,NixieTubeBit[DISPLAY_Buffer[0]]); //字符显示
    HAL_Delay(1);

    GPIOSetMutiValue(GPIOB,0XFF,0x2); //字符显示
    GPIOSetMutiValue(DSPORT,0XFF,NixieTubeBit[DISPLAY_Buffer[1]]); //字符显示
    HAL_Delay(1);

    GPIOSetMutiValue(GPIOB,0XFF,0x8); //字符显示
    GPIOSetMutiValue(DSPORT,0XFF,NixieTubeBit[DISPLAY_Buffer[2]]); //字符显示
    HAL_Delay(1);

    GPIOSetMutiValue(GPIOB,0XFF,0x10); //字符显示
    GPIOSetMutiValue(DSPORT,0XFF,NixieTubeBit[DISPLAY_Buffer[3]]); //字符显示
    HAL_Delay(1);
    /* USER CODE BEGIN 3 */
}
```




```c
/* FunctionName : GPIOSetMutiValue(GPIO_TypeDef* GPIOx,uint16_t ;)
 * Description  : 输出多个位，GPIO_Pin_Position为要输出的位，PortVal是要输出的端口值
 * EntryParameter : (GPIO_TypeDef* GPIOx,uint16_t GPIO_Pin_Position,uint16_t PortVal)
 * ReturnValue    : NO
 */
void GPIOSetMutiValue(GPIO_TypeDef* GPIOx,uint16_t GPIO_Pin_Position,uint16_t PortVal)
{
    uint8_t i=0;
    uint16_t k=0;
    uint16_t b=0x0001;
    k=GPIO_Pin_Position & PortVal;
    for(i=0;i<8;i++)
    {
        if(k&(0x01))
        {
            HAL_GPIO_WritePin(GPIOx,b,GPIO_PIN_SET);
        }
        else
        {
            HAL_GPIO_WritePin(GPIOx,b,GPIO_PIN_RESET);
        }
        b<<=1;
        k>>=1;
    }
}
```


- main( )


```c
/* Private variables ---------------------------------------------------------*/
uint8_t NixieTubeBit[]={0xc0,0xF9,0xa4,0xb0,0x99,0x92,0x82,0xf8,0x80,0x90};
int8_t DISPLAY_Buffer[]={0,0,0,0};
```


- GPIOSetMutiValue( )

<!-- slide: 42 -->

- 5.6.2 行列式键盘扫描实例
- 设计一个2×2行列式键盘，将键盘的每一列配置为下拉输入，依次给每一行输出高电平，如果这一行某一列的按键按下，则会在那一列产生高电平，并控制对应LED的亮、灭。具体控制过程如下：S1、S2、S3和S4控制LED1、LED2、LED3和LED4。
![image](../_visuals/c183c46ace2fd0b432cf83f38cac1a4b61ac4d5c474c992ff8c2b197724b630c.gif)

STM32F103矩阵按键扫描实验：四个LED D1–D4（LED-GREEN）各由3.3V经LED及100Ω电阻连接PA0–PA3；四个按键形成2×2矩阵，PB0、PB1连接行，PB2、PB3连接列；NRST使用10kΩ上拉、电容C3=0.1μF及复位按键BTN1；外部晶振X1=8M，C1、C2=15pF；VBAT接3.3V，BOOT0接地。动画首帧D1亮，其余三灯灭。



<!-- slide: 43 -->

- 行列式键盘扫描
- 独立式键盘的电路简单，易于编程，但占用的IO口线较多，当需要较多按键时可能产生IO口资源紧张问题。行列式键盘将IO口分为行线和列线，按键跨接在行线和列线上，并且把行线和列线设定为输出或输入。 这些按键都有是一端跨在一根输出线上，另一端跨在一根输入线上， 要是没有按键按下时，输入状态和输出状态没有任何关系，这时嵌入式微控制器读输入线的状态，得到的结果全是默认或设定的值；若有按键按下，输出线的状态就会反映在输入线上。然后根据输入和输出线的交叉关系，就能计算出具体的键值。

<!-- slide: 44 -->

- 使用STM32CubeMX工具配置PA0,PA1,PA2,PA3为输出，PB0,PB1,PB2,PB3为输入，同时PB2和PB3配置为下拉，具体配置
STM32CubeMX STM32F103R6Tx（LQFP64）配置：PA0–PA3及PB0、PB1为GPIO_Output；PB2、PB3为GPIO_Input；PD0为RCC_OSC_IN，PD1为RCC_OSC_OUT；BOOT0与NRST专用引脚。


GPIO Mode and Configuration → Configuration → Group By Peripherals → GPIO / RCC。
|Pin Name|Signal on Pin|GPIO output level|GPIO mode|GPIO Pull-up/Pull-down|Maximum output speed|Modified|
|---|---|---|---|---|---|---|
|PA0-WKUP|n/a|Low|Output Push Pull|No pull-up and no pull-down|Low|否|
|PA1|n/a|Low|Output Push Pull|No pull-up and no pull-down|Low|否|
|PA2|n/a|Low|Output Push Pull|No pull-up and no pull-down|Low|否|
|PA3|n/a|Low|Output Push Pull|No pull-up and no pull-down|Low|否|
|PB0|n/a|Low|Output Push Pull|No pull-up and no pull-down|Low|否|
|PB1|n/a|Low|Output Push Pull|No pull-up and no pull-down|Low|否|
|PB2|n/a|n/a|Input mode|Pull-down|n/a|是|
|PB3|n/a|n/a|Input mode|Pull-down|n/a|是|



<!-- slide: 45 -->



```c
int main(void)
{
    HAL_Init();
    SystemClock_Config();
    MX_GPIO_Init();
    //关闭4个LED
    HAL_GPIO_WritePin(GPIOA,GPIO_PIN_0|GPIO_PIN_1|GPIO_PIN_2|GPIO_PIN_3,
        GPIO_PIN_SET);
    while (1)
    {
        /* USER CODE END WHILE */
        //将第一行设置为高电平，进行第一行检测
        HAL_GPIO_WritePin(GPIOB,GPIO_PIN_0,GPIO_PIN_SET);
        //将第二行设置为低电平，停止第二行的检测
        HAL_GPIO_WritePin(GPIOB,GPIO_PIN_1,GPIO_PIN_RESET);
        //检测第一列，如果为高电平，表示按键按下
        if(HAL_GPIO_ReadPin(GPIOB,GPIO_PIN_2))
        {
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_0,GPIO_PIN_RESET); //点亮LED
        }else{
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_0,GPIO_PIN_SET); //熄灭LED
        }
// 本页代码未完，见下一页。
```


- 主程序如下：

<!-- slide: 46 -->



续上一页代码：
```c
        //检测第二列，如果为高电平，表示按键按下
        if(HAL_GPIO_ReadPin(GPIOB,GPIO_PIN_3))
        {
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_1,GPIO_PIN_RESET); //点亮LED
        }else{
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_1,GPIO_PIN_SET); //熄灭LED
        }
        //将第一行设置为低电平，停止第一行的检测
        HAL_GPIO_WritePin(GPIOB,GPIO_PIN_0,GPIO_PIN_RESET);
        //将第二行设置为高电平，进行第二行检测
        HAL_GPIO_WritePin(GPIOB,GPIO_PIN_1,GPIO_PIN_SET);
        //检测第一列，如果为高电平，表示按键按下
        if(HAL_GPIO_ReadPin(GPIOB,GPIO_PIN_2))
        {
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_3,GPIO_PIN_RESET); //点亮LED
        }else{
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_3,GPIO_PIN_SET); //熄灭LED
        }
        //检测第二列，如果为高电平，表示按键按下
        if(HAL_GPIO_ReadPin(GPIOB,GPIO_PIN_3))
        {
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_4,GPIO_PIN_RESET); //点亮LED
        }else{
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_4,GPIO_PIN_SET); //熄灭LED
        }
        HAL_GPIO_WritePin(GPIOB,GPIO_PIN_1,GPIO_PIN_RESET); //将第二行设置为低电平，停止第二行的检测
        /* USER CODE BEGIN 3 */
    }
    /* USER CODE END 3 */
}
```
（以上引脚编号按原图转录。）



<!-- slide: 47 -->

- 谢谢!
