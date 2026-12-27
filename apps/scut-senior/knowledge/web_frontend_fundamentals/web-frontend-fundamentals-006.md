---
source_id: web-frontend-fundamentals-006
course_id: web_frontend_fundamentals
title: "Lecture 13 Asynchronous JavaScript and XML (AJAX)(C)"
original_file: "学科资料/web开发前端技术基础/ppt/Lecture 13 Asynchronous JavaScript and XML (AJAX)(C).ppt"
document_role: note
year: 
locator_type: slide
---

# Lecture 13 Asynchronous JavaScript and XML (AJAX)(C)

<!-- slide: 1 -->

## 第13讲 异步JavaScript和XML (AJAX)

<!-- slide: 2 -->

## 概要

- 同步 vs. 异步
- XMLHttpRequest
- Prototype中的Ajax
- Ajax的局限
- 调试 Ajax

<!-- slide: 3 -->

## 服务器与浏览器的交互

- 浏览器如何与用户交互?
- 它什么时候发送一个请求?


Web Browser（User’s Computer）显示 `http://example.com/hello.php`，页面 Hello world!；浏览器向 Web Server（Server Computer）发送 `GET hello.php`，服务器 Execute script（PHP Script），生成 HTML Output，再返回浏览器。

PHP Script 可见片段（右侧截断）：
```php
<?php
include('header.p
if (isset($_GET['
  page = $_GET['p
} else {
```
HTML Output 可见片段（截断）：
```html
<!DOCTYPE html PU
<html xmlns="http
  <head>
    <title>Hello
```



<!-- slide: 4 -->

## 同步网络通信

- 同步: 用户必须等待新的页面加载完毕
  - 在网页中使用传统的通信模式(点击, 等待, 刷新)
- 几乎所有带有新数据的变化都会导致页面刷新
传统同步网页请求时序（Time 向右）：User → View page → EVENT! → 向 Server 发请求 → User waits for response；服务器 Generate and send page → 返回 User → View page。上述过程重复两次，每次用户都等待服务器生成完整页面后才能继续。

<!-- slide: 5 -->

## Web应用 与 Ajax

- Web应用: 一个类似桌面应用的动态网站
  - 一种连续的用户体验而不是分离的页面
  - 例如: Gmail, Google Maps, Google Docs and Spreadsheets, Flickr
- Ajax: 异步JavaScript和XML
  - 不是一种编程语言; 而是使用JavaScript的一种特别途径
  - 在后台从服务器获取数据
  - 允许动态更新一个页面
  - 避免“点击-等待-刷新” 模式
  - 例子:  Google Suggest



<!-- slide: 6 -->

- 什么是 AJAX ？
  - AJAX = 异步 JavaScript 和 XML。
  - AJAX 是一种用于创建快速动态网页的技术。
  - 通过在后台与服务器进行少量数据交换，AJAX 可以使网页实现异步更新。这意味着可以在不重新加载整个网页的情况下，对网页的某部分进行更新。
  - 传统的网页（不使用 AJAX）如果需要更新内容，必需重载整个网页面。
  - 有很多使用 AJAX 的应用程序案例：新浪微博、Google 地图、开心网等等。

<!-- slide: 7 -->

- Google Suggest
  - 在 2005 年，Google 通过其 Google Suggest 使 AJAX 变得流行起来。
  - Google Suggest 使用 AJAX 创造出动态性极强的 web 界面：当您在谷歌的搜索框输入关键字时，JavaScript 会把这些字符发送到服务器，然后服务器会返回一个搜索建议的列表。

<!-- slide: 8 -->

## 异步网络通信

- 异步: 当页面装载数据的时候, 用户仍然能够保持交互
  - 通信模式因为Ajax而成为可能
- 更新数据而网页不用刷新
Ajax异步时序（Time向右）：User层 View page 持续向右，无需暂停；两次 EVENT! 陆续交给中间 Ajax 层，Ajax 再向 Server 发出请求；Server Generate and send partial page，将不同请求的部分页面数据返回 Ajax；Ajax 分别把结果传到 User（View result）。第三次 EVENT! 再经 Ajax 向 Server 发送请求；用户仍可操作。

<!-- slide: 9 -->

## XML实现Ajax的原理

- AJAX 全称Asynchronous Javascript And XML 就是异步js和XML。通过AJAX可以在浏览器中向服务器发送异步请求，最大的优势：无刷新全部页面，而是获取需要的数据。
- XML (Extensible Maekup Language)可扩展标记语言被设计用来传输和存储数据。
- HTML被设计用来描述网页上的内容，是网页内容的载体
- XML被设计用来传输和存储数据，是数据的载体
- 然后再更新页面中需要更新的数据即可。
web服务器 ——传输网页内容（HTML）→ 用户的电脑（客户端）。

<!-- slide: 10 -->

## AJAX如何工作



# AJAX 如何工作
浏览器：发生某个事件… → 创建 XMLHttpRequest 对象 → 发送 HttpRequest → Internet → 服务器：处理 HttpRequest，创建响应并将数据返回浏览器 → Internet → 浏览器：使用 JS 处理被返回的数据，更新页面内容。

1. 网页中发生一个事件（页面加载、按钮点击）
2. 由 JavaScript 创建 XMLHttpRequest 对象
3. XMLHttpRequest 对象向 web 服务器发送请求
4. 服务器处理该请求
5. 服务器将响应发送回网页
6. 由 JavaScript 读取响应
7. 由 JavaScript 执行正确的动作（比如更新页面）



<!-- slide: 11 -->

## 概要

- 同步 vs. 异步
- XMLHttpRequest
- Prototype中的Ajax
- Ajax的局限
- 调试 Ajax

<!-- slide: 12 -->

## XMLHttpRequest

- JavaScript 包含一个能够从网络服务器上获取文件的 XMLHttpRequest对象
  - IE5+, Safari, Firefox, Opera, Chrome, 等浏览器支持 (有少量的兼容性问题)
- 可以 异步地 完成这些 (在后台中, 对用户透明)
- 使用 DOM 把获取的文件内容放进当前页面中
- 听起来很好!...
- ... 但它用起来很繁重, 而且有各种各样的浏览器兼容问题
- Prototype提供一种更好的对Ajax的封装, 因此我们将使用Prototype代替它

<!-- slide: 13 -->



# XMLHttpRequest 对象方法

|方法|描述|
|---|---|
|`new XMLHttpRequest()`|创建新的 XMLHttpRequest 对象|
|`abort()`|取消当前请求|
|`getAllResponseHeaders()`|返回头部信息|
|`getResponseHeader()`|返回特定的头部信息|
|`open(method, url, async, user, psw)`|规定请求；method：请求类型 GET 或 POST；url：文件位置；async：true（异步）或 false（同步）；user：可选的用户名称；psw：可选的密码|
|`send()`|将请求发送到服务器，用于 GET 请求|
|`send(string)`|将请求发送到服务器，用于 POST 请求|
|`setRequestHeader()`|向要发送的报头添加标签/值对|


- XMLHttpRequest

<!-- slide: 14 -->

## 一个典型的Ajax请求

- 用户点击, 调用一个事件句柄
- 句柄代码创建一个XMLHttpRequest 对象
- XMLHttpRequest 对象从服务器请求页面
- 服务器检索合适的数据并返回
- 当数据到达时XMLHttpRequest 触发一个 event
  - 这事件通常叫做 callback
  - 你能够对这个事件附加一个句柄函数
- 你能够调用事件句柄处理并显示这些数据
Browser Client 和 Server-side Systems：① User Interface 通过 JavaScript call → ② XMLHttpRequest；③ XMLHttpRequest → HTTP Request → Web Server；Web Server 与 datastores 双向 data exchange；④ Web Server → Data → XMLHttpRequest callback()；⑤ callback() → HTML & CSS data → User Interface。

<!-- slide: 15 -->

## 概要

- 同步 vs. 异步
- XMLHttpRequest
- Prototype中的Ajax
- Ajax的局限
- 调试 Ajax

<!-- slide: 16 -->

## Prototype 的 Ajax 模型

- 构造一个Prototype的Ajax.Request对象使用Ajax向服务器请求一个页面
- 构造器接受2个参数:
  - 需要获取的URL, 以字符串的形式,
  - 一系列的选项, 以 key : value 配对的形式组成一个数组放在 {} 括号中 (一个匿名JS对象)
- 把粗糙的XMLHttpRequest中的难看的细节隐藏起来; 在所有的浏览器中都能运行得很好


```javascript
new Ajax.Request("url",
    {
        option : value,
        option : value,
        ...
        option : value
    }
);
```



<!-- slide: 17 -->

## Prototype 的 Ajax 方法和属性

- 传递给Ajax.Request构造器的选项
- 在Ajax.Request对象中你能够处理的事件

| 选项 | 描述 |
|---|---|
| method | 如何从服务器上获取请求(默认使用"post") |
| parameters | 需要传回服务器的查询参数(如果有的话) |
| asynchronous (默认为true), contentType, encoding, requestHeaders |  |

| 事件 | 描述 |
|---|---|
| onSuccess | 成功地完成请求 |
| onFailure | 请求失败 |
| onException | 请求含有语法错误, 安全错误等 |
| onCreate, onComplete, on### (HTTP错误码###) |  |

<!-- slide: 18 -->

## Prototype的Ajax模板

- 课程中大部分Ajax的请求都是GET请求
- 附加一个句柄去处理onSuccess事件
- 这个句柄接受一个Ajax response对象作为参数, 我们把它命名为ajax


```javascript
new Ajax.Request("url",
    {
        method: "get",
        onSuccess: functionName
    }
);
...

function functionName(ajax) {
    do something with ajax.responseText;
}
```



<!-- slide: 19 -->

## Ajax response 对象

- 最常用来访问获取的数据的属性是 responseText

| 属性 | 描述 |
|---|---|
| status | 请求的HTTP错误码(200 = OK, 等等.) |
| statusText | HTTP错误码文本 |
| responseText | 以String的形式获取页面的全部文本, |
| responseXML | 以XML的DOM树形式获取页面的全部文本内容,(稍后将会看到) |



```javascript
function handleRequest(ajax) {
    alert(ajax.responseText);
}
```



<!-- slide: 20 -->

## Prototype 的 Ajax Updater

- Ajax.Updater 获取一个文件并把它的内容注入到一个元素的innerHTML中
- 第一个参数指定需要注入的元素的id
- 不需要onSuccess句柄(但onFailure, onException 句柄仍可能有用)


```javascript
new Ajax.Updater(
    "id",
    "url",
    {
        method: "get"
    }
);
```



<!-- slide: 21 -->

## 创建POST请求

- Ajax.Request 也可以用于提交数据给服务器
- method 应该改为 “post” (或者省略; post 是默认值)
- 任何一个查询参数应该置于 parameters 参数中传递
  - 以一系列 name : value 配对放在{}括号之中(又一种匿名对象)
  - get 请求的参数也可以以这种方式传递


```javascript
new Ajax.Request("url",
    {
        method: "post",    // optional
        parameters: { name: value, name: value, ..., name: value },
        onSuccess: functionName,
        onFailure: functionName,
        onException: functionName
    }
);
```



<!-- slide: 22 -->

## 概要

- 同步 vs. 异步
- XMLHttpRequest
- Prototype中的Ajax
- Ajax的局限
- 调试 Ajax

<!-- slide: 23 -->

## XMLHttpRequest 安全约束

- 不能在你硬盘上存储的网页中运行
- 只能运行于储存在服务器上的网页
- SOP


浏览器地址栏：`file:///C:/Documents%20and%...`（截断）。页面 Student UWNetID: `essigw`；按钮 Get ASCIImation；下方调试器 Inspect、Clear、Profile；Console、HTML、CSS、Script、DOM、Net、Options。
Console 报错：`uncaught exception: Permission denied to call method XMLHttpRequest.open`。
底部 Done，1 Error，Adblock。



<!-- slide: 24 -->

## 同源策略

- 同源策略(SOP) 限制了浏览器只能从同一个来源网站上获取内容.
  - 除了资源: 图片, 脚本, 视频, 等等.
- 同源策略(SOP) 不允许Ajax请求访问它们运行的页面以外的另一个 完整的域名 .
  - 甚至是相同域名的其它端口!
- SOP 完全是为了防范 XSS (跨站脚本)

<!-- slide: 25 -->

## 限制同时最多2条请求

- HTTP 1.1 (RFC 2616) 指出单一用户不应该维持与服务器或者代理器超过2条的请求.
- 大部分浏览器 (包括IE) 遵守这条规则
![image](../_visuals/17405aa997d77efff46261793dab1376035cf5fe5a1700356841c7aea8464425.png)

|请求|域名|大小|耗时|
|---|---|---|---:|
|prototypejs.org|prototypejs.org|2 KB|17ms|
|home.css|prototypejs.org|2 KB|159ms|
|prototype.js|prototypejs.org|18 KB|112ms|
|code_highlighter.j…|prototypejs.org|3 KB|52ms|
|javascript.js|prototypejs.org|422 b|10ms|
|html.js|prototypejs.org|279 b|9ms|
|css.js|prototypejs.org|267 b|6ms|
|ruby.js|prototypejs.org|316 b|7ms|
|ebnf.js|prototypejs.org|146 b|4ms|
|urchin.js|google-analytics.com|6 KB|45ms|
|__utm.gif|google-analytics.com|35 b|140ms|
|hdrtile-home.gif|prototypejs.org|3 KB|138ms|
|codesample1.gif|prototypejs.org|6 KB|348ms|
|tagline-home.gif|prototypejs.org|8 KB|346ms|

合计：14 requests，45 KB，743ms。



<!-- slide: 26 -->

## 概要

- 同步 vs. 异步
- XMLHttpRequest
- Prototype中的Ajax
- Ajax的局限
- 调试 Ajax

<!-- slide: 27 -->

## 处理Ajax错误

- 为了用户(和开发者)的利益, 当请求失败之后应该显示一条错误信息.


```javascript
new Ajax.Request("url",
    {
        method: "get",
        onSuccess: functionName,
        onFailure: ajaxFailure,
        onException: ajaxFailure
    }
);
...
function ajaxFailure(ajax, exception) {
    alert("Error making Ajax request:" +
        "\n\nServer status:\n" + ajax.status + " " + ajax.statusText +
        "\n\nServer response text:\n" + ajax.responseText);
    if (exception) {
        throw exception;
    }
}
```



<!-- slide: 28 -->

## 调试Ajax代码

- Net 标签展示每个请求, 和它的参数, 反馈和任何错误.
- 使用 + 展开一个请求并通过 Response 标签去查看 Ajax 的结果


浏览器开发工具网络监控（Net 标签选中，红圈强调）。请求列表：
| 文件 | 主机 | 大小 | 时间 |
|---|---|---|---|
| names.html | faculty.washington.edu | 2KB（部分遮挡） | 10ms |
| names_style.css | faculty.washington.edu | 2KB | 100ms |
| names_script.js | faculty.washington.edu | 2KB | 100ms |
| babynames.php | faculty.washington.edu | ? | 340ms |

展开 babynames.php，选中 Response 页签（红圈强调）；另有 Params、Headers。
可见响应开头（其后被截图截断）：
```xml
<?xml version="1.0" encoding="UTF-8"?>
<baby name="Martin">
    <rank year="1900">66</rank>
    <rank year="1910">79</rank>
```
上部网页部分被截断，可见粉色柱图与 W3C XHTML 1.1、W3C CSS 图标。



<!-- slide: 29 -->

## 总结

- 同步 vs. 异步
- XMLHttpRequest
- Prototype 的 Ajax
  - Ajax.Request, Ajax.Updater
- Ajax 的限制
  - SOP, 最多同时2条请求
- 调试 Ajax

<!-- slide: 30 -->

## 练习

- 在单个页面上编写一个简单的 Ajax 待办事项列表应用.
  - 使用 <div id=“to-do”></div> 元素封装所有的HTML元素
  - 一个用于添加新项目的表单和一个展示所有项目的列表
  - “select all”, “deselect all”, “remove”的按钮
  - 当点击“add”按钮时, 新的待办事项会使用Ajax的技术加入到列表的最底部
    - 创建一个php脚本生成新待办事项的html碎片 (类似<li>YOUR_NEW_TO-DO_ITEM</li> )
    - 修改onclick 句柄使用prototype.js中的Ajax.Request发送一个XMLHttpRequest
      - 该使用哪个“method”, “GET” 还是“POST”?
      - “onSuccess”, “onFailure”, “onException”
    - 使用Ajax.Updater重写这个句柄

<!-- slide: 31 -->

## 阅读材料

- W3C XMLHttpRequest 规范http://www.w3.org/TR/XMLHttpRequest
- W3School XMLHttpRequest 参考http://www.w3schools.com/dom/dom_http.asp
- W3School Ajax 指南http://www.w3schools.com/ajax/default.asp
- Google Code University Ajax 指南http://code.google.com/edu/ajax/tutorials/ajax-tutorial.html
- Prototype Learning Center http://www.prototypejs.org/learn
- Developer Notes for prototype.js http://www.sergiopereira.com/articles/prototype.js.html

<!-- slide: 32 -->



Web 2.0概念图：
- 数据/内容：Hard to Recreate Data，Enrichment & Annotation，Copyrighted & IP Content，Unique Formulas，Software That Gets Better The More People Use it。
- 界面与服务：Face（HTML, Ajax, Flash, etc.）；OpenSim；Services/API（RSS, REST, SOAP, JSON, etc.）；user control、small pieces、permalinks。
- 用户及交互：people、World-Wide Web；各层与人通过 HTTP/TCP stream 进行 two-way interaction（双向交互）；数据通过 HTTP 连接服务及 mash-up。
- 特征关键词：trust、tagging、beta、unintended uses、user contributions、effortless scalability、radical decentralization、customer self-service、mass service of micromarkets、software as a service、right to remix、participation。
- 应用/技术示例：blogs、wikis、VOIP、podcasting、filtering、sharing、social search、collaboration、social bookmarking、RIAs、Ajax、SSE、RoR、BitTorrent、KatrinaList、Wikipedia、Skype。


- 谢谢!
