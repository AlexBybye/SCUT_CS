---
source_id: web-frontend-fundamentals-019
course_id: web_frontend_fundamentals
title: "Lecture 9 More JavaScript and DOM(C)"
original_file: "学科资料/web开发前端技术基础/ppt/Lecture 9 More JavaScript and DOM(C).ppt"
document_role: note
year: 
locator_type: slide
---

# Lecture 9 More JavaScript and DOM(C)

<!-- slide: 1 -->

## 第9讲更多JavaScript和DOM

<!-- slide: 2 -->

## 概要

- 事件驱动JavaScript
- DOM 基础
- Prototype 与 DOM
- 计时器

<!-- slide: 3 -->

## 事件驱动编程

- 你从前习惯从main开始编程
- 相对从main开始,  有些程序则一直等待用户发出动作(称为事件), 并对这些动作做出响应
- 事件驱动编程: 编写由用户事件驱动的程序


1. User interacts with page（按钮 Click me!）。
2. An "event" occurs（EVENT!）。
3. A piece of JS code runs in response:
```javascript
function myEvent() {
    ...
}
```
4. The page's appearance is updated/modified in some way as a result。
第4步回到第1步，形成事件交互循环。



<!-- slide: 4 -->

## <button>

- 按钮的文本在标签中; 也可以包含图片
- 创建一个能响应的按钮或者其它UI控件:
  - 选择控件(例如 button)和感兴趣的事件(例如 mouse click)
  - 写一个处理这个事件的JavaScript函数
  - 把这个函数绑定到控件的事件上


the canonical clickable UI control (inline)
```html
<button>Click me!</button>
```
输出：显示文本为 `Click me!` 的普通按钮。



<!-- slide: 5 -->

## 事件句柄

- JavaScript 函数可以被用作事件处理函数
  - 当你与这个元素交互时, 这个函数会执行
- onclick 只是我们在众多HTML事件属性中用到的其中一个
- 直到它们要处理（响应）的事件发生，这些特定的事件处理函数才会被执行


```html
<element attributes onclick="function();">...
<button onclick="myFunction();">Click me!</button>
```
输出：`Click me!` 按钮。



<!-- slide: 6 -->

## 概要

- 事件驱动JavaScript
- DOM 基础
- Prototype 与 DOM
- 计时器

<!-- slide: 7 -->

## 文档对象模型(DOM)



DOM 树结构：
```text
html
├── head
│   └── title
└── body
    ├── h1
    └── div
        └── p
```


- 一系列JavaScript 对象，用来描述页面上每个元素
- 大部分JS 代码操作着HTML页面上的元素
- 我们可以遍历元素的状态
  - 例如 检查一个选项框是否被选中
- 我们可以改变状态
  - 例如 往一个div里面插入一些文本
- 我们可以改变样式
  - 例如 使一段文字变成红色

<!-- slide: 8 -->

## DOM 元素

- 事实上, 浏览器在运行时把网页转换成相应的DOM对象


HTML：
```html
<p>
  Look at this octopus:
  <img src="octopus.jpg" alt="an octopus" id="icon01" />
  Cute, huh?
</p>
```
DOM Element Object 属性表：
|Property|Value|
|---|---|
|tagName|`"IMG"`|
|src|`"octopus.jpg"`|
|alt|`"an octopus"`|
|id|`"icon01"`|
JavaScript：
```javascript
var icon = document.getElementById("icon01");
icon.src = "kitty.gif";
```
通过id定位该DOM元素并修改其src属性。


- 每一个页面上的元素都有一个相应的 DOM 对象
- 访问/修改DOM对象的属性 :
- objectName.attributeName

<!-- slide: 9 -->

## 访问元素: document.getElementById

- document.getElementById 返回给定 id 元素的 DOM 对象
- 可以通过设定 innerHTML 属性来改变大部分元素内部的文本
- 可以通过设定 value 属性来改变表单控件的文本


```javascript
var name = document.getElementById("id");
```
```html
<button onclick="changeText();">Click me!</button>
<span id="output">replace me</span>
<input id="textbox" type="text" />
```
```javascript
function changeText() {
  var span = document.getElementById("output");
  var textBox = document.getElementById("textbox");
  textBox.value = span.innerHTML;
  span.innerHTML = "Hello, how are you?";
}
```
初始输出界面：`Click me!` 按钮、`replace me` 文本、空输入框。按下按钮时输入框接受原span文字，span更新为Hello, how are you?。



<!-- slide: 10 -->

## DOM 本质

- 由浏览器创建的对象, 并且开放它们的JS API
- 事实上, 浏览器开放的不仅是DOM对象
Browser Objects (BOM)：顶层为 `window`，下设 `frames[]`、`history`、`location`、`navigator`、`screen`、`document`。`document` 代表 DOM，图中列有 `anchors[]`、`applets[]`、`areas[]`、`embeds[]`、`forms[]`、`images[]`、`layers[]`、`links[]` 等集合。图源：www.dreamdu.com。

<!-- slide: 11 -->

## 概要

- 事件驱动JavaScript
- DOM 基础
- Prototype 与 DOM
- 计时器

<!-- slide: 12 -->

## JavaScript 的问题

- JavaScript 是一种强大的语言, 但它也有很多瑕疵:
- DOM使用起来很笨重
  - document.getElementById , 超过20个字符!
- 同样的代码在不同浏览器中运行起来并不总是相同
  - 在Firefox, Safari, ... 里运行得很好的代码, 在IE中并不好. 反之依然.
- 很多开发者通过侵入式编程来解决这些问题 (检查浏览器是不是 IE, 等.)

<!-- slide: 13 -->

## Prototype 框架

- Prototype JavaScript 库为 JavaScript 添加了很多有用的功能:
  - 大量有用的 DOM扩展
  - 增加 String, Array, Date, Number, Object 的方法
  - 提高事件驱动编程
  - 大量跨浏览器兼容性的修复
  - 使 Ajax编程 更容易 (稍后将会见到)


```html
<script src="http://ssw2p.3322.org/public/scripts/prototype/prototype-1.6.0.3.js"
 type="text/javascript"></script>
<!-- or link to Prototype home site -->
<script src="http://prototypejs.org/assets/2008/9/29/prototype-1.6.0.3.js"
 type="text/javascript"></script>
```



<!-- slide: 14 -->

## $ 函数

- 返回给定 id 所代表的元素的DOM 对象
- document.getElementById(“id”) 的缩写
- 通常用于编写更为紧凑的 DOM 代码:


```javascript
$("id")
```




```javascript
$("footer").innerHTML = $("username").value.toUpperCase();
```



<!-- slide: 15 -->

## DOM 对象属性

| 属性 | 描述 | 例子 |
|---|---|---|
| tagName | 元素的HTML标签 | $("main").tagName is "DIV" |
| className | 元素的CSS 类 | $("main").className is "foo bar" |
| innerHTML | 元素的内容 | $("main").innerHTML is "\n <p>Hello, <em>ve... |
| src | 图片的URL目标 | $("icon").src is "images/borat.jpg" |



```html
<div id="main" class="foo bar">
  <p>Hello, <em>very</em> happy to see you!</p>
  <img id="icon" src="images/borat.jpg" alt="Borat" />
</div>
```



<!-- slide: 16 -->

## 表单控件的 DOM 属性

| 属性 | 描述 | 例子 |
|---|---|---|
| value | input 控件内的文本 | $(“sid”).value 是"1234567" |
| checked | 选项框是否被选中 | $(“frosh”).checked 为true |
| disabled | 控件是否失效(boolean) | $(“frosh”).disabled 为 false |
| readOnly | 文本框是否只读 | $(“sid”).readOnly 为false |



```html
<input id="sid" type="text" size="7" maxlength="7" />
<input id="frosh" type="checkbox" checked="checked" /> Freshman?
```
输出：一个空文本框、一个已选中的复选框及标签 Freshman?。



<!-- slide: 17 -->

## 滥用 innerHTML

- innerHTML 可以向页面注入任意HTML内容
- 然而, 这样容易导致bug和错误, 并且是糟糕的风格
- 我们禁止使用 innerHTML 注入 HTML 标签; 只注入简单的文本
  - (稍后, 我们将会看到更好地往HTML标签注入内容的方法)


```javascript
// bad style!
var paragraph = document.getElementById("welcome");
paragraph.innerHTML = "<p>text and <a href="page.html">link</a>";
```
注：原图中的内层双引号未转义，且未关闭 p 标签，以上按原图保留。



<!-- slide: 18 -->

## 通过 DOM 调整样式

- 包含跟CSS相同的属性, 但使用驼峰命名法. 例如: backgroundColor, borderLeftWidth, fontFamily


```html
<button id="clickme">Color Me</button>
```
```javascript
window.onload = function() {
    document.getElementById("clickme").onclick = changeColor;
};
function changeColor() {
    var clickMe = document.getElementById("clickme");
    clickMe.style.color = "red";
}
```
输出：按钮 Color Me（点击改变其文字颜色）。



| 属性 | 描述 |
|---|---|
| style | 允许你为元素设定任意的CSS样式 |

<!-- slide: 19 -->

## 常见的 DOM 样式错误

- 当设定样式时, 很多学生忘记写 .style
- 样式属性应该写成 likeThis, 而不是 like-this
- 样式属性必须设定为字符串, 通常最后跟着单位
  - 跟在CSS里面一样, 但需要写上引号


```javascript
var clickMe = document.getElementById("clickme");
// 原图划除：clickMe.color = "red";
clickMe.style.color = "red";
```




```javascript
// 原图划除：clickMe.style.font-size = "14pt";
clickMe.style.fontSize = "14pt";
```




```javascript
// 原图划除：clickMe.style.width = 200;
clickMe.style.width = "200px";
clickMe.style.padding = "0.5em";
```



<!-- slide: 20 -->

## 不显眼的样式

- 风格好的 JavaScript 代码应该包含尽量少的 CSS
- 使用 JS 去设定元素的 CSS classes/IDs
- 在你的CSS文件中定义这些 classes/IDs 的样式


```javascript
function okayClick() {
    // 原图划除：this.style.color = "red";
    this.className = "highlighted";
}
```
```css
.highlighted { color: red; }
```



<!-- slide: 21 -->

## 概要

- 事件驱动JavaScript
- DOM 基础
- Prototype 与 DOM
- 计时器

<!-- slide: 22 -->

## Timer 事件

- setTimeout 和 setInterval 都返回一个代表该计时器的 ID
  - 这个 ID 可以传递给 clearTimeout/Interval 以停止该计时器

| 方法 | 描述 |
|---|---|
| setTimeout(function, delayMS); | 在指定的毫秒数后调用指定的函数 |
| setInterval(function, delayMS); | 每经过指定的毫秒数后重复调用指定的函数 |
| clearTimeout(timerID); clearInterval(timerID); | 停止给定的计时器, 使其不再调用函数 |

<!-- slide: 23 -->

## setTimeout 例子



```html
<button onclick="delayMsg();">Click me!</button>
<span id="output"></span>
```
```javascript
function delayMsg() {
    setTimeout(booyah, 5000);
    $("output").innerHTML = "Wait for it...";
}

function booyah() {    // called when the timer goes off
    $("output").innerHTML = "BOOYAH!";
}
```
输出：按钮 Click me!



<!-- slide: 24 -->

## setInterval 例子



```javascript
var timer = null;  // stores ID of interval timer

function delayMsg2() {
    if (timer == null) {
        timer = setInterval(rudy, 1000);
    } else {
        clearInterval(timer);
        timer = null;
    }
}

function rudy() {   // called each time the timer goes off
    $("output").innerHTML += " Rudy!";
}
```
输出：按钮 Click me!



<!-- slide: 25 -->

## 传递参数给计时器

- 所有在延时参数之后的参数都会传递给计时器函数
  - IE6 无法使用; 必须创建一个中间函数去传递这些参数


```javascript
function delayedMultiply() {
    // 6 and 7 are passed to multiply when timer goes off
    setTimeout(multiply, 2000, 6, 7);
}
function multiply(a, b) {
    alert(a * b);
}
```
输出：按钮 Click me



<!-- slide: 26 -->

- JavaScript事件驱动编程 - 高级事件


JavaScript 可以在时间间隔内执行。

这就是所谓的定时事件（Timing Events）。




## Timing 事件

window 对象允许以指定的时间间隔执行代码。

这些时间间隔称为定时事件。

通过 JavaScript 使用的有两个关键的方法：

- `setTimeout(function, milliseconds)`：在等待指定的毫秒数后执行函数。
- `setInterval(function, milliseconds)`：等同于 setTimeout()，但持续重复执行该函数。

setTimeout() 和 setInterval() 都属于 HTML DOM Window 对象的方法。




## setTimeout() 方法

```javascript
window.setTimeout(function, milliseconds);
```
window.setTimeout() 方法可以不带 window 前缀来编写。

第一个参数是要执行的函数。

第二个参数指示执行之前的毫秒数。




## 实例

单击按钮。等待 3 秒，然后页面会提示 "Hello"：

```html
<button onclick="setTimeout(myFunction, 3000)">试一试</button>

<script>
function myFunction() {
    alert('Hello');
}
</script>
```


- 计时器事件

<!-- slide: 27 -->



## 如何停止执行？

`clearTimeout()` 方法停止执行 `setTimeout()` 中规定的函数。


- JavaScript事件驱动编程 - 高级事件


```javascript
window.clearTimeout(timeoutVariable)
```




window.clearTimeout() 方法可以不带 window 前缀来写。

clearTimeout() 使用从 setTimeout() 返回的变量：

```javascript
myVar = setTimeout(function, milliseconds);
clearTimeout(myVar);
```




## 实例

类似上例，但是添加了“停止”按钮：

```html
<button onclick="myVar = setTimeout(myFunction, 3000)">试一试</button>

<button onclick="clearTimeout(myVar)">停止执行</button>
```


- 计时器事件

<!-- slide: 28 -->

- JavaScript事件驱动编程 - 高级事件


## setInterval() 方法

`setInterval()` 方法在每个给定的时间间隔重复给定的函数。




```javascript
window.setInterval(function, milliseconds);
```




window.setInterval() 方法可以不带 window 前缀来写。

第一个参数是要执行的函数。

第二个参数每个执行之间的时间间隔的长度。

本例每秒执行一次函数 "myTimer"（就像数字手表）。




实例

显示当前时间：
```javascript
var myVar = setInterval(myTimer, 1000);

function myTimer() {
    var d = new Date();
    document.getElementById("demo").innerHTML = d.toLocaleTimeString();
}
```


一秒有 1000 毫秒。


## 如何停止执行?
`clearInterval()` 方法停止 `setInterval()` 方法中指定的函数的执行。


`window.clearInterval(timerVariable)`


`window.clearInterval()` 方法可以不带 window 前缀来写。
`clearInterval()` 方法使用从 `setInterval()` 返回的变量：
```javascript
myVar = setInterval(function, milliseconds);
clearInterval(myVar);
```




实例
类似上例，但是我们添加了一个“停止时间”按钮：
```html
<p id="demo"></p>

<button onclick="clearInterval(myVar)">停止时间</button>

<script>
var myVar = setInterval(myTimer, 1000);
 function myTimer() {
    var d = new Date();
    document.getElementById("demo").innerHTML = d.toLocaleTimeString();
}
</script>
```


- 计时器事件

<!-- slide: 29 -->

## 常见计时器错误

- 当传递函数的时候, 很多学生会写上()
- 如果你写上(), 事实上浏览器会怎么做?
- 它会马上调用这个函数, 而不是等待到给定的时间


错误写法（原图红色删除线）：~~`setTimeout(booyah(), 2000);`~~
正确写法：
```javascript
setTimeout(booyah, 2000);
```
错误写法：~~`setTimeout(multiply(num1 * num2), 2000);`~~
正确写法：
```javascript
setTimeout(multiply, 2000, num1, num2);
```



<!-- slide: 30 -->

## 总结

- 事件驱动JavaScript
  - EDP, button, 事件句柄
- DOM 基础
  - DOM, DOM 元素, 访问元素
  - BOM & DOM
- Prototype 和 DOM
  - JS 问题, prototype, $
  - DOM 对象属性(表单控件)
  - innerHTML, style, 常见错误
- 计时器
  - timer 事件, setTimeout, setInterval
  - 参数传递, 常见错误

<!-- slide: 31 -->

JavaScript 实例


## JavaScript 输出
- 写入 HTML 输出
- 写入 HTML 元素
- 写入窗口提示框
- 写入浏览器控制台




## JavaScript 语法
- JavaScript 语句
- JavaScript 数字
- JavaScript 字符串
- JavaScript 变量
- JavaScript 运算符
- JavaScript 赋值
- JavaScript 表达式（使用常量）
- JavaScript 表达式（使用字符串）
- JavaScript 表达式（使用变量）
- JavaScript 关键词
- JavaScript 注释
- JavaScript 对大小写敏感




## JavaScript 语句
- JavaScript 语句是对浏览器的命令
- JavaScript 代码是一系列语句
- JavaScript 语句由分号分隔
- 一行允许多条语句
- JavaScript 语句可以在代码块中组合在一起
- 您可以在运算符或逗号之后对代码折行




## JavaScript 注释
- 单行注释
- 行末的单行注释
- 多行注释
- 阻止执行的单行注释
- 阻止执行的多行注释




## JavaScript 对象
- 创建 JavaScript 变量
- 创建 JavaScript 对象
- 创建 person 对象（单行）
- 创建 person 对象（多行）
- 使用 .property 访问对象属性
- 使用 [property] 访问对象属性
- 以方法访问函数属性
- 以属性访问函数属性


- JS主要内容

<!-- slide: 32 -->

- JS主要内容


## JavaScript 变量
- JavaScript 变量
- 作为代数的 JavaScript 变量
- JavaScript 数字和字符串
- JavaScript var 关键词
- 在一条语句中声明多个变量
- 多行声明多个变量
- 没有值的变量返回值 undefined
- 重新声明变量不会破坏值
- JavaScript 数组相加
- JavaScript 字符串相加
- 字符串和数字相加
- 数值和字符串相加




## JavaScript 算术
- 加 (+) 运算符
- 减 (-) 运算符
- 乘 (*) 运算符
- 除 (/) 运算符
- 取模 (%) 运算符
- 递增 (++) 运算符
- 递减 (--) 运算符




## JavaScript 赋值
- = 赋值运算符
- += 赋值运算符
- -= 赋值运算符
- *= 赋值运算符
- /= 赋值运算符
- %= 赋值运算符




## JavaScript 字符串级联
- 使用级联运算符 (+) 将两个字符串相加
- 对两个字符串相加，第一个字符串中包含空格
- 对两个字符串相加，字符串之间有空格
- 使用 += 运算符对两个字符串相加
- 对字符串和数字相加




## JavaScript 数据类型
- 声明（创建）字符串
- 声明（创建）数字
- 声明（创建）数组
- 声明（创建）对象
- 确定变量的类型
- 对两个数字和一个字符串相加
- 对一个字符串和两个数字相加
- 一个未定义变量
- 一个空变量



<!-- slide: 33 -->

- JS主要内容


## JavaScript 函数
- 一个简单的函数
- 带一个参数的函数
- 带一个参数的函数 2
- 返回一个值的函数
- 把华氏度转换为摄氏度的函数
- 没有 () 的函数




## JavaScript 事件
- 更改 HTML 元素的 onclick 事件
- 更改元素本身的 onclick 事件
- 调用函数的 onclick 事件




## JavaScript 字符串
- 字符串可由单引号或双引号包围
- 展示一些字符串实例
- 在引号前添加反斜杠被认定为引号
- 确定字符串的长度
- 用反斜杠对文本字符串折行
- 无法对代码使用反斜杠折行
- 确定文本在字符串中首次出现的位置 - indexOf()
- 在字符串中搜索文本并在找到后返回这段文本 - match()
- 替换字符串中的字符 - replace()
- 把字符串转换为大写 - toUpperCase()
- 把字符串转换为小写 - toLowerCase()
- 把字符串拆分入数组 - split()




## JavaScript 数学
- Math.PI 返回 PI 的值
- Math.round(x) 返回 x 的 取整值（舍入值）
- Math.pow(x, y) 返回 x 的 y 次方
- Math.sqrt(x) 返回 x 的平方（原截图文字）
- Math.abs(x) 返回 x 的绝对值
- Math.ceil(x) 返回 x 的向上舍入值
- Math.floor(x) 返回 x 的向下舍入值
- Math.sin(x) 返回角度 x（以弧度计）的正弦
- Math.cos(x) 返回角度 x（以弧度计）的余弦
- Math.max() 返回参数列表中的最高值
- Math.min() 返回参数列表中的最低值
- 把摄氏度转换为华氏度



<!-- slide: 34 -->

- JS主要内容


## JavaScript 随机
- Math.random() 返回介于 0（包括）与 1（不包括）之间的随机整数（原截图文字）
- 如何返回介于 0 与 9 之间（都包括）的随机整数
- 如何返回介于 0 与 10 之间（都包括）的随机整数
- 如何返回介于 0 与 99 之间（都包括）的随机整数
- 如何返回介于 0 与 100 之间（都包括）的随机整数
- 如何返回介于 1 与 10 之间（都包括）的随机整数
- 如何返回介于 1 与 100 之间（都包括）的随机整数
- 如何返回介于 x（包括）与 y（不包括）之间的随机整数
- 如何返回介于 x 与 y 之间（都包括）的随机整数




## JavaScript 日期
- 使用 Date() 来显示今天的日期和时间
- 使用 getFullYear() 显示年份
- 使用 getTime() 计算 1970 年至今的毫秒数
- 使用 setFullYear() 设置一个具体的日期
- 使用 toUTCString() 把今天的日期（根据 UTC）转换为字符串
- 使用 getDay() 以数字显示星期名
- 使用 getDay() 以及一个数组以名称显示星期名
- 显示时钟




## JavaScript 数组

- 创建数组 1
- 创建数组 2
- 访问数组元素
- 更改数组元素
- 访问整个数组
- 确定数组的长度




- 遍历数组
- 向数组添加元素
- 将未定义的“孔”添加到数组中
- 如何识别数组 1
- 如何识别数组 2




## JavaScript 类型转换

- 显示所有变量的类型
- 显示所有变量类型的构造器
- 使用 String() 把数转换为字符串
- 使用 toString() 把数转换为字符串
- 确认变量是否是数组
- 确认变量是否是日期



<!-- slide: 35 -->

- JS主要内容


## JavaScript 条件

- if 语句
- else 语句
- else if 语句
- 随机链接
- Switch 语句




## JavaScript 循环

- for 循环
- 遍历 HTML 标题
- while 循环
- do while 循环
- 打破循环
- 打破并继续循环
- 使用 for...in 语句遍历对象中的元素




## JavaScript 错误处理

- try...catch 语句
- 弹出提示框的 try...catch 语句
- onerror 事件




## JavaScript 正则表达式

- 在字符串中检索表达式
- 检索表达式然后替换它




## JavaScript 对象属性

- 使用 .property 访问属性
- 使用 [property] 访问属性
- 使用 for in 访问属性
- 向已有对象添加新属性
- 从对象中删除属性




## JavaScript 对象

- 创建 JavaScript 变量
- 创建 JavaScript 对象
- 创建 JavaScript 对象（单行）
- 创建 JavaScript 对象（多行）
- 使用 new 创建 JavaScript 对象
- 使用构造器创建 JavaScript 对象
- 创建内置的 JavaScript 对象
- 创建 JavaScript 变量的最佳方式
- JavaScript 对象是易变的



<!-- slide: 36 -->

## 练习

- 编写一个网页, 展示你最喜欢电影(最少3个)
- 使这些电影名字的颜色每隔10秒逐个从黑色变成红色
- 在网页上添加一个按钮.当点击该按钮时，它将电影列表上的电影名称进行反序处理，然后在消息对话框中弹出。
  - 使用 DOM 函数
  - 使用 Prototype.js 函数

<!-- slide: 37 -->

## 阅读材料

- W3School DOM 节点参考http://www.w3school.com/dom/dom_node.asp/
- W3School DOM 指南
- http://www.w3schools.com/htmldom/
- Quirksmode DOM 指南http://www.quirksmode.org/dom/intro.html
- Prototype Learning Center http://www.prototypejs.org/learn
- Prototype 如何扩展 DOM http://www.prototypejs.org/learn/extensions

<!-- slide: 38 -->



Web 2.0概念图：
- 数据/内容：Hard to Recreate Data，Enrichment & Annotation，Copyrighted & IP Content，Unique Formulas，Software That Gets Better The More People Use it。
- 界面与服务：Face（HTML, Ajax, Flash, etc.）；OpenSim；Services/API（RSS, REST, SOAP, JSON, etc.）；user control、small pieces、permalinks。
- 用户及交互：people、World-Wide Web；各层与人通过 HTTP/TCP stream 进行 two-way interaction（双向交互）；数据通过 HTTP 连接服务及 mash-up。
- 特征关键词：trust、tagging、beta、unintended uses、user contributions、effortless scalability、radical decentralization、customer self-service、mass service of micromarkets、software as a service、right to remix、participation。
- 应用/技术示例：blogs、wikis、VOIP、podcasting、filtering、sharing、social search、collaboration、social bookmarking、RIAs、Ajax、SSE、RoR、BitTorrent、KatrinaList、Wikipedia、Skype。


- 谢谢!
