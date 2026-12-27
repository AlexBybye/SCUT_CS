---
source_id: web-frontend-fundamentals-016
course_id: web_frontend_fundamentals
title: "Lecture 6 Basic JavaScript"
original_file: "学科资料/web开发前端技术基础/ppt/Lecture 6 Basic JavaScript.ppt"
document_role: note
year: 
locator_type: slide
---

# Lecture 6 Basic JavaScript

<!-- slide: 1 -->

## Lecture 6基础JavaScript

<!-- slide: 2 -->

## 动态Vs. 静态

- 静态网页
  - 客户端/用户的观点 : 一个指向不变的html文件的url
  - 服务器/开发者的观点:一个存储在Web服务器根目录或者子目录下的html文件 …
  - 可以直接在浏览器上显示
- 动态网页
  - 客户端/用户的观点 :一个指向动态的html文件的url (每次请求访问都可能不一样)
  - 服务器/开发者的观点: 一个生成html的程序/脚本
  - 不是 html, 但是程序生成html
  - 不能直接在浏览器上显示
- 动态网页, Dynamic HTML (DHTML), 有何不同?

<!-- slide: 3 -->

## 概要

- JavaScript简介
- JavaScript入门

<!-- slide: 4 -->

## JavaScript简介

- JavaScript 是世界上最流行的编程语言之一。
- 这门语言可用于 HTML 和 web，更可广泛用于服务器、PC、笔记本电脑、平板电脑和智能手机等设备。
- JavaScript 是脚本语言
- JavaScript 是一种轻量级的编程语言。
- JavaScript 是可插入 HTML 页面的编程代码。
- JavaScript 插入 HTML 页面后，可由所有的现代浏览器执行。
- JavaScript 很容易学习。

<!-- slide: 5 -->

- JavaScript 与 Java 是两种完全不同的语言，无论在概念还是设计上。
- Java（由 Sun 发明）是更复杂的编程语言。
- ECMA-262 是 JavaScript 标准的官方名称。
- JavaScript 由 Brendan Eich 发明。它于 1995 年出现在 Netscape 中（该浏览器已停止更新），并于 1997 年被 ECMA（一个标准协会）采纳。

<!-- slide: 6 -->

## Hello, World!

- 以下内容可以放在一个HTML中:
- 脚本代码<scrpt开始，以 /script>结束
- JavaScript语句, 函数声明等放在这两个起始和结束标记之间
- <script>
- document.write(“Hello, World!");
- </script>
- HTML
- Hello, World!

<!-- slide: 7 -->

## 观察JavaScript的输出

- 你的JavaScript代码必须先运行/执行，才能在浏览器输出。
Internet Explorer 打开本地JavaScript示例文件后页面空白，底部黄色通知栏：Internet Explorer 已限制此网页运行脚本或 ActiveX 控件。红框标明按钮「允许阻止的内容(A)」。这是旧版浏览器教学截图。
Internet Explorer 示例页面在允许脚本执行后显示文本：`Hello, World!`。

<!-- slide: 8 -->

## JavaScript：对事件作出反应

- alert() 函数在 JavaScript 中并不常用，但它对于代码测试非常方便。
- onclick 事件只是JavaScript中众多事件之一。
- <script>
- <button type="button" onclick="alert('Welcome!')">点击这里</button>
- </script>
- HTML
页面按钮「点击这里」，点击后弹出「来自网页的消息」警告框，消息内容 Welcome!，黄色警告图标，按钮「确定」。

<!-- slide: 9 -->

## JavaScript：改变 HTML 内容

- 以后会经常看到 document.getElementByID("some id")。这个方法是 HTML DOM 中定义的。
- DOM（文档对象模型）是用以访问 HTML 元素的正式 W3C 标准。
- <script>
- function myFunction()
- {
- x=document.getElementById("demo");  // 找到元素
- x.innerHTML="Hello JavaScript!";    // 改变内容
- }
- </script>
- HTML

<!-- slide: 10 -->

## JavaScript：改变 HTML 图像

- <script>
- function changeImage()
- {
- element=document.getElementById('myimage')
- if (element.src.match("bulbon"))
- {
- element.src="eg_bulboff.gif";
- }
- else
- {
- element.src="eg_bulbon.gif";
- }
- }
- </script>
- <img id="myimage" onclick="changeImage()" src="eg_bulboff.gif">
- HTML

<!-- slide: 11 -->

## JavaScript：改变 HTML 样式

- <p id="demo">
- JavaScript 能改变 HTML 元素的样式。
- </p>
- <script>
- function myFunction()
- {
- x=document.getElementById("demo") // 找到元素
- x.style.color="#ff0000";          // 改变样式
- }
- </script>
- <button type=“button” onclick=“myFunction()”>点击这里</button>
- HTML

<!-- slide: 12 -->

## JavaScript 的使用



## <script> 标签
在 HTML 中，JavaScript 代码必须位于 `<script>` 与 `</script>` 标签之间。

实例：
```html
<script>
document.getElementById("demo").innerHTML = "我的第一段 JavaScript";
</script>
```




## JavaScript 函数和事件
JavaScript 函数是一种 JavaScript 代码块，它可以在调用时被执行。
例如，当发生事件时调用函数，比如当用户点击按钮时。
提示：您将在稍后的章节学到更多有关函数和事件的知识。




## <head> 或 <body> 中的 JavaScript
您能够在 HTML 文档中放置任意数量的脚本。
脚本可被放置与 HTML 页面的 `<body>` 或 `<head>` 部分中，或兼而有之。



<!-- slide: 13 -->

## JavaScript 的使用



## <head> 中的 JavaScript
在本例中，JavaScript 函数被放置于 HTML 页面的 `<head>` 部分。
该函数会在按钮被点击时调用：

实例：
```html
<!DOCTYPE html>
<html>
<head>
<script>
function myFunction() {
    document.getElementById("demo").innerHTML = "段落被更改。";
}
</script>
</head>

<body>

<h1>一张网页</h1>
<p id="demo">一个段落</p>
<button type="button" onclick="myFunction()">试一试</button>

</body>
</html>
```




## <body> 中的 JavaScript
在本例中，JavaScript 函数被放置于 HTML 页面的 `<body>` 部分。
该函数会在按钮被点击时调用：

实例：
```html
<!DOCTYPE html>
<html>
<body>

<h1>A Web Page</h1>
<p id="demo">一个段落</p>
<button type="button" onclick="myFunction()">试一试</button>

<script>
function myFunction() {
    document.getElementById("demo").innerHTML = "段落被更改。";
}
</script>

</body>
</html>
```



<!-- slide: 14 -->

## JavaScript 的使用



## 外部脚本
脚本可被置与外部文件中：
外部文件：myScript.js
```javascript
function myFunction() {
    document.getElementById("demo").innerHTML = "段落被更改。";
}
```

外部脚本很实用，如果相同的脚本被用于许多不同的网页。
JavaScript 文件的文件扩展名是 .js。
如需使用外部脚本，请在 `<script>` 标签的 src (source) 属性中设置脚本的名称：

实例：
```html
<script src="myScript.js"></script>
```



<!-- slide: 15 -->

## JavaScript 的使用



## 外部 JavaScript 的优势
在外部文件中放置脚本有如下优势：
- 分离了 HTML 和代码
- 使 HTML 和 JavaScript 更易于阅读和维护
- 已缓存的 JavaScript 文件可加速页面加载

如需向一张页面添加多个脚本文件，请使用多个 script 标签：

实例：
```html
<script src="myScript1.js"></script>
<script src="myScript2.js"></script>
```




## 外部引用
可通过完整的 URL 或相对于当前网页的路径引用外部脚本：
本例使用完整的 URL 来链接至脚本：

实例：
```html
<script src="https://www.w3school.com.cn/js/myScript1.js"></script>
```



<!-- slide: 16 -->

## JavaScript 的使用

JavaScript 输出
JavaScript 不提供任何内建的打印或显示函数。


## JavaScript 显示方案
JavaScript 能够以不同方式“显示”数据：
- 使用 `window.alert()` 写入警告框
- 使用 `document.write()` 写入 HTML 输出
- 使用 `innerHTML` 写入 HTML 元素
- 使用 `console.log()` 写入浏览器控制台




## 使用 innerHTML

如需访问 HTML 元素，JavaScript 可使用 `document.getElementById(id)` 方法。

`id` 属性定义 HTML 元素。innerHTML 属性定义 HTML 内容：




```html
<!DOCTYPE html>
<html>
<body>

<h1>我的第一张网页</h1>

<p>我的第一个段落</p>

<p id="demo"></p>

<script>
 document.getElementById("demo").innerHTML = 5 + 6;
</script>

</body>
</html>
```



<!-- slide: 17 -->

## JavaScript 的使用



## 使用 document.write()

出于测试目的，使用 `document.write()` 比较方便：

实例

```html
<!DOCTYPE html>
<html>
<body>

<h1>我的第一张网页</h1>

<p>我的第一个段落</p>

<script>
document.write(5 + 6);
</script>

</body>
</html>
```




```html
<!DOCTYPE html>
<html>
<body>

<h1>我的第一张网页</h1>

<p>我的第一个段落</p>

<button onclick="document.write(5 + 6)">试一试</button>

</body>
</html>
```



<!-- slide: 18 -->

## JavaScript 的使用

在 HTML 中，JavaScript 语句是由 web 浏览器“执行”的“指令”。


实例

```javascript
var x, y, z;    // 语句 1
x = 22;        // 语句 2
y = 11;        // 语句 3
z = x + y;     // 语句 4
```




## JavaScript 程序

计算机程序是由计算机“执行”的一系列“指令”。

在编程语言中，这些编程指令被称为语句。

JavaScript 程序就是一系列的编程语句。

注释：在 HTML 中，JavaScript 程序由 web 浏览器执行。




## JavaScript 语句

JavaScript 语句由以下构成：

值、运算符、表达式、关键词和注释。

这条语句告诉浏览器在 id="demo" 的 HTML 元素中输出 "Hello Kitty.":

实例
```javascript
document.getElementById("demo").innerHTML = "Hello Kitty.";
```




大多数 JavaScript 程序都包含许多 JavaScript 语句。

这些语句会按照它们被编写的顺序逐一执行。

注释：JavaScript 程序（以及 JavaScript 语句）常被称为 JavaScript 代码。



<!-- slide: 19 -->

## JS能做什么？



```html
<!DOCTYPE html>
<html>
<body>

<h2>JavaScript 能做什么</h2>

<p id="demo">JavaScript 能够改变 HTML 内容。</p>

<button type="button" onclick='document.getElementById("demo").innerHTML = "Hello JavaScript!"'>点击我！</button>

</body>
</html>
```




Javascript 能做什么

Javascript 能够改变 HTML 内容。

[点击我！]




Javascript 能做什么

Hello Javascript!

[点击我！]




JavaScript 能做什么？

- JavaScript 能够改变 HTML 内容
- JavaScript 能够改变 HTML 属性
- JavaScript 能够改变 CSS 样式
- JavaScript 能够隐藏 HTML 元素
- JavaScript 能够显示隐藏的 HTML 元素



<!-- slide: 20 -->

## JS能做什么？



```html
<!DOCTYPE html>
<html>
<body>

<h2>JavaScript 能做什么？</h2>

<p>JavaScript 能够改变 HTML 属性值。</p>

<p>在本例中，JavaScript 改变了图像的 src 属性值。</p>

<button onclick="document.getElementById('myImage').src='/i/eg_bulbon.gif'">开灯
</button>

<img id="myImage" border="0" src="/i/eg_bulboff.gif" style="text-align:center;">

<button onclick="document.getElementById('myImage').src='/i/eg_bulboff.gif'">关灯
</button>

</body>
</html>
```




Javascript 能够改变 HTML 属性值。

在本例中，Javascript 改变了图像的 src 属性值。

示例截图显示黄色点亮的灯泡图标，左右为[开灯]和[关灯]按钮。



<!-- slide: 21 -->

## JS能做什么？



```html
<!DOCTYPE html>
<html>
<body>

<h2>JavaScript 能够做什么</h2>

<p id="demo">JavaScript 能够改变 HTML 元素的样式。</p>

<button type="button"
onclick="document.getElementById('demo').style.fontSize='35px'">
点击我！
</button>

</body>
</html>
```




Javascript 能够做什么

Javascript 能够改变 HTML 元素的样式。

[点击我！]




Javascript 能够改变 HTML 元素的样式。

[点击我！]

点击后段落字体变大（35px）。




<!-- slide: 22 -->

## JS能做什么？



```html
<!DOCTYPE html>
<html>
<body>

<h2>JavaScript 能够做什么</h2>

<p>JavaScript 能够显示隐藏的 HTML 元素。</p>

<p id="demo" style="display:none">Hello JavaScript!</p>

<button type="button"
onclick="document.getElementById('demo').style.display='block'">
点击我！
</button>

</body>
</html>
```




Javascript 能够做什么

Javascript 能够显示隐藏的 HTML 元素。

[点击我！]




Javascript 能够做什么

Javascript 能够显示隐藏的 HTML 元素。

Hello Javascript!

[点击我！]



<!-- slide: 23 -->

## JS能做什么？



```html
<!DOCTYPE html>
<html>
<head>
<script>
function myFunction() {
    document.getElementById("demo").innerHTML = "段落已被更改。";
}
</script>
</head>

<body>

<h2>Head 中的 JavaScript</h2>

<p id="demo">一个段落。</p>

<button type="button" onclick="myFunction()">试一试</button>

</body>
</html>
```




Head 中的 Javascript

一个段落。

[试一试]




## Head 中的 Javascript

段落已被更改。

[试一试]



<!-- slide: 24 -->

## JS能做什么？



```html
<!DOCTYPE html>
<html>
<body>

<h2>Body 中的 JavaScript</h2>

<p id="demo">一个段落。</p>

<button type="button" onclick="myFunction()">试一试</button>

<script>
function myFunction() {
    document.getElementById("demo").innerHTML = "段落已被更改。";
}
</script>

</body>
</html>
```




Head 中的 Javascript

一个段落。

[试一试]




## Head 中的 Javascript

段落已被更改。

[试一试]



<!-- slide: 25 -->



```html
<!DOCTYPE html>
<html>
<body>

<h2>外部 JavaScript</h2>

<p id="demo">一个段落。</p>

<button type="button" onclick="myFunction()">试一试</button>

<p>（myFunction 存储在名为 "myScript.js" 的外部文件中。）</p>

<script src="/demo/myScript.js"></script>

</body>
</html>
```




## 外部 Javascript

一个段落。

[试一试]

（myFunction 存储在名为 "myscript.js" 的外部文件中。）




## 外部 Javascript

段落已更改。

[试一试]



<!-- slide: 26 -->

## JavaScript编程案例-根据日期动态改变



```html
<!DOCTYPE html>
<html>
<body>

<p id="demo"></p>

<script>
var day;
switch (new Date().getDay()) {
  case 0:
    day = "周日";
    break;
  case 1:
    day = "周一";
    break;
  case 2:
    day = "周二";
    break;
  case 3:
    day = "周三";
    break;
  case 4:
    day = "周四";
    break;
  case 5:
    day = "周五";
    break;
  case 6:
    day = "周六";
```




```html
}
document.getElementById("demo").innerHTML = "今天是" + day;
</script>

</body>
</html>
```


今天是周四

<!-- slide: 27 -->



```html
<!DOCTYPE html>
<html>
    <head>
        <meta charset="UTF-8">
        <title>圆的周长和面积</title>
    </head>
    <body>
        <div>
            <p>圆的半径<input id="r" type="text"></p>
            <p>圆的周长<input id="cir" type="text"></p>
            <p>圆的面积<input id="area" type="text"></p>
        </div>
        <script type="text/javascript">
            var r=prompt("请输入圆的半径");
            r=parseFloat(r)&&Number(r);
            if(!isNaN(r)){
            var cir=2*Math.PI*r;
            var area=Math.PI*r*r;
            document.getElementById('r').value=r;
            document.getElementById('cir').value=cir.toFixed(2);
            document.getElementById('area').value=area.toFixed(2);
            }else{
                alert("请输入正确的数字");
            }
```




```html
        </script>
    </body>
</html>
```


## 根据圆的半径求周长和面积
- 园的半径在JS代码中输入，并把周长和面积结果显示在页面的一个div中


运行结果截图：

localhost:63343 显示

请输入圆的半径

[输入框] [确定] [取消]

圆的半径：4

圆的周长：25.12

圆的面积：50.24


- JavaScript编程案例-用户互动输入

<!-- slide: 28 -->

## 总结

- JavaScript基础

<!-- slide: 29 -->

## 练习题

- 练习今天所讲的JavaScript基础

<!-- slide: 30 -->



Web 2.0概念图：
- 数据/内容：Hard to Recreate Data，Enrichment & Annotation，Copyrighted & IP Content，Unique Formulas，Software That Gets Better The More People Use it。
- 界面与服务：Face（HTML, Ajax, Flash, etc.）；OpenSim；Services/API（RSS, REST, SOAP, JSON, etc.）；user control、small pieces、permalinks。
- 用户及交互：people、World-Wide Web；各层与人通过 HTTP/TCP stream 进行 two-way interaction（双向交互）；数据通过 HTTP 连接服务及 mash-up。
- 特征关键词：trust、tagging、beta、unintended uses、user contributions、effortless scalability、radical decentralization、customer self-service、mass service of micromarkets、software as a service、right to remix、participation。
- 应用/技术示例：blogs、wikis、VOIP、podcasting、filtering、sharing、social search、collaboration、social bookmarking、RIAs、Ajax、SSE、RoR、BitTorrent、KatrinaList、Wikipedia、Skype。


- Thank you!
