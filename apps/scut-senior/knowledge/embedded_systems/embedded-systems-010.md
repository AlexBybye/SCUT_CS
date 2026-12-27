---
source_id: embedded-systems-010
course_id: embedded_systems
title: "ch6微控制器中断"
original_file: "学科资料/嵌入式/课程PPT讲义/ch6微控制器中断.ppt"
document_role: note
year: 
locator_type: slide
---

# ch6微控制器中断

<!-- slide: 1 -->

## 第6章  微控制器中断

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

- 6.1 STM32中断介绍
- 6.2嵌套向量中断控制器
- 6.3 EXTI外部中断
- 6.4 EXTI中断应用实例
- 第6章  微控制器中断

<!-- slide: 4 -->

- 6.1 STM32中断介绍
- STM32F103系列芯片目前支持的中断总计为76个（10个内核异常+60个外部中断），其中10个内核异常是与Cortex-M3内核有关，因此这10个内部异常是任何半导体商也改不了的；60个外部中断和STM32F103系列芯片的接口有关。
- 中断是微控制器中的重要组成部分，加强了CPU对多任务事件的处理能力，通过中断CPU可以暂时停止当前程序的执行转而执行处理新情况的程序和执行过程。

<!-- slide: 5 -->

- 中断向量表


STM32中断向量表（第一部分）：
|位置|优先级|优先级类型|名称|说明|地址|
|---:|---:|---|---|---|---|
|—|—|—|—|保留|0x00000000|
|—|-3|固定|Reset|复位|0x00000004|
|—|-2|固定|NMI|不可屏蔽中断，RCC时钟安全系统(CSS)连接到NMI向量|0x00000008|
|—|-1|固定|硬件失效(HardFault)|所有类型的失效|0x0000000C|
|—|0|可设置|存储管理(MemManage)|存储器管理|0x00000010|
|—|1|可设置|总线错误(BusFault)|预取指失效、存储器访问失效|0x00000014|
|—|2|可设置|错误应用(UsageFault)|未定义的指令或非法状态|0x00000018|
|—|—|—|—|保留|0x0000001C–0x0000002B|
|—|3|可设置|SVCall|通过SWI指令的系统服务调用|0x0000002C|
|—|4|可设置|调试监控|调试监控器|0x00000030|
|—|—|—|—|保留|0x00000034|
|—|5|可设置|PendSV|可挂起的系统服务|0x00000038|
|—|6|可设置|SysTick|系统滴答定时器|0x0000003C|
|0|7|可设置|WWDG|窗口定时器中断|0x00000040|
|1|8|可设置|PVD|连到EXTI的电源电压检测(PVD)中断|0x00000044|
|2|9|可设置|TAMPER|侵入检测中断|0x00000048|
|3|10|可设置|RTC|实时时钟(RTC)全局中断|0x0000004C|
|4|11|可设置|Flash|闪存全局中断|0x00000050|
|5|12|可设置|RCC|复位和时钟控制(RCC)中断|0x00000054|
|6|13|可设置|EXTI0|EXTI线0中断|0x00000058|
|7|14|可设置|EXTI1|EXTI线1中断|0x0000005C|
|8|15|可设置|EXTI2|EXTI线2中断|0x00000060|
|9|16|可设置|EXTI3|EXTI线3中断|0x00000064|
|10|17|可设置|EXTI4|EXTI线4中断|0x00000068|
|11|18|可设置|DMA1通道1|DMA1通道1全局中断|0x0000006C|
|12|19|可设置|DMA1通道2|DMA1通道2全局中断|0x00000070|
|13|20|可设置|DMA1通道3|DMA1通道3全局中断|0x00000074|
|14|21|可设置|DMA1通道4|DMA1通道4全局中断|0x00000078|
|15|22|可设置|DMA1通道5|DMA1通道5全局中断|0x0000007C|
|16|23|可设置|DMA1通道6|DMA1通道6全局中断|0x00000080|
|17|24|可设置|DMA1通道7|DMA1通道7全局中断|0x00000084|




STM32中断向量表（续），除保留行外均为可设置优先级：

|位置|优先级|名称|说明|地址|
|---:|---:|---|---|---|
|18|25|ADC1_2|ADC1和ADC2全局中断|0x00000088|
|19|26|CAN1_TX|CAN1发送中断|0x0000008C|
|20|27|CAN1_RX0|CAN1接收0中断|0x00000090|
|21|28|CAN1_RX1|CAN1接收1中断|0x00000094|
|22|29|CAN_SCE|CAN1 SCE中断|0x00000098|
|23|30|EXTI9_5|EXTI线[9:5]中断|0x0000009C|
|24|31|TIM1_BRK|TIM1刹车中断|0x000000A0|
|25|32|TIM1_UP|TIM1更新中断|0x000000A4|
|26|33|TIM1_TRG_COM|TIM1触发和通信中断|0x000000A8|
|27|34|TIM1_CC|TIM1捕获比较中断|0x000000AC|
|28|35|TIM2|TIM2全局中断|0x000000B0|
|29|36|TIM3|TIM3全局中断|0x000000B4|
|30|37|TIM4|TIM4全局中断|0x000000B8|
|31|38|I2C1_EV|I2C1事件中断|0x000000BC|
|32|39|I2C1_ER|I2C1错误中断|0x000000C0|
|33|40|I2C2_EV|I2C2事件中断|0x000000C4|
|34|41|I2C2_ER|I2C2错误中断|0x000000C8|
|35|42|SPI1|SPI1全局中断|0x000000CC|
|36|43|SPI2|SPI2全局中断|0x000000D0|
|37|44|USART1|USART1全局中断|0x000000D4|
|38|45|USART2|USART2全局中断|0x000000D8|
|39|46|USART3|USART3全局中断|0x000000DC|
|40|47|EXTI15_10|EXTI线[15:10]中断|0x000000E0|
|41|48|RTCAlarm|连到EXTI的RTC闹钟中断|0x000000E4|
|42|49|OTG_FS_WKUP唤醒|连到EXTI的全速USB OTG唤醒中断|0x000000E8|
|—|—|—|保留|0x000000EC–0x00000104|
|50|57|TIM5|TIM5全局中断|0x00000108|
|51|58|SPI3|SPI3全局中断|0x0000010C|
|52|59|UART4|UART4全局中断|0x00000110|
|53|60|UART5|UART5全局中断|0x00000114|
|54|61|TIM6|TIM6全局中断|0x00000118|
|55|62|TIM7|TIM7全局中断|0x0000011C|
|56|63|DMA2通道1|DMA2通道1全局中断|0x00000120|
|57|64|DMA2通道2|DMA2通道2全局中断|0x00000124|
|58|65|DMA2通道3|DMA2通道3全局中断|0x00000128|
|59|66|DMA2通道4_5|DMA2通道4和DMA2通道5全局中断|0x0000012C|



> 备注：有三个异常：复位、NMI、硬件失效（fault）的优先级是负的，是最高的，是软件不能编程的，比其他任何异常都高。
再来看其他的异常及中断，随着编号的增大而优先级降低，但它们的优先级都是可以编程的，软件优先级数字越大优先级越低。

<!-- slide: 6 -->

- 6.2嵌套向量中断控制器
- STM32中有一个强大而方便的嵌套向量中断控制器(Nested Vectored Interrupt Controller，NVIC)，它是属于Cortex-M3内核的器件，内核异常和外部中断都由它来处理。
- 6.2.1 NVIC寄存器


NVIC寄存器名称：
|缩写|全称|中文|
|---|---|---|
|ISER|Interrupt Set Enable Register|中断使能设置寄存器|
|ICER|Interrupt Clear Enable Register|中断清除使能寄存器|
|ISPR|Interrupt Set Pending Register|中断挂起设置寄存器|
|ICPR|Interrupt Clear Pending Register|中断清除挂起寄存器|
|IABR|Interrupt Active Bit Register|中断激活状态位寄存器|
|IPR|Interrupt Priority Register|中断优先级寄存器|
|STIR|Software Trigger Interrupt Register|软件触发方式寄存器|


- 其中NVIC寄存器表如下：

<!-- slide: 7 -->

- 6.2.2系统控制寄存器（SCB）
- 系统控制寄存器组（SCB）也是和Cortex-M3内核相关的寄存器，并且在中断配置时用到。


系统控制寄存器组（SCB）名称：
|缩写|全称|中文|
|---|---|---|
|CPUID|CPUID Base Register|CPU ID基址寄存器|
|ICSR|Interrupt Control State Register|中断控制状态寄存器|
|VTOR|Vector Table Offset Register|向量表偏移量寄存器|
|AIRCR|Application Interrupt/Reset Control Register|应用中断和复位控制寄存器|
|SCR|System Control Register|系统控制寄存器|
|CCR|Configuration Control Register|配置和控制寄存器|
|SHPR|System Handlers Priority Register|系统处理优先级寄存器|
|SHCSR|System Handler Control and State Register|系统处理控制和状态寄存器|
|CFSR|Configurable Fault Status Registers|可配置故障状态寄存器|
|HFSR|Hard Fault Status Register|硬件失效状态寄存器|
|DFSR|Debug Fault Status Register|调试失效状态寄存器|
|MMFAR|Mem Manage Address Register|内存管理地址寄存器|
|BFAR|Bus Fault Address Register|总线失效地址寄存器|
|AFSR|Auxiliary Fault Status Register|辅助失效状态寄存器|



<!-- slide: 8 -->

- 6.2.3中断和异常处理


中断和异常的寄存器处理通路：
- 中断通道 → 中断挂起控制寄存器ISPR →（ISER设置中断使能，ICER清除中断使能；ICPR解除挂起）→ 中断优先级寄存器IPR → 中断激活位寄存器IABR；
- 异常 → 中断控制状态寄存器ICSR → 系统处理优先级寄存器SHPR → 系统处理控制和状态寄存器SHCSR。
两路处理结果汇合，经PRIMASK/FAULTMASK中断屏蔽控制后送处理器核。


- TM32芯片的中断和异常是分别处理的，其内部处理结构也是分开的

> 备注：中断挂起设置寄存器（ISPR），作用是挂起暂停正在进行的中断，即ISPR寄存器相应位设置为1，而执行更高级别的中断；随后可以通过中断清除挂起寄存器（ICPR）来解除被挂起的中断，即ICPR寄存器相应位设置为1。中断使能设置寄存器（ISER），对相应的中断进行使能使其可以中断响应，即ISER寄存器相应位设置为1；如果不让相应的中断进行响应，则通过中断清除使能寄存器（ICER，类似“屏蔽寄存器”）对相应的中断进行屏蔽使其不能中断响应，即ICER寄存器相应位设置为1。中断优先级寄存器（IPR）用来设置中断的优先级，具体设置在后面内容会详细讲解。中断激活状态位寄存器（IABR）类似中断标志寄存器，若IABR寄存器某位为1，则表示该位所对应的中断正在被执行，这是一个只读寄存器，通过此寄存器可知道当前正在执行的中断，在中断执行完成后，该位由硬件自动清零。
异常通过中断控制状态寄存器（ICSR）来管理，对于NMI、SysTick定时器及PendSV，可以通过此寄存器手工悬起它们；另外，在该寄存器中，有好多位段都用于调试目的；在大多数情况下，它们对于应用软件都没有什么用处，只有悬起位对应用程序常常比较有参考价值。系统处理优先级寄存器（SHPR）：用于对优先级进行配置；以及系统处理控制和状态寄存器（SHCSR）：由于硬件fault，总线fault以及存储器管理fault都是特殊的异常，因此给它们开了小灶，它们的使能控制都是通过SHCSR寄存器来实现，各种faults的悬起状态和大多数系统异常的活动状态也都在该寄存器中。
最后，STM32还可以通过屏蔽寄存器（PRIMASK），可以屏蔽除不可屏蔽中断（NMI）和硬件失效（fault）以外的其他中断/异常；当通过屏蔽错误中断寄存器（FAULTMASK）把当前优先级改为-1，连硬件失效(fault)都可以进行屏蔽，所以除NMI不可屏蔽中断外，其他中断/异常都可以进行屏蔽。屏蔽寄存器虽然能一手遮天，却都动不了NMI，因为NMI是用在最危急的情况下的。

<!-- slide: 9 -->

- 6.2.4 STM32中断优先级
- （1）具有高抢占式优先级的中断可以在具有低抢占式优先级的中断处理过程中被响应，即中断嵌套，或者说高抢占式优先级的中断可以嵌套低抢占式优先级的中断。
- （2）当两个中断源的抢占式优先级相同时，这两个中断将没有嵌套关系，当一个中断到来后，如果正在处理另一个中断，这个后到来的中断就要等到前一个中断处理完之后才能被处理。如果这两个中断同时到达，则中断控制器根据他们的响应优先级高低来决定先处理哪一个；如果他们的抢占式优先级和响应优先级都相等，则根据他们在中断表中的排位顺序（即硬件默认位置）决定先处理哪一个。
- （3）响应优先级不可以中断嵌套。
- STM32(Cortex-M3)中有两个优先级的概念——抢占式优先级和响应优先级。

<!-- slide: 10 -->

- STM32 目前支持的中断共为16级，用4位表示：


4个优先级描述位可有5种组合方式：
|优先级组别|占先式优先级|副优先级|
|---|---|---|
|4|4位/16级|0位/0级|
|3|3位/8级|1位/2级|
|2|2位/4级|2位/4级|
|1|1位/2级|3位/8级|
|0|0位/0级|4位/16级|
图中占先式优先级由高位到低位占据前4、3、2、1、0位，其余位为副优先级。


- 可以通过调用STM32的固件库中的函数NVIC_PriorityGroupConfig()选择使用哪种优先级分组方式，这个函数的参数有下列5种：
- NVIC_PriorityGroup_0 => 选择第0组     NVIC_PriorityGroup_1 => 选择第1组     NVIC_PriorityGroup_2 => 选择第2组     NVIC_PriorityGroup_3 => 选择第3组     NVIC_PriorityGroup_4 => 选择第4组
- 可以由void NVIC_PriorityGroupConfig(u32 NVIC_PriorityGroup)库函数进行中断分组设置。

<!-- slide: 11 -->

- 指定中断源的优先级设定
- Cortex-M3为每个中断通道都配备了8位中断优先级控制字IP_n，STM32芯片中只使用该字节高4位，这4位被分成2组，从高位开始，前面是定义抢占优先级的位，后面用于定义响应式优先级，必须根据中断优先级分组中设置好的位数来在该寄存器中设置相应的数值。假如你选择中断优先级分组的第3组：最高3位用于指定抢占优先级，最低1位用于指定响应优先级，那么抢占优先级就有000～111共8种数据选择，也就是有8个中断嵌套，而响应优先级中有0和1两种，总共有8×2=16种优先级。

<!-- slide: 12 -->

- 在STM32F103XX处理器中，外部中断/事件控制器由用于产生事件/中断请求的19个边沿检测器组成，其中16个中断通道EXTI0-EXTI15对应GPIOx_Pin0-GPIOx_Pin15，另外3个是EXTI16连接PVD（Programmable Votage Detector 可编程电压监测器，作用是监视供电电压）输出，EXTI17连接到RTC（Real Time Clock，实时时钟）和EXTI18连接到USB唤醒事件。
在 AFIO_EXTICR1 寄存器的 EXTI0[3:0] 位选择 PA0、PB0、PC0、PD0、PE0、PF0、PG0 中的一路，输出到 EXTI0。
在 AFIO_EXTICR1 寄存器的 EXTI1[3:0] 位选择 PA1、PB1、PC1、PD1、PE1、PF1、PG1 中的一路，输出到 EXTI1。
在 AFIO_EXTICR4 寄存器的 EXTI15[3:0] 位选择 PA15、PB15、PC15、PD15、PE15、PF15、PG15 中的一路，输出到 EXTI15。


- EXTI线16连接到PVD输出。
- EXTI线17连接到RTC闹钟事件。
- EXTI线18连接到USB唤醒事件。


- 6.3 EXTI外部中断
- 6.3.1 EXTI硬件结构

> 备注：每根外部中断输入线也均可以被单独屏蔽，并且处理器通过一个挂起寄存器保存中断请求的状态。外部中断/事件控制器EXTI的主要特性如下所示：
（1）每根外部中断/事件输入线上均可独立触发和屏蔽
（2）每根外部中断/事件输入线都具有专门的状态标志位
（3）最多可产生19个软件事件/中断请求
（4）可捕获脉宽频率低于APB时钟的外部信号

<!-- slide: 13 -->

![必要图示](../_visuals/af6cccdce5c876be98eabbd8b6fe747d6b67fce07cd7091221b1fd25370985fa.png)

AMBA APB总线经外设模块接口连接中断屏蔽寄存器、挂起请求寄存器、软件中断/事件寄存器、上升沿选择寄存器、下降沿选择寄存器（各19路），PCLK2接外设模块接口。路径编号：①输入线；②边沿检测电路；③软件中断/事件与检测信号组合；④中断屏蔽逻辑，输出至NVIC中断控制器（19路）；⑤事件屏蔽逻辑（事件屏蔽寄存器）；⑥脉冲发生器（19路）。


- EXTI硬件结构如图所示，给出了STM32处理器中某一条外部中断线或外部事件线的信号结构图，图中虚线标出了外部中断信号的传输路径。外部中断/事件信号从芯片引脚1输入，经过边沿检测电路2后，通过或门3进入中断“挂起请求寄存器”，最后经过与门4将外部信号输出到NVIC中断控制器。

<!-- slide: 14 -->

- 6.3.2 EXTI中断操作
- STM32外围接口直接通过中断请求通道（IRQ Channel）与NVIC接口关联，而GPIO外部中断（EXTI）则要通过控制器EXTI与NVIC接口。GPIO与EXTI之间的接口称为EXTI line；而EXTI与NVIC之间则为中断请求通道。
STM32 外部中断链路：GPIO — line → EXTI — IRQ Channel → NVIC（位于 Cortex-M3 内核）。

<!-- slide: 15 -->

- 对于编程而言，需要对GPIO、EXTI、NVIC 3个模块分别进行配置和操作。把中断可以简单分为3部分，即中断通道、中断处理和中断响应。
- （1）首先设定好中断通道，具体就是配置GPIO的引脚为输入中断方式，可选择上升沿(GPIO_MODE_IT_RISING)、下降沿(GPIO_MODE_IT_FALLING)和上升下降沿(GPIO_MODE_IT_RISING_FALLING)三种方式。
- （2）接着是中断处理，配置EXTI触发条件，配置相应NVIC，根据中断编号对应到中断向量表查找中断服务函数xxx_IRQHandler(void)的入口地址，即函数指针。
- （3）最后是中断响应，当达到中断触发条件时，内核从主程序先跳转到相应的中断向量处，然后根据中断向量提供地址信息，又跳转到中断服务函数入口地址，并在执行完中断服务函数程序后，返回主程序处恢复执行。

> 备注：（1）可通过HAL库的void HAL_NVIC_SetPriority(IRQn_Type IRQn, uint32_t PreemptPriority, uint32_t SubPriority)和void HAL_NVIC_EnableIRQ(IRQn_Type IRQn)设置相应的中断号。
（2）EXTI函数void EXTIx_IRQHandler(void)的实现在stm32f3xx_it.c中，它实际上仅仅调用了HAL库的HAL_GPIO_EXTI_IRQHandler()函数，将端口号作为参数传递进去。
（3）HAL库处理中断响应的程序在stm32f1xx_hal_gpio.c中，在HAL_GPIO_EXTI_IRQHandler()函数中调用了一个回调函数HAL_GPIO_EXTI_Callback()，而该回调函数的默认实现声明为__weak属性，__weak是一个弱化标识，带有这个标识的函数就是一个弱化函数，就是你可以在其他地方写一个名称和参数都一模一样的函数，编译器就会忽略这一个函数，而去执行你写的那个函数，因此可以在用户文件中进行覆盖。

<!-- slide: 16 -->

- 6.4 EXTI中断应用实例
- 利用外部中断对按钮进行检测，在检测到按钮按下时，控制LED信号反转一次。
![image](../_visuals/6f06c78b6f6a99eca6ce3eeb3d710eb1be0c73861668c44771da8cf5999268ed.gif)

Proteus 仿真：STM32F103R6（U1）；PA0-WKUP（14脚）经 R3（10kΩ）上拉至3.3V，并经按键 S1（SW-PB）接GND；PB0（26脚）经 R2（100Ω）接绿色LED D1，LED另一端接3.3V。NRST（7脚）有 R1（10kΩ）上拉、C3（0.1µF）及按钮BTN1接地；OSCIN_PD0、OSCOUT_PD1 经 X1（8M）及 C1、C2（各15pF）构成外部时钟；VBAT 接3.3V，BOOT0接GND，VDD/VDDA为3.3V。动画展示按键活动与LED亮灭变化。



<!-- slide: 17 -->

- 首先在STM32CubeMX软件中设置PA0口为外部中断输入，PB0为输出，时钟配置和前面的例子一样，并在NVIC中使能EXTI line0，4位抢占型优先级，优先级为1；0位响应性优先级，优先级为0。


NVIC / Code generation
- Priority Group：4 bits for pre-emption priority 0 bits for subpriority。
- Sort by Preemption Priority and Sub Priority 未选中；Show only enabled interrupts 未选中；Force DMA channels interrupts 已选中。

|NVIC Interrupt Table|Enabled|Preemption Priority|Sub Priority|
|---|---|---|---|
|Non maskable interrupt|是|0|0|
|Hard fault interrupt|是|0|0|
|Memory management fault|是|0|0|
|Prefetch fault, memory access fault|是|0|0|
|Undefined instruction or illegal state|是|0|0|
|System service call via SWI instruction|是|0|0|
|Debug monitor|是|0|0|
|Pendable request for system service|是|0|0|
|Time base: System tick timer|是|0|0|
|PVD interrupt through EXTI line 16|否|0|0|
|Flash global interrupt|否|0|0|
|RCC global interrupt|否|0|0|
|EXTI line0 interrupt|是|1|0|



<!-- slide: 18 -->



Keil 工程 Project: EXTI0。项目树：Application/MDK-ARM、Application/User（main.c、gpio.c、stm32f1xx_it.c、stm32f1xx_hal_msp.c）、Drivers/STM32F1xx_HAL_Driver、Drivers/CMSIS、CMSIS。
演示中先浏览 gpio.c（为所有 GPIO 引脚提供配置代码，包含 gpio.h），定位 MX_GPIO_Init()，配置 PA0 为上升沿中断、PB0 为推挽输出，设置并开启 EXTI0_IRQn，随后进入 stm32f1xx_it.c 定位 EXTI0_IRQHandler()；再追踪 stm32f1xx_hal_gpio.c 中的 HAL_GPIO_EXTI_IRQHandler() 与弱回调，最后在 main.c 中增加用户回调。

```c
void SysTick_Handler(void) {
  HAL_IncTick();
}
void EXTI0_IRQHandler(void) {
  HAL_GPIO_EXTI_IRQHandler(GPIO_PIN_0);
}
void HAL_GPIO_EXTI_IRQHandler(uint16_t GPIO_Pin) {
  /* EXTI line interrupt detected */
  if (__HAL_GPIO_EXTI_GET_IT(GPIO_Pin) != 0x00u) {
    __HAL_GPIO_EXTI_CLEAR_IT(GPIO_Pin);
    HAL_GPIO_EXTI_Callback(GPIO_Pin);
  }
}
__weak void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin) {
  /* Prevent unused argument(s) compilation warning */
  UNUSED(GPIO_Pin);
  /* NOTE: This function should not be modified; when the callback is needed,
     the HAL_GPIO_EXTI_Callback could be implemented in the user file. */
}
void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin) {
  if (GPIO_Pin == GPIO_PIN_0) {
    if (HAL_GPIO_ReadPin(GPIOA, GPIO_PIN_0) == 0) {
      HAL_GPIO_TogglePin(GPIOB, GPIO_PIN_0);
    }
    __HAL_GPIO_EXTI_CLEAR_IT(GPIO_PIN_0);
  }
}
int main(void) {
  HAL_Init();
  SystemClock_Config();
  MX_GPIO_Init();
  while (1) { }
}
```
GPIO 配置完整代码见下一图的文字转录。



<!-- slide: 19 -->

- 基于HAL库生成实现对外部中断引脚的初始化程序如下：


```c
void MX_GPIO_Init(void)
{
  GPIO_InitTypeDef GPIO_InitStruct = {0};
  /* GPIO Ports Clock Enable */
  __HAL_RCC_GPIOD_CLK_ENABLE();
  __HAL_RCC_GPIOA_CLK_ENABLE();
  __HAL_RCC_GPIOB_CLK_ENABLE();
  /*Configure GPIO pin Output Level */
  HAL_GPIO_WritePin(GPIOB, GPIO_PIN_0, GPIO_PIN_RESET);
  /*Configure GPIO pin : PA0 */
  GPIO_InitStruct.Pin = GPIO_PIN_0;
  GPIO_InitStruct.Mode = GPIO_MODE_IT_RISING;
  GPIO_InitStruct.Pull = GPIO_NOPULL;
  HAL_GPIO_Init(GPIOA, &GPIO_InitStruct);
  /*Configure GPIO pin : PB0 */
  GPIO_InitStruct.Pin = GPIO_PIN_0;
  GPIO_InitStruct.Mode = GPIO_MODE_OUTPUT_PP;
  GPIO_InitStruct.Pull = GPIO_NOPULL;
  GPIO_InitStruct.Speed = GPIO_SPEED_FREQ_HIGH;
  HAL_GPIO_Init(GPIOB, &GPIO_InitStruct);
  /* EXTI interrupt init*/
  HAL_NVIC_SetPriority(EXTI0_IRQn, 1, 0);
  HAL_NVIC_EnableIRQ(EXTI0_IRQn);
}
```



<!-- slide: 20 -->

- 并在生成的main.c程序中添加中断处理函数如下：


```c
void HAL_GPIO_EXTI_Callback(uint16_t GPIO_Pin)
{
    if(GPIO_Pin == GPIO_PIN_0)
    {
        if(HAL_GPIO_ReadPin(GPIOA,GPIO_PIN_0)==0)
        {
            HAL_GPIO_TogglePin(GPIOB,GPIO_PIN_0); //控制 PB0 引脚反转
        }
        __HAL_GPIO_EXTI_CLEAR_IT(GPIO_PIN_0);
    }
}
```



<!-- slide: 21 -->

- 谢谢!
