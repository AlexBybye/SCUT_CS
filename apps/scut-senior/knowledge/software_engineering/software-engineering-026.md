---
source_id: software-engineering-026
course_id: software_engineering
title: "第7章"
original_file: "学科资料/软件工程/课件/第7章.ppt"
document_role: note
year: 
locator_type: slide
---

# 第7章

<!-- slide: 1 -->

- 软件架构理论及实践
- 华南理工大学计算机学院
- 高英
- gaoying@scut.edu.cn
- 2012.2

<!-- slide: 2 -->

- 课 程 内 容
- ◇ 软件体系结构概论
- ◇ 软件体系结构建模
- ◇ 软件体系结构风格
- ◇ 软件体系结构描述
- ◇ 动态软件体系结构
- ◇ Web服务体系结构
- ◇ 基于体系结构的软件开发
- ◇ 软件体系结构的分析与测试
- ◇ 软件体系结构评估
- ◇ 软件产品线体系结构

<!-- slide: 3 -->

- 设计模式
- 设计模式（Design pattern）是一套被反复使用、多数人知晓的、经过分类编目的、代码设计经验的总结。使用设计模式是为了可重用代码、让代码更容易被他人理解、保证代码可靠性。
- 设计模式：是指在软件开发中，经过验证的、用于解决在特定环境下、重复出现的、特点问题的解决方案。

<!-- slide: 4 -->

- 设计模式四人帮
- GOF（“四人帮”，又称Gang of Four，即Erich Gamma, Richard Helm, Ralph Johnson & John Vlissides四人）的《设计模式》，原名《Design Patterns: Elements of Reusable Object-Oriented Software》（1995年出版，出版社：Addison Wesly Longman.Inc），第一次将设计模式提升到理论高度，并将之规范化。该书提出了23种基本设计模式。时至今日，在可复用面向对象软件的发展过程中，新的设计模式仍然不断出现。

<!-- slide: 5 -->

- 框架
- 框架是构成一类特定软件可复用设计的一组相互协作的类，EJB（EnterpriseJavaBeans）是Java应用于企业计算的框架。
- 框架通常定义了应用体系的整体结构类和对象的关系等等设计参数，以便于具体应用实现者能集中精力于应用本身的特定细节。框架主要记录软件应用中共同的设计决策，框架强调设计复用，因此框架设计中必然要使用设计模式。

<!-- slide: 6 -->



框架是什么
简单点说：框架就是能完成一定功能的半成品软件。
就其本质而言，框架是一个软件，而且是一个半成品的软件。所谓半成品，就是还不能完全实现用户需要的功能，框架只是实现用户需要的功能的一部分，还需要进一步加工，才能成为一个满足用户需要的、完整的软件。因此框架级的软件，它的主要客户是开发人员，而不是最终用户。




框架能干什么
能完成一定功能，加快应用开发进度
由于框架完成了一定的功能，而且通常是一些基础的、有难度的、通用的功能，这就避免我们在应用开发的时候完全从头开始，而是在框架已有的功能之上继续开发，也就是说会复用框架的功能，从而加快应用的开发进度。
给我们一个精良的程序架构
框架定义了应用的整体结构，包括类和对象的分割，各部分的主要责任，类和对象怎么协作，以及控制流程等等。


- 框架：

<!-- slide: 7 -->



对于应用程序和框架的关系，可以用一个图来简单描述一下，如图1所示：
左侧柱形：全部自己实现（从起点水平线到项目终结水平线）。右侧柱形：下部框架，上部在框架之上进行开发。项目的终结水平线，实现所有的功能，满足用户的要求；软件开始实现的起点水平线，基本认为从零开始。
应用程序和框架的简单关系示意图。



<!-- slide: 8 -->



**基于框架开发，可以不去做框架所做的事情，但是应该明白框架在干什么，以及框架是如何实现相应功能的**

事实上，在实际开发中，应用程序和框架的关系，通常都不会如上面讲述的那样，分得那么清楚，更为普遍的是相互交互的，也就是应用程序做一部分工作，然后框架做一部分工作，然后应用程序再做一部分工作，然后框架再做一部分工作，如此交错，最后由应用程序和框架组合起来完成用户的功能要求。

也用个图来说明，如图2所示：

图2 应用程序和框架的关系示意图：应用程序（蓝色）与框架（绿色）交错嵌合，依次为应用程序—框架—应用程序—框架—应用程序。



<!-- slide: 9 -->



## 框架和设计模式的关系

### 设计模式比框架更抽象
框架已经是实现出来的软件了，虽然只是个半成品的软件，但毕竟是已经实现出来的了。而设计模式的重心还在于解决问题的方案上，也就是还停留在思想的层面。因此设计模式比框架更为抽象。

### 设计模式是比框架更小的体系结构元素
如上所述，框架是已经实现出来的软件，并实现了一系列的功能，因此一个框架，通常会包含多个设计模式的应用。




### 框架比设计模式更加特例化
框架是完成一定功能的半成品软件，也就是说，框架的目的很明确，就是要解决某一个领域的某些问题，那是很具体的功能，不同的领域实现出来的框架是不一样的。

而设计模式还停留在思想的层面，在不同的领域都可以应用，只要相应的问题适合用某个设计模式来解决。因此框架总是针对特定领域的，而设计模式更加注重从思想上，从方法上来解决问题，更加通用化。



<!-- slide: 10 -->

- 设计模式的原则
- "开－闭"原则
- 此原则是由"Bertrand Meyer"提出的。原文是："Software entities should be open for extension,but closed for modification"。就是说模块应对扩展开放，而对修改关闭。
- 里氏代换原则
- 里氏代换原则是由"Barbara Liskov"提出的。如果调用的是父类的话，那么换成子类也完全可以运行。里氏代换原则是继承复用的一个基础。
- 合成复用原则
- 要少用继承，多用合成关系来实现.

<!-- slide: 11 -->

- 依赖倒转原则
- 抽象不应该依赖于细节，细节应当依赖于抽象。
- 要针对接口编程，而不是针对实现编程。
- 传递参数，或者在组合聚合关系中，尽量引用层次高的类
- 接口隔离原则
- 定制服务的例子，每一个接口应该是一种角色，不多不少，不干不该干的事，该干的事都要干
- 抽象类
- 抽象类不会有实例，一般作为父类为子类继承，一般包含这个系的共同属性和方法。
- 迪米特法则
- 最少知识原则。不要和陌生人说话。

<!-- slide: 12 -->

- 一个模式的四个基本要素


设计模式使人们可以更加简单方便地复用成功的设计和体系结构。将已证实的技术表述成设计模式也会使新系统开发者更加容易理解其设计思路。

**模式名称（pattern name）**
一个助记名，它用一两个词来描述模式的问题、解决方案和效果。

**问题(problem)**
描述了应该在何时使用模式。它解释了设计问题和问题存在的前因后果，它可能描述了特定的设计问题，如怎样用对象表示算法等。也可能描述了导致不灵活设计的类或对象结构。有时候，问题部分会包括使用模式必须满足的一系列先决条件。

**解决方案(solution)**
描述了设计的组成成分，它们之间的相互关系及各自的职责和协作方式。因为模式就像一个模板，可应用于多种不同场合，所以解决方案并不描述一个特定而具体的设计或实现，而是提供设计问题的抽象描述和怎样用一个具有一般意义的元素组合（类或对象组合）来解决这个问题。




**效果(consequences)**
描述了模式应用的效果及使用模式应权衡的问题。



<!-- slide: 13 -->

- 接口


### （1）Java中接口的概念
在Java中接口是一种特殊的抽象类，跟一般的抽象类相比，接口里面的所有方法都是抽象方法，接口里面的所有属性都是常量。也就是说，接口里面是只有方法定义而不会有任何方法实现。

### （2）接口用来干什么
通常用接口来定义实现类的外观，也就是实现类的行为定义，用来约束实现类的行为。接口就相当于一份契约，根据外部应用需要的功能，约定了实现类应该要实现的功能，但是具体的实现类除了实现接口约定的功能外，还可以根据需要实现一些其它的功能，这是允许的，也就是说实现类的功能包含但不仅限于接口约束的功能。

通过使用接口，可以实现不相关类的相同行为，而不需考虑这些类之间的层次关系，接口就是实现类对外的外观。

### （3）接口的思想
根据接口的作用和用途，浓缩下来，**接口的思想就是“封装隔离”。**

通常提到封装是指对数据的封装，但是这里的封装是指“对被隔离体的行为的封装”，或者是“对被隔离体的职责的封装”；而隔离指的是外部调用和内部实现，外部调用只能通过接口进行调用，而外部调用是不知


道内部具体实现的，也就是说外部调用和内部实现是被接口隔离开的。

<!-- slide: 14 -->



### （4）使用接口的好处
由于外部调用和内部实现被接口隔离开了，那么只要接口不变，内部实现的变化就不会影响到外部应用，从而使得系统更灵活，具有更好的扩展性和可维护性，这也就是所谓“接口是系统可插拔性的保证”这句话的意思。

### （5）接口和抽象类的选择
既然接口是一种特殊的抽象类，那么在开发中，何时选用接口，何时选用抽象类呢？

对于它们的选择，在开发中是一个很重要的问题，特别总结两句话给大家：
- 优先选用接口
- **在如下情况应选择抽象类：既要定义子类的行为，又要为子类提供公共的功能**



<!-- slide: 15 -->

- 面向接口编程


面向接口编程是Java编程中的一个重要原则。

在Java程序设计里面，非常讲究层的划分和模块的划分。通常按照三层来划分Java程序，分别是表现层、逻辑层、数据层，它们之间都要通过接口来通讯。

在每一个层里面，又有很多个小模块，一个小模块对外也应该是一个整体，那么一个模块对外也应该提供接口，其它地方需要使用到这个模块的功能，都应该通过此接口来进行调用。这也就是常说的“接口是被其隔离部分的外观”。基本的三层结构如图1所示：




图1 基本的三层结构示意图
- 表现层：UI组件、UI模块。
- 逻辑层：逻辑层组件、业务模块；二者连接《interface》逻辑层接口，表现层调用逻辑层接口。
- 数据层：数据处理组件、数据存储组件；二者连接《interface》数据层接口，逻辑层调用数据层接口。




图2 一个层内部的各个模块交互示意图

逻辑层包含模块1、模块2、组件1、模块3。模块1提供《interface》模块1的接口；模块2提供《interface》模块2的接口；组件1提供《interface》组件1的接口。虚线调用方向：模块1→模块2的接口；模块1→组件1的接口；模块3→模块1的接口。



<!-- slide: 16 -->



所谓组件：**从设计上讲，组件就是能完成一定功能的封装体。** 小到一个类，大到一个系统，都可以称为组件，因为一个小系统放到更大的系统里面去，也就当个组件而已。事实上，从设计的角度看，系统、子系统、模块、组件等说的其实是同一回事，都是完成一定功能的封装体，只不过功能多少不同而已。

不管是一层还是一个模块或者一个组件，都是一个被接口隔离的整体，统一认为都是接口隔离体即可，如图3所示：

图3 接口隔离体示意图：接口隔离体内部包含“具体实现，封装在内部”的组件，组件连接《interface》对外的接口，接口露出在隔离体上方。



<!-- slide: 17 -->

- 不用模式的解决方案
- 假设有一个接口叫Api，然后有一个实现类Impl实现了它，在客户端怎么用这个接口呢？


图4 基本的接口和实现
- Client：`+main(args:String[]):void`（静态）。
- 《interface》Api：`+test1(s:String):void`。
- Impl：`+test1(s:String):void`。
- Client分别依赖Api和Impl（虚线箭头）；Impl实现Api（空心三角虚线箭头）。



<!-- slide: 18 -->



（1）先定义接口Api，示例代码如下：

```java
/**
 * 某个接口(通用的、抽象的、非具体的功能)
 */
public interface Api {
    /**
     * 某个具体的功能方法的定义，用test1来演示一下。
     * 这里的功能很简单，把传入的s打印输出即可
     * @param s 任意想要打印输出的字符串
     */
    public void test1(String s);
}
```




（2）既然有了接口，自然就要有实现，定义实现Impl，示例代码如下：

```java
/**
 * 对接口的实现
 */
public class Impl implements Api{
    public void test1(String s) {
        System.out.println("Now In Impl. The input s=="+s);
    }
}
```



<!-- slide: 19 -->



（3）客户端

按照Java的知识，接口不能直接使用，需要使用接口的实现类，示例代码如下：

```java
/**
 * 客户端：测试使用Api接口
 */
public class Client {
    public static void main(String[] args) {
        Api api = new Impl();
        api.test1("哈哈，不要紧张，只是个测试而已！");
    }
}
```



<!-- slide: 20 -->

- 简单工厂


### 1：简单工厂定义
提供一个创建对象实例的功能，而无须关心其具体实现。被创建实例的类型可以是接口、抽象类，也可以是具体的类。

### 2：应用简单工厂来解决的思路
分析上面的问题，虽然不能让模块外部知道模块内的具体实现，但是模块内部是可以知道实现类的，而且创建接口是需要具体实现类的。

那么干脆在模块内部新建一个类，在这个类里面来创建接口，然后把创建好的接口返回给客户端，这样外部应用就只需要根据这个类来获取相应的接口对象，然后就可以操作接口定义的方法了。把这样的对象称为简单工厂，就叫Factory吧。

这样一来，客户端就可以通过这个Factory来获取需要的接口对象，然后调用接口的方法来实现需要的功能，而且客户端也不用再关心具体实现了。



<!-- slide: 21 -->



简单工厂类图：
- Client：`+main(args:String[]):void`（静态）。
- 《interface》Api：`+operation(s:String):void`。
- ImplA：`+operation(s:String):void`。
- ImplB：`+operation(s:String):void`。
- Factory：`+createApi(condition:int):Api`（静态）。
- Client→Api（实线）、Client→Factory（虚线）；Factory→Api（虚线）、Factory→ImplB（实线）、Factory→ImplA（虚线）；ImplA和ImplB均实现Api（空心三角虚线指向Api）。




**Api：** 定义客户所需要的功能接口

**Impl：** 具体实现Api的实现类，可能会有多个

**Factory：** 工厂，选择合适的实现类来创建Api接口对象

**Client：** 客户端，通过Factory去获取Api接口对象，然后面向Api接口编程



<!-- slide: 22 -->

- 简单工厂示例代码


（1）先看看Api的定义，示例代码如下：

```java
/**
 * 接口的定义，该接口可以通过简单工厂来创建
 */
public interface Api {
    /**
     * 示意，具体的功能方法的定义
     * @param s 示意，需要的参数
     */
    public void operation(String s);
}
```



<!-- slide: 23 -->

（2）定义了接口，该来实现它了，ImplA的示例代码如下：


```java
/**
 * 接口的具体实现对象A
 */
public class ImplA implements Api{
    public void operation(String s) {
        //实现功能的代码，示意一下
        System.out.println("ImplA s=="+s);
    }
}
```




ImplB的示意实现和ImplA基本一样，示例代码如下：

```java
/**
 * 接口的具体实现对象B
 */
public class ImplB implements Api{
    public void operation(String s) {
        //实现功能的代码，示意一下
        System.out.println("ImplB s=="+s);
    }
}
```



<!-- slide: 24 -->



（3）简单工厂的实现，示例代码如下：

```java
/**
 * 工厂类，用来创造Api对象
 */
public class Factory {
    /**
     * 具体的创造Api对象的方法
     * @param condition 示意，从外部传入的选择条件
     * @return 创造好的Api对象
     */
    public static Api createApi(int condition){
        //应该根据某些条件去选择究竟创造哪一个具体的实现对象，
        //这些条件可以从外部传入，也可以从其它途径获取。
        //如果只有一个实现，可以省略条件，因为没有选择的必要。
```




```java
//示意使用条件
Api api = null;
if(condition == 1){
    api = new ImplA();
}else if(condition == 2){
    api = new ImplB();
}
return api;
    }
}
```



<!-- slide: 25 -->



（4）客户端的示意，示例代码如下：
```java
/**
 * 客户端，使用Api接口
 */
public class Client {
    public static void main(String[] args) {
        //通过简单工厂来获取接口对象
        Api api = Factory.createApi(1);
        api.operation("正在使用简单工厂");
    }
}
```




就如同上面的示例，客户端通过简单工厂创建了一个实现接口的对象，然后面向接口编程，从客户端来看，它根本就不知道具体的实现是什么，也不知道是如何实现的，它只知道通过工厂获得了一个接口对象，然后就能通过这个接口来获取想要的功能。
事实上，简单工厂能帮助我们真正开始面向接口编程，像以前的做法，其实只是用到了接口的多态那部分的功能，最重要的“封装隔离性”并没有体现出来。



<!-- slide: 26 -->



整理后的简单工厂结构（UML）：
- Client：`+main(args:String[]):void`，依赖 Api、Factory。
- `«interface» Api`：`+operation(s:String):void`。
- ImplA、ImplB：各含 `+operation(s:String):void`，均实现 Api（空心三角箭头指向接口）。
- Factory：`+createApi(condition:int):Api`，依赖 Api、ImplA、ImplB。
虚线边框将 Api、ImplA、ImplB 与 Factory 的相关实现部分划为封装结构。



<!-- slide: 27 -->



（1）简单工厂的功能
一定要注意，虽然前面的示例是利用简单工厂来创建的接口，但是也是可以用简单工厂来创建抽象类或者是普通类的实例的。
（2）静态工厂
使用简单工厂的时候，通常不用创建简单工厂类的类实例，没有创建实例的必要。因此可以把简单工厂类实现成一个工具类，直接使用静态方法就可以了，也就是说简单工厂的方法通常都是静态的，所以也被称为静态工厂。如果要防止客户端无谓的创造简单工厂实例，还可以把简单工厂的构造方法私有化了。
（3）万能工厂
一个简单工厂可以包含很多用来构造东西的方法，这些方法可以创造不同的接口、抽象类或者是类实例，一个简单工厂理论上可以构造任何东西，所以又称之为“万能工厂”。
虽然上面的实例中，在简单工厂里面只有一个方法，但事实上，是可以有很多这样创建方法的，这点要注意。
（4）简单工厂创建对象的范围
虽然从理论上讲，简单工厂什么都能造，但对于简单工厂可创建对象的范围，通常不要太大，建议控制在一个独立的组件级别或者一个模块级别，也就是一个组件或模块一个简单工厂。否则这个简单工厂类会职责不明，有点太杂烩的感觉。



<!-- slide: 28 -->



简单工厂的调用顺序如图8所示（生命线 Client、Api、Factory、Impl）：
1. Client→Factory：调用简单工厂中创建Api的方法。
1.1. Factory→Impl：真正选择并创建具体实现对象的实例。
Factory→Client（虚线返回）：返回创建好的接口对象。
2. Client→Api：调用接口的方法进行功能处理。
简单工厂的调用顺序示意图。



<!-- slide: 29 -->

- 可配置的简单工厂


所以简单工厂方法的内部主要实现的功能是“选择合适的实现类”来创建实例对象。既然要实现选择，那么就需要选择的条件或者是选择的参数，选择条件或者是参数的来源通常又有几种：
- 来源于客户端，由Client来传入参数
- 来源于配置文件，从配置文件获取用于判断的值
- 来源于程序运行期的某个值，比如从缓存中获取某个运行期的值



<!-- slide: 30 -->



那就需要修改工厂类，才能把新的实现添加到现有系统中。比如现在新加了一个实现Impl3，那么需要类似下面这样来修改工厂类：
```java
public class Factory {
    public static Api createApi(int type){
        Api api = null;
        if(type==1){
            api = new Impl1();
        }else if(type==2){
            api = new Impl2();
        }
        else if(type==3){
            api = new Impl3();
        }
        return api;
    }
}
```



<!-- slide: 31 -->

一个解决的方法就是使用配置文件，当有了新的实现类过后，只要在配置文件里面配置上新的实现类就好了，在简单工厂的方法里面可以使用反射，当然也可以使用IoC/DI（控制反转/依赖注入）来实现。
（1）配置文件用最简单的properties文件，实际开发中多是xml配置。定义一个名称为“FactoryTest.properties”的配置文件，放置到Factory同一个包下面，内容如下：


```properties
ImplClass=cn.javass.dp.simplefactory.example5.Impl
```




（2）此时的工厂类实现如下：
```java
/**
 * 工厂类，用来创造Api对象
 */
public class Factory {
    /**
     * 具体的创造Api的方法，根据配置文件的参数来创建接口
     * @return 创造好的Api对象
     */
    public static Api createApi(){
        //直接读取配置文件来获取需要创建实例的类
        //至于如何读取Properties，还有如何反射这里就不解释了
        Properties p = new Properties();
        InputStream in = null;
        try {
            in = Factory.class.getResourceAsStream(
                "FactoryTest.properties");
```
（续页）



<!-- slide: 32 -->



```java
            p.load(in);
        } catch (IOException e) {
            System.out.println(
                "装载工厂配置文件出错了，具体的堆栈信息如下：");
            e.printStackTrace();
        }finally{
            try {
                in.close();
            } catch (IOException e) {
                e.printStackTrace();
            }
        }
        //用反射去创建，那些例外处理等完善的工作这里就不做了
        Api api = null;
        try {
            api = (Api)Class.forName(p.getProperty("ImplClass"))
```
（续页）




```java
            .newInstance();
        } catch (InstantiationException e) {
            e.printStackTrace();
        } catch (IllegalAccessException e) {
            e.printStackTrace();
        } catch (ClassNotFoundException e) {
            e.printStackTrace();
        }
        return api;
    }
}
```



<!-- slide: 33 -->



（3）客户端就变得很简单了，不再需要传入参数，代码示例如下：
```java
public class Client {
    public static void main(String[] args) {
        Api api = Factory.createApi();
        api.test1("哈哈，不要紧张，只是个测试而已！");
    }
}
```



<!-- slide: 34 -->

- 简单工厂的优缺点


- 帮助封装：简单工厂虽然很简单，但是非常友好的帮助我们实现了组件的封装，然后让组件外部能真正面向接口编程。
- 解耦：通过简单工厂，实现了客户端和具体实现类的解耦。如同上面的例子，客户端根本就不知道具体是由谁来实现，也不知道具体是如何实现的，客户端只是通过工厂获取它需要的接口对象。
- 可能增加客户端的复杂度：如果通过客户端的参数来选择具体的实现类，那么就必须让客户端能理解各个参数所代表的具体功能和含义，这会增加客户端使用的难度，也部分暴露了内部实现，这种情况可以选用可配置的方式来实现。


- 不方便扩展子工厂：私有化简单工厂的构造方法，使用静态方法来创建接口，也就不能通过写简单工厂类的子类来改变创建接口的方法的行为了。

<!-- slide: 35 -->



## 何时选用简单工厂
建议在如下情况中，选用简单工厂：
- 如果想要完全封装隔离具体实现，让外部只能通过接口来操作封装体，那么可以选用简单工厂，让客户端通过工厂来获取相应的接口，而无需关心具体实现。
- 如果想要把对外创建对象的职责集中管理和控制，可以选用简单工厂，一个简单工厂可以创建很多的、不相关的对象，可以把对外创建对象的职责集中到一个简单工厂来，从而实现集中管理和控制。



<!-- slide: 36 -->



（1）工厂方法模式定义
定义一个用于创建对象的接口，让子类决定实例化哪一个类，Factory Method使一个类的实例化延迟到其子类。


工厂方法模式的解决思路：定义一个抽象方法来创建接口对象。


图3 工厂方法模式结构示意图：`<<interface>> Product`；`ConcreteProduct` 实现 `Product`；`Creator` 声明 `#factoryMethod():Product`、`+someOperation():void`；`ConcreteCreator` 继承 `Creator`，实现 `#factoryMethod():Product`，并依赖 `ConcreteProduct`。
Product：定义工厂方法所创建的对象的接口，也就是实际需要使用的对象的接口。
ConcreteProduct：具体的Product接口的实现对象。
Creator：创建器，声明工厂方法，工厂方法通常会返回一个Product类型的实例对象，而且多是抽象方法。也可以在Creator里面提供工厂方法的默认实现，让工厂方法返回一个缺省的Product类型的实例对象。
ConcreteCreator：具体的创建器对象，覆盖实现Creator定义的工厂方法，返回具体的Product实例。



<!-- slide: 37 -->

- 工厂方法模式示例代码


（1）先看看Product的定义，示例代码如下：
```java
/**
 * 工厂方法所创建的对象的接口
 */
public interface Product {
    //可以定义Product的属性和方法
}
```
（2）再看看具体的Product的实现对象，示例代码如下：




```java
/**
 * 具体的Product对象
 */
public class ConcreteProduct implements Product {
    //实现Product要求的方法
}
```
（3）接下来看看创建器的定义，示例代码如下：
```java
/**
 * 创建器，声明工厂方法
 */
public abstract class Creator {
    /**
     * 创建Product的工厂方法
     * @return Product对象
     */
    protected abstract Product factoryMethod();
    /**
     * 示意方法，实现某些功能的方法
     */
    public void someOperation() {
        //通常在这些方法实现中，需要调用工厂方法来获取Product对象
        Product product = factoryMethod();
    }
}
```
（4）再看看具体的创建器实现对象，示例代码如下：



<!-- slide: 38 -->



（4）再看看具体的创建器实现对象，示例代码如下：
```java
/**
 * 具体的创建器实现对象
 */
public class ConcreteCreator extends Creator {
    protected Product factoryMethod() {
        //重定义工厂方法，返回一个具体的Product对象
        return new ConcreteProduct();
    }
}
```



<!-- slide: 39 -->

- 考虑这样一个实际应用：实现一个导出数据的应用框架，来让客户选择数据的导出方式，并真正执行数据导出。

<!-- slide: 40 -->



要使用工厂方法模式来实现示例，先来按照工厂方法模式的结构，对应出哪些是被创建的Product，哪些是Creator。分析要求实现的功能，导出的文件对象接口ExportFileApi就相当于是Product，而用来实现导出数据的业务功能对象就相当于Creator。把Product和Creator分开过后，就可以分别来实现它们了。

使用工厂模式来实现示例的程序结构如图4所示：

- «interface» ExportFileApi: +export(data:String):boolean
- ExportTxtFile: +export(data:String):boolean
- ExportDB: +export(data:String):boolean
- ExportOperate: +export(data:String):boolean; #factoryMethod():ExportFileApi
- ExportTxtFileOperate: #factoryMethod():ExportFileApi
- ExportDBOperate: #factoryMethod():ExportFileApi
- ExportTxtFile、ExportDB 实现 ExportFileApi；ExportTxtFileOperate、ExportDBOperate 继承 ExportOperate；ExportTxtFileOperate 依赖 ExportTxtFile，ExportDBOperate 依赖 ExportDB。

图4 使用工厂模式来实现示例的程序结构示意图



<!-- slide: 41 -->

（1）导出的文件对象接口ExportFileApi的实现没有变化


```java
/**
 * 导出的文件对象的接口
 */
public interface ExportFileApi {
    /**
     * 导出内容成为文件
     * @param data 示意：需要保存的数据
     * @return 是否导出成功
     */
    public boolean export(String data);
}
```

对于实现导出数据的业务功能对象，它应该根据需要来创建相应的ExportFileApi的实现对象，因为特定的ExportFileApi的实现是与具体的业务相关的。但是对于实现导出数据的业务功能对象而言，它并不知道应该创建哪一个ExportFileApi的实现对象，也不知道如何创建。



<!-- slide: 42 -->



（2）接下来看看接口ExportFileApi的实现，为了示例简单，只实现导出文本文件格式和数据库备份文件两种。
先看看导出文本文件格式的实现，示例代码如下：

```java
/**
 * 导出成文本文件格式的对象
 */
public class ExportTxtFile implements ExportFileApi{
    public boolean export(String data) {
        //简单示意一下，这里需要操作文件
        System.out.println("导出数据"+data+"到文本文件");
        return true;
    }
}
```




再看看导出成数据库备份文件形式的对象的实现，示例代码如下：

```java
/**
 * 导出成数据库备份文件形式的对象
 */
public class ExportDB implements ExportFileApi{
    public boolean export(String data) {
        //简单示意一下，这里需要操作数据库和文件
        System.out.println("导出数据"+data+"到数据库备份文件");
        return true;
    }
}
```



<!-- slide: 43 -->



（3）Creator这边的实现，首先看看ExportOperate的实现，示例代码如下：

```java
/**
 * 实现导出数据的业务功能对象
 */
public abstract class ExportOperate {
    /**
     * 导出文件
     * @param data 需要保存的数据
     * @return 是否成功导出文件
     */
    public boolean export(String data){
        //使用工厂方法
        ExportFileApi api = factoryMethod();
        return api.export(data);
    }
    /**
     * 工厂方法，创建导出的文件对象的接口对象
     * @return 导出的文件对象的接口对象
     */
    protected abstract ExportFileApi factoryMethod();
}
```



<!-- slide: 44 -->



（4）加入了两个Creator实现，先看看创建导出成文本文件格式的对象，示例代码如下：

```java
/**
 * 具体的创建器实现对象，实现创建导出成文本文件格式的对象
 */
public class ExportTxtFileOperate extends ExportOperate{
    protected ExportFileApi factoryMethod() {
        //创建导出成文本文件格式的对象
        return new ExportTxtFile();
    }
}
```




再看看创建导出成数据库备份文件形式的对象，示例代码如下：

```java
/**
 * 具体的创建器实现对象，实现创建导出成数据库备份文件形式的对象
 */
public class ExportDBOperate extends ExportOperate{
    protected ExportFileApi factoryMethod() {
        //创建导出成数据库备份文件形式的对象
        return new ExportDB();
    }
}
```

（5）客户端直接创建需要使用的Creator对象，然后调用相应的功能方法，示例代码如下：



<!-- slide: 45 -->



（5）客户端直接创建需要使用的Creator对象，然后调用相应的功能方法，示例代码如下：

```java
public class Client {
    public static void main(String[] args) {
        //创建需要使用的Creator对象
        ExportOperate operate = new ExportDBOperate();
        //调用输出数据的功能方法
        operate.export("测试数据");
    }
}
```



<!-- slide: 46 -->



**（1）模式的功能**

工厂方法的主要功能是让父类在不知道具体实现的情况下，完成自身的功能调用，而具体的实现延迟到子类来实现。

这样在设计的时候，不用去考虑具体的实现，需要某个对象，把它通过工厂方法返回就好了，在使用这些对象实现功能的时候还是通过接口来操作

**（2）实现成抽象类**

工厂方法的实现中，通常父类会是一个抽象类，里面包含创建所需对象的抽象方法，这些抽象方法就是工厂方法。

这里要注意一个问题，子类在实现这些抽象方法的时候，通常并不是真的由子类来实现具体的功能，而是在子类的方法里面做选择，选择具体的产品实现对象。

父类里面，通常会有使用这些产品对象来实现一定的功能的方法，而且这些方法所实现的功能通常都是公共的功能，不管子类选择了何种具体的产品实现，这些方法的功能总是能正确执行。



<!-- slide: 47 -->



**工厂方法模式的调用顺序示意图**

由于客户端使用Creator对象有两种典型的情况，因此调用的顺序示意图也分做两种情况，先看看客户端使用由Creator创建出来的对象情况的调用顺序示意图，如图.5所示：




参与者：Client、Creator、ConcreteCreator、ConcreteProduct、Product。

1. Client → ConcreteCreator：初始化具体的子类来得到一个Creator对象（虚线返回 Client）。
2. Client → Creator：调用创建某产品的方法。
   - 2.1 Creator → ConcreteCreator：会使用子类的工厂方法来获取，所需要的产品所包含的部件对象。
   - 2.1.1 ConcreteCreator → ConcreteProduct：创建真正的产品对象，这些产品对象是客户端所需产品的部件对象。
   - ConcreteProduct 虚线返回 ConcreteCreator，再虚线返回 Creator。
   - Creator → Client：客户端需要的产品对象。
3. Client → Product：调用产品对象的方法，完成客户端想要完成的功能。

图5 客户端使用由Creator创建出来的对象的调用顺序示意图



<!-- slide: 48 -->



接下来看看客户端使用Creator对象时候的调用顺序示意图，如图6所示：

参与者：Client、Creator、ConcreteCreator、ConcreteProduct。
1. Client → ConcreteCreator：初始化具体的子类来得到一个Creator对象（虚线返回 Client）。
2. Client → Creator：调用操作方法。
   - 2.1 Creator → ConcreteCreator：会使用子类的工厂方法来获取需要的产品对象。
   - 2.1.1 ConcreteCreator → ConcreteProduct：创建真正的产品对象。
   - ConcreteProduct 虚线返回 ConcreteCreator，再虚线返回 Creator。

图6 客户端使用Creator对象的调用顺序示意图



<!-- slide: 49 -->



主要是控制对象实例的创建

为何叫反转：

反转是相对于正向而言的，那么什么算是正向的呢？考虑一下常规情况下的应用程序，如果要在A里面使用C，你会怎么做呢？当然是直接去创建C的对象，也就是说，是在A类中主动去获取所需要的外部资源C，这种情况被称为正向的。那么什么是反向呢？就是A类不再主动去获取C，而是被动等待，等待IoC/DI的容器获取一个C的实例，然后反向的注入到A类中。

用图例来说明一下，先看没有IoC/DI的时候，常规的A类使用C类的示意图，如图7所示：

A类（在A类里面需要使用C，C就相当于A的外部资源）—主动创建→ C。

常规A使用C示意图

当有了IoC/DI的容器后，A类不再主动去创建C了，如图8所示：



<!-- slide: 50 -->



A类（在A类里面需要使用C，C就相当于A的外部资源）—×→ C。

图8 A类不再主动创建C

而是被动等待，等待IoC/DI的容器获取一个C的实例，然后反向的注入到A类中，如图9所示：




应用程序（虚线以上）：A类（在A类里面需要使用C，C就相当于A的外部资源），C。

IoC/DI容器（虚线以下）：负责去获取C的实例，然后把C的实例注入回到A里面。
- IoC/DI容器 → C：先获取C的实例。
- IoC/DI容器 → A：然后向A注入C的实例。

图9 有IoC/DI容器后程序结构示意图



<!-- slide: 51 -->



依赖注入和控制反转是同一概念吗？

根据上面的讲述，应该能看出来，依赖注入和控制反转是对同一件事情的不同描述，从某个方面讲，就是它们描述的角度不同。依赖注入是从应用程序的角度在描述，可以把依赖注入描述完整点：应用程序依赖容器创建并注入它所需要的外部资源；而控制反转是从容器的角度在描述，描述完整点：容器控制应用程序，由容器反向的向应用程序注入应用程序所需要的外部资源。

其实IoC/DI对编程带来的最大改变不是从代码上，而是从思想上，发生了“主从换位”的变化。应用程序原本是老大，要获取什么资源都是主动出击，但是在IoC/DI思想中，应用程序就变成被动的了，被动的等待IoC/DI容器来创建并注入它所需要的资源了。

这么小小的一个改变其实是编程思想的一个大进步，这样就有效的分离了对象和它所需要的外部资源，使得它们松散耦合，有利于功能复用，更重要的是使得程序的整个体系结构变得非常灵活。



<!-- slide: 52 -->

- 工厂方法模式和IoC/DI有什么关系呢？

<!-- slide: 53 -->

- 单例模式（Singleton）


**读取配置文件的内容**

考虑这样一个应用，读取配置文件的内容。

很多应用项目，都有与应用相关的配置文件，这些配置文件多是由项目开发人员自定义的，在里面定义一些应用需要的参数数据。当然在实际的项目中，这种配置文件多采用xml格式的。也有采用properties格式的，毕竟使用Java来读取properties格式的配置文件比较简单。



<!-- slide: 54 -->

- 不用模式的解决方案


为了示例简单，假设系统是采用的properties格式的配置文件。

（1）那么直接使用Java来读取配置文件，示例代码如下：

```java
/**
 * 读取应用配置文件
 */
public class AppConfig {
    /**
```




```java
     * 用来存放配置文件中参数A的值
     */
    private String parameterA;
    /**
     * 用来存放配置文件中参数B的值
     */
    private String parameterB;

    public String getParameterA() {
        return parameterA;
    }
    public String getParameterB() {
        return parameterB;
    }
    /**
     * 构造方法
     */
    public AppConfig(){
        //调用读取配置文件的方法
        readConfig();
    }
```



<!-- slide: 55 -->



```java
     * 读取配置文件，把配置文件中的内容读出来设置到属性上
     */
    private void readConfig(){
        Properties p = new Properties();
        InputStream in = null;
        try {
            in = AppConfig.class.getResourceAsStream(
"AppConfig.properties");
            p.load(in);
            //把配置文件中的内容读出来设置到属性上
            this.parameterA = p.getProperty("paramA");
            this.parameterB = p.getProperty("paramB");
        } catch (IOException e) {
            System.out.println("装载配置文件出错了，具体堆栈信息如下：");
            e.printStackTrace();
```




```java
        }finally{
            try {
                in.close();
            } catch (IOException e) {
                e.printStackTrace();
            }
        }
    }
}
```



<!-- slide: 56 -->



（2）应用的配置文件，名字是AppConfig.properties，放在AppConfig相同的包里面，简单示例如下：

```properties
paramA=a
paramB=b
```

（3）写个客户端来测试一下，示例代码如下：

```java
public class Client {
    public static void main(String[] args) {
        //创建读取应用配置的对象
        AppConfig config = new AppConfig();

        String paramA = config.getParameterA();
        String paramB = config.getParameterB();

        System.out.println("paramA="+paramA+",paramB="+paramB);
    }
}
```



<!-- slide: 57 -->



# 解决方案

**（1）单例模式定义**

保证一个类仅有一个实例，并提供一个访问它的全局访问点。

**（2）应用单例模式来解决的思路**

仔细分析上面的问题，现在一个类能够被创建多个实例，问题的根源在于类的构造方法是公开的，也就是可以让类的外部来通过构造方法创建多个实例。换句话说，只要类的构造方法能让类的外部访问，就没有办法去控制外部来创建这个类的实例个数。

要想控制一个类只被创建一个实例，那么首要的问题就是要把创建实例的权限收回来，让类自身来负责自己类实例的创建工作，然后由这个类来提供外部可以访问这个类实例的方法，这就是单例模式的实现方式。




## 图1 单例模式结构图
Singleton
- private static uniqueInstance: Singleton
- <<create>> private Singleton()
- public static getInstance(): Singleton
- public singletonOperation(): void
- private singletonData: String

Singleton：负责创建Singleton类自己的唯一实例，并提供一个getInstance的方法，让外部来访问这个类的唯一实例。



<!-- slide: 58 -->

- 单例模式示例代码


（1）懒汉式实现，示例代码如下：
```java
/**
 * 懒汉式单例实现的示例
 */
public class Singleton {
    /**
     * 定义一个变量来存储创建好的类实例
     */
    private static Singleton uniqueInstance = null;
    /**
     * 私有化构造方法，好在内部控制创建实例的数目
     */
    private Singleton(){
        //
    }
    /**
     * 定义一个方法来为客户端提供类实例
     * @return 一个Singleton的实例
```



<!-- slide: 59 -->



```java
     */
    public static synchronized Singleton getInstance(){
        //判断存储类实例的变量是否有值
        if(uniqueInstance == null){
            //如果没有，就创建一个类实例，并把值赋值给存储类实例的变量
            uniqueInstance = new Singleton();
        }
        //如果有值，那就直接使用
        return uniqueInstance;
    }
    /**
     * 示意方法，单例可以有自己的操作
     */
    public void singletonOperation(){
        //功能处理
    }
    /**
     * 示意属性，单例可以有自己的属性
     */
    private String singletonData;
    /**
     * 示意方法，让外部通过这些方法来访问属性的值
     * @return 属性的值
     */
```




```java
    public String getSingletonData(){
        return singletonData;
    }
}
```



<!-- slide: 60 -->



（2）饿汉式实现，示例代码如下：
```java
/**
 * 饿汉式单例实现的示例
 */
public class Singleton {
```




```java
    /**
     * 定义一个变量来存储创建好的类实例，直接在这里创建类实例，只会创建一次
     */
    private static Singleton uniqueInstance = new Singleton();
    /**
     * 私有化构造方法，好在内部控制创建实例的数目
     */
    private Singleton(){
        //
    }
    /**
     * 定义一个方法来为客户端提供类实例
     * @return 一个Singleton的实例
     */
    public static Singleton getInstance(){
        //直接使用已经创建好的实例
        return uniqueInstance;
    }
```



<!-- slide: 61 -->



```java
    /**
     * 示意方法，单例可以有自己的操作
     */
    public void singletonOperation(){
        //功能处理
    }
    /**
     * 示意属性，单例可以有自己的属性
     */
    private String singletonData;
    /**
     * 示意方法，让外部通过这些方法来访问属性的值
     * @return 属性的值
     */
    public String getSingletonData(){
        return singletonData;
    }
}
```



<!-- slide: 62 -->

- 使用单例模式重写示例


```java
/**
 * 读取应用配置文件，单例实现
 */
public class AppConfig {
    /**
     * 定义一个变量来存储创建好的类实例，直接在这里创建类实例，只会创建一次
     */
    private static AppConfig instance = new AppConfig();
    /**
     * 定义一个方法来为客户端提供AppConfig类的实例
     * @return 一个AppConfig的实例
     */
    public static AppConfig getInstance(){
        return instance;
    }
```




```java
    /**
     * 用来存放配置文件中参数A的值
     */
    private String parameterA;
    /**
     * 用来存放配置文件中参数B的值
     */
    private String parameterB;
    public String getParameterA() {
        return parameterA;
    }
    public String getParameterB() {
```



<!-- slide: 63 -->



```java
        return parameterB;
    }
    /**
     * 私有化构造方法
     */
    private AppConfig(){
        //调用读取配置文件的方法
        readConfig();
    }
    /**
     * 读取配置文件，把配置文件中的内容读出来设置到属性上
     */
```



<!-- slide: 64 -->



```java
     * 读取配置文件，把配置文件中的内容读出来设置到属性上
     */
    private void readConfig(){
        Properties p = new Properties();
        InputStream in = null;
        try {
            in = AppConfig.class.getResourceAsStream(
"AppConfig.properties");
            p.load(in);
            //把配置文件中的内容读出来设置到属性上
            this.parameterA = p.getProperty("paramA");
            this.parameterB = p.getProperty("paramB");
        } catch (IOException e) {
            System.out.println("装载配置文件出错了，具体堆栈信息如下：");
            e.printStackTrace();
        }finally{
            try {
                in.close();
            } catch (IOException e) {
                e.printStackTrace();
            }
        }
    }
}
```



<!-- slide: 65 -->



当然，测试的客户端也需要相应的变化，示例代码如下：
```java
public class Client {
    public static void main(String[] args) {
        //创建读取应用配置的对象
        AppConfig config = AppConfig.getInstance();

        String paramA = config.getParameterA();
        String paramB = config.getParameterB();

        System.out.println("paramA="+paramA+",paramB="+paramB);
    }
}
```



<!-- slide: 66 -->



### （1）单例模式的功能
单例模式的功能是用来保证这个类在运行期间只会被创建一个类实例，另外单例模式还提供了一个全局唯一访问这个类实例的访问点，就是那个getInstance的方法。不管采用懒汉式还是饿汉式的实现方式，这个全局访问点是一样的。
对于单例模式而言，不管采用何种实现方式，它都是只关心类实例的创建问题，并不关心具体的业务功能。
### （2）单例模式的范围
也就是在多大范围内是单例呢？
观察上面的实现可以知道，目前Java里面实现的单例是一个ClassLoader及其子ClassLoader的范围。因为一个ClassLoader在装载懒汉式实现的单例类的时候就会创建一个类的实例。
这就意味着如果一个虚拟机里面有很多个ClassLoader，而且这些ClassLoader都装载某个类的话，就算这个类是单例，它也会产生很多个实例。当然，如果一个机器上有多个虚拟机，那么每个虚拟机里面都应该至少有一个这个类的实例，也就是说整个机器上就有很多个实例，更不会是单例了。
另外请注意一点，这里讨论的单例模式并不适用于集群环境，对于集群环境下的单例这里不去讨论，那不属于这里的内容范围。
### （3）单例模式的命名
一般建议单例模式的方法命名为：getInstance()，这个方法的返回类型肯定是单例类的类型了。
getInstance方法可以有参数，这些参数可能是创建类实例所需要的参数，当然，大多数情况下是不需要的。
单例模式的名称：单例、单件、单体等等，翻译的不同，都是指的同一个模式。



<!-- slide: 67 -->



## 1：第一种方案 懒汉式
### （1）私有化构造方法
要想在运行期间控制某一个类的实例只有一个，那首先的任务就是要控制创建实例的地方，也就是不能随随便便就可以创建类实例，否则就无法控制创建的实例个数了。现在是让使用类的地方来创建类实例，也就是




在类外部来创建类实例。
那么怎样才能让类的外部不能创建一个类的实例呢？很简单，私有化构造方法就可以了！示例代码如下：
```java
private Singleton(){
}
```
### （2）提供获取实例的方法
构造方法被私有化了，外部使用这个类的地方不干了，外部创建不了类实例就没有办法调用这个对象的方法，就实现不了功能处理，这可不行。经过思考，单例模式决定让这个类提供一个方法来返回类的实例，好让外面使用。示例代码如下：
```java
public Singleton getInstance(){
}
```



<!-- slide: 68 -->



### （3）把获取实例的方法变成静态的
又有新的问题了，获取对象实例的这个方法是个实例方法，也就是说客户端要想调用这个方法，需要先得到类实例，然后才可以调用，可是这个方法就是为了得到类实例，这样一来不就形成一个死循环了吗？这不就是典型的“先有鸡还是先有蛋的问题”嘛。
解决方法也很简单，在方法上加上static，这样就可以直接通过类来调用这个方法，而不需要先得到类实例了，示例代码如下：
```java
public static Singleton getInstance(){
}
```
### （4）定义存储实例的属性
方法定义好了，那么方法内部如何实现呢？如果直接创建实例并返回，这样行不行呢？示例代码如下：
```java
public static Singleton getInstance(){
    return new Singleton();
}
```



<!-- slide: 69 -->



### （5）把这个属性也定义成静态的
这个属性变量应该在什么地方用呢？肯定是第一次创建类实例的地方，也就是在前面那个返回对象实例的静态方法里面使用。
由于要在一个静态方法里面使用，所以这个属性被迫成为一个类变量，要强制加上static，也就是说，这里并没有使用static的特性。示例代码如下：
```java
private static Singleton instance = null;
```
### （6）实现控制实例的创建
现在应该到getInstance方法里面实现控制实例创建了，控制的方式很简单，只要先判断一下，是否已经创建过实例了。如何判断？那就看存放实例的属性是否有值，如果有值，说明已经创建过了，如果没有值，那就是应该创建一个，示例代码如下：
```java
public static Singleton getInstance(){
    //先判断instance是否有值
    if(instance == null){
        //如果没有值，说明还没有创建过实例，那就创建一个
        //并把这个实例设置给instance
        instance = new Singleton ();
    }
    //如果有值，或者是创建了值，那就直接使用
    return instance;
}
```



<!-- slide: 70 -->



### （7）完整的实现
至此，成功解决了：在运行期间，控制某个类只被创建一个实例的要求。完整的代码如下，为了大家好理解，用注释标示了代码的先后顺序，示例代码如下：
```java
public class Singleton {
    //4：定义一个变量来存储创建好的类实例
    //5：因为这个变量要在静态方法中使用，所以需要加上static修饰
    private static Singleton instance = null;
```




```java
    //1：私有化构造方法，好在内部控制创建实例的数目
    private Singleton(){
    }
    //2：定义一个方法来为客户端提供类实例
    //3：这个方法需要定义成类方法，也就是要加static
    public static Singleton getInstance(){
        //6：判断存储实例的变量是否有值
        if(instance == null){
            //6.1：如果没有，就创建一个类实例，并把值赋值给存储类实例的变量
            instance = new Singleton();
        }
        //6.2：如果有值，那就直接使用
        return instance;
    }
}
```



<!-- slide: 71 -->



这种方案跟第一种方案相比，前面的私有化构造方法，提供静态的getInstance方法来返回实例等步骤都一样。差别在如何实现getInstance方法，在这个地方，单例模式还想到了另外一种方法来实现getInstance方法。
不就是要控制只创建一个实例吗？那么有没有什么现成的解决办法呢？很快，单例模式回忆起了Java中static的特性：
- static变量在类装载的时候进行初始化
- 多个实例的static变量会共享同一块内存区域。
这就意味着，在Java中，static变量只会被初始化一次，就是在类装载的时候，而且多个实例都会共享这个内存空间，这不就是单例模式要实现的功能吗？真是得来全不费功夫啊。根据这些知识，写出了第二种解决方案的代码，示例代码如下：
```java
public class Singleton {
    //4：定义一个静态变量来存储创建好的类实例
    //直接在这里创建类实例，只会创建一次
    private static Singleton instance = new Singleton();
    //1：私有化构造方法，好在内部控制创建实例的数目
    private Singleton(){
    }
```



<!-- slide: 72 -->



```java
    //2：定义一个方法来为客户端提供类实例
    //3：这个方法需要定义成类方法，也就是要加static
    //这个方法里面就不需要控制代码了
    public static Singleton getInstance(){
        //5：直接使用已经创建好的实例
        return instance;
    }
}
```



<!-- slide: 73 -->



## 3：单例模式的调用顺序示意图
由于单例模式有两种实现方式，那么它的调用顺序也分成两种。先看懒汉式的调用顺序，如图2所示：
Client→Singleton：1：调用getInstance方法。
Singleton 内部：if(判断是否已有实例)。先判断存储实例的变量是否有值，如果没有，就创建一个类实例，并把值赋值给存储类实例的变量；如果有值，那就直接使用。
Singleton→Client：返回Singleton实例。
Client→Singleton：2：调用其他方法。
图2 懒汉式调用顺序示意图。



<!-- slide: 74 -->



Client→Singleton：1：调用getInstance方法。不用判断，直接返回已经创建好的实例。
Singleton→Client：返回Singleton实例。
Client→Singleton：2：调用其他方法。
图3 饿汉式调用顺序示意图。



<!-- slide: 75 -->

- 桥接模式（Bridge）
- 将抽象部分与它的实现部分分离，使它们都可以独立地变化。
- 例：


## 发送提示消息
考虑这样一个实际的业务功能：发送提示消息。
从业务上看，消息又分成普通消息、加急消息和特急消息多种，不同的消息类型，业务功能处理是不一样的，比如加急消息是在消息上添加加急，而特急消息除了添加特急外，还会做一条催促的记录，多久不完成会继续催促。从发送消息的手段上看，又有系统内短消息、手机短消息、邮件等等。
现在要实现这样的发送提示消息的功能，该如何实现呢？



<!-- slide: 76 -->

- 不用模式的解决方案


### 1：实现简化版本
先考虑实现一个简单点的版本，比如：消息先只是实现发送普通消息，发送的方式呢，先实现系统内短消息和邮件。其它的功能，等这个版本完成过后，再继续添加，这样先把问题简单化，实现起来会容易一点。
（1）由于发送普通消息会有两种不同的实现方式，为了让外部能统一操作，因此，把消息设计成接口，然后由两个不同的实现类，分别实现系统内短消息方式和邮件发送消息的方式。此时系统结构如图1所示：


图1 简化版本的系统结构示意图：接口 Message（+send:void）；CommonMessageSMS（+send:void）和 CommonMessageEmail（+send:void）均实现 Message。

<!-- slide: 77 -->



（2）消息的统一接口，示例代码如下：
```java
/**
 * 消息的统一接口
 */
public interface Message {
    /**
     * 发送消息
     * @param message 要发送的消息内容
     * @param toUser 消息发送的目的人员
     */
    public void send(String message,String toUser);
}
```



<!-- slide: 78 -->



```java
/**
 * 以站内短消息的方式发送普通消息
 */
public class CommonMessageSMS implements Message{
    public void send(String message, String toUser) {
        System.out.println("使用站内短消息的方式，发送消息'"
+message+"'给"+toUser);
    }
}
```




```java
/**
 * 以Email的方式发送普通消息
 */
public class CommonMessageEmail implements Message{
    public void send(String message, String toUser) {
        System.out.println("使用Email的方式，发送消息'"
+message+"'给"+toUser);
    }
}
```



<!-- slide: 79 -->



### 2：实现发送加急消息
添加发送加急消息的功能，也有两种发送的方式，同样是站内短消息和Email的方式。

加急消息的实现跟普通消息不同，加急消息会自动在消息上添加加急，然后再发送消息；另外加急消息会提供监控的方法，让客户端可以随时通过这个方法来了解对于加急消息处理的进度，比如：相应的人员是否接收到这个信息，相应的工作是否已经开展等等。因此加急消息需要扩展出一个新的接口，除了基本的发送消息的功能，还需要添加监控的功能，这个时候，系统的结构如图2所示：



<!-- slide: 80 -->



图2：
- 《interface》Message：+send:void；CommonMessageSMS 和 CommonMessageEmail 均实现 Message，均有 +send:void。
- 《interface》UrgencyMessage 继承 Message，新增 +watch:Object；UrgencyMessageSMS、UrgencyMessageEmail 均实现 UrgencyMessage，均有 +send:void、+watch:Object。



<!-- slide: 81 -->



（1）先看看扩展出来的加急消息的接口，示例代码如下：
```java
/**
 * 加急消息的抽象接口
 */
public interface UrgencyMessage extends Message{
    /**
     * 监控某消息的处理过程
     * @param messageId 被监控的消息的编号
     * @return 包含监控到的数据对象，这里示意一下，所以用了Object
     */
    public Object watch(String messageId);
}
```



<!-- slide: 82 -->



（2）相应的实现方式还是发送站内短消息和Email两种，同样需要两个实现类来分别实现这两种方式，先看站内短消息的方式，示例代码如下：
```java
public class UrgencyMessageSMS implements UrgencyMessage{
    public void send(String message, String toUser) {
        message = "加急："+message;
        System.out.println("使用站内短消息的方式，发送消息'"
+message+"'给"+toUser);
    }
```




```java
    public Object watch(String messageId) {
        //获取相应的数据，组织成监控的数据对象，然后返回
        return null;
    }
}
```



<!-- slide: 83 -->



再看看Email的方式，示例代码如下：
```java
public class UrgencyMessageEmail implements UrgencyMessage{
    public void send(String message, String toUser) {
        message = "加急："+message;
        System.out.println("使用Email的方式，发送消息'"
+message+"'给"+toUser);
    }
    public Object watch(String messageId) {
        //获取相应的数据，组织成监控的数据对象，然后返回
        return null;
    }
}
```



<!-- slide: 84 -->



### 1：继续添加特急消息的处理
特急消息不需要查看处理进程，只要没有完成，就直接催促，也就是说，对于特急消息，在普通消息的处理基础上，需要添加催促的功能。而特急消息、还有催促的发送方式，相应的实现方式还是发送站内短消息和Email两种，此时系统的结构如图3所示：




图3：
- Message 接口（+send:void）；CommonMessageSMS、CommonMessageEmail 实现 Message（+send:void）。
- UrgencyMessage 接口继承 Message（+watch:Object）；UrgencyMessageSMS、UrgencyMessageEmail 实现 UrgencyMessage（各有 +send:void、+watch:Object）。
- SpecialUrgencyMessage 接口继承 Message（+hurry:void）；SpecialUrgencyMessageSMS、SpecialUrgencyMessageEmail 实现 SpecialUrgencyMessage（各有 +hurry:void、+send:void）。



<!-- slide: 85 -->



### 2：继续添加发送手机消息的处理方式
添加发送手机消息的处理方式。
仔细观察现在的实现，如果要添加一种新的发送消息的方式，是需要在每一种抽象的具体实现里面，都要添加发送手机消息的处理的。也就是说：发送普通消息、加急消息和特急消息的处理，都可以通过手机来发送。这就意味着，需要添加三个实现。此时系统结构如图4所示：




图4：
- Message 接口（+send:void）；CommonMessageSMS、CommonMessageEmail、CommonMessageMobile 均实现 Message（各 +send:void）。
- UrgencyMessage 接口继承 Message（+watch:Object）；UrgencyMessageSMS、UrgencyMessageEmail、UrgencyMessageMobile 均实现 UrgencyMessage（各 +send:void、+watch:Object）。
- SpecialUrgencyMessage 接口继承 Message（+hurry:void）；SpecialUrgencyMessageSMS、SpecialUrgencyMessageEmail、SpecialUrgencyMessageMobile 均实现 SpecialUrgencyMessage（各 +hurry:void、+send:void）。



<!-- slide: 86 -->



### 3：小结一下出现的问题
采用通过继承来扩展的实现方式，有个明显的缺点：扩展消息的种类不太容易，不同种类的消息具有不同的业务，也就是有不同的实现，在这种情况下，每个种类的消息，需要实现所有不同的消息发送方式。
更可怕的是，如果要新加入一种消息的发送方式，那么会要求所有的消息种类，都要加入这种新的发送方式的实现。
要是考虑业务功能上再扩展一下呢？比如：要求实现群发消息，也就是一次可以发送多条消息，这就意味着很多地方都得修改。
那么究竟该如何实现才能既实现功能，又能灵活的扩展呢？



<!-- slide: 87 -->



### （1）桥接模式定义
**将抽象部分与它的实现部分分离，使它们都可以独立地变化。**

### （2）应用桥接模式来解决的思路
仔细分析上面的示例，根据示例的功能要求，示例的变化具有两个纬度，一个纬度是抽象的消息这边，包括普通消息、加急消息和特急消息，这几个抽象的消息本身就具有一定的关系，加急消息和特急消息会扩展普通消息；另一个纬度在具体的消息发送方式上，包括站内短消息、Email和手机短信息，这几个方式是平等的，可被切换的方式。这两个纬度一共可以组合出9种不同的可能性来，它们的关系如下图5所示：

图5：横轴消息类型：普通消息、加急消息、加急消息（图中第三项同样标作加急消息；正文为特急消息）；纵轴发送消息的方式：站内短消息、手机短消息、Email。3×3种组合。



<!-- slide: 88 -->



## 模式结构和说明
桥接模式的结构如图6所示：
- Abstraction：#impl:Implementor；《create》+Abstraction；+operation:void。通过空心菱形聚合关联指向 Implementor。
- 《interface》Implementor：+operationImpl:void。
- RefinedAbstraction 继承 Abstraction；《create》+RefinedAbstraction；+otherOperation:void。
- ConcreteImplementorB、ConcreteImplementorA 均实现 Implementor，各 +operationImpl:void。
图6 桥接模式的结构示意图




**Abstraction：**
抽象部分的接口。通常在这个对象里面，要维护一个实现部分的对象引用，在抽象对象里面的方法，需要调用实现部分的对象来完成。这个对象里面的方法，通常都是跟具体的业务相关的方法。

**RefinedAbstraction：**
扩展抽象部分的接口，通常在这些对象里面，定义跟实际业务相关的方法，这些方法的实现通常会使用Abstraction中定义的方法，也可能需要调用实现部分的对象来完成。

**Implementor：**
定义实现部分的接口，这个接口不用和Abstraction里面的方法一致，通常是由Implementor接口提供基本的操作，而Abstraction里面定义的是基于这些基本操作的业务方法，也就是说Abstraction定义了基于这些基本操作的较高层次的操作。

**ConcreteImplementor：**
真正实现Implementor接口的对象。



<!-- slide: 89 -->



（1）先看看Implementor接口的定义，示例代码如下：
```java
/**
 * 定义实现部分的接口，可以与抽象部分接口的方法不一样
 */
public interface Implementor {
    /**
     * 示例方法，实现抽象部分需要的某些具体功能
     */
    public void operationImpl();
}
```



<!-- slide: 90 -->



（2）再看看Abstraction接口的定义，注意一点，虽然说是接口定义，但其实是实现成为抽象类。示例代码如下：
```java
/**
 * 定义抽象部分的接口
 */
public abstract class Abstraction {
    /**
     * 持有一个实现部分的对象
     */
    protected Implementor impl;
    /**
     * 构造方法，传入实现部分的对象
     * @param impl 实现部分的对象
     */
    public Abstraction(Implementor impl){
        this.impl = impl;
    }
    * 示例操作，实现一定的功能，可能需要转调实现部分的具体实现方法
    */
    public void operation() {
        impl.operationImpl();
    }
}
```
（原截图在最后一段注释前未显示起始注释符。）



<!-- slide: 91 -->



```java
/**
 * 真正的具体实现对象
 */
public class ConcreteImplementorA implements Implementor {
    public void operationImpl() {
        //真正的实现
    }
}
```
另外一个实现，示例代码如下：
```java
/**
 * 真正的具体实现对象
 */
public class ConcreteImplementorB implements Implementor {
    public void operationImpl() {
        //真正的实现
    }
}
```



<!-- slide: 92 -->



（4）最后来看看扩展Abstraction接口的对象实现，示例代码如下：
```java
/**
 * 扩充由Abstraction定义的接口功能
 */
public class RefinedAbstraction extends Abstraction {
    public RefinedAbstraction(Implementor impl) {
        super(impl);
    }
    /**
     * 示例操作，实现一定的功能
     */
    public void otherOperation(){
        //实现一定的功能，可能会使用具体实现部分的实现方法，
        //但是本方法更大的可能是使用Abstraction中定义的方法，
        //通过组合使用Abstraction中定义的方法来完成更多的功能
```




```java
    }
}
```



<!-- slide: 93 -->

- 使用桥接模式重写示例
- 1：从简单功能开始
- 从相对简单的功能开始，先实现普通消息和加急消息的功能，发送方式先实现站内短消息和Email这两种。
- 使用桥接模式来实现这些功能的程序结构如图7所示
消息发送的桥接结构（UML）：抽象类 `AbstractMessage` 持有 `#impl:MessageImplementor`（聚合，指向实现接口），构造方法 `+AbstractMessage`，操作 `+sendMessage:void`。`CommonMessage`、`UrgencyMessage` 继承 `AbstractMessage`，均有相应构造方法和 `+sendMessage:void`；UrgencyMessage 另有 `+watch:Object`。接口 `«interface» MessageImplementor` 声明 `+send:void`；`MessageSMS`、`MessageEmail` 实现该接口，各有 `+send:void`。

<!-- slide: 94 -->



（1）先看看实现部分定义的接口，示例代码如下：
```java
/**
 * 实现发送消息的统一接口
 */
public interface MessageImplementor {
    /**
     * 发送消息
     * @param message 要发送的消息内容
     * @param toUser 消息发送的目的人员
     */
    public void send(String message,String toUser);
}
```



<!-- slide: 95 -->



```java
public abstract class AbstractMessage {
    /**
     * 持有一个实现部分的对象
     */
    protected MessageImplementor impl;
    /**
     * 构造方法，传入实现部分的对象
     * @param impl 实现部分的对象
     */
    public AbstractMessage(MessageImplementor impl){
        this.impl = impl;
    }
    /**
     * 发送消息，转调实现部分的方法
     * @param message 要发送的消息内容
     * @param toUser 消息发送的目的人员
     */
```
（续页）




```java
    public void sendMessage(String message,String toUser){
        this.impl.send(message, toUser);
    }
}
```



<!-- slide: 96 -->



（3）看看如何具体的实现发送消息，先看站内短消息的实现吧，示例代码如下：
```java
 * 以站内短消息的方式发送消息
 */
public class MessageSMS implements MessageImplementor{
    public void send(String message, String toUser) {
        System.out.println("使用站内短消息的方式，发送消息'"
            +message+"'给"+toUser);
    }
}
```




再看看Email方式的实现，示例代码如下：
```java
/**
 * 以Email的方式发送消息
 */
public class MessageEmail implements MessageImplementor{
    public void send(String message, String toUser) {
        System.out.println("使用Email的方式，发送消息'"
            +message+"'给"+toUser);
    }
}
```



<!-- slide: 97 -->



（4）接下来该看看如何扩展抽象的消息接口了，先看普通消息的实现，示例代码如下：
```java
public class CommonMessage extends AbstractMessage{
    public CommonMessage(MessageImplementor impl) {
        super(impl);
    }
    public void sendMessage(String message, String toUser) {
        //对于普通消息，什么都不干，直接调父类的方法，把消息发送出去就可以了
        super.sendMessage(message, toUser);
    }
}
```



<!-- slide: 98 -->



再看看加急消息的实现，示例代码如下：
```java
public class UrgencyMessage extends AbstractMessage{
    public UrgencyMessage(MessageImplementor impl) {
        super(impl);
    }
    public void sendMessage(String message, String toUser) {
        message = "加急："+message;
        super.sendMessage(message, toUser);
    }
    /**
```
（续页）




```java
    /**
     * 扩展自己的新功能：监控某消息的处理过程
     * @param messageId 被监控的消息的编号
     * @return 包含监控到的数据对象，这里示意一下，所以用了Object
     */
    public Object watch(String messageId) {
        //获取相应的数据，组织成监控的数据对象，然后返回
        return null;
    }
}
```



<!-- slide: 99 -->



（2）再看看使用手机短消息的方式发送消息的实现，示例代码如下：
```java
/**
 * 以手机短消息的方式发送消息
 */
public class MessageMobile implements MessageImplementor{
    public void send(String message, String toUser) {
        System.out.println("使用手机短消息的方式，发送消息'"
            +message+"'给"+toUser);
    }
}
```



<!-- slide: 100 -->



```java
public class Client {
    public static void main(String[] args) {
        //创建具体的实现对象
        MessageImplementor impl = new MessageSMS();
        //创建一个普通消息对象
        AbstractMessage m = new CommonMessage(impl);
        m.sendMessage("请喝一杯茶", "小李");
        //创建一个紧急消息对象
        m = new UrgencyMessage(impl);
        m.sendMessage("请喝一杯茶", "小李");
        //创建一个特急消息对象
        m = new SpecialUrgencyMessage(impl);
        m.sendMessage("请喝一杯茶", "小李");

        //把实现方式切换成手机短消息，然后再实现一遍
        impl = new MessageMobile();
        m = new CommonMessage(impl);
        m.sendMessage("请喝一杯茶", "小李");
        m = new UrgencyMessage(impl);
```
（图片底部截断）




```java
        m = new SpecialUrgencyMessage(impl);
        m.sendMessage("请喝一杯茶", "小李");
    }
}
```



<!-- slide: 101 -->



（1）什么是桥接
所谓桥接，通俗点说就是在不同的东西之间搭一个桥，让他们能够连接起来，可以相互通讯和使用。那么在桥接模式中到底是给什么东西来搭桥呢？就是为被分离了的抽象部分和实现部分来搭桥，比如前面示例中抽象的消息和具体消息发送之间搭个桥。
但是这里要注意一个问题：在桥接模式中的桥接是单向的，也就是只能是抽象部分的对象去使用具体实现部分的对象，而不能反过来，也就是个单向桥。




（2）为何需要桥接
为了达到让抽象部分和实现部分都可以独立变化的目的，在桥接模式中，是把抽象部分和实现部分分离开来的，虽然从程序结构上是分开了，但是在抽象部分实现的时候，还是需要使用具体的实现的，这可怎么办呢？抽象部分如何才能调用到具体实现部分的功能呢？很简单，搭个桥就可以了，搭个桥，让抽象部分通过这个桥就可以调用到实现部分的功能了，因此需要桥接。
（3）如何桥接
这个理解上也很简单，只要让抽象部分拥有实现部分的接口对象，这就桥接上了，在抽象部分就可以通过这个接口来调用具体实现部分的功能。也就是说，桥接在程序上就体现成了在抽象部分拥有实现部分的接口对象，维护桥接就是维护这个关系。



<!-- slide: 102 -->



（4）独立变化
桥接模式的意图：使得抽象和实现可以独立变化，都可以分别扩充。也就是说抽象部分和实现部分是一种非常松散的关系，从某个角度来讲，抽象部分和实现部分是可以完全分开的，独立的，抽象部分不过是一个使用实现部分对外接口的程序罢了。
那抽象和实现为何还要组合在一起呢？原因是在抽象部分和实现部分还是存在内部联系的，抽象部分的实现通常是需要调用实现部分的功能来实现的。




（8）桥接模式的调用顺序示意图
桥接模式的调用顺序如图8所示：生命线 Client、扩展抽象对象、抽象部分的接口、具体的实现。
1. Client→具体的实现：创建一个实现部分的具体实现对象。
2. Client→扩展抽象对象：创建一个抽象部分的对象，传入实现部分的具体实现对象。
3. Client→扩展抽象对象：调用实现某功能的方法。
3.1 扩展抽象对象→抽象部分的接口：调用父类相应的方法。
3.1.1 抽象部分的接口→具体的实现：转调到真正的实现上去。
图8 桥接模式的调用顺序示意图。



<!-- slide: 103 -->

- 命令模式
- 如何开机:


- 当我们按下启动按钮，电源开始向主板和其它设备供电
- 主板的系统BIOS（基本输入输出系统）开始加电后自检
- 主板的BIOS会依次去寻找显卡等其它设备的BIOS，并让它们自检或者初始化
- 开始检测CPU、内存、硬盘、光驱、串口、并口、软驱、即插即用设备等等
- BIOS更新ESCD（扩展系统配置数据），ESCD是BIOS和操作系统交换硬件配置数据的一种手段
- 等前面的事情都完成后，BIOS才按照用户的配置进行系统引导，进入操作系统里面，等到操作系统装载并初始化完毕，就出现我们熟悉的系统登录界面了。


- 客户端只是发出命令或者请求，不关心请求的真正接收者是谁，也不关心具体如何实现，而且同一个请求的动作可以有不同的请求内容，当然具体的处理功能也不一样，该怎么实现？

<!-- slide: 104 -->



（1）命令模式定义
将一个请求封装为一个对象，从而使你可用不同的请求对客户进行参数化；对请求排队或记录请求日志，以及支持可撤销的操作。
（2）应用命令模式来解决的思路
首先来看看实际电脑的解决方案。先画个图来描述一下，看看实际的电脑是如何处理上面描述的这个问题的，如图1所示：
图1 电脑操作示意图：用户操作机箱上的操作按钮，按钮和主板的连接线插接到主板上。右侧列出微星主板、技嘉主板两种选择；示例连接线指向技嘉主板。




当客户按下按钮的时候，按钮本身并不知道如何处理，于是通过连接线来请求主板，让主板去完成真正启动机器的功能。
这里为了描述它们之间的关系，把主板画到了机箱的外面。如果连接线连接到不同的主板，那么真正执行按钮请求的主板也就不同了，而客户是不知道这些变化的。
通过引入按钮和连接线，来让发出命令的客户和命令的真正实现者——主板完全解耦，客户操作的始终是按钮，按钮后面的事情客户就统统不管了。



<!-- slide: 105 -->



在命令模式中，会定义一个命令的接口，用来约束所有的命令对象，然后提供具体的命令实现，每个命令实现对象是对客户端某个请求的封装，对应于机箱上的按钮，一个机箱上可以有很多按钮，也就相当于会有多个具体的命令实现对象。
在命令模式中，命令对象并不知道如何处理命令，会有相应的接收者对象来真正执行命令。就像电脑的例子，机箱上的按钮并不知道如何处理功能，而是把这个请求转发给主板，由主板来执行真正的功能，这个主板就相当于命令模式的接收者。
在命令模式中，命令对象和接收者对象的关系，并不是与生俱来的，需要有一个装配的过程，命令模式中的Client对象就来实现这样的功能。这就相当于在电脑的例子中，有了机箱上的按钮，也有了主板，还需要有一个连接线把这个按钮连接到主板上才行。
命令模式还会提供一个Invoker对象来持有命令对象，就像电脑的例子，机箱上会有多个按钮，这个机箱就相当于命令模式的Invoker对象。这样一来，命令模式的客户端就可以通过Invoker来触发并要求执行相应的命令了，这也相当于真正的客户是按下机箱上的按钮来操作电脑一样。



<!-- slide: 106 -->



图2 命令模式结构图：Client 依赖 Receiver 和 ConcreteCommand；Invoker 聚合 `<<interface>> Command`，成员 `-command:Command=null`，操作 `+runCommand():void`；Command 声明 `+execute():void`；ConcreteCommand 实现 Command，含 `-receiver:Receiver=null`、`-state:String`、构造 `+ConcreteCommand(receiver:Receiver)`、`+execute():void`，关联Receiver；Receiver 操作 `+action():void`。
Command：定义命令的接口，声明执行的方法。
ConcreteCommand：命令接口实现对象，是“虚”的实现；通常会持有接收者，并调用接收者的功能来完成命令要执行的操作。
Receiver：接收者，真正执行命令的对象。任何类都可能成为一个接收者，只要它能够实现命令要求实现的相应功能。
Invoker：要求命令对象执行请求，通常会持有命令对象，可以持有很多的命令对象。这个是客户端真正触发命令并要求命令执行相应操作的地方，也就是说相当于使用命令对象的入口。


Client：创建具体的命令对象，并且设置命令对象的接收者。注意这个不是我们常规意义上的客户端，而是在组装命令对象和接收者，或许，把这个Client称为装配者会更好理解，因为真正使用命令的客户端是从Invoker来触发执行。

<!-- slide: 107 -->



# 命令模式示例代码
（1）先来看看命令接口的定义，示例代码如下：
Java代码
```java
/**
 * 命令接口，声明执行的操作
 */
public interface Command {
    /**
     * 执行命令对应的操作
     */
    public void execute();
}
```




（2）再来看看具体的命令实现对象，示例代码如下：
Java代码
```java
/**
 * 具体的命令实现对象
 */
public class ConcreteCommand implements Command {
    /**
     * 持有相应的接收者对象
     */
    private Receiver receiver = null;
    /**
     * 示意，命令对象可以有自己的状态
     */
    private String state;
    /**
     * 构造方法，传入相应的接收者对象
     * @param receiver 相应的接收者对象
     */
    public ConcreteCommand(Receiver receiver){
        this.receiver = receiver;
    }
    public void execute() {
        //通常会转调接收者对象的相应方法，让接收者来真正执行功能
        receiver.action();
    }
}
```




（3）再来看看接收者对象的实现示意，示例代码如下：
Java代码
~~~java
/**
 * 接收者对象
 */
public class Receiver {
    /**
     * 示意方法，真正执行命令相应的操作
     */
    public void action(){
        //真正执行命令操作的功能代码
    }
}
~~~



<!-- slide: 108 -->



（4）接下来看看 Invoker 对象，示例代码如下：
Java代码
~~~java
/**
 * 调用者
 */
public class Invoker {
    /**
     * 持有命令对象
     */
    private Command command = null;
    /**
     * 设置调用者持有的命令对象
     * @param command 命令对象
     */
    public void setCommand(Command command) {
        this.command = command;
    }
    /**
     * 示意方法，要求命令执行请求
     */
    public void runCommand() {
        //调用命令对象的执行方法
        command.execute();
    }
}
~~~




（5）再来看看 Client 的实现，注意这个不是我们通常意义上的测试客户端，主要功能是要创建命令对象并设定它的接收者，示例代码如下：
Java代码
~~~java
public class Client {
    /**
     * 示意，负责创建命令对象，并设定它的接收者
     */
    public void assemble(){
        //创建接收者
        Receiver receiver = new Receiver();
        //创建命令对象，设定它的接收者
        Command command = new ConcreteCommand(receiver);
        //创建Invoker，把命令对象设置进去
        Invoker invoker = new Invoker();
        invoker.setCommand(command);
    }
}
~~~



<!-- slide: 109 -->

- 使用命令模式来实现示例


- 机箱上的按钮就相当于是命令对象
- 机箱相当于是 Invoker
- 主板相当于接收者对象
- 命令对象持有一个接收者对象，就相当于是给机箱的按钮连上了一根连接线
- 当机箱上的按钮被按下的时候，机箱就把这个命令通过连接线发送出去。

主板类才是真正实现开机功能的地方，是真正执行命令的地方，也就是“接收者”。命令的实现对象，其实是个“虚”的实现，就如同那根连接线，它哪知道如何实现啊，还不就是把命令传递给连接线连到的主板。




使用命令模式来实现示例的结构如图3所示：
|类型|字段|方法|
|---|---|---|
|Client||+main(args:String[]):void（静态）|
|Box|−openCommand:Command|+openButtonPressed():void|
|«interface» Command||+execute():void|
|«interface» MainBoardApi||+open():void|
|OpenCommand|−mainBoard:MainBoardApi=null|«create» +OpenCommand(mainBoard:MainBoardApi); +execute():void|
|GigaMainBoard||+open():void|
|MsiMainBoard||+open():void|

Box 聚合 Command；OpenCommand 实现 Command，关联 MainBoardApi；GigaMainBoard 和 MsiMainBoard 实现 MainBoardApi；Client 通过虚线依赖 MainBoardApi 和 OpenCommand。
图3 使用命令模式来实现示例的结构示意图。



<!-- slide: 110 -->



（1）定义主板
根据前面的描述，我们会发现，真正执行客户命令或请求的是主板，也只有主板才知道如何去实现客户的命令，因此先来抽象主板，把它用对象描述出来。
先来定义主板的接口，最起码主板会有一个能开机的方法，示例代码如下：
Java代码
~~~java
/**
 * 主板的接口
 */
public interface MainBoardApi {
    /**
     * 主板具有能开机的功能
     */
    public void open();
}
~~~




定义了接口，那就接着定义实现类吧，定义两个主板的实现类，一个是技嘉主板，一个是微星主板，现在的实现是一样的，但是不同的主板对同一个命令的操作可以是不同的，这点大家要注意。由于两个实现基本一样，就示例一个，示例代码如下：
Java代码
~~~java
/**
 * 技嘉主板类，开机命令的真正实现者，在Command模式中充当Receiver
 */
public class GigaMainBoard implements MainBoardApi{
    /**
     * 真正的开机命令的实现
     */
    public void open(){
        System.out.println("技嘉主板现在正在开机，请等候");
        System.out.println("接通电源......");
        System.out.println("设备检查......");
        System.out.println("装载系统......");
        System.out.println("机器正常运转起来......");
        System.out.println("机器已经正常打开，请操作");
    }
}
~~~



<!-- slide: 111 -->



（2）定义命令接口和命令的实现
对于客户来说，开机就是按下按钮，别的什么都不想做。把用户的这个动作抽象一下，就相当于客户发出了一个命令或者请求，其它的客户就不关心了。为描述客户的命令，现定义出一个命令的接口，里面只有一个方法，那就是执行，示例代码如下：
Java代码
~~~java
/**
 * 命令接口，声明执行的操作
 */
public interface Command {
    /**
     * 执行命令对应的操作
     */
    public void execute();
}
~~~



<!-- slide: 112 -->



有了命令的接口，再来定义一个具体的实现，其实就是模拟现实中机箱上按钮的功能，因为我们按下的是按钮，但是按钮本身是不知道如何启动电脑的，它需要把这个命令转给主板，让主板去真正执行开机功能。示例代码如下：
Java代码（第1–21行，后续括号见下一图）
~~~java
/**
 * 开机命令的实现，实现Command接口，
 * 持有开机命令的真正实现，通过调用接收者的方法来实现命令
 */
public class OpenCommand implements Command{
    /**
     * 持有真正实现命令的接收者——主板对象
     */
    private MainBoardApi mainBoard = null;
    /**
     * 构造方法，传入主板对象
     * @param mainBoard 主板对象
     */
    public OpenCommand(MainBoardApi mainBoard) {
        this.mainBoard = mainBoard;
    }
    public void execute() {
        //对于命令对象，根本不知道如何开机，会转调主板对象
        //让主板去完成开机的功能
        this.mainBoard.open();
~~~




Java代码续（第22–23行）：
~~~java
    }
}
~~~




由于客户不想直接和主板打交道，而且客户根本不知道具体的主板是什么，客户只是希望按下启动按钮，电脑就正常启动了，就这么简单。就算换了主板，客户还是一样的按下启动按钮就可以了。
换句话说就是：客户想要和主板完全解耦，怎么办呢？
这就需要在客户和主板之间建立一个中间对象了，客户发出的命令传递给这个中间对象，然后由这个中间对象去找真正的执行者——主板，来完成工作。
很显然，这个中间对象就是上面的命令实现对象，请注意：这个实现其实是个虚的实现，真正的实现是主板完成的，在这个虚的实现里面，是通过转调主板的功能来实现的，主板对象实例，是从外面传进来的。



<!-- slide: 113 -->



（3）提供机箱
客户需要操作按钮，按钮是放置在机箱之上的，所以需要把机箱也定义出来，示例代码如下：
Java代码（第1–22行）
~~~java
/**
 * 机箱对象，本身有按钮，持有按钮对应的命令对象
 */
public class Box {
    /**
     * 开机命令对象
     */
    private Command openCommand;
    /**
     * 设置开机命令对象
     * @param command 开机命令对象
     */
    public void setOpenCommand(Command command){
        this.openCommand = command;
    }
    /**
     * 提供给客户使用，接收并响应用户请求，相当于按钮被按下触发的方法
     */
    public void openButtonPressed(){
        //按下按钮，执行命令
        openCommand.execute();
    }
~~~




Java代码续（原图重复第22行）：
~~~java
    }
}
~~~



<!-- slide: 114 -->



（4）客户使用按钮
抽象好了机箱和主板，命令对象也准备好了，客户想要使用按钮来完成开机的功能，在使用之前，客户的第一件事情就应该是把按钮和主板组装起来，形成一个完整的机器。
在实际生活中，是由装机工程师来完成这部分工作，这里为了测试简单，直接写在客户端开头了。机器组装好过后，客户应该把与主板连接好的按钮对象放置到机箱上，等待客户随时操作。把这个过程也用代码描述出来，示例代码如下
Java代码
~~~java
public class Client {
    public static void main(String[] args) {
        //1：把命令和真正的实现组合起来，相当于在组装机器，
        //把机箱上按钮的连接线插接到主板上。
        MainBoardApi mainBoard = new GigaMainBoard();
        OpenCommand openCommand = new OpenCommand(mainBoard);
        //2：为机箱上的按钮设置对应的命令，让按钮知道该干什么
        Box box = new Box();
        box.setOpenCommand(openCommand);

        //3：然后模拟按下机箱上的按钮
        box.openButtonPressed();
    }
}
~~~



<!-- slide: 115 -->



1. 技嘉主板现在正在开机，请等候
2. 接通电源......
3. 设备检查......
4. 装载系统......
5. 机器正常运转起来......
6. 机器已经正常打开，请操作

你可以给命令对象组装不同的主板实现类，然后再次测试，看看效果。
事实上，你会发现，如果对象结构已经组装好了过后，对于真正的客户端，也就是真实的用户而言，任务就是面对机箱，按下机箱上的按钮，就可以执行开机的命令了，实际生活中也是这样的。

（5）小结
如同前面的示例，把客户的开机请求封装成为一个 OpenCommand 对象，客户的开机操作就变成了执行 OpenCommand 对象的方法了？如果还有其它的命令对象，比如让机器重启的 ResetCommand 对象；那么客户按下按钮的动作，就可以用这不同的命令对象去匹配，也就是对客户进行参数化。
客户按下一个按钮，到底是开机还是重启，那要看参数化配置的是哪一个具体的按钮对象，如果参数化的是开机的命令对象，那就执行开机的功能，如果参数化的是重启的命令对象，那就执行重启的功能。虽然按下的是同一个按钮，但是请求是不同的，对应执行的功能也就不同了。



<!-- slide: 116 -->



（1）命令模式的关键
命令模式的关键之处就是把请求封装成为对象，也就是命令对象，并定义了统一的执行操作的接口，这个命令对象可以被存储、转发、记录、处理、撤销等，整个命令模式都是围绕这个对象在进行。
（2）命令模式的组装和调用
在命令模式中经常会有一个命令的组装者，用它来维护命令的“虚”实现和真实实现之间的关系。如果是超级智能的命令，也就是说命令对象自己完全实现好了，不需要接收者，那就是命令模式的退化，不需要接收者，自然也不需要组装者了。
而真正的用户就是具体化请求的内容，然后提交请求并进行触发就好了。真正的用户会通过 invoker 来触发命令。
在实际开发过程中，Client 和 Invoker 可以融合在一起，由客户在使用命令模式的时候，先进行命令对象和接收者的组装，组装完成后，就可以调用命令执行请求。
（3）命令模式的接收者
接收者可以是任意的类，对它没有什么特殊要求，这个对象知道如何真正执行命令的操作，执行时是从 command 的实现类里面转调过来。
一个接收者对象可以处理多个命令，接收者和命令之间没有约定的对应关系。接收者提供的方法个数、名称、功能和命令中的可以不一样，只要能够通过调用接收者的方法来实现命令对应的功能就可以了。
（4）智能命令
在标准的命令模式里面，命令的实现类是没有真正实现命令要求的功能的，真正执行命令的功能的是接收者。
如果命令的实现对象比较智能，它自己就能真实地实现命令要求的功能，而不再需要调用接收者，那么这种情况就称为智能命令。
也可以有半智能的命令，命令对象知道部分实现，其它的还是需要调用接收者来完成，也就是说命令的功能由命令对象和接收者共同来完成。




（5）发起请求的对象和真正实现的对象是解耦的
请求究竟由谁处理，如何处理，发起请求的对象是不知道的，也就是发起请求的对象和真正实现的对象是解耦的。发起请求的对象只管发出命令，其它的就不管了。
（6）命令模式的调用顺序示意图
使用命令模式的过程分成两个阶段，一个阶段是组装命令对象和接收者对象的过程，另外一个阶段是触发调用 Invoker，来让命令真正执行的过程。



<!-- slide: 117 -->



图4 命令模式组装过程的调用顺序示意图
参与对象：组装者 Client、接收者对象、命令对象、Invoker。
1. Client→接收者对象：创建接收者对象。
2. Client→命令对象：创建命令对象，设置命令对象和接收者对象的关系。
3. Client→Invoker：创建Invoker对象。
4. Client→Invoker：把命令对象设置到Invoker中，让Invoker持有命令对象。

接下来再看看真正执行命令时的调用顺序示意图，如图5所示：
发出命令请求的Client→Invoker对象：1. 调用Invoker的方法，触发要求执行命令。
Invoker对象→命令对象：1.1. 要求持有的命令对象执行功能。
命令对象→接收者：1.1.1. 要求持有的接收者真正实现功能。
图5 命令模式执行过程的调用顺序示意图。



<!-- slide: 118 -->

- 装饰模式


复杂的奖金计算
考虑这样一个实际应用：就是如何实现灵活的奖金计算。
奖金计算是相对复杂的功能，尤其是对于业务部门的奖金计算方式，是非常复杂的，除了业务功能复杂外，另外一个麻烦之处是计算方式还经常需要变动，因为业务部门经常通过调整奖金的计算方式来激励士气。
先从业务上看看现有的奖金计算方式的复杂性：
- 首先是奖金分类：对于个人，大致有个人当月业务奖金、个人累计奖金、个人业务增长奖金、及时回款奖金、限时成交加码奖金等等；
- 对于业务主管或者是业务经理，除了个人奖金外，还有：团队累计奖金、团队业务增长奖金、团队盈利奖金等等。
- 其次是计算奖金的金额，又有这么几个基数：销售额、销售毛利、实际回款、业务成本、奖金基数等等；
- 另外一个就是计算的公式，针对不同的人、不同的奖金类别、不同的计算奖金的金额，计算的公式是不同的，就算是同一个公式，里面计算的比例参数也有可能是不同的。




简化后的奖金计算体系
简化一下，演示用的奖金计算体系如下：
- 每个人当月业务奖金 = 当月销售额 × 3%
- 每个人累计奖金 = 总的回款额 × 0.1%
- 团队奖金 = 团队总销售额 × 1%



<!-- slide: 119 -->

- 不用模式的解决方案


一个人的奖金分成很多个部分，要实现奖金计算，主要就是要按照各个奖金计算的规则，把这个人可以获取的每部分奖金计算出来，然后计算一个总和，这就是这个人可以得到的奖金。
（1）为了演示，先准备点测试数据，在内存中模拟数据库，示例代码如下：
Java代码
~~~java
/**
 * 在内存中模拟数据库，准备点测试数据，好计算奖金
 */
public class TempDB {
    private TempDB(){
    }
    /**
     * 记录每个人的月度销售额，只用了人员，月份没有用
     */
    public static Map<String,Double> mapMonthSaleMoney =
    new HashMap<String,Double>();
    static{
        //填充测试数据
        mapMonthSaleMoney.put("张三",10000.0);
        mapMonthSaleMoney.put("李四",20000.0);
        mapMonthSaleMoney.put("王五",30000.0);
    }
}
~~~



<!-- slide: 120 -->

- （2）按照奖金计算的规则，实现奖金计算，示例代码如下：


Java代码（第1–26行）
~~~java
/**
 * 计算奖金的对象
 */
public class Prize {
    /**
     * 计算某人在某段时间内的奖金，有些参数在演示中并不会使用，
     * 但是在实际业务实现上是会用的，为了表示这是个具体的业务方法，
     * 因此这些参数被保留了
     * @param user 被计算奖金的人员
     * @param begin 计算奖金的开始时间
     * @param end 计算奖金的结束时间
     * @return 某人在某段时间内的奖金
     */
    public double calcPrize(String user,Date begin,Date end){
        double prize = 0.0;
        //计算当月业务奖金，所有人都会计算
        prize = this.monthPrize(user, begin, end);
        //计算累计奖金
        prize += this.sumPrize(user, begin, end);

        //需要判断该人员是普通人员还是业务经理，团队奖金只有业务经理才有
        if(this.isManager(user)){
            prize += this.groupPrize(user, begin, end);
        }
        return prize;
    }
~~~



<!-- slide: 121 -->



Java代码（第28–47行）
~~~java
    /**
     * 计算某人的当月业务奖金，参数重复，就不再注释了
     */
    private double monthPrize(String user, Date begin, Date end) {
        //计算当月业务奖金，按照人员去获取当月的业务额，然后再乘以3%
        double prize = TempDB.mapMonthSaleMoney.get(user) * 0.03;
        System.out.println(user+"当月业务奖金"+prize);
        return prize;
    }

    /**
     * 计算某人的累计奖金，参数重复，就不再注释了
     */
    public double sumPrize(String user, Date begin, Date end) {
        //计算累计奖金，其实应该按照人员去获取累计的业务额，然后再乘以0.1%
        //简单演示一下，假定大家的累计业务额都是1000000元
        double prize = 1000000 * 0.001;
        System.out.println(user+"累计奖金"+prize);
        return prize;
    }
~~~



<!-- slide: 122 -->



Java代码（第50–76行，开头注释为原始截段）
~~~java
     * 判断人员是普通人员还是业务经理
     * @param user 被判断的人员
     * @return true表示是业务经理,false表示是普通人员
     */
    private boolean isManager(String user){
        //应该从数据库中获取人员对应的职务
        //为了演示，简单点判断，只有王五是经理
        if("王五".equals(user)){
            return true;
        }
        return false;
    }
    /**
     * 计算当月团队业务奖，参数重复，就不再注释了
     */
    public double groupPrize(String user, Date begin, Date end) {
        //计算当月团队业务奖金，先计算出团队总的业务额，然后再乘以1%，
        //假设都是一个团队的
        double group = 0.0;
        for(double d : TempDB.mapMonthSaleMoney.values()){
            group += d;
        }
        double prize = group * 0.01;
        System.out.println(user+"当月团队业务奖金"+prize);
        return prize;
    }
}
~~~



<!-- slide: 123 -->



（3）写个客户端来测试一下，看看是否能正确地计算奖金，示例代码如下：

Java代码
```java
public class Client {
    public static void main(String[] args) {
        //先创建计算奖金的对象
        Prize p = new Prize();

        //日期对象都没有用上，所以传null就可以了
        double zs = p.calcPrize("张三",null,null);
        System.out.println("==========张三应得奖金："+zs);
        double ls = p.calcPrize("李四",null,null);
        System.out.println("==========李四应得奖金："+ls);
        double ww = p.calcPrize("王五",null,null);
        System.out.println("==========王经理应得奖金："+ww);
    }
}
```




测试运行的结果如下：

Java代码

```
张三当月业务奖金300.0
张三累计奖金1000.0
==========张三应得奖金：1300.0
李四当月业务奖金600.0
李四累计奖金1000.0
==========李四应得奖金：1600.0
王五当月业务奖金900.0
王五累计奖金1000.0
王五当月团队业务奖金600.0
==========王经理应得奖金：2500.0
```



<!-- slide: 124 -->

- 有何问题


举个简单的例子来说，现在根据业务需要，需要增加一个“环比增长奖金”，就是本月的销售额比上个月有增加，而且要达到一定的比例，当然增长比例越高，奖金比例越大。那么软件就必须要重新实现这个功能，并正确的添加到系统中去。过了两个月，业务奖励的策略发生了变化，不再需要这个奖金了，或者是另外换了一个新的奖金方式了，那么软件就需要把这个功能从软件中去掉，然后再实现新的功能。

很明显，一种方案是通过继承来扩展功能；另外一种方案就是到计算奖金的对象里面，添加或者删除新的功能，并在计算奖金的时候，调用新的功能或是不调用某些去掉的功能，这种方案会严重违反开-闭原则。

还有一个问题，就是在运行期间，不同人员参与的奖金计算方式也是不同的，举例来说：如果是业务经理，除了参与个人计算部分外，还要参加团队奖金的计算，这就意味着需要在运行期间动态来组合需要计算的部分，也就又会有一堆的if-else。

总结一下，奖金计算面临如下问题：
- （1）计算逻辑复杂
- （2）要有足够灵活性，可以方便的增加或者减少功能
- （3）要能动态的组合计算方式，不同的人参与的计算不同


- 如何才能够透明的给一个对象增加功能，并实现功能的动态组合呢？

<!-- slide: 125 -->



**（1）装饰模式定义**

动态地给一个对象添加一些额外的职责。就增加功能来说，装饰模式比生成子类更为灵活。

**（2）应用装饰模式来解决的思路**

虽然经过简化，业务简单了很多，但是需要解决的问题不会少，还是要解决：要透明的给一个对象增加功能，并实现功能的动态组合。

所谓透明的给一个对象增加功能，换句话说就是要给一个对象增加功能，但是不能让这个对象知道，也就是不能去改动这个对象。而实现了能够给一个对象透明的增加功能，自然就能够实现功能的动态组合，比如原来的对象有A功能，现在透明的给它增加了一个B功能，是不是就相当于动态组合了A和B功能呢。

要想实现透明的给一个对象增加功能，也就是要扩展对象的功能了，使用继承啊，有人马上提出了一个方案，但很快就被否决了，那要减少或者修改功能呢？事实上继承是非常不灵活的复用方式。那就用“对象组合”嘛，又有人提出新的方案来了，这个方案得到了大家的赞同。

在装饰模式的实现中，为了能够和原来使用被装饰对象的代码实现无缝结合，是通过定义一个抽象类，让这个类实现与被装饰对象相同的接口，然后在具体实现类里面，转调被装饰的对象，在转调的前后添加新的功能，这就实现了给被装饰对象增加功能，这个思路跟“对象组合”非常类似。如果对“对象组合”不熟悉，请参见3.1的第2小节。

在转调的时候，如果觉得被装饰的对象的功能不再需要了，还可以直接替换掉，也就是不再转调，而是在装饰对象里面完全全新的实现。



<!-- slide: 126 -->



装饰模式的结构如图1所示：

- Component: +operation():void
- ConcreteComponent: +operation():void
- Decorator: #component:Component; «create» +Decorator(component:Component); +operation():void
- ConcreteDecoratorA: «create» +ConcreteDecoratorA(component:Component); +operation():void; −addedState:String
- ConcreteDecoratorB: «create» +ConcreteDecoratorB(component:Component); −addedBehavior():void; +operation():void
- ConcreteComponent、Decorator 继承 Component；Decorator 聚合 Component（空心菱形在 Decorator）；ConcreteDecoratorA、ConcreteDecoratorB 继承 Decorator。

图1 装饰模式结构图




**Component：**
组件对象的接口，可以给这些对象动态的添加职责。

**ConcreteComponent：**
具体的组件对象，实现组件对象接口，通常就是被装饰器装饰的原始对象，也就是可以给这个对象添加职责。

**Decorator：**
所有装饰器的抽象父类，需要定义一个与组件接口一致的接口，并持有一个Component对象，其实就是持有一个被装饰的对象。
注意这个被装饰的对象不一定是最原始的那个对象了，也可能是被其它装饰器装饰过后的对象，反正都是实现的同一个接口，也就是同一类型。

**ConcreteDecorator：**
实际的装饰器对象，实现具体要向被装饰对象添加的功能。



<!-- slide: 127 -->



# 装饰模式示例代码

（1）先来看看组件对象的接口定义，示例代码如下：

Java代码

```java
/**
 * 组件对象的接口，可以给这些对象动态的添加职责
 */
public abstract class Component {
    /**
     * 示例方法
     */
    public abstract void operation();
}
```




（2）定义了接口，那就看看具体组件实现对象示意吧，示例代码如下：

Java代码

```java
/**
 * 具体实现组件对象接口的对象
 */
public class ConcreteComponent extends Component {
    public void operation() {
        //相应的功能处理
    }
}
```



<!-- slide: 128 -->



（3）接下来看看抽象的装饰器对象，示例代码如下：

Java代码

```java
/**
 * 装饰器接口，维持一个指向组件对象的接口对象，并定义一个与组件接口一致的接口
 */
public abstract class Decorator extends Component {
    /**
     * 持有组件对象
     */
    protected Component component;
    /**
     * 构造方法，传入组件对象
     * @param component 组件对象
     */
    public Decorator(Component component) {
        this.component = component;
    }
    public void operation() {
        //转发请求给组件对象，可以在转发前后执行一些附加动作
        component.operation();
    }
}
```



<!-- slide: 129 -->



（4）该来看看具体的装饰器实现对象了，这里有两个示意对象，一个示意了添加状态，一个示意了添加职责。先看添加了状态的示意对象吧，示例代码如下：

Java代码

```java
/**
 * 装饰器的具体实现对象，向组件对象添加职责
 */
public class ConcreteDecoratorA extends Decorator {
    public ConcreteDecoratorA(Component component) {
        super(component);
    }
    /**
     * 添加的状态
     */
    private String addedState;
    public String getAddedState() {
        return addedState;
    }
    public void setAddedState(String addedState) {
        this.addedState = addedState;
    }
    public void operation() {
        //调用父类的方法，可以在调用前后执行一些附加动作
        //在这里进行处理的时候，可以使用添加的状态
        super.operation();
    }
}
```



<!-- slide: 130 -->



接下来看看添加职责的示意对象，示例代码如下：

Java代码

```java
/**
 * 装饰器的具体实现对象，向组件对象添加职责
 */
public class ConcreteDecoratorB extends Decorator {
    public ConcreteDecoratorB(Component component) {
        super(component);
    }
    /**
     * 需要添加的职责
     */
    private void addedBehavior() {
        //需要添加的职责实现
    }
    public void operation() {
        //调用父类的方法，可以在调用前后执行一些附加动作
        super.operation();
        addedBehavior();
    }
}
```



<!-- slide: 131 -->



# 使用装饰模式重写示例

看完了装饰模式的基本知识，该来考虑如何使用装饰模式重写前面的示例了。要使用装饰模式来重写前面的示例，大致会有如下改变：
- 首先需要定义一个组件对象的接口，在这个接口里面定义计算奖金的业务方法，因为外部就是使用这个接口来操作装饰模式构成的对象结构中的对象
- 需要添加一个基本的实现组件接口的对象，可以让它返回奖金为0就可以了
- 把各个计算奖金的规则当作装饰器对象，需要为它们定义一个统一的抽象的装饰器对象，好约束各个具体的装饰器的接口
- 把各个计算奖金的规则实现成为具体的装饰器对象

先看看现在示例的整体结构，好整体理解和把握示例，如图2所示：



<!-- slide: 132 -->



- Component: +calcPrize(user:String, begin:Date, end:Date):double
- ConcreteComponent: +calcPrize(user:String, begin:Date, end:Date):double
- Decorator: #c:Component; «create» +Decorator(c:Component); +calcPrize(user:String, begin:Date, end:Date):double
- GroupPrizeDecorator: «create» +GroupPrizeDecorator(c:Component); +calcPrize(user:String, begin:Date, end:Date):double
- SumPrizeDecorator: «create» +SumPrizeDecorator(c:Component); +calcPrize(user:String, begin:Date, end:Date):double
- MonthPrizeDecorator: «create» +MonthPrizeDecorator(c:Component); +calcPrize(user:String, begin:Date, end:Date):double
- ConcreteComponent、Decorator 继承 Component；Decorator 聚合 Component；GroupPrizeDecorator、SumPrizeDecorator、MonthPrizeDecorator 继承 Decorator。

图2 使用装饰模式重写示例的程序结构示意图



<!-- slide: 133 -->



**（1）计算奖金的组件接口和基本的实现对象**

在计算奖金的组件接口中，需要定义原本的业务方法，也就是实现奖金计算的方法，示例代码如下：

Java代码

```java
/**
 * 计算奖金的组件接口
 */
public abstract class Component {
    /**
     * 计算某人在某段时间内的奖金，有些参数在演示中并不会使用，
     * 但是在实际业务实现上是会用的，为了表示这是个具体的业务方法，
     * 因此这些参数被保留了
     * @param user 被计算奖金的人员
     * @param begin 计算奖金的开始时间
     * @param end 计算奖金的结束时间
     * @return 某人在某段时间内的奖金
     */
    public abstract double calcPrize(String user
        ,Date begin,Date end);
}
```



<!-- slide: 134 -->



为这个业务接口提供一个基本的实现，示例代码如下：

Java代码

```java
/**
 * 基本的实现计算奖金的类，也是被装饰器装饰的对象
 */
public class ConcreteComponent extends Component{
    public double calcPrize(String user, Date begin, Date end) {
        //只是一个默认的实现，默认没有奖金
        return 0;
    }
}
```




**（2）定义抽象的装饰器**

在进一步定义装饰器之前，先定义出各个装饰器公共的父类，在这里定义所有装饰器对象需要实现的方法。这个父类应该实现组件的接口，这样才能保证被装饰后的对象仍然可以继续被装饰。示例代码如下：

Java代码

```java
/**
 * 装饰器的接口，需要跟被装饰的对象实现同样的接口
 */
public abstract class Decorator extends Component{
    /**
     * 持有被装饰的组件对象
     */
    protected Component c;
    /**
     * 通过构造方法传入被装饰的对象
     * @param c被装饰的对象
     */
    public Decorator(Component c){
        this.c = c;
    }
    public double calcPrize(String user, Date begin, Date end) {
        //转调组件对象的方法
        return c.calcPrize(user, begin, end);
    }
}
```



<!-- slide: 135 -->



**（3）定义一系列的装饰器对象**

用一个具体的装饰器对象，来实现一条计算奖金的规则，现在有三条计算奖金的规则，那就对应有三个装饰器对象来实现，依次来看看它们的实现。

这些装饰器涉及到的TempDB跟以前一样，这里就不去赘述了。

首先来看实现计算当月业务奖金的装饰器，示例代码如下：

Java代码

```java
/**
 * 装饰器对象，计算当月业务奖金
 */
public class MonthPrizeDecorator extends Decorator{
    public MonthPrizeDecorator(Component c){
        super(c);
    }
    public double calcPrize(String user, Date begin, Date end) {
        //1:先获取前面运算出来的奖金
        double money = super.calcPrize(user, begin, end);
        //2:然后计算当月业务奖金，按人员和时间去获取当月业务额，然后再乘以3%
        double prize = TempDB.mapMonthSaleMoney.get(user) * 0.03;
        System.out.println(user+"当月业务奖金"+prize);
        return money + prize;
    }
}
```



<!-- slide: 136 -->



接下来看实现计算累计奖金的装饰器，示例代码如下：

Java代码

```java
/**
 * 装饰器对象，计算累计奖金
 */
public class SumPrizeDecorator extends Decorator{
    public SumPrizeDecorator(Component c){
        super(c);
    }
    public double calcPrize(String user, Date begin, Date end) {
        //1:先获取前面运算出来的奖金
        double money = super.calcPrize(user, begin, end);
        //2:然后计算累计奖金，其实应按人员去获取累计的业务额，然后再乘以0.1%
        //简单演示一下，假定大家的累计业务额都是1000000元
        double prize = 1000000 * 0.001;
        System.out.println(user+"累计奖金"+prize);
        return money + prize;
    }
}
```



<!-- slide: 137 -->



接下来看实现计算当月团队业务奖金的装饰器，示例代码如下：

Java代码

```java
/**
 * 装饰器对象，计算当月团队业务奖金
 */
public class GroupPrizeDecorator extends Decorator{
    public GroupPrizeDecorator(Component c){
        super(c);
    }
    public double calcPrize(String user, Date begin, Date end) {
        //1:先获取前面运算出来的奖金
        double money = super.calcPrize(user, begin, end);
        //2:然后计算当月团队业务奖金，先计算出团队总的业务额，然后再乘以1%
        //假设都是一个团队的
        double group = 0.0;
        for(double d : TempDB.mapMonthSaleMoney.values()){
            group += d;
        }
        double prize = group * 0.01;
        System.out.println(user+"当月团队业务奖金"+prize);
        return money + prize;
    }
}
```



<!-- slide: 138 -->

- （4）使用装饰器的客户端


```java
 * 使用装饰模式的客户端
 */
public class Client {
    public static void main(String[] args) {
        //先创建计算基本奖金的类，这也是被装饰的对象
        Component c1 = new ConcreteComponent();

        //然后对计算的基本奖金进行装饰，这里要组合各个装饰
        //说明，各个装饰者之间最好是不要有先后顺序的限制，
        //也就是先装饰谁和后装饰谁都应该是一样的

        //先组合普通业务人员的奖金计算
        Decorator d1 = new MonthPrizeDecorator(c1);
        Decorator d2 = new SumPrizeDecorator(d1);

        //注意：这里只需使用最后组合好的对象调用业务方法即可，会依次调用回去
        //日期对象都没有用上，所以传null就可以了
        double zs = d2.calcPrize("张三",null,null);
        System.out.println("==========张三应得奖金："+zs);
        double ls = d2.calcPrize("李四",null,null);
        System.out.println("==========李四应得奖金："+ls);

        //如果是业务经理，还需要一个计算团队的奖金计算
        Decorator d3 = new GroupPrizeDecorator(d2);
        double ww = d3.calcPrize("王五",null,null);
        System.out.println("==========王经理应得奖金："+ww);
    }
}
```




Java代码

```
张三当月业务奖金300.0
张三累计奖金1000.0
==========张三应得奖金：1300.0
李四当月业务奖金600.0
李四累计奖金1000.0
==========李四应得奖金：1600.0
王五当月业务奖金900.0
王五累计奖金1000.0
王五当月团队业务奖金600.0
==========王经理应得奖金：2500.0
```



<!-- slide: 139 -->



当测试运行的时候会按照装饰器的组合顺序，依次调用相应的装饰器来执行业务功能，是一个递归的调用方法，以业务经理“王五”的奖金计算做例子，画个图来说明奖金的计算过程吧，看看是如何调用的，如图3所示：

客户端 → 计算团队奖金的装饰器 → （装饰）计算累计奖金的装饰器 → （装饰）计算当月业务奖金装饰器 → （装饰）默认的计算奖金对象，被装饰的对象。

- 默认的计算奖金对象：返回0
- 计算当月业务奖金装饰器：返回加上当月奖金后的值：900+0
- 计算累计奖金的装饰器：返回加上累计奖金后的值：1000+900
- 计算团队奖金的装饰器：返回加上团队奖金后的值：600+1900
- 返回客户端。

图3 装饰模式示例的组合和调用过程示意图

这个图很好的揭示了装饰模式的组合和调用过程，请仔细体会一下。



<!-- slide: 140 -->



# 认识装饰模式

**（1）模式功能**

装饰模式能够实现动态的为对象添加功能，是从一个对象外部来给对象增加功能，相当于是改变了对象的外观。当装饰过后，从外部使用系统的角度看，就不再是使用原始的那个对象了，而是使用被一系列的装饰器装饰过后的对象。

这样就能够灵活的改变一个对象的功能，只要动态组合的装饰器发生了改变，那么最终所得到的对象的功能也就发生了改变。

变相的还得到了另外一个好处，那就是装饰器功能的复用，可以给一个对象多次增加同一个装饰器，也可以用同一个装饰器装饰不同的对象。

**（2）对象组合**

前面已经讲到了，一个类的功能的扩展方式，可以是继承，也可以是功能更强大、更灵活的对象组合的方式。

其实，现在在面向对象设计中，有一条很基本的规则就是“尽量使用对象组合，而不是对象继承”来扩展和复用功能。装饰模式的思考起点就是这个规则



<!-- slide: 141 -->



**什么是对象组合**

直接举例来说吧，假若有一个对象A，实现了一个a1的方法，而C1对象想要来扩展A的功能，给它增加一个c11的方法，那么一个方案是继承，A对象示例代码如下：

Java代码

```java
public class A {
    public void a1(){
        System.out.println("now in A.a1");
    }
}
```

```java
public class A {
    public void a1(){
        System.out.println("now in A.a1");
    }
}
```




C1对象示例代码如下：

Java代码
```java
public class C1 extends A{
    public void c11(){
        System.out.println("now in C1.c11");
    }
}
```
（原图随后重复同一代码）
```java
public class C1 extends A{
    public void c11(){
        System.out.println("now in C1.c11");
    }
}
```



<!-- slide: 142 -->



另外一个方案就是使用对象组合，怎么组合呢？就是在C1对象里面不再继承A对象了，而是去组合使用A对象的实例，通过转调A对象的功能来实现A对象已有的功能，写个新的对象C2来示范，示例代码如下：

Java代码
```java
public class C2 {
    /**
     * 创建A对象的实例
     */
    private A a = new A();

    public void a1(){
        //转调A对象的功能
        a.a1();
    }
    public void c11(){
        System.out.println("now in C2.c11");
    }
}
```




```java
public class C2 {
    /**
     * 创建A对象的实例
     */
    private A a = new A();

    public void a1(){
        //转调A对象的功能
        a.a1();
    }
    public void c11(){
        System.out.println("now in C2.c11");
    }
}
```



<!-- slide: 143 -->



- 首先可以有选择的复用功能，不是所有A的功能都会被复用，在C2中少调用几个A定义的功能就可以了；
- 其次在转调前后，可以实现一些功能处理，而且对于A对象是透明的，也就是A对象并不知道在a1方法处理的时候被追加了功能；
- 还有一个额外的好处，就是可以组合拥有多个对象的功能，假如还有一个对象B，而C2也想拥有B对象的功能，那很简单，再增加一个方法，然后转调B对象就好了，B对象示例如下：

Java代码
```java
public class B {
    public void b1(){
        System.out.println("now in B.b1");
    }
}
```
（原图随后重复同一代码）
```java
public class B {
    public void b1(){
        System.out.println("now in B.b1");
    }
}
```



<!-- slide: 144 -->



同时拥有A对象功能，B对象的功能，还有自己实现的功能的C3对象示例代码如下：

Java代码
```java
public class C3 {
    private A a = new A();
    private B b = new B();

    public void a1(){
        //转调A对象的功能
        a.a1();
    }
    public void b1(){
        //转调B对象的功能
        b.b1();
    }
    public void c11(){
        System.out.println("now in C3.c11");
    }
}
```



<!-- slide: 145 -->



```java
public class C3 {
    private A a = new A();
    private B b = new B();

    public void a1(){
        //转调A对象的功能
        a.a1();
    }
    public void b1(){
        //转调B对象的功能
        b.b1();
    }
    public void c11(){
        System.out.println("now in C3.c11");
    }
}
```




就是关于对象组合中，何时创建被组合对象的实例：
- 一种方案是在属性上直接定义并创建需要组合的对象实例
- 另外一种方案是在属性上定义一个变量，来表示持有被组合对象的实例，具体实例从外部传入，也可以通过IoC/DI容器来注入



<!-- slide: 146 -->



Java代码
```java
public class C4 {
    //示例直接在属性上创建需要组合的对象
    private A a = new A();

    //示例通过外部传入需要组合的对象
    private B b = null;
    public void setB(B b){
        this.b = b;
    }
    public void a1(){
        //转调A对象的功能
        a.a1();
    }
    public void b1(){
        //转调B对象的功能
        b.b1();
    }
    public void c11(){
        System.out.println("now in C4.c11");
    }
}
```



<!-- slide: 147 -->



## （3）装饰器
装饰器实现了对被装饰对象的某些装饰功能，可以在装饰器里面调用被装饰对象的功能，获取相应的值，这其实是一种递归调用。
在装饰器里不仅仅是可以给被装饰对象增加功能，还可以根据需要选择是否调用被装饰对象的功能，如果不调用被装饰对象的功能，那就变成完全重新实现了，相当于动态修改了被装饰对象的功能。
另外一点，各个装饰器之间最好是完全独立的功能，不要有依赖，这样在进行装饰组合的时候，才没有先后顺序的限制，也就是先装饰谁和后装饰谁都应该是一样的，否则会大大降低装饰器组合的灵活性。

### （4）装饰器和组件类的关系
装饰器是用来装饰组件的，装饰器一定要实现和组件类一致的接口，保证它们是同一个类型，并具有同一个外观，这样组合完成的装饰才能够递归的调用下去。
组件类是不知道装饰器的存在的，装饰器给组件添加功能是一种透明的包装，组件类毫不知情。需要改变的是外部使用组件类的地方，现在需要使用包装后的类，接口是一样的，但是具体的实现类发生了改变。



<!-- slide: 148 -->

- 第7章 基于体系结构的软件开发
- 本章作业与思考题
- 1、请把基于体系结构的软件开发模型与其他软件开发模型进行比较。
- 2、请把基于体系结构的软件设计方法与其他软件设计方法进行比较。
- 3、如何才能提高软件系统的可演化性。
