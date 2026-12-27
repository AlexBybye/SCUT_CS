---
source_id: web-frontend-fundamentals-017
course_id: web_frontend_fundamentals
title: "Lecture 7 Basic JavaScript"
original_file: "学科资料/web开发前端技术基础/ppt/Lecture 7 Basic JavaScript 2.ppt"
document_role: note
year: 
locator_type: slide
---

# Lecture 7 Basic JavaScript

<!-- slide: 1 -->

## Lecture 7基础JavaScript 2

<!-- slide: 2 -->

## JavaScript 对象

- JavaScript 中的所有事物都是对象：字符串、数字、数组、日期，等等。
- 在 JavaScript 中，对象是拥有属性和方法的数据。

<!-- slide: 3 -->

## JavaScript 对象

- 属性和方法
- 属性是与对象相关的值。
- 方法是能够在对象上执行的动作。
- 举例：汽车就是现实生活中的对象。
- 汽车的属性：
- 汽车的方法：
- car.name=Fiat
- car.model=500
- car.weight=850kg
- car.color=white
- car.start()
- car.drive()
- car.brake()

<!-- slide: 4 -->

## 创建 JavaScript 对象

- JavaScript 中的几乎所有事务都是对象：字符串、数字、数组、日期、函数，等等。
- 你也可以创建自己的对象。
- 本例创建名为 "person" 的对象，并为其添加了四个属性：
- person=new Object();
- person.firstname="Bill";
- person.lastname="Gates";
- person.age=56;
- person.eyecolor="blue";

<!-- slide: 5 -->

## 创建 JavaScript 对象

## JavaScript 对象定义


在 JavaScript 中，对象是王。如果您理解了对象，就理解了 JavaScript。

在 JavaScript 中，几乎“所有事物”都是对象。

- 布尔是对象（如果用 **new** 关键词定义）
- 数字是对象（如果用 **new** 关键词定义）
- 字符串是对象（如果用 **new** 关键词定义）
- 日期永远都是对象
- 算术永远都是对象
- 正则表达式永远都是对象
- 数组永远都是对象
- 函数永远都是对象
- 对象永远都是对象

所有 JavaScript 值，除了原始值，都是对象。




| 值 | 类型 | 注释 |
|---|---|---|
| "Hello" | string | "Hello" 始终是 "Hello" |
| 3.14 | number | 3.14 始终是 3.14 |
| true | boolean | true 始终是 true |
| false | boolean | false 始终是 false |
| null | null | (object) null 始终是 null |
| undefined | undefined | undefined 始终是 undefined |




## JavaScript 原始值

**原始值**指的是没有属性或方法的值。

**原始数据类型**指的是拥有原始值的数据。

JavaScript 定义了 5 种原始数据类型：

- string
- number
- boolean
- null
- undefined

原始值是一成不变的（它们是硬编码的，因此不能改变）。

假设 x = 3.14，您能够改变 x 的值。但是您无法改变 3.14 的值。



<!-- slide: 6 -->

## 创建 JavaScript 对象



## 使用对象字面量

这是创建对象最简答的方法。

使用对象文字，您可以在一条语句中定义和创建对象。

对象文字指的是花括号 `{}` 中的名称:值对（比如 age:62）。

下面的例子创建带有四个属性的新的 JavaScript 对象：




```javascript
var person = {firstName:"Bill", lastName:"Gates", age:62, eyeColor:"blue"};
```




空格和折行不重要。对象定义可横跨多行：

**实例**

```javascript
var person = {
    firstName:"Bill",
    lastName:"Gates",
    age:62,
    eyeColor:"blue"
};
```




## 使用 JavaScript 关键词 new

下面的例子也创建了带有四个属性的新的 JavaScript 对象：

**实例**

```javascript
var person = new Object();
person.firstName = "Bill";
person.lastName = "Gates";
person.age = 50;
person.eyeColor = "blue";
```




## JavaScript 对象是易变的

对象是易变的：它们通过引用来寻址，而非值。

如果 person 是一个对象，下面的语句不会创建 person 的副本：

```javascript
var x = person;  // 这不会创建 person 的副本。
```

对象 x **并非** person 的副本。它**就是** person。x 和 person 是同一个对象。

对 x 的任何改变都将改变 person，因为 x 和 person 是相同的对象。




```javascript
var person = {firstName:"Bill", lastName:"Gates", age:62, eyeColor:"blue"}

var x = person;
x.age = 10;          // 这将同时改变 both x.age 和 person.age
```



<!-- slide: 7 -->

## 创建 JavaScript 对象



## JavaScript 方法

JavaScript 方法是能够在对象上执行的动作。

JavaScript 方法是包含**函数定义**的属性。

| 属性 | 值 |
|---|---|
| firstName | Bill |
| lastName | Gates |
| age | 62 |
| eyeColor | blue |
| fullName | `function() {return this.firstName + " " + this.lastName;}` |

方法是存储为对象属性的函数。




## this 关键词

在 JavaScript 中，被称为 `this` 的事物，指的是拥有该 JavaScript 代码的对象。

`this` 的值，在函数中使用时，是“拥有”该函数的对象。

请注意 `this` 并非变量。它是关键词。您无法改变 `this` 的值。




```javascript
var person = {
  firstName: "Bill",
  lastName : "Gates",
  id       : 648,
  fullName : function() {
    return this.firstName + " " + this.lastName;
  }
};
```


JavaScript 对象方法

<!-- slide: 8 -->

## 创建 JavaScript 对象



访问对象方法

请使用如下语法创建对象方法：




```javascript
methodName : function() { 代码行 }
```


请通过如下语法来访问对象方法：
`objectName.methodName()`


您通常会把 fullName() 描述为 person 对象的方法，把 fullName 描述为属性。

fullName 属性在被通过 () 调用后会以函数形式执行。

此例访问 person 对象的 fullName() 方法：


`name = person.fullName();`


使用内建方法

此例使用 String 对象的 `toUpperCase()` 方法，把文本转换为大写：




```javascript
var message = "Hello world!";
var x = message.toUpperCase();
```




添加新的方法

向对象添加方法是在构造器函数内部完成的：




```javascript
function person(firstName, lastName, age, eyeColor) {
    this.firstName = firstName;
    this.lastName = lastName;
    this.age = age;
    this.eyeColor = eyeColor;
    this.changeName = function (name) {
        this.lastName = name;
    };
}
```


changeName() 函数 name 的值赋给了 person 的 lastName 属性。

<!-- slide: 9 -->

JavaScript 显示对象


如何显示 JavaScript 对象？

显示 JavaScript 对象将输出 `[object Object]`。




```javascript
const person = {
  name: "Bill",
  age: 19,
  city: "Seattle"
};

document.getElementById("demo").innerHTML = person;
```




显示 JavaScript 对象的一些常见解决方案是：
- 按名称显示对象属性
- 循环显示对象属性
- 使用 Object.values() 显示对象
- 使用 JSON.stringify() 显示对象




显示对象属性

对象的属性可显示为字符串：




```javascript
const person = {
  name: "Bill",
  age: 19,
  city: "Seattle"
};

document.getElementById("demo").innerHTML =
person.name + "," + person.age + "," + person.city;
```




在循环中显示对象

可以在循环中收集对象的属性：




```javascript
const person = {
  name: "Bill",
  age: 19,
  city: "Seattle"
};

let txt = "";
for (let x in person) {
txt += person[x] + " ";
};

document.getElementById("demo").innerHTML = txt;
```




您必须在循环中使用 `person[x]`。

`person.x` 将不起作用（因为 x 是一个变量）。



<!-- slide: 10 -->

## 调用带参数的函数

- 在调用函数时，您可以向其传递值，这些值被称为参数。
- 这些参数可以在函数中使用。
- 可以发送任意多的参数，由逗号 (,) 分隔：
- <button onclick="myFunction('Bill Gates','CEO')">点击这里</button>
- <script>
- function myFunction(name,job)
- {
- alert("Welcome " + name + ", the " + job);
- }
- </script>

<!-- slide: 11 -->

## 带有返回值的函数

- 希望函数将值返回调用它的地方。
- 通过使用 return 语句就可以实现。
- 在使用 return 语句时，函数会停止执行，并返回指定的值。
- 注意：整个 JavaScript 并不会停止执行，仅仅是函数。JavaScript 将继续执行代码，从调用函数的地方。
- function myFunction()
- {
- var x=5;
- return x;
- }

<!-- slide: 12 -->

- 实例:计算两个数字的乘积，并返回结果
- 在您仅仅希望退出函数时 ，也可使用 return 语句。
- function myFunction(a,b)
- {
- return a*b;
- }
- document.getElementById("demo").innerHTML=myFunction(4,3);
- function myFunction(a,b)
- {
- if (a>b)
- {
- return;
- }
- x=a+b
- }

<!-- slide: 13 -->

## 局部和全局

- 局部 JavaScript 变量：在 JavaScript 函数内部声明的变量（使用 var）是局部变量，所以只能在函数内部访问它。（该变量的作用域是局部的）。
- 全局 JavaScript 变量：在函数外声明的变量是全局变量，网页上的所有脚本和函数都能访问它。

<!-- slide: 14 -->

## JavaScript 运算符

- JavaScript 算术运算符：给定 y=5，下面的表格解释了这些算术运算符：


| 运算符 | 描述 | 例子 | 结果 |
|---|---|---|---|
| `+` | 加 | `x=y+2` | x=7 |
| `-` | 减 | `x=y-2` | x=3 |
| `*` | 乘 | `x=y*2` | x=10 |
| `/` | 除 | `x=y/2` | x=2.5 |
| `%` | 求余数（保留整数） | `x=y%2` | x=1 |
| `++` | 累加 | `x=++y` | x=6 |
| `--` | 递减 | `x=--y` | x=4 |



<!-- slide: 15 -->

## JavaScript 运算符

- JavaScript 赋值运算符：给定 x=10 和 y=5，下面的表格解释了赋值运算符：


| 运算符 | 例子 | 等价于 | 结果 |
|---|---|---|---|
| `=` | `x=y` | | x=5 |
| `+=` | `x+=y` | `x=x+y` | x=15 |
| `-=` | `x-=y` | `x=x-y` | x=5 |
| `*=` | `x*=y` | `x=x*y` | x=50 |
| `/=` | `x/=y` | `x=x/y` | x=2 |
| `%=` | `x%=y` | `x=x%y` | x=0 |



<!-- slide: 16 -->

## JavaScript 运算符

- 用于字符串的 + 运算符：+ 运算符用于把文本值或字符串变量加起来（连接起来）。
- 对字符串和数字进行加法运算：如果把数字与字符串相加，结果将成为字符串。
- x="5"+5;
- document.write(x);

<!-- slide: 17 -->

## JavaScript 比较和逻辑运算符

- 比较运算符：给定 x=5，下面的表格解释了比较运算符


|运算符|描述|例子|
|---|---|---|
|`==`|等于|`x==8` 为 false|
|`===`|全等（值和类型）|`x===5` 为 true；`x==="5"` 为 false|
|`!=`|不等于|`x!=8` 为 true|
|`>`|大于|`x>8` 为 false|
|`<`|小于|`x<8` 为 true|
|`>=`|大于或等于|`x>=8` 为 false|
|`<=`|小于或等于|`x<=8` 为 true|



<!-- slide: 18 -->

## JavaScript 比较和逻辑运算符

- 逻辑运算符用于测定变量或值之间的逻辑：给定 x=6 以及 y=3，下表解释了逻辑运算符
- 条件运算符


|运算符|描述|例子|
|---|---|---|
|`&&`|and|`(x < 10 && y > 1)` 为 true|
|`\|\|`|or|`(x==5 \|\| y==5)` 为 false|
|`!`|not|`!(x==y)` 为 true|


- greeting=(visitor=="PRES")?"Dear President ":"Dear ";

<!-- slide: 19 -->

## JavaScript If...Else 语句

- 在 JavaScript 中，我们可使用以下条件语句：
  - if 语句 - 只有当指定条件为 true 时，使用该语句来执行代码
  - if...else 语句 - 当条件为 true 时执行代码，当条件为 false 时执行其他代码
  - if...else if....else 语句 - 使用该语句来选择多个代码块之一来执行
  - switch 语句 - 使用该语句来选择多个代码块之一来执行
- if (time<10)  {
- x="Good morning";
- }
- else if (time<20)  {
- x="Good day";
- }
- else  {
- x="Good evening";
- }

<!-- slide: 20 -->

## JavaScript Switch 语句

- 请使用 switch 语句来选择要执行的多个代码块之一
- switch(n)
- {
- case 1:
- 执行代码块 1
- break;
- case 2:
- 执行代码块 2
- break;
- default:
- n 与 case 1 和 case 2 不同时执行的代码
- }

<!-- slide: 21 -->

## JavaScript For 循环

- 语法
- 例子
- for (语句 1; 语句 2; 语句 3)
- {
- 被执行的代码块
- }
- for (var i=0; i<5; i++)
- {
- x=x + "The number is " + i + "<br>";
- }

<!-- slide: 22 -->

## JavaScript For 循环

- JavaScript for/in 语句循环遍历对象的属性
- var person={fname:"John",lname:"Doe",age:25};
- for (x in person)
- {
- txt=txt + person[x];
- }

<!-- slide: 23 -->

## JavaScript While 循环

- 语法：
- 实例：
- while (条件)
- {
- 需要执行的代码
- }
- while (i<5)
- {
- x=x + "The number is " + i + "<br>";
- i++;
- }

<!-- slide: 24 -->

## JavaScript While 循环

- do/while 循环
- 实例：
- do
- {
- 需要执行的代码
- }
- while (条件);
- do
- {
- x=x + "The number is " + i + "<br>";
- i++;
- }
- while (i<5);

<!-- slide: 25 -->

## JavaScript Break 和 Continue 语句

- break 语句用于跳出循环。
- continue 用于跳过循环中的一个迭代。
- for (i=0;i<10;i++)
- {
- if (i==3)
- {
- break;
- }
- x=x + "The number is " + i + "<br>";
- }
- for (i=0;i<=10;i++)
- {
- if (i==3) continue;
- x=x + "The number is " + i + "<br>";
- }

<!-- slide: 26 -->

## JavaScript Break 和 Continue 语句

- JavaScript 标签语法
- 实例
- label:
- 语句
- cars=["BMW","Volvo","Saab","Ford"];
- list:
- {
- document.write(cars[0] + "<br>");
- document.write(cars[1] + "<br>");
- document.write(cars[2] + "<br>");
- break list;
- document.write(cars[3] + "<br>");
- document.write(cars[4] + "<br>");
- document.write(cars[5] + "<br>");
- }

<!-- slide: 27 -->

## JavaScript异常处理

- try 语句测试代码块的错误。
- catch 语句处理错误。
- throw 语句创建自定义错误。
- try - catch语法：
- try
- {
- //在这里运行代码
- }
- catch(err)
- {
- //在这里处理错误
- }

<!-- slide: 28 -->

## JavaScript异常处理

- try – catch 实例
- <script>
- var txt="";
- function message(){
- try  {
- adddlert("Welcome guest!");
- }
- catch(err)  {
- txt="There was an error on this page.\n\n";
- txt+="Error description: " + err.message + "\n\n";
- txt+="Click OK to continue.\n\n";
- alert(txt);
- }
- }
- </script>

<!-- slide: 29 -->

## JavaScript异常处理

- Throw 语句
- throw 语句允许我们创建自定义错误。
- 正确的技术术语是：创建或抛出异常（exception）。
- 如果把 throw 与 try 和 catch 一起使用，那么您能够控制程序流，并生成自定义的错误消息。
- 语法
- throw exception

<!-- slide: 30 -->

## JavaScript异常处理

- throw 实例
- function myFunction()
- {
- try
- {
- var x=document.getElementById("demo").value;
- if(x=="")    throw "empty";
- if(isNaN(x)) throw "not a number";
- if(x>10)     throw "too high";
- if(x<5)      throw "too low";
- }
- catch(err)
- {
- var y=document.getElementById("mess");
- y.innerHTML="Error: " + err + ".";
- }
- }

<!-- slide: 31 -->

## 总结

- JavaScript基础
  - 对象
  - 函数
  - 运算符
  - 比较
  - 循环
  - 异常处理

<!-- slide: 32 -->

## 练习题

- 练习今天所讲的JavaScript基础，并用JavaScript编写一个快速排序算法，要求在页面上输出原始输入应对列及排序后的结果

<!-- slide: 33 -->



Web 2.0概念图：
- 数据/内容：Hard to Recreate Data，Enrichment & Annotation，Copyrighted & IP Content，Unique Formulas，Software That Gets Better The More People Use it。
- 界面与服务：Face（HTML, Ajax, Flash, etc.）；OpenSim；Services/API（RSS, REST, SOAP, JSON, etc.）；user control、small pieces、permalinks。
- 用户及交互：people、World-Wide Web；各层与人通过 HTTP/TCP stream 进行 two-way interaction（双向交互）；数据通过 HTTP 连接服务及 mash-up。
- 特征关键词：trust、tagging、beta、unintended uses、user contributions、effortless scalability、radical decentralization、customer self-service、mass service of micromarkets、software as a service、right to remix、participation。
- 应用/技术示例：blogs、wikis、VOIP、podcasting、filtering、sharing、social search、collaboration、social bookmarking、RIAs、Ajax、SSE、RoR、BitTorrent、KatrinaList、Wikipedia、Skype。


- Thank you!
