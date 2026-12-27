---
source_id: embedded-systems-001
course_id: embedded_systems
title: ch10DMA
original_file: "学科资料/嵌入式/课程PPT讲义/ch10DMA.ppt"
document_role: note
year: 
locator_type: slide
---

# ch10DMA

<!-- slide: 1 -->

## 第10章 DMA方式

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

- 第10章  DMA
- 10.1 DMA概述
- 10.2 DMA应用实例

<!-- slide: 4 -->

- 10.1 DMA概述
- DMA（Direct Memory Access，直接存储器存取），是一种可以大大减轻CPU工作量的数据存取方式，因而被广泛地使用。早在8086的应用中就已经有Intel的这种典型的DMA控制器，而STM32的DMA则是以的类似外设的形式添加到Cortex内核之外的。
- DMA的作用就是实现数据的直接传输，而去掉了传统数据传输需要CPU寄存器参与的环节，主要涉及四种情况的数据传输:外设到内存、内存到外设、内存到内存、外设到外设。

<!-- slide: 5 -->

- STM32芯片DMA的主要特性：
- 10.1.1 STM32芯片DMA特性
- （1）12个独立的可配置的通道（请求），DMA1有7个通道，DMA2有5个通道。
- （2）每个通道都直接连接专用的硬件DMA请求，每个通道都同样支持软件触发。这些功能通过软件来配置。
- （3）优先权可以通过软件编程设置（共有4级：很高、高、中等和低），假如在相等优先权时由硬件决定（请求0优先于请求1，其余类推）。
- （4）独立的源和目标数据区的传输宽度（字节、半字、全字），模拟打包和拆包的过程。源和目标地址必须按数据传输宽度对齐。
- （5）支持循环的缓冲器管理。
- （6）每个通道都有3个事件标志（DMA半传输，DMA传输完成和DMA传输出错），这3个事件标志逻辑或成为一个单独的中断请求。
- （7）存储器和存储器间的传输。
- （8）外设和存储器，存储器和外设的传输。
- （9）闪存Flash、内部SRAM、外部SRAM、APB1、 APB2和AHB外设均可作为访问的源和目标。
- （10）可编程的数据传输数目：最大为65536。

<!-- slide: 6 -->



DMA1 请求映射和硬件优先级。每个通道的多个外设请求信号经逻辑或合并为硬件请求，配合软件触发 MEM2MEM 位及对应通道的 EN 位选择/使能，进入固定硬件优先级仲裁器（通道1最高、通道7最低），最终产生内部DMA1请求。

|通道|外设请求信号|
|---|---|
|1|ADC1、TIM2_CH3、TIM4_CH1|
|2|USART3_TX、TIM1_CH1、TIM2_UP、TIM3_CH3、SPI1_RX|
|3|USART3_RX、TIM1_CH2、TIM3_CH4、TIM3_UP、SPI1_TX|
|4|USART1_TX、TIM1_CH4、TIM1_TRIG、TIM1_COM、TIM4_CH2、SPI2/I2S2_RX、I2C2_TX|
|5|USART1_RX、TIM1_UP、SPI2/I2S2_TX、TIM2_CH1、TIM4_CH3、I2C2_RX|
|6|USART2_RX、TIM1_CH3、TIM3_CH1、TIM3_TRIG、I2C1_TX|
|7|USART2_TX、TIM2_CH2、TIM2_CH4、TIM4_UP、I2C1_RX|


- DMA1控制器结构，有7个通道

<!-- slide: 7 -->



DMA2 请求映射。各外设请求经逻辑或成为硬件请求，各通道另有软件触发 MEM2MEM 位，并受相应通道EN位控制。固定硬件优先级从通道1最高到通道5最低，汇入内部DMA2请求。

|通道|外设请求信号|
|---|---|
|1|TIM5_CH4、TIM5_TRIG、TIM8_CH3、TIM8_UP、SPI3/I2S3_RX|
|2|TIM8_CH4、TIM8_TRIG、TIM8_COM、TIM5_CH3、TIM5_UP、SPI3/I2S3_TX|
|3|TIM8_CH1、UART4_RX、TIM6_UP/DAC_Channel1|
|4|TIM5_CH2、SDIO、TIM7_UP/DAC_Channel2|
|5|ADC3、TIM8_CH2、TIM5_CH1、UART4_TX|


- DMA2控制器结构，有5个通道

<!-- slide: 8 -->

- 10.1.2 STM32的DMA主要寄存器
- DMA主要寄存器功能


|寄存器名称|功能|
|---|---|
|DMA中断状态寄存器(DMA_ISR)|保存DMA中断状态|
|DMA中断标志清除寄存器(DMA_IFCR)|清除DMA中断标志|
|DMA通道x配置寄存器(DMA_CCRx)(x=1…7)|设置DMA通道x|
|DMA通道x传输数量寄存器(DMA_CNDTRx)(x=1,…,7)|数据传输数量，数据传输数量为0至65535|
|DMA通道x外设地址寄存器(DMA_CPARx)(x=1,…,7)|外设地址，外设数据寄存器的基地址，作为数据传输的源或目标|
|DMA通道x存储器地址寄存器(DMA_CMARx)(x=1,…,7)|当开启通道时不能写该寄存器|



<!-- slide: 9 -->

- 10.2 DMA应用实例
- 10.2.1 ADC数据采集DMA方式
- 【例10.1】 以DMA方式对ADC的数据进行采集，利用DMA把数据从外设转移到内存。使用STM32CubeMX初始化ADC数据采集DMA模式。
DMA Configuration（DMA1/MemToMem）：DMA Request=ADC1；Channel=DMA1 Channel 1；Direction=Peripheral To Memory；Priority=High。DMA Request Settings：Mode=Circular；Peripheral Increment Address 不勾选；Peripheral Data Width=Half Word。
- 配置内容：ADC采集连接DMA1的通道1；DMA方向是外设到内存；优先级高；DMA模式是Circular，DMA在配置为Circular模式时循环进入中断；外设和内存的数据宽度为半字(Half Word)。相对于Circular方式，有Normal模式表示单次模式。

<!-- slide: 10 -->

- 生成的代码如下：
- 主程序相关DMA的主要内容如下：


```c
void MX_DMA_Init(void)
{
    /* DMA controller clock enable */
    __HAL_RCC_DMA1_CLK_ENABLE();
    /* DMA interrupt init *//* DMA1_Channel1_IRQn interrupt configuration */
    HAL_NVIC_SetPriority(DMA1_Channel1_IRQn, 0, 0);
    HAL_NVIC_EnableIRQ(DMA1_Channel1_IRQn);
}
```




```c
int main(void)
{ ......
    MX_GPIO_Init();               // 初始化ADC相关的GPIO
    MX_DMA_Init();                // 初始化ADC相关的DMA
    MX_ADC1_Init();               // 初始化ADC
    HAL_ADCEx_Calibration_Start(&hadc1); // ADC校准
    HAL_Delay(10);
    // 开启DMA传输，传送一个字的数据到ADC_Value这个变量里
    HAL_ADC_Start_DMA(&hadc1, (uint32_t*)&ADC_Value, 1);
    while (1)
    {
        HAL_Delay(12);
        Value = (float)ADC_Value*3.3/4096;
        // 3.3V为A/D转换的参考电压值，STM32的A/D转换为12位，2^12=4096，即当输入为3.3V时，A/D转换结果为4096（原图说明）
        // LED数码管显示数据代码
        ......
    }
}
```



<!-- slide: 11 -->

- 10.2.2 串口发送DMA方式
- 【例10.2】 通过实例对STM32的DMA进行讲解，以DMA方式使用串口发送数据，串口发送电路和前面的串行通信实例一样。此过程利用DMA把数据从内存转移到外设，这个过程是不需要内核干预的，所以在串口发送数据时，内核同时还可以进行其他操作。
- 使用STM32CubeMX初始化串行通信DMA模式：
DMA Configuration：USART1_TX，DMA1 Channel 4，Memory To Peripheral，Priority=Low；Mode=Normal；Increment Address：Peripheral未勾选、Memory勾选；Data Width：Peripheral=Byte，Memory=Byte。
- 配置内容：串口发送USART1_TX连接DMA1的通道4；DMA方向是内存到外设；优先级低；DMA模式是Normal，DMA在配置为Normal模式时只能进入一次中断；外设和内存的数据宽度为1字节。相对于Normal方式，有Circular模式表示循环模式。

<!-- slide: 12 -->

- 生成的代码如下：
- 在stm32f1xx_it.c程序中产生出相应DAM函数，如下：
- 主程序相关DMA的主要内容如下


```c
void MX_DMA_Init(void)
{
    /* DMA controller clock enable */
    __HAL_RCC_DMA1_CLK_ENABLE();
    /* DMA interrupt init, DMA1_Channel4_IRQn interrupt configuration */
    HAL_NVIC_SetPriority(DMA1_Channel4_IRQn, 0, 0);
    HAL_NVIC_EnableIRQ(DMA1_Channel4_IRQn);
}
```




```c
void DMA1_Channel4_IRQHandler(void)
{
    HAL_DMA_IRQHandler(&hdma_usart1_tx);
}
```




```c
int main(void)
{ ......
    uint8_t Senbuff[] = "UART DMA Test \r\n"; // 定义数据发送数组
    MX_GPIO_Init(); // 串行通信GPIO初始化
    MX_DMA_Init(); // DMA初始化
    MX_USART1_UART_Init(); // 串行通信初始化
    while (1)
    {
        HAL_UART_Transmit_DMA(&huart1, (uint8_t *)Senbuff, sizeof(Senbuff));
        HAL_Delay(1000);
    }
}
```



<!-- slide: 13 -->

- 谢谢!
