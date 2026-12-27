---
source_id: embedded-systems-020
course_id: embedded_systems
title: "嵌入式"
original_file: "学科资料/嵌入式/嵌入式复习方向/嵌入式.pptx"
document_role: note
year: 
locator_type: slide
---

# 嵌入式

<!-- slide: 1 -->

- 嵌入式系统
- 202330453151 计科一班 于博宇

<!-- slide: 2 -->



# 嵌入式原理
## 1. 汇编部分
（1）运行以下程序后：
```asm
MOV r0, #10
MOV r1, #3
ADD r0, r0, r1
MOV r2,#0x10
ADD r2, r2, r1
ADD r3, r1, #2
AND r4, r1, r0
SUB r5, r0, r1
CMP r0,r1
MRS r6,CPSR
CMP r1,r0
MRS r7,CPSR
MUL r8, r0, r1
MVN r9,#0x88000000
MOV r10,#0x12800000
```
寄存器值：
- r0 = 13（初始值10 + r1的3）
- r1 = 3（初始值3）
- r2 = 0x13（初始值0x10 + r1的3）
- r3 = 5（r1的3 + 2）
- r4 = 1（r1的3 AND r0的13，结果为1）
- r5 = 10（r0的13 - r1的3）
- r6 = CPSR（比较r0和r1后的状态寄存器值）
- r7 = CPSR（比较r1和r0后的状态寄存器值）
- r8 = 39（r0的13 × r1的3）
- r9 = 0x77FFFFFF（对0x88000000取反）
- r10 = 0x12800000（直接赋值）



<!-- slide: 3 -->



```asm
MOV R1,#0x100
LDR R2,=0x66122345
STR R2,[R0]
LDRB R3,[R0,#2]
LDRB R4,[R0]
LDRB R5,[R1,#2]!
LDRB R6,[R1]
LDRB R7,[R0],#2
LDRB R8,[R0]
LDRH R9,0x100
```
|寄存器|小端模式原图答案|大端模式原图答案|说明|
|---|---|---|---|
|R0|0x102|0x102|STR后R0增加2|
|R1|0x102|0x102|LDRB后R1增加2|
|R2|0x66122345|0x66122345|直接赋值|
|R3|0x23|0x45|地址0x102的字节|
|R4|0x45|0x66|地址0x100的字节|
|R5|0x12|0x23|地址0x102的字节，R1增加2|
|R6|0x66|0x12|地址0x100的字节|
|R7|0x23|0x45|地址0x102的字节，R0增加2|
|R8|0x45|0x66|地址0x102的字节|
|R9|0x2345|0x1223|地址0x100的半字|
注：以上是原图答案，部分取值和寻址解释有明显疑点。



<!-- slide: 4 -->



## 2. 编程题
### (1) 控制2个LED全亮和全灭的代码
```c
#include "stm32f10x.h"

void GPIO_Init_LED(void) {
    RCC->APB2ENR |= RCC_APB2ENR_IOPAEN; //使能PA时钟
    GPIOA->CRH &= ~GPIO_CRH_MODE0; //配置PA0为输出
    GPIOA->CRH &= ~GPIO_CRH_MODE1; //配置PA1为输出
    GPIOA->CRH |= GPIO_CRH_MODE0_1; //设置PA0为推挽输出
    GPIOA->CRH |= GPIO_CRH_MODE1_1; //设置PA1为推挽输出
}
void LED_On(void) {
    GPIOA->ODR |= GPIO_ODR_ODR0 | GPIO_ODR_ODR1; //PA0和PA1全亮
}
void LED_Off(void) {
    GPIOA->ODR &= ~(GPIO_ODR_ODR0 | GPIO_ODR_ODR1); //PA0和PA1全灭
}
int main(void) {
    GPIO_Init_LED();
    while (1) {
        LED_On();
        //延时代码
        LED_Off();
        //延时代码
    }
}
```



<!-- slide: 5 -->

![必要图示](../_visuals/4b616ee87e6e4ffda96f16a35cd125dad8bc2a5e7c91b0148f37cf8d063fcff7.png)

Proteus 8 Professional/Schematic Capture：U1 STM32F103C6；D1 LED-RED、D2 LED-YELLOW；R1、R2均300Ω；PA0-WKUP、PA1接两LED支路，PB0、PB1、VDDA、VSSA、BOOT0及地的连接以原电路图为准。



<!-- slide: 6 -->



### (2) 外部中断实现按钮控制灯亮灭
```c
#include "stm32f10x.h"

void GPIO_Init_Button(void) {
    RCC->APB2ENR |= RCC_APB2ENR_IOPAEN; //使能PA时钟
    RCC->APB2ENR |= RCC_APB2ENR_IOPBEN; //使能PB时钟
    GPIOA->CRL &= ~GPIO_CRL_MODE8; //配置PA8为输入
    GPIOB->CRL &= ~GPIO_CRL_MODE1; //配置PB1为输出
    GPIOB->CRL |= GPIO_CRL_MODE1_1; //设置PB1为推挽输出
}
void EXTI_Init(void) {
    AFIO->EXTICR[0] |= AFIO_EXTICR1_EXTI8_PA; //选择PA8作为EXTI8
    EXTI->RTSR |= EXTI_RTSR_TR8; //上升沿触发
    EXTI->FTSR |= EXTI_FTSR_TR8; //下降沿触发
    EXTI->IMR |= EXTI_IMR_MR8; //使能EXTI8中断
    NVIC_EnableIRQ(EXTI9_5_IRQn); //使能中断
}
void EXTI9_5_IRQHandler(void) {
    if (EXTI->PR & EXTI_PR_PR8) {
        EXTI->PR |= EXTI_PR_PR8; //清除中断标志
        GPIOB->ODR ^= GPIO_ODR_ODR1; //切换PB1状态
    }
}
int main(void) {
    GPIO_Init_Button();
    EXTI_Init();
    while (1);
}
```



<!-- slide: 7 -->

![必要图示](../_visuals/e8da0442383236bc259b5ed4ee590ea3748768dda4e39f479deb472c34baf746.png)

U1 AT89C52：VCC — D1（LED-RED）— R1（500Ω）— P1.6（7脚）；按钮连接 P3.2/INT0（12脚）与 GND。图中还有 XTAL1/2、RST、PSEN、ALE、EA、P0/AD0–7、P2/A8–15、P1及P3复用引脚。



<!-- slide: 8 -->



### (3) USART1串口通信程序
```c
#include "stm32f10x.h"
void USART1_Init(void) {
    RCC->APB2ENR |= RCC_APB2ENR_USART1EN; //使能USART1时钟
    RCC->APB2ENR |= RCC_APB2ENR_IOPAEN; //使能PA时钟
    GPIOA->CRL &= ~GPIO_CRL_MODE9; //配置PA9为复用推挽输出
    GPIOA->CRL |= GPIO_CRL_MODE9_1;
    GPIOA->CRL &= ~GPIO_CRL_MODE10; //配置PA10为浮空输入
    USART1->BRR = 0x0683; //设置波特率为9600
    USART1->CR1 |= USART_CR1_UE | USART_CR1_TE | USART_CR1_RE; //使能USART1
    USART1->CR1 |= USART_CR1_RXNEIE; //使能接收中断
    NVIC_EnableIRQ(USART1_IRQn); //使能中断
}
void USART1_IRQHandler(void) {
    if (USART1->SR & USART_SR_RXNE) {
        USART1->DR; //读取接收到的数据
        //处理接收到的数据
    }
}
int main(void) {
    USART1_Init();
    while (1);
}
```



<!-- slide: 9 -->

![image](../_visuals/806f13638ad7bb2091d59e74a089d67919ef3e4df35d5433437abf4b19d81f35.png)

单片机U1连接8路LED D1–D8；P0.0–P0.7（39至32脚）总线标记P0–P7，RP1（RESPACK-8）上拉，电阻 R2–R9 均100Ω，各接LED及电源。晶振X1经 C1/C2（22pF）接地；RST复位电路包括R1（1kΩ）、C3（0.1µF）及按钮。P3.0/RXD（10）与P3.1/TXD（11）分别连到虚拟终端TXD、RXD；另有RTS、CTS。



<!-- slide: 10 -->



### (4) 利用STM32通用定时器精确延时10ms
```c
#include "stm32f10x.h"
void TIM3_Init(void) {
    RCC->APB1ENR |= RCC_APB1ENR_TIM3EN; //使能TIM3时钟
    TIM3->PSC = 71; //预分频器设置
    TIM3->ARR = 999; //自动重装载寄存器
    TIM3->CR1 |= TIM_CR1_URS; //更新请求中断屏蔽
    TIM3->DIER |= TIM_DIER_UIE; //使能更新中断
    NVIC_EnableIRQ(TIM3_IRQn); //使能中断
    TIM3->CR1 |= TIM_CR1_CEN; //启动定时器
}
void TIM3_IRQHandler(void) {
    if (TIM3->SR & TIM_SR_UIF) {
        TIM3->SR &= ~TIM_SR_UIF; //清除中断标志
        //延时10ms完成
    }
}
int main(void) {
    TIM3_Init();
    while (1);
}
```



<!-- slide: 11 -->



### (5) ADC采集程序
```c
#include "stm32f10x.h"
void ADC_Init(void) {
    RCC->APB2ENR |= RCC_APB2ENR_ADC1EN; //使能ADC1时钟
    RCC->APB2ENR |= RCC_APB2ENR_IOPAEN; //使能PA时钟
    GPIOA->CRL &= ~GPIO_CRL_MODE5; //配置PA5为模拟输入
    ADC1->CR2 |= ADC_CR2_ADON; //使能ADC
}
void ADC_Sample(void) {
    ADC1->SQR3 = 5; //选择通道5
    ADC1->CR2 |= ADC_CR2_SWSTART; //启动转换
    while (!(ADC1->SR & ADC_SR_EOC)); //等待转换完成
    uint16_t result = ADC1->DR; //读取结果
    float voltage = (result * 3.3) / 4096; //计算电压
}
int main(void) {
    ADC_Init();
    while (1) {
        ADC_Sample();
    }
}
```



<!-- slide: 12 -->

- 计算 ADC 数字值对应的模拟电压
- STM32 的 ADC 是一个 12 位的模数转换器，其数字输出范围是 0 - 4095（因为 2^12=4096）。
- 假设 ADC 的参考电压（VREF）为 3.3V（不同的 STM32 芯片可能有所不同，这里以常见的 3.3V 为例）。
- 当 ADC 数字值为 819 时，对应的模拟电压计算公式为：
- Uin = (ADC 数值 / 4095) × VREF
- Uin = (819 / 4095) × 3.3V≈0.66V

<!-- slide: 13 -->



### (6) DMA实现ADC采集
```c
#include "stm32f10x.h"
void ADC_DMA_Init(void) {
    RCC->APB2ENR |= RCC_APB2ENR_ADC1EN; //使能ADC1时钟
    RCC->APB2ENR |= RCC_APB2ENR_DMA1EN; //使能DMA1时钟
    RCC->APB2ENR |= RCC_APB2ENR_IOPAEN; //使能PA时钟
    GPIOA->CRL &= ~GPIO_CRL_MODE5; //配置PA5为模拟输入
    ADC1->CR2 |= ADC_CR2_ADON; //使能ADC
    DMA1_Channel1->CPAR = (uint32_t)&ADC1->DR; //配置DMA源地址
    DMA1_Channel1->CMAR = (uint32_t)buffer; //配置DMA目标地址
    DMA1_Channel1->CNDTR = 10; //配置传输数量
    DMA1_Channel1->CCR = DMA_CCR_MINC | DMA_CCR_PINC | DMA_CCR_DIR |
        DMA_CCR_TCIE | DMA_CCR_EN; //配置DMA
    ADC1->CR2 |= ADC_CR2_DMA; //使能DMA模式
    ADC1->CR2 |= ADC_CR2_SWSTART; //启动转换
}
uint16_t buffer[10];
int main(void) {
    ADC_DMA_Init();
    while (1);
}
```


