---
source_id: web-frontend-fundamentals-018
course_id: web_frontend_fundamentals
title: "Lecture 8 Object-Oriented JavaScript"
original_file: "学科资料/web开发前端技术基础/ppt/Lecture 8 Object-Oriented JavaScript.ppt"
document_role: note
year: 
locator_type: slide
---

# Lecture 8 Object-Oriented JavaScript

<!-- slide: 1 -->

## Lecture 8 面向对象的JavaScript

<!-- slide: 2 -->

## 概要

- 学习工具
- 对象和函数
- 构造函数和原型
- 基础
- 多态

<!-- slide: 3 -->

## 学习工具– Firebug



Firebug 控制台（Inspect / Clear / Profile；Console、HTML、CSS、Script、DOM、Net）：
```javascript
>>> var a = 1;
>>> a
1
>>> console.log({a: 1});
Object a=1
>>> "Wow"
```



<!-- slide: 4 -->

## 学习工具– JavaScript shell

- 使用书签版本的shell: 命令会在所打开的页面中执行
  - https://www.squarefree.com/bookmarklets/webdevel.html


JavaScript Shell 1.4 – Mozilla Firefox（地址栏 `http://scholar.google.com/schhp?hl=en&tab=ws`）。

Features: autocompletion of property names with Tab, multiline input with Shift+Enter, input history with [原截图右缘裁切]。
Values and functions: ans, print(string), props(object), blink(node), clear(), load(scriptURL), scope(object).
Using bookmarklet version of shell: commands will run in opener's context.
```javascript
var a = 1;
a
1
props(document);
```
Methods of prototype: addBinding, adoptNode, appendChild, captureEvents, clear, cloneNode, close, [右缘裁切]。
Fields of prototype: ATTRIBUTE_NODE, CDATA_SECTION_NODE, COMMENT_NODE, DOCUMENT_FRAGM…
Unreachables of prototype: domConfig.



<!-- slide: 5 -->

## 概要

- 学习工具
- 对象和函数
- 构造函数和原型
- 继承
- 多态

<!-- slide: 6 -->

## JavaScript != Java

- 类似C语言的语法
- 类（Classes）          
- 数据类型:
  - 原始的:
    - 数字类型– 1, 3, 1001, 11.12, 2e+3
    - 字符串– "a", "stoyan", "0"
    - 布尔类型– true | false
    - 空（null）
    - 未定义
  - 对象: 一切都是对象 …

<!-- slide: 7 -->

## 对象

- 每一个对象实际上都是一个内部哈希表 (键: 值)
- 当一个属性是函数时我们称之为方法
- var obj = {};
- obj.name = 'my object';
- obj.shiny = true;
- var obj = {
- shiny: true,
- isShiny: function() {
- return this.shiny;
- }
- };
- obj.isShiny(); // true

<!-- slide: 8 -->

## 对象字面量

- 键-值对 (Key-value)
- 用逗号分隔
- 被花括号包裹
- {a: 1, b: "test"}

<!-- slide: 9 -->

## 数组

- 数组也是对象
- 自动增加属性
- 一些有用的方法
- 数组字面量
- >>> var a = [1,3,2];
- >>> a[0]
- 1
- >>> typeof a
- "object"
- var array = [
- "Square",
- "brackets",
- "wrap",
- "the",
- "comma-delimited",
- "elements"
- ];

<!-- slide: 10 -->

## JavaScript对象表示法(JSON)

- 对象字面量+ 数组字面量
- 对象序列化 ,  在保存跟传送对象 时很有用
- 一个 JSON 字符串可以通过eval() 函数实例化
- {"num": 1, "str": "abc", "arr": [1,2,3]}
- var jsonStr = '{"num": 1, "str": "abc", "arr": [1,2,3]}‘;
- obj = eval(jsonStr);

<!-- slide: 11 -->

## JSON 简介


JSON: JavaScript Object Notation（JavaScript 对象标记法）。

JSON 是一种存储和交换数据的语法。

JSON 是通过 JavaScript 对象标记法书写的文本。




## 交换数据
当数据在浏览器与服务器之间进行交换时，这些数据只能是文本。

JSON 属于文本，并且我们能够把任何 JavaScript 对象转换为 JSON，然后将 JSON 发送到服务器。

我们也能把从服务器接收到的任何 JSON 转换为 JavaScript 对象。

以这样的方式，我们能够把数据作为 JavaScript 对象来处理，无需复杂的解析和转译。




## 发送数据
如果您的数据存储在 JavaScript 对象中，您可以把该对象转换为 JSON，然后将其发送到服务器。




```javascript
var myObj = { name:"Bill Gates", age:62, city:"Seattle" };
var myJSON = JSON.stringify(myObj);
window.location = "demo_json.php?x=" + myJSON;
```


- JSON

<!-- slide: 12 -->



## 接收数据
如果您以 JSON 格式接收到数据，您能够将其转换为 JavaScript 对象：




```javascript
var myJSON = '{ "name":"Bill Gates", "age":62, "city":"Seattle" }';
var myObj = JSON.parse(myJSON);
document.getElementById("demo").innerHTML = myObj.name;
```




## 存储数据
在存储数据时，数据必须是某种具体的格式，并且无论您选择在何处存储它，文本永远是合法格式之一。

JSON 让 JavaScript 对象存储为文本成为可能。




```javascript
//存储数据:
myObj = { name:"Bill Gates", age:62, city:"Seattle" };
myJSON = JSON.stringify(myObj);
localStorage.setItem("testJSON", myJSON);

//接收数据:
text = localStorage.getItem("testJSON");
obj = JSON.parse(text);
document.getElementById("demo").innerHTML = obj.name;
```




## 什么是 JSON?
- JSON 指的是 JavaScript 对象标记法（JavaScript Object Notation）
- JSON 是一种轻量级的数据交换格式
- JSON 具有自我描述性且易于理解
- JSON 独立于语言*




JSON 使用 JavaScript 语法，但是 JSON 格式是纯文本的。

文本可被任何编程语言作为数据来读取和使用。

JSON 格式最初由 Douglas Crockford 提出。




## 为什么使用 JSON?
因为 JSON 格式仅仅是文本，它能够轻松地在服务器浏览器之间传输，并用作任何编程语言的数据格式。


- JSON

<!-- slide: 13 -->

## 函数

- 函数是对象
  - 拥有属性
  - 拥有方法
  - 可以被复制，删除，扩充...
  - 特征 : 可调用（invokable）
- function say(what) {
- return what;
- }
- var say = function(what) {
- return what;
- };
- var say = function say(what) {
- return what;
- };

<!-- slide: 14 -->

## 函数是对象

- >>> say.length
- 1
- >>> say.name
- "boo"
- >>> var tell = say;
- >>> tell("doodles")
- "doodles"
- >>> tell.call(null, "moo!");
- "moo!"

<!-- slide: 15 -->

## 返回值

- 所有的函数总是返回一个值
- 如果函数没有显式返回一个值, 它返回的是未定义值(undefined)
- 函数可以返回对象,包括其它函数

<!-- slide: 16 -->

## 概要

- 学习工具
- 对象和函数
- 构造函数和原型
- 继承
- 多态

<!-- slide: 17 -->

## 构造函数

- 当使用 new创建时, 函数将返回一个this对象
- 在它返回之前，你可以修改  this 对象
- 命名约定 : 	  构造函数： MyConstructor ；
- 函数：	myFunction  .
- var Person = function(name) {
- this.name = name;
- this.getName = function() {
- return this.name;
- };
- };
- var me = new Person("Stoyan");
- me.getName(); // "Stoyan"

<!-- slide: 18 -->

## 构造函数属性

- >>> function Person(){};
- >>> var jo = new Person();
- >>> jo.constructor === Person
- true
- >>> var o = {};
- >>> o.constructor === Object
- true
- >>> [1,2].constructor === Array
- true

<!-- slide: 19 -->

## 内置构造函数

- Object
- Array
- Function
- RegExp ：RegExp 对象表示正则表达式，它是对字符串执行模式匹配的强大工具。
- Number
- String
- Boolean
- Date
- Error, SyntaxError, ReferenceError…

<!-- slide: 20 -->

## 约定

| 使用这个方法 | 而不是这种方法 |
|---|---|
| var o = {}; | var o = new Object(); |
| var a = []; | var a = new Array(); |
| var re = /[a-z]/gmi; | var re = new RegExp(<br>    '[a-z]', 'gmi'); |
| var fn = function(a, b){<br>  return a + b;<br>} | var fn = new Function(<br>'a, b','return a+b'); |

<!-- slide: 21 -->

## 原型

- prototype 是函数对象的一个特殊属性
- prototype 不是指我们使用的JavaScript 工具包
- 扩充 prototype
- 重写 prototype
- >>> var boo = function(){};
- >>> typeof boo.prototype
- "object"
- >>> boo.prototype.a = 1;
- >>> boo.prototype.sayAh = function(){};
- >>> boo.prototype ={a: 1, b: 2};

<!-- slide: 22 -->

## prototype属性的使用

- 当一个函数被调用时， prototype 作为构造函数被使用
- var Person = function(name) {
- this.name = name;
- };
- Person.prototype.say = function(){
- return this.name;
- };
- >>> var dude = new Person('dude');
- >>> dude.name;
- "dude"
- >>> dude.say();
- "dude"
- say() 是 prototype对象的一个属性，但它却像dude对象的属性一样被使用

<!-- slide: 23 -->

## 自带属性 vs. prototype包含的属性

- isPrototypeOf()
- >>> dude.hasOwnProperty('name');
- true
- >>> dude.hasOwnProperty('say');
- false
- >>> Person.prototype.isPrototypeOf(dude);
- true
- >>> Object.prototype.isPrototypeOf(dude);
- true

<!-- slide: 24 -->

## __proto__

- 对象有一个隐式链接，链接到创建它们的对象的构造函数的 prototype
- >>> dude.__proto__.hasOwnProperty('say')
- true
- >>> dude.prototype
- ??? // Trick question
- >>> dude.__proto__.__proto__.hasOwnProperty('toString')
- true

<!-- slide: 25 -->

## __proto__ 链

- >>> typeof dude.numlegs
- "undefined"
- >>> Person.prototype.numlegs = 2;
- >>> dude.numlegs
- 2
- 这是一条生存链
JavaScript 原型链示意：对象 A 内部 `__proto__` 指向对象 B，B 的 `__proto__` 指向对象 C，C 的 `__proto__` 继续指向后续原型（…）。

<!-- slide: 26 -->

## 概要

- 学习工具
- 对象和函数
- 构造函数和原型
- 继承
- 多态

<!-- slide: 27 -->

## 怎样实现?

- function NormalObject() { //  父构造函数
- this.name = 'normal';
- this.getName = function() {
- return this.name;
- };
- }
- function PreciousObject(){ //  子构造函数
- this.shiny = true;
- this.round = true;
- }
- /***  我们如何实现下面这个? ***/
- var crystal_ball = new PreciousObject();
- crystal_ball.name = 'Crystal Ball.';
- crystal_ball.round; // true
- crystal_ball.getName(); // "Crystal Ball."

<!-- slide: 28 -->

## 通过复制实现对象的继承

- //  两个对象
- var shiny = {
- shiny: true,
- round: true
- };
- var normal = {
- name: 'name me',
- getName: function() {
- return this.name;
- }
- };
- // 继承功能函数
- function extend(parent, child){
- for (var i in parent) {
- child[i] = parent[i];
- }
- }
- // 通过复制的继承
- extend(normal, shiny);
- shiny.getName(); // "name me”

<!-- slide: 29 -->

## 原型的继承

- function object(o) {
- function F(){}
- F.prototype = o;
- return new F();
- }
- >>> var parent = {a: 1};
- >>> var child = object(parent);
- >>> child.a;
- 1
- >>> child.hasOwnProperty(a);
- false
- 产生对象

<!-- slide: 30 -->

## 概要

- 学习工具
- 对象和函数
- 构造函数 和原型
- 继承
- 多态

<!-- slide: 31 -->

## JavaScript 是面向对象的语言?

- 肯定是!
- 面向对象 不是 面向类
  - 封装
  - 继承
  - 多态 – 因为JavaScript 是一种动态语言, 多态很容易实现也很常见 .
  - 两种常见的多态:
    - 运行时替换
    - 载入时分支
- 它比Java 和C++这些编译型语言更具有动态性

<!-- slide: 32 -->

## 载入时分支

- var getXHR = function () {
- if (window.XMLHttpRequest) {
- return function () {
- // 返回一个标准的XHR实例
- };
- }
- else {
- return function () {
- // 返回一个浏览器的XHR实例
- };
- }
- }(); // 注意: 父对象触发自我调用

<!-- slide: 33 -->

## 运行时替换

- var documentListFactory = function () {
- var out = []; // 只是一个简单的数组
- // 重写默认的.push()方法
- out.push = function (document) {
- Array.prototype.push.call(out, {
- document  : document,
- timestamp : new Date().getTime()
- });
- };
- return out;
- };

<!-- slide: 34 -->

## 总结

- 学习工具
  - Firebug
- 对象和函数
  - JavaScript != Java
  - 对象字面量, 数组字面量, JSON
  - 函数: 对象, 可调用, 返回值
- 构造函数和原型( Prototype)
  - 构造函数 , 构造函数属性
  - 内置构造函数 , 约定
  - 原型, __proto__ 链
- 继承
  - 通过复制, 原型的
- 多态
  - 载入时分支, 运行时替换

<!-- slide: 35 -->

## 练习

- 在Firebug控制台中用JavaScript编写代码定义Employee , Manager , 和Secretary 的类
  - 每个Employee拥有名字和薪水
  - 每个 Manager 都是 Employee, 并且管理一组其他的Employees
  - 每个 Secretary  都是Employee, 并为Manager 工作
- 给这些类添加方法
  - 每个Employee 有一个show()方法，以字符串的形式返回自己 的名字和薪水
  - 每个 Manager 有一个 getInferiors()方法，返回他的下属
  - 每个Secretary 有一个getSuperior()方法， 返回他的老板
- 尝试使用两种不同的继承方式, 复制和原型

<!-- slide: 36 -->

## 进阶阅读

- JavaScript介绍
- http://en.wikipedia.org/wiki/JavaScript
- W3Schools JavaScript 教程http://www.w3schools.com/js/default.asp
- Mozilla Developer Center JavaScript 文档https://developer.mozilla.org/en/javascript
- JavaScript面向对象编程 ，作者Mike Koss http://mckoss.com/jscript/object.htm
- JavaScript面向对象编程 Part 1 http://articles.sitepoint.com/article/oriented-programming-1
- JavaScript面向对象编程 Part 2 http://articles.sitepoint.com/article/oriented-programming-2

<!-- slide: 37 -->



Web 2.0概念图：
- 数据/内容：Hard to Recreate Data，Enrichment & Annotation，Copyrighted & IP Content，Unique Formulas，Software That Gets Better The More People Use it。
- 界面与服务：Face（HTML, Ajax, Flash, etc.）；OpenSim；Services/API（RSS, REST, SOAP, JSON, etc.）；user control、small pieces、permalinks。
- 用户及交互：people、World-Wide Web；各层与人通过 HTTP/TCP stream 进行 two-way interaction（双向交互）；数据通过 HTTP 连接服务及 mash-up。
- 特征关键词：trust、tagging、beta、unintended uses、user contributions、effortless scalability、radical decentralization、customer self-service、mass service of micromarkets、software as a service、right to remix、participation。
- 应用/技术示例：blogs、wikis、VOIP、podcasting、filtering、sharing、social search、collaboration、social bookmarking、RIAs、Ajax、SSE、RoR、BitTorrent、KatrinaList、Wikipedia、Skype。


- Thank you!
