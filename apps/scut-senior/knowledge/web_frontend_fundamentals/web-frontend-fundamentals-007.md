---
source_id: web-frontend-fundamentals-007
course_id: web_frontend_fundamentals
title: "Lecture 14+Pragmatic+XML"
original_file: "学科资料/web开发前端技术基础/ppt/Lecture 14+Pragmatic+XML.ppt"
document_role: note
year: 
locator_type: slide
---

# Lecture 14+Pragmatic+XML

<!-- slide: 1 -->

## Lecture 14 实用的XML

<!-- slide: 2 -->

## 概要

- XML 基础
- XML 和  Ajax
- XML编程

<!-- slide: 3 -->

## 什么是XML?

- XML(可扩展标记语言 ): 一个创造标记语言的“骨架”
- 其实你已经见识过了!
  - 语法与XHTML的相同:
- XML编写说明:
  - 标签名 		在 XHTML中: h1, div, img, 等等.
  - 属性名 		在XHTML中: id/class, src, href, 等等 .
  - 它们协调配合的规则			在XHTML中:  如内联和 块级元素
- 以人们可读的格式来显示复杂的数据
  - “自我描述的数据"


```xml
<element attribute="value">content</element>
```



<!-- slide: 4 -->

## 剖析XML 文件

- 以首标签<?xml ... ?>开始 (“开头")
- 有一个简单的根元素 (在这个例子中是 note)
- 标签,属性,和注释的语法类似 XHTML


```xml
<?xml version="1.0" encoding="UTF-8"?>   <!-- XML prolog -->
<note>   <!-- root element -->
  <to>Tove</to>
  <from>Jani</from>   <!-- element ("tag") -->
  <subject>Reminder</subject>   <!-- content of element -->
  <message language="english">   <!-- attribute and its value -->
    Don't forget me this weekend!
  </message>
</note>
```



<!-- slide: 5 -->

## XML基础 - 简介



XML 被设计用来传输和存储数据。

HTML 被设计用来显示数据。




## 什么是 XML?
- XML 指可扩展标记语言（EXtensible Markup Language）
- XML 是一种标记语言，很类似 HTML
- XML 的设计宗旨是传输数据，而非显示数据
- XML 标签没有被预定义。您需要自行定义标签。
- XML 被设计为具有自我描述性。
- XML 是 W3C 的推荐标准




## XML 与 HTML 的主要差异
XML 不是 HTML 的替代。
XML 和 HTML 为不同的目的而设计：
XML 被设计为传输和存储数据，其焦点是数据的内容。
HTML 被设计用来显示数据，其焦点是数据的外观。
HTML 旨在显示信息，而 XML 旨在传输信息。




## XML 仅仅是纯文本
XML 没什么特别的。它仅仅是纯文本而已。有能力处理纯文本的软件都可以处理 XML。
不过，能够读懂 XML 的应用程序可以有针对性地处理 XML 的标签。标签的功能性意义依赖于应用程序的特性。




## 没有任何行为的 XML
**XML 是不作为的。**

也许这有点难以理解，但是 XML 不会做任何事情。XML 被设计用来结构化、存储以及传输信息。

下面是 John 写给 George 的便签，存储为 XML：
```xml
<note>
<to>George</to>
<from>John</from>
<heading>Reminder</heading>
<body>Don't forget the meeting!</body>
</note>
```
上面的这条便签具有自我描述性。它拥有标题以及留言，同时包含了发送者和接受者的信息。


- 但是，这个 XML 文档仍然没有做任何事情。它仅仅是包装在 XML 标签中的纯粹的信息。我们需要编写软件或者程序，才能传送、接收和显示出这个文档。

<!-- slide: 6 -->

## XML基础 - 简介



## 通过 XML 您可以发明自己的标签
上例中的标签没有在任何 XML 标准中定义过（比如 `<to>` 和 `<from>`）。这些标签是由文档的创作者发明的。
这是因为 XML 没有预定义的标签。
在 HTML 中使用的标签（以及 HTML 的结构）是预定义的。HTML 文档只使用在 HTML 标准中定义过的标签（比如 `<p>`、`<h1>` 等等）。
XML 允许创作者定义自己的标签和自己的文档结构。




## XML 不是对 HTML 的替代
**XML 是对 HTML 的补充。**
XML 不会替代 HTML，理解这一点很重要。在大多数 web 应用程序中，XML 用于传输数据，而 HTML 用于格式化并显示数据。
对 XML 最好的描述是：
**XML 是独立于软件和硬件的信息传输工具。**




## XML 是 W3C 的推荐标准
可扩展标记语言（XML）于 1998 年 2 月 10 日成为 W3C 的推荐标准。
如需有关 W3C XML 活动的更多信息，请访问我们的 W3C 教程。




## XML 无所不在
当我们看到 XML 标准突飞猛进的开发进度，以及大批的软件开发商采用这个标准的日新月异的速度时，真的是不禁感叹这真是令人叹为观止。
目前，XML 在 Web 中起到的作用不会亚于一直作为 Web 基石的 HTML。
XML 无所不在。XML 是各种应用程序之间进行数据传输的最常用的工具，并且在信息存储和描述领域变得越来越流行。



<!-- slide: 7 -->

## 使用XML

- XML 的数据可以来自网络上的许多资源:
  - Web服务器 以XML 文件的形式保存数据
  - 数据库有时以XML的形式返回查询字符串
  - 网络服务 使用XML进行通信
- XML 事实上是交换数据的通用格式
- XML 语言被用于 音乐 ,  数学 , 向量图  等方面
- 广泛使用 : RSS，用于新闻订阅& 传播

<!-- slide: 8 -->

## XML基础 - 用途

XML 应用于 web 开发的许多方面，常用于简化数据的存储和共享。


## XML 把数据从 HTML 分离
如果你需要在 HTML 文档中显示动态数据，那么每当数据改变时将花费大量的时间来编辑 HTML。
通过 XML，数据能够存储在独立的 XML 文件中。这样你就可以专注于使用 HTML 进行布局和显示，并确保修改底层数据不再需要对 HTML 进行任何的改变。
通过使用几行 JavaScript，你就可以读取一个外部 XML 文件，然后更新 HTML 中的数据内容。




## XML 简化数据共享
在真实的世界中，计算机系统和数据使用不兼容的格式来存储数据。
XML 数据以纯文本格式进行存储，因此提供了一种独立于软件和硬件的数据存储方法。
这让创建不同应用程序可以共享的数据变得更加容易。




## XML 简化数据传输
通过 XML，可以在不兼容的系统之间轻松地交换数据。
对开发人员来说，其中一项最费时的挑战一直是在因特网上的不兼容系统之间交换数据。
由于可以通过各种不兼容的应用程序来读取数据，以 XML 交换数据降低了这种复杂性。




## XML 简化平台的变更
升级到新的系统（硬件或软件平台），总是非常费时的。必须转换大量的数据，不兼容的数据经常会丢失。
XML 数据以文本格式存储。这使得 XML 在不损失数据的情况下，更容易扩展或升级到新的操作系统、新应用程序或新的浏览器。



<!-- slide: 9 -->

## XML基础 - 用途



## XML 使您的数据更有用
由于 XML 独立于硬件、软件以及应用程序，XML 使您的数据更可用，也更有用。
不同的应用程序都能够访问您的数据，不仅仅在 HTML 页中，也可以从 XML 数据源中进行访问。
通过 XML，您的数据可供各种阅读设备使用（手持的计算机、语音设备、新闻阅读器等），还可以供盲人或其他残障人士使用。




## XML 用于创建新的 Internet 语言
很多新的 Internet 语言是通过 XML 创建的：
其中的例子包括：
- XHTML - 最新的 HTML 版本
- WSDL - 用于描述可用的 web service
- WAP 和 WML - 用于手持设备的标记语言
- RSS - 用于 RSS feed 的语言
- RDF 和 OWL - 用于描述资源和本体
- SMIL - 用于描述针对 web 的多媒体




## 假如开发人员都是理性的
**假如他们都是理性的，就让未来的应用程序使用 XML 来交换数据吧。**
未来也许会出现某种字处理软件、电子表格程序以及数据库，它们可以使用纯文本格式读取彼此的数据，而不需要使用任何的转换程序。



<!-- slide: 10 -->

## XML的利弊

- 优点 :
  - 容易阅读(对人类跟计算机)
  - 标准的格式使自动化操作变得简单
  - 不用为新类型的数据白费力气重复做工
  - 国际化的, 作业平台独立的, 开源／免费标准
  - 能表示几乎所有常见数据类型(记录, 表, 树tree)
- 缺点　:
  - 庞大的 语法/结构使存储文件变得很大; 可能会降低性能
    - 例子: 　MathML语言中的二次公式
  - 在一个好的XML格式中插入数据可能会很困难

<!-- slide: 11 -->

## 在XML中，什么是合法标签?

- 你想要的任何标签!
- 例子:
  - 一条邮件信息可能用到名字叫to, from, subject的标签
  - 图书馆可能用到叫book, title, author的标签
- 当设计XML文件时, 你要自己选择能最好地表示数据的标签和属性
- 经验法则: 数据=标签, 　元数据= 属性

<!-- slide: 12 -->

## Doctype和Schema

- 个人特色的XML “规则说明书 "
  - 列出哪些标签跟属性在语言中是有效的, 以及它们如何一起使用
- 用来验证XML 文件，以确保它们遵守你的规则
  - W3C HTML 验证器使用XHTML 文档类型来验证你的 HTML代码
- 获取更多信息:
  - 文档类型描述(DTD) (“文档类型")
  - W3C XML Schema
- 可选的 — 如果你没定义的话 , 在现有的标准的XML语法之外，就没有其它规则了

<!-- slide: 13 -->

## 概要

- XML基础
- XML 和 Ajax
- 使用XML编程

<!-- slide: 14 -->

## XML基础 - 树结构

XML 文档形成了一种树结构，它从“根部”开始，然后扩展到“枝叶”。


## 一个 XML 文档实例
XML 使用简单的具有自我描述性的语法：
```xml
<?xml version="1.0" encoding="ISO-8859-1"?>
<note>
<to>George</to>
<from>John</from>
<heading>Reminder</heading>
<body>Don't forget the meeting!</body>
</note>
```




第一行是 XML 声明。它定义 XML 的版本（1.0）和所使用的编码（ISO-8859-1 = Latin-1/西欧字符集）。

下一行描述文档的根元素（像在说：“本文档是一个便签”）：




接下来 4 行描述根的 4 个子元素（to, from, heading 以及 body）：
```xml
<to>George</to>
<from>John</from>
<heading>Reminder</heading>
<body>Don't forget the meeting!</body>
```


最后一行定义根元素的结尾：


## XML 文档形成一种树结构

XML 文档必须包含根元素。该元素是所有其他元素的父元素。

XML 文档中的元素形成了一棵文档树。这棵树从根部开始，并扩展到树的最底端。

所有元素均可拥有子元素：

```xml
<root>
  <child>
    <subchild>.....</subchild>
  </child>
</root>
```

父、子以及同胞等术语用于描述元素之间的关系。父元素拥有子元素。相同层级上的子元素成为同胞（兄弟或姐妹）。

所有元素均可拥有文本内容和属性（类似 HTML 中）。



<!-- slide: 15 -->

## XML DOM 树状结构

- <?xml version="1.0" encoding="UTF-8"?> <categories> 	<category>children</category> 			<category>computers</category> ... </categories>
`ajax.responseXML` 的 `firstChild` 是 `<categories>`；其 `firstChild` 是空白文本节点 `"    "`；其 `nextSibling` 是 `<category>`，该节点文字为 `"children"`；接着的 `nextSibling` 是换行空白文本节点 `" \n "`，其 `nextSibling` 是另一个 `<category>`，文字为 `"computers"`；下方还有其他同胞节点。
- XML标签有一个树结构
- DOM 节点有父节点，子节点，兄弟节点

<!-- slide: 16 -->

## XML基础 - 树结构



```xml
<bookstore>
  <book category="COOKING">
    <title lang="en">Everyday Italian</title>
    <author>Giada De Laurentiis</author>
    <year>2005</year>
    <price>30.00</price>
  </book>
  <book category="CHILDREN">
    <title lang="en">Harry Potter</title>
    <author>J K. Rowling</author>
    <year>2005</year>
    <price>29.99</price>
  </book>
  <book category="WEB">
    <title lang="en">Learning XML</title>
    <author>Erik T. Ray</author>
    <year>2003</year>
    <price>39.95</price>
  </book>
</bookstore>
```


根元素 `<bookstore>` 是 `<book>` 的父元素，`<book>` 是其子元素。`<book>` 具有属性 `category`，其四个同级子元素：`<title>`（属性 `lang`，文本 `Harry Potter`）、`<author>`（文本 `J K. Rowling`）、`<year>`（文本 `2005`）、`<price>`（文本 `29.99`）。


例子中的根元素是 `<bookstore>`。文档中的所有 `<book>` 元素都被包含在 `<bookstore>` 中。

`<book>` 元素有4个子元素：`<title>`、`<author>`、`<year>`、`<price>`。



<!-- slide: 17 -->

## XML基础 - 语法规则

XML 的语法规则很简单，且很有逻辑。这些规则很容易学习，也很容易使用。


## 所有 XML 元素都须有关闭标签

在 HTML，经常会看到没有关闭标签的元素：

```html
<p>This is a paragraph
<p>This is another paragraph
```

在 XML 中，省略关闭标签是非法的。所有元素都必须有关闭标签：

```xml
<p>This is a paragraph</p>
<p>This is another paragraph</p>
```




## XML 标签对大小写敏感

XML 元素使用 XML 标签进行定义。

XML 标签对大小写敏感。在 XML 中，标签 `<Letter>` 与标签 `<letter>` 是不同的。

必须使用相同的大小写来编写打开标签和关闭标签：

```xml
<Message>这是错误的。</message>

<message>这是正确的。</message>
```




## XML 必须正确地嵌套

在 HTML 中，常会看到没有正确嵌套的元素：

```html
<b><i>This text is bold and italic</b></i>
```

在 XML 中，所有元素都必须彼此正确地嵌套：

```xml
<b><i>This text is bold and italic</i></b>
```




## XML 文档必须有根元素

XML 文档必须有一个元素是所有其他元素的父元素。该元素称为根元素。

```xml
<root>
  <child>
    <subchild>.....</subchild>
  </child>
</root>
```



<!-- slide: 18 -->

## XML基础 - 语法规则



## XML 的属性值须加引号

与 HTML 类似，XML 也可拥有属性（名称/值的对）。

在 XML 中，XML 的属性值须加引号。请研究下面的两个 XML 文档。第一个是错误的，第二个是正确的：

```xml
<note date=08/08/2008>
<to>George</to>
<from>John</from>
</note>
```

```xml
<note date="08/08/2008">
<to>George</to>
<from>John</from>
</note>
```

在第一个文档中的错误是，note 元素中的 date 属性没有加引号。




## 实体引用

在 XML 中，一些字符拥有特殊的意义。

如果你把字符“<”放在 XML 元素中，会发生错误，这是因为解析器会把它当作新元素的开始。

这样会产生 XML 错误：

```xml
<message>if salary < 1000 then</message>
```

为了避免这个错误，请用实体引用来代替“<”字符：

```xml
<message>if salary &lt; 1000 then</message>
```




在 XML 中，有5个预定义的实体引用：

| 实体引用 | 字符 | 含义 |
|---|---|---|
| `&lt;` | `<` | 小于 |
| `&gt;` | `>` | 大于 |
| `&amp;` | `&` | 和号 |
| `&apos;` | `'` | 单引号 |
| `&quot;` | `"` | 引号 |

注释：在 XML 中，只有字符“<”和“&”确实是非法的。大于号是合法的，但是用实体引用来代替它是一个好习惯。



<!-- slide: 19 -->

## XML基础 - 语法规则



## XML 中的注释

在 XML 中编写注释的语法与 HTML 的语法很相似：

```xml
<!-- This is a comment -->
```




## 在 XML 中，空格会被保留

HTML 会把多个连续的空格字符裁减（合并）为一个：

```text
HTML:  Hello          my name is David.
输出： Hello my name is David.
```

在 XML 中，文档中的空格不会被删节。




## XML 以 LF 存储换行

在 Windows 应用程序中，换行通常以一对字符来存储：回车符（CR）和换行符（LF）。这对字符与打字机设置新行的动作有相似之处。在 Unix 应用程序中，新行以 LF 字符存储。而 Macintosh 应用程序使用 CR 来存储新行。



<!-- slide: 20 -->

## XML基础 - 元素

XML 文档包含 XML 元素。


## 什么是 XML 元素？

XML 元素指的是从（且包括）开始标签直到（且包括）结束标签的部分。

元素可包含其他元素、文本或者两者的混合物。元素也可以拥有属性。

```xml
<bookstore>
  <book category="CHILDREN">
    <title>Harry Potter</title>
    <author>J K. Rowling</author>
    <year>2005</year>
    <price>29.99</price>
  </book>
  <book category="WEB">
    <title>Learning XML</title>
    <author>Erik T. Ray</author>
    <year>2003</year>
    <price>39.95</price>
  </book>
</bookstore>
```


- 在上例中，<bookstore> 和 <book> 都拥有元素内容，因为它们包含了其他元素。<author> 只有文本内容，因为它仅包含文本。
- 在上例中，只有 <book> 元素拥有属性 (category="CHILDREN")。


## XML 命名规则

XML 元素必须遵循以下命名规则：

- 名称可以含字母、数字以及其他的字符
- 名称不能以数字或者标点符号开始
- 名称不能以字符“xml”（或者 XML、Xml）开始
- 名称不能包含空格

可使用任何名称，没有保留的字词。




## XML 元素是可扩展的

XML 元素是可扩展，以携带更多的信息。

请看下面这个 XML 例子：

```xml
<note>
<to>George</to>
<from>John</from>
<body>Don't forget the meeting!</body>
</note>
```




想象一下，之后这个 XML 文档作者又向这个文档添加了一些额外的信息：

```xml
<note>
<date>2008-08-08</date>
<to>George</to>
<from>John</from>
<heading>Reminder</heading>
<body>Don't forget the meeting!</body>
</note>
```



<!-- slide: 21 -->

## XML基础 - 元素



## 最佳命名习惯

使名称具有描述性。使用下划线的名称也很不错。

名称应当比较简短，比如：`<book_title>`，而不是：`<the_title_of_the_book>`。

避免“-”字符。如果您按照这样的方式进行命名：“first-name”，一些软件会认为你需要提取第一个单词。

避免“.”字符。如果您按照这样的方式进行命名：“first.name”，一些软件会认为“name”是对象“first”的属性。

避免“:”字符。冒号会被转换为命名空间来使用（稍后介绍）。

XML 文档经常有一个对应的数据库，其中的字段会对应 XML 文档中的元素。有一个实用的经验，即使用数据库的名称规则来命名 XML 文档中的元素。

非英语的字母比如 éòá 也是合法的 XML 元素名，不过需要留意当软件开发商不支持这些字符时可能出现的问题。



<!-- slide: 22 -->

## XML基础 - 属性



XML 元素可以在开始标签中包含属性，类似 HTML。

属性（Attribute）提供关于元素的额外（附加）信息。




## XML 属性

从 HTML，你会回忆起这个：`<img src="computer.gif">`。"src" 属性提供有关 `<img>` 元素的额外信息。

在 HTML 中（以及在 XML 中），属性提供有关元素的额外信息：

```html
<img src="computer.gif">
<a href="demo.asp">
```




属性通常提供不属于数据组成部分的信息。在下面的例子中，文件类型与数据无关，但是对需要处理这个元素的软件来说却很重要：

```xml
<file type="gif">computer.gif</file>
```




## XML 属性必须加引号

属性值必须被引号包围，不过单引号和双引号均可使用。比如一个人的性别，person 标签可以这样写：




```xml
<person sex="female">
```


或者这样也可以：


```xml
<person sex='female'>
```


如果属性值本身包含双引号，那么有必要使用单引号包围它，就像这个例子：


```xml
<gangster name='George "Shotgun" Ziegler'>
```



<!-- slide: 23 -->

## XML基础 - 属性



## XML 元素 vs. 属性

请看这些例子：

```xml
<person sex="female">
  <firstname>Anna</firstname>
  <lastname>Smith</lastname>
</person>

<person>
  <sex>female</sex>
  <firstname>Anna</firstname>
  <lastname>Smith</lastname>
</person>
```


- 在第一个例子中，sex 是一个属性。在第二个例子中，sex 则是一个子元素。两个例子均可提供相同的信息。
- 没有什么规矩可以告诉我们什么时候该使用属性，而什么时候该使用子元素。我的经验是在 HTML 中，属性用起来很便利，但是在 XML 中，您应该尽量避免使用属性。如果信息感觉起来很像数据，那么请使用子元素吧。


## 我最喜欢的方式

下面的三个 XML 文档包含完全相同的信息：

第一个例子中使用了 date 属性：

```xml
<note date="08/08/2008">
<to>George</to>
<from>John</from>
<heading>Reminder</heading>
<body>Don't forget the meeting!</body>
</note>
```




第二个例子中使用了 date 元素：

```xml
<note>
<date>08/08/2008</date>
<to>George</to>
<from>John</from>
<heading>Reminder</heading>
<body>Don't forget the meeting!</body>
</note>
```




第三个例子中使用了扩展的 date 元素（这是我的最爱）：

```xml
<note>
<date>
  <day>08</day>
  <month>08</month>
  <year>2008</year>
</date>
<to>George</to>
<from>John</from>
<heading>Reminder</heading>
<body>Don't forget the meeting!</body>
</note>
```



<!-- slide: 24 -->

## XML基础 - 属性



## 避免 XML 属性？

因使用属性而引起的一些问题：

- 属性无法包含多重的值（元素可以）
- 属性无法描述树结构（元素可以）
- 属性不易扩展（为未来的变化）
- 属性难以阅读和维护

请尽量使用元素来描述数据。而仅仅使用属性来提供与数据无关的信息。

不要做这样的蠢事（这不是 XML 应该被使用的方式）：

```xml
<note day="08" month="08" year="2008"
to="George" from="John" heading="Reminder"
body="Don't forget the meeting!">
</note>
```




## 针对元数据的 XML 属性

有时候会向元素分配 ID 引用。这些 ID 索引可用于标识 XML 元素，它起作用的方式与 HTML 中 ID 属性是一样的。




```xml
<messages>
  <note id="501">
    <to>George</to>
    <from>John</from>
    <heading>Reminder</heading>
    <body>Don't forget the meeting!</body>
  </note>
  <note id="502">
    <to>John</to>
    <from>George</from>
    <heading>Re: Reminder</heading>
    <body>I will not</body>
  </note>
</messages>
```


- 上面的 ID 仅仅是一个标识符，用于标识不同的便签。它并不是便签数据的组成部分。
- 在此我们极力向您传递的理念是：元数据（有关数据的数据）应当存储为属性，而数据本身应当存储为元素。

<!-- slide: 25 -->

## XML基础 - 树结构



```xml
<bookstore>
  <book category="COOKING">
    <title lang="en">Everyday Italian</title>
    <author>Giada De Laurentiis</author>
    <year>2005</year>
    <price>30.00</price>
  </book>
  <book category="CHILDREN">
    <title lang="en">Harry Potter</title>
    <author>J K. Rowling</author>
    <year>2005</year>
    <price>29.99</price>
  </book>
  <book category="WEB">
    <title lang="en">Learning XML</title>
    <author>Erik T. Ray</author>
    <year>2003</year>
    <price>39.95</price>
  </book>
</bookstore>
```


根元素 `<bookstore>` 是 `<book>` 的父元素，`<book>` 是其子元素。`<book>` 具有属性 `category`，其四个同级子元素：`<title>`（属性 `lang`，文本 `Harry Potter`）、`<author>`（文本 `J K. Rowling`）、`<year>`（文本 `2005`）、`<price>`（文本 `29.99`）。


例子中的根元素是 `<bookstore>`。文档中的所有 `<book>` 元素都被包含在 `<bookstore>` 中。

`<book>` 元素有4个子元素：`<title>`、`<author>`、`<year>`、`<price>`。



<!-- slide: 26 -->

## XML基础 - 语法规则

XML 的语法规则很简单，且很有逻辑。这些规则很容易学习，也很容易使用。


## 所有 XML 元素都须有关闭标签

在 HTML，经常会看到没有关闭标签的元素：

```html
<p>This is a paragraph
<p>This is another paragraph
```

在 XML 中，省略关闭标签是非法的。所有元素都必须有关闭标签：

```xml
<p>This is a paragraph</p>
<p>This is another paragraph</p>
```




## XML 标签对大小写敏感

XML 元素使用 XML 标签进行定义。

XML 标签对大小写敏感。在 XML 中，标签 `<Letter>` 与标签 `<letter>` 是不同的。

必须使用相同的大小写来编写打开标签和关闭标签：

```xml
<Message>这是错误的。</message>

<message>这是正确的。</message>
```




## XML 必须正确地嵌套

在 HTML 中，常会看到没有正确嵌套的元素：

```html
<b><i>This text is bold and italic</b></i>
```

在 XML 中，所有元素都必须彼此正确地嵌套：

```xml
<b><i>This text is bold and italic</i></b>
```




## XML 文档必须有根元素

XML 文档必须有一个元素是所有其他元素的父元素。该元素称为根元素。

```xml
<root>
  <child>
    <subchild>.....</subchild>
  </child>
</root>
```



<!-- slide: 27 -->

## XML基础 - 语法规则



## XML 的属性值须加引号

与 HTML 类似，XML 也可拥有属性（名称/值的对）。

在 XML 中，XML 的属性值须加引号。请研究下面的两个 XML 文档。第一个是错误的，第二个是正确的：

```xml
<note date=08/08/2008>
<to>George</to>
<from>John</from>
</note>
```

```xml
<note date="08/08/2008">
<to>George</to>
<from>John</from>
</note>
```

在第一个文档中的错误是，note 元素中的 date 属性没有加引号。




## 实体引用

在 XML 中，一些字符拥有特殊的意义。

如果你把字符“<”放在 XML 元素中，会发生错误，这是因为解析器会把它当作新元素的开始。

这样会产生 XML 错误：

```xml
<message>if salary < 1000 then</message>
```

为了避免这个错误，请用实体引用来代替“<”字符：

```xml
<message>if salary &lt; 1000 then</message>
```




在 XML 中，有5个预定义的实体引用：

| 实体引用 | 字符 | 含义 |
|---|---|---|
| `&lt;` | `<` | 小于 |
| `&gt;` | `>` | 大于 |
| `&amp;` | `&` | 和号 |
| `&apos;` | `'` | 单引号 |
| `&quot;` | `"` | 引号 |

注释：在 XML 中，只有字符“<”和“&”确实是非法的。大于号是合法的，但是用实体引用来代替它是一个好习惯。



<!-- slide: 28 -->

## XML基础 - 语法规则



## XML 中的注释

在 XML 中编写注释的语法与 HTML 的语法很相似：

```xml
<!-- This is a comment -->
```




## 在 XML 中，空格会被保留

HTML 会把多个连续的空格字符裁减（合并）为一个：

```text
HTML:  Hello          my name is David.
输出： Hello my name is David.
```

在 XML 中，文档中的空格不会被删节。




## XML 以 LF 存储换行

在 Windows 应用程序中，换行通常以一对字符来存储：回车符（CR）和换行符（LF）。这对字符与打字机设置新行的动作有相似之处。在 Unix 应用程序中，新行以 LF 字符存储。而 Macintosh 应用程序使用 CR 来存储新行。



<!-- slide: 29 -->

## XML基础 - 元素

XML 文档包含 XML 元素。


## 什么是 XML 元素？

XML 元素指的是从（且包括）开始标签直到（且包括）结束标签的部分。

元素可包含其他元素、文本或者两者的混合物。元素也可以拥有属性。

```xml
<bookstore>
  <book category="CHILDREN">
    <title>Harry Potter</title>
    <author>J K. Rowling</author>
    <year>2005</year>
    <price>29.99</price>
  </book>
  <book category="WEB">
    <title>Learning XML</title>
    <author>Erik T. Ray</author>
    <year>2003</year>
    <price>39.95</price>
  </book>
</bookstore>
```


- 在上例中，<bookstore> 和 <book> 都拥有元素内容，因为它们包含了其他元素。<author> 只有文本内容，因为它仅包含文本。
- 在上例中，只有 <book> 元素拥有属性 (category="CHILDREN")。


## XML 命名规则

XML 元素必须遵循以下命名规则：

- 名称可以含字母、数字以及其他的字符
- 名称不能以数字或者标点符号开始
- 名称不能以字符“xml”（或者 XML、Xml）开始
- 名称不能包含空格

可使用任何名称，没有保留的字词。




## XML 元素是可扩展的

XML 元素是可扩展，以携带更多的信息。

请看下面这个 XML 例子：

```xml
<note>
<to>George</to>
<from>John</from>
<body>Don't forget the meeting!</body>
</note>
```




想象一下，之后这个 XML 文档作者又向这个文档添加了一些额外的信息：

```xml
<note>
<date>2008-08-08</date>
<to>George</to>
<from>John</from>
<heading>Reminder</heading>
<body>Don't forget the meeting!</body>
</note>
```



<!-- slide: 30 -->

## XML基础 - 元素



## 最佳命名习惯

使名称具有描述性。使用下划线的名称也很不错。

名称应当比较简短，比如：`<book_title>`，而不是：`<the_title_of_the_book>`。

避免“-”字符。如果您按照这样的方式进行命名：“first-name”，一些软件会认为你需要提取第一个单词。

避免“.”字符。如果您按照这样的方式进行命名：“first.name”，一些软件会认为“name”是对象“first”的属性。

避免“:”字符。冒号会被转换为命名空间来使用（稍后介绍）。

XML 文档经常有一个对应的数据库，其中的字段会对应 XML 文档中的元素。有一个实用的经验，即使用数据库的名称规则来命名 XML 文档中的元素。

非英语的字母比如 éòá 也是合法的 XML 元素名，不过需要留意当软件开发商不支持这些字符时可能出现的问题。



<!-- slide: 31 -->

## XML基础 - 属性



XML 元素可以在开始标签中包含属性，类似 HTML。

属性（Attribute）提供关于元素的额外（附加）信息。




## XML 属性

从 HTML，你会回忆起这个：`<img src="computer.gif">`。"src" 属性提供有关 `<img>` 元素的额外信息。

在 HTML 中（以及在 XML 中），属性提供有关元素的额外信息：

```html
<img src="computer.gif">
<a href="demo.asp">
```




属性通常提供不属于数据组成部分的信息。在下面的例子中，文件类型与数据无关，但是对需要处理这个元素的软件来说却很重要：

```xml
<file type="gif">computer.gif</file>
```




## XML 属性必须加引号

属性值必须被引号包围，不过单引号和双引号均可使用。比如一个人的性别，person 标签可以这样写：




```xml
<person sex="female">
```


或者这样也可以：


```xml
<person sex='female'>
```


如果属性值本身包含双引号，那么有必要使用单引号包围它，就像这个例子：


```xml
<gangster name='George "Shotgun" Ziegler'>
```



<!-- slide: 32 -->

## XML基础 - 属性



## XML 元素 vs. 属性

请看这些例子：

```xml
<person sex="female">
  <firstname>Anna</firstname>
  <lastname>Smith</lastname>
</person>

<person>
  <sex>female</sex>
  <firstname>Anna</firstname>
  <lastname>Smith</lastname>
</person>
```


- 在第一个例子中，sex 是一个属性。在第二个例子中，sex 则是一个子元素。两个例子均可提供相同的信息。
- 没有什么规矩可以告诉我们什么时候该使用属性，而什么时候该使用子元素。我的经验是在 HTML 中，属性用起来很便利，但是在 XML 中，您应该尽量避免使用属性。如果信息感觉起来很像数据，那么请使用子元素吧。


## 我最喜欢的方式

下面的三个 XML 文档包含完全相同的信息：

第一个例子中使用了 date 属性：

```xml
<note date="08/08/2008">
<to>George</to>
<from>John</from>
<heading>Reminder</heading>
<body>Don't forget the meeting!</body>
</note>
```




第二个例子中使用了 date 元素：

```xml
<note>
<date>08/08/2008</date>
<to>George</to>
<from>John</from>
<heading>Reminder</heading>
<body>Don't forget the meeting!</body>
</note>
```




第三个例子中使用了扩展的 date 元素（这是我的最爱）：

```xml
<note>
<date>
  <day>08</day>
  <month>08</month>
  <year>2008</year>
</date>
<to>George</to>
<from>John</from>
<heading>Reminder</heading>
<body>Don't forget the meeting!</body>
</note>
```



<!-- slide: 33 -->

## XML基础 - 属性



## 避免 XML 属性？

因使用属性而引起的一些问题：

- 属性无法包含多重的值（元素可以）
- 属性无法描述树结构（元素可以）
- 属性不易扩展（为未来的变化）
- 属性难以阅读和维护

请尽量使用元素来描述数据。而仅仅使用属性来提供与数据无关的信息。

不要做这样的蠢事（这不是 XML 应该被使用的方式）：

```xml
<note day="08" month="08" year="2008"
to="George" from="John" heading="Reminder"
body="Don't forget the meeting!">
</note>
```




## 针对元数据的 XML 属性

有时候会向元素分配 ID 引用。这些 ID 索引可用于标识 XML 元素，它起作用的方式与 HTML 中 ID 属性是一样的。




```xml
<messages>
  <note id="501">
    <to>George</to>
    <from>John</from>
    <heading>Reminder</heading>
    <body>Don't forget the meeting!</body>
  </note>
  <note id="502">
    <to>John</to>
    <from>George</from>
    <heading>Re: Reminder</heading>
    <body>I will not</body>
  </note>
</messages>
```


- 上面的 ID 仅仅是一个标识符，用于标识不同的便签。它并不是便签数据的组成部分。
- 在此我们极力向您传递的理念是：元数据（有关数据的数据）应当存储为属性，而数据本身应当存储为元素。

<!-- slide: 34 -->

## XML JavaScript

XMLHttpRequest 对象用于在后台与服务器交换数据。


## 什么是 XMLHttpRequest 对象？

XMLHttpRequest 对象用于在后台与服务器交换数据。

XMLHttpRequest 对象是**开发者的梦想**，因为您能够：

- 在不重新加载页面的情况下更新网页
- 在页面已加载后从服务器请求数据
- 在页面已加载后从服务器接收数据
- 在后台向服务器发送数据

所有现代的浏览器都支持 XMLHttpRequest 对象。




## 创建 XMLHttpRequest 对象

所有现代浏览器（IE7+、Firefox、Chrome、Safari 以及 Opera）都内建了 XMLHttpRequest 对象。

通过一行简单的 JavaScript 代码，我们就可以创建 XMLHttpRequest 对象。

**创建 XMLHttpRequest 对象的语法：**

```javascript
xmlhttp=new XMLHttpRequest();
```




```html
<script type="text/javascript">
var xmlhttp;
function loadXMLDoc(url)
{
xmlhttp=null;
if (window.XMLHttpRequest)
  {// code for all new browsers
  xmlhttp=new XMLHttpRequest();
  }
else if (window.ActiveXObject)
  {// code for IE5 and IE6
  xmlhttp=new ActiveXObject("Microsoft.XMLHTTP");
  }
if (xmlhttp!=null)
  {
  xmlhttp.onreadystatechange=state_Change;
  xmlhttp.open("GET",url,true);
  xmlhttp.send(null);
  }
else
  {
  alert("Your browser does not support XMLHTTP.");
  }
}
```



<!-- slide: 35 -->

## XML JavaScript



```javascript
function state_Change()
{
if (xmlhttp.readyState==4)
  {// 4 = "loaded"
  if (xmlhttp.status==200)
    {// 200 = OK
    // ...our code here...
    }
  else
    {
    alert("Problem retrieving XML data");
    }
  }
}
</script>
```


- onreadystatechange 是一个事件句柄。它的值 (state_Change) 是一个函数的名称，当 XMLHttpRequest 对象的状态发生改变时，会触发此函数。状态从 0 (uninitialized) 到 4 (complete) 进行变化。仅在状态为 4 时，我们才执行代码。


## XMLHttpRequest 对象是 W3C 的标准吗？

任何 W3C 推荐标准均未规定 XMLHttpRequest 对象。



<!-- slide: 36 -->

## 回顾: Javascript XML (XHTML) DOM

- 我们已经知道的DOM 属性和方法 * 也能用在 XML节点上:
- 属性:
  - firstChild, lastChild, childNodes, nextSibling, previousSibling, parentNode
  - nodeName, nodeType, nodeValue, attributes
- 方法:
  - appendChild, insertBefore, removeChild, replaceChild
  - getElementsByTagName, getAttribute, hasAttributes, hasChildNodes
- 警告:  在 XML DOM中不能使用HTML特有的属性，例如innerHTML!
- * (不是Prototype中的,例如up, down, ancestors, childElements, descendants, 或 siblings等等)

<!-- slide: 37 -->

## 操纵节点树

- 警告 :在XML DOM 中只能用标准的DOM 方法和属性 ，HTML DOM 拥有Prototype的方法  , 但XML 没有!
- 警告 : 不能使用id 或class属性来获取特定的节点
  - id 和class并不一定要作为属性被定义在你自己的XML中
- 警告 : firstChild/nextSibling 属性是不可靠的
  - 令人厌烦的空白文本节点!
- 遍寻XML 树最好的方法:
  - 对于一个给定的标签名，以数组 的形式返回其所有节点的子节点
  - 获取一个元素的属性


```javascript
var elms = node.getElementsByTagName("tagName")
```




```javascript
node.getAttribute("attributeName")
```



<!-- slide: 38 -->

## 概要

- XML 基础
- XML 和 Ajax
- XML编程

<!-- slide: 39 -->

## 在网页中使用XML 数据

- 步骤:
- 使用Ajax获取数据
- 用DOM方法检查XML:
  - XMLnode.getElementsByTagName()
- 从XML中提取我们需要的数据:
  - XMLelement.getAttribute(), XMLelement.firstChild.nodeValue, 等等.
- 创造新的HTML节点并装入提取的数据:
  - document.createElement(), HTMLelement.innerHTML
- 将新创建的HTML节点加入网页中
  - HTMLelement.appendChild()

<!-- slide: 40 -->

## 使用Ajax (模板)提取XML

- ajax.responseText 以纯文本存放XML数据
- ajax.responseXML  是一个事先解析过的 XML DOM对象


```javascript
new Ajax.Request(
  "url",
  {
    method: "get",
    onSuccess: functionName
  }
);
...

function functionName(ajax) {
  do something with ajax.responseXML;
}
```



<!-- slide: 41 -->

## 使用DOM分析一个被提取的 XML 文件

- 我们可以在ajax.responseXML上，使用DOM的属性和方法:


```xml
<?xml version="1.0" encoding="UTF-8"?>
<foo bloop="bleep">
  <bar/>
  <baz><quux/></baz>
  <baz><xyzzy/></baz>
</foo>
```




```javascript
// zeroth element of array of length 1
var foo = ajax.responseXML.getElementsByTagName("foo")[0];

// ditto
var bar = foo.getElementsByTagName("bar")[0];

// array of length 2
var all_bazzes = foo.getElementsByTagName("baz");

// string "bleep"
var bloop = foo.getAttribute("bloop");
```



<!-- slide: 42 -->

## 回顾: DOM里面的陷阱

- DOM里面的陷阱 :


```xml
<?xml version="1.0" encoding="UTF-8"?>
<foo bloop="bleep">
  <bar/>
  <baz><quux/></baz>
  <baz><xyzzy/></baz>
</foo>
```




```javascript
// works - XML prolog is removed from document tree
var foo = ajax.responseXML.firstChild;

// WRONG - just a text node with whitespace!
var bar = foo.firstChild;

// works
var first_baz = foo.getElementsByTagName("baz")[0];

// WRONG - just a text node with whitespace!
var second_baz = first_baz.nextSibling;

// works - why?
var xyzzy = second_baz.firstChild;
```



<!-- slide: 43 -->

## 更大的XML 文件示例



```xml
<?xml version="1.0" encoding="UTF-8"?>
<bookstore>
  <book category="cooking">
    <title lang="en">Everyday Italian</title>
    <author>Giada De Laurentiis</author>
    <year>2005</year><price>30.00</price>
  </book>
  <book category="computers">
    <title lang="en">XQuery Kick Start</title>
    <author>James McGovern</author>
    <year>2003</year><price>49.99</price>
  </book>
  <book category="children">
    <title lang="en">Harry Potter</title>
    <author>J K. Rowling</author>
    <year>2005</year><price>29.99</price>
  </book>
  <book category="computers">
    <title lang="en">Learning XML</title>
    <author>Erik T. Ray</author>
    <year>2003</year><price>39.95</price>
  </book>
</bookstore>
```



<!-- slide: 44 -->

## 操纵节点树示例



```javascript
// make a paragraph for each book about computers
var books = ajax.responseXML.getElementsByTagName("book");
for (var i = 0; i < books.length; i++) {
  var category = books[i].getAttribute("category");
  if (category == "computers") {
    // extract data from XML
    var title = books[i].getElementsByTagName("title")[0].firstChild.nodeValue;
    var author = books[i].getElementsByTagName("author")[0].firstChild.nodeValue;

    // make an XHTML <p> tag containing data from XML
    var p = document.createElement("p");
    p.innerHTML = title + ", by " + author;
    document.body.appendChild(p);
  }
}
```



<!-- slide: 45 -->

## 历史的插曲: 为什么是XHTML?

- 在 XML中, 不同的 “特性”可以组合放在一个文件里
- 理论上包含其他XML数据在XHTML中有好处
  - 但没人这么做
- 大多数嵌入式数据都是非XML的格式数据 (例如, Flash)
  - 非XML的格式数据 都必须用其他方式来嵌入  (稍后讨论)
- XML的“特性”需要浏览器/插件的支持
  - 对以前不存在的东西的支持发展缓慢
  - 大多数XML “特性”是用于特定用途的

<!-- slide: 46 -->

## 在Firebug中调试 responseXML

- 我们可以检查整个XML 文件, 它的节点/树结构


Watch / Breakpoints / Options

- this: Window names.html
- ajax: XMLHttpRequest readyState=4
  - channel: [xpconnect wrapped nsIChannel]
  - multipart: false
  - onerror: null
  - readyState: 4
  - responseText: `"<?xml version="1.0" encoding="UTF-8"?>\n<baby name="Martin">\n    <rank year="1900">66</rank>\n    <ran..."`（界面截断）
  - responseXML: Document
    - nodeType: 9
    - firstChild: baby
      - nodeType: 1
      - tagName: "baby"
      - nodeName: "baby"
      - parentNode: Document
      - nextSibling: null
      - previousSibling: null
      - firstChild: "\n    "
      - lastChild: "\n"
      - childNodes: ["\n    ", rank, "\n    ", 20 more...]



<!-- slide: 47 -->

## 总结

- XML 基础
  - XML是一种特定的数据结构语言
  - 利与弊
  - 文档类型和结构
- XML 和Ajax
  - XML 和Ajax
  - XML DOM
  - 在网页中使用XML的数据
- XML编程
  - 操纵和调试XML

<!-- slide: 48 -->

## 练习

- 用XML描述下图


根元素 `<bookstore>` 是元素 `<book>` 的父节点，后者是前者的子节点。
```text
<bookstore> [根元素]
└── <book> [元素；属性 category]
    ├── <title> [元素；属性 lang]
    │   └── Harry Potter [文本]
    ├── <author> [元素]
    │   └── J K. Rowling [文本]
    ├── <year> [元素]
    │   └── 2005 [文本]
    └── <price> [元素]
        └── 29.99 [文本]
```
title、author、year、price 是同级元素。



<!-- slide: 49 -->

## 阅读材料

- W3C XML 说明文档 http://www.w3.org/XML/
- W3Schools XML 教程http://www.w3schools.com/xml/default.asp
- W3Schools XML 例子http://www.w3schools.com/XML/xml_examples.asp
- Ajax/JavaScript XML 操作实例/教程http://www.captain.at/howto-ajax-process-xml.php
- prototype.js开发者笔记 http://www.sergiopereira.com/articles/prototype.js.html

<!-- slide: 50 -->



Web 2.0概念图：
- 数据/内容：Hard to Recreate Data，Enrichment & Annotation，Copyrighted & IP Content，Unique Formulas，Software That Gets Better The More People Use it。
- 界面与服务：Face（HTML, Ajax, Flash, etc.）；OpenSim；Services/API（RSS, REST, SOAP, JSON, etc.）；user control、small pieces、permalinks。
- 用户及交互：people、World-Wide Web；各层与人通过 HTTP/TCP stream 进行 two-way interaction（双向交互）；数据通过 HTTP 连接服务及 mash-up。
- 特征关键词：trust、tagging、beta、unintended uses、user contributions、effortless scalability、radical decentralization、customer self-service、mass service of micromarkets、software as a service、right to remix、participation。
- 应用/技术示例：blogs、wikis、VOIP、podcasting、filtering、sharing、social search、collaboration、social bookmarking、RIAs、Ajax、SSE、RoR、BitTorrent、KatrinaList、Wikipedia、Skype。


- Thank you!
