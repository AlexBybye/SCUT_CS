---
source_id: web-frontend-fundamentals-013
course_id: web_frontend_fundamentals
title: "Lecture 3 More Basic HTM and CSS(C)"
original_file: "学科资料/web开发前端技术基础/ppt/Lecture 3 More Basic HTM and CSS(C).ppt"
document_role: note
year: 
locator_type: slide
---

# Lecture 3 More Basic HTM and CSS(C)

<!-- slide: 1 -->

## 第三讲更多基础的HTML和CSS

- Web Programming
- School of Computer Science and Engineering,
- South China University of Technology

<!-- slide: 2 -->

## 概要

- 更多HTML元素
- 更多基础的CSS
- CSS实践

<!-- slide: 3 -->

## 网页元数据: <meta>

- HTML语言head区的一个辅助性标签，位于文档的头部，不包含任何内容。 标签的属性定义了与文档相关联的名称/值对。
- meta元素可提供相关页面的元信息（meta-information），比如针对搜索引擎和更新频度的描述和关键词。
- meta标签共有两个属性，它们分别是http-equiv属性和name属性，不同的属性又有不同的参数值，这些不同的参数值就实现了不同的网页功能。

<!-- slide: 4 -->

## 网页元数据: <meta>

- name
  - author
  - description
  - keywords
  - generator
  - revised
- http-equiv
  - content-type
  - expires
  - refresh
- <meta http-equiv="Content-Type" content="text/html; charset=iso-8859-1" />
- <meta name="description" content="Authors' web site for Building Java Programs." />
- <meta name="keywords" content="java, textbook" />
- XHTML


| 属性 | 值 | 描述 |
|---|---|---|
| charset (#) | character_set | 定义文档的字符编码。 |
| content | text | 定义与 http-equiv 或 name 属性相关的元信息。 |
| http-equiv | content-type, default-style, refresh | 把 content 属性关联到 HTTP 头部。 |
| name | application-name, author, description, generator, keywords | 把 content 属性关联到一个名称。 |
| scheme | format/URI | HTML5不支持。定义用于翻译 content 属性值的格式。 |



<!-- slide: 5 -->

## 网页元数据: <meta>

- name属性主要用于描述网页，与之对应的属性值为content，content中的内容主要是便于搜索引擎机器人查找信息和分类信息用的。
- meta标签的name属性语法格式是：<meta name="参数" content="具体的参数值">；。
- http-equiv属性相当于http的文件头作用，它可以向浏览器传回一些有用的信息，以帮助正确和精确地显示网页内容，与之对应的属性值为content，content中的内容其实就是各个参数的变量值。
- meta标签的http-equiv属性语法格式是：<meta http-equiv="参数" content="参数变量值"> ；

<!-- slide: 6 -->

## 网页元数据: <meta>

- 如果你能够用好meta标签，会给你带来意想不到的效果，例如加入关键字会自动被大型搜索网站自动搜集；可以设定页面格式及刷新等等。


```html
<head>

<meta http-equiv="content-Type" content="text/html; charset=gb2312" >

</head>
```


- content-Type（显示字符集的设定）

<!-- slide: 7 -->

## 网页元数据: <meta>

- 其中name属性主要有以下几种参数：
- A、Keywords（关键字）
- 说明：keywords用来告诉搜索引擎你网页的关键字是什么。
- 举例：<meta name ="keywords" content="science,education,culture,politics,ecnomics,relationships,entertainment,human">
- B、description（网站内容描述）
- 说明：description用来告诉搜索引擎你的网站主要内容。
- 网站内容描述（description）的设计要点：
- ①网页描述为自然语言而不是罗列关键词（与keywords设计正好相反）；

<!-- slide: 8 -->

## 网页元数据: <meta>

- C、robots（机器人向导）
- 说明：robots用来告诉搜索机器人哪些页面需要索引，哪些页面不需要索引。
- content的参数有all,none,index,noindex,follow,nofollow。默认是all。
- 举例：<meta name="robots" content="none">
- D、author（作者）
- 说明：标注网页的作者

<!-- slide: 9 -->

## 网页元数据: <meta>

- meta标签的http-equiv属性语法格式是：<meta http-equiv="参数" content="参数变量值"> ；其中http-equiv属性主要有以下几种参数：
- A、Expires（期限）：可以用于设定网页的到期时间。一旦网页过期，必须到服务器上重新传输。
- 用法：<meta http-equiv="expires" content="Fri,12 Jan 2001 18:18:18 GMT">
- 注意：必须使用GMT的时间格式。
- B、Pragma(cache模式）：禁止浏览器从本地计算机的缓存中访问页面内容。
- 用法：<meta http-equiv="Pragma" content="no-cache">
- 注意：这样设定，访问者将无法脱机浏览。

<!-- slide: 10 -->

## 网页元数据: <meta>

- C、Refresh（刷新）：自动刷新并转到新页面。
- 用法：<meta http-equiv="Refresh" content="2;URL">；（注意后面的分号，分别在秒数的后面和网址的前面，URL可为空）注意：其中的2是指停留2秒钟后自动刷新到URL网址。
- D、Set-Cookie(cookie设定）：如果网页过期，那么存盘的cookie将被删除。
- 用法：<meta http-equiv="Set-Cookie" content="cookievalue=xxx; expires=Friday,12-Jan-2001 18:18:18 GMT; path=/">注意：必须使用GMT的时间格式。
- E、Window-target（显示窗口的设定）：强制页面在当前窗口以独立页面显示。
- 用法：<meta http-equiv="Window-target" content="_top">
- 注意：用来防止别人在框架里调用自己的页面。

<!-- slide: 11 -->

## 网页元数据: <meta>

- F、content-Type（显示字符集的设定）
- 说明：设定页面使用的字符集。
- 用法：<meta http-equiv="content-Type" content="text/html; charset=gb2312">
- G、content-Language（显示语言的设定）
- 用法：<meta http-equiv="Content-Language" content="zh-cn" />

<!-- slide: 12 -->

## 网页元数据: <meta>

- 功能
- 上面我们介绍了meta标签的一些基本组成，接着我们再来一起看看meta标签的常见功能：
- 帮助主页被各大搜索引擎登录
- 定义页面的使用语言
- 自动刷新并指向新的页面
- 动画效果
- 网页定级评价
- 控制网页窗口

<!-- slide: 13 -->

## 网页元数据: <meta>

- 其他用法
- scheme(方案)
- 用于指定要用来翻译属性值的方案。此方案应在由 <head> 标签的 profile 属性指定的概况文件中进行了定义。
- 用法：<meta scheme="ISBN" name="identifier" content="0-14-XXXXXX-1" >
- Link （链接）
- 说明：链接到文件
- 用法：<Link href="soim.ico" rel="Shortcut Icon">
- Base (基链接)
- 说明：插入网页基链接属性

<!-- slide: 14 -->

## 表格: <table>, <tr>, <td>, <th>, <caption>

| name | gender |
|---|---|
| Bill | male |
| Susan | female |

- <table>
- <caption>Smart Guys</caption>
- <tr><th>name</th><th>gender</th></tr>
- <tr><td>Bill</td><td>male</td></tr>
- <tr><td>Susan</td><td>female</td></tr>
- </table>
- HTML
- output
- 不要使用表格进行布局~!
- Smart Guys

| name | gender |
|---|---|
| Bill | male |
| Susan | female |

<!-- slide: 15 -->

## 表格: <table>, <tr>, <td>, <th>, <caption>



**通讯录**

| 姓名 | QQ | 联系电话 |
|---|---|---|
| 张三 | 123456789 | 123456789 |




```html
<table border="2">
    <caption align="center">通讯录</caption>
    <tr>
        <th>姓名</th>
        <th>QQ</th>
        <th>联系电话</th>
    </tr>
    <tr>
        <td>张三</td>
        <td>123456789</td>
        <td>123456789</td>
    </tr>
</table>
```



<!-- slide: 16 -->

## 定义列表: <dl>, <dt>, <dd>

- dl 表示一个定义列表(块元素)
- dt 表示每一个项目(即术语), 而 dd 表示它的意义
- <dl>
- <dt>newbie</dt><dd>one who does not have mad skills</dd>
- <dt>own</dt><dd>to soundly defeat
- (e.g. I owned that newbie!)</dd>
- <dt>frag</dt> <dd>a kill in a shooting game</dd>
- </dl>
- HTML
- newbie
- one who does not have mad skills
- own
- to soundly defeat (e.g. I owned that newbie!)
- frag
- a kill in a shooting game
- output

<!-- slide: 17 -->

## 引用: <blockquote>

- 一段长引用(块元素)
- <p>As Lincoln said in his famous Gettysburg Address:</p> <blockquote>
  - <p>Fourscore and seven years ago, our fathers brought forth on this continent a new nation, conceived in liberty, and dedicated to the proposition that all men are created equal.</p>
- </blockquote>
- HTML
- As Lincoln said in his famous Gettysburg Address:
  - Fourscore and seven years ago, our fathers brought forth on this continent a new nation, conceived in liberty, and dedicated to the proposition that all men are created equal.
- output

<!-- slide: 18 -->

## 行内引用: <q>

- 一段短引用(行内元素)
- <p>Quoth the Raven, <q>Nevermore.</q></p>
- HTML
- Quoth the Raven, “Nevermore”.
- output
- 为什么不直接这样写?
  - <p>Quoth the Raven, "Nevermore."</p>
- 基于以下两个理由,我们不使用 “ :
  - XHTML不应该包含文字的引用符号; 他们应该写成 &quot;
  - 使用 <q>允许我们将CSS样式应用于quotations中

<!-- slide: 19 -->

## HTML字符实体

- 完整的HTML字符实体列表
- 你会如何显示网页上的&amp;?
- 在网页中表示任何unicode字符的方法

| 字符 | 实体 |
|---|---|
| < > | &lt; &gt; |
| é è ñ | &eacute; &egrave; &ntilde; |
| ™ © | &trade; &copy; |
| π δ Δ | &pi; &delta; &Delta; |
| И | &#1048; |
| " & | &quot; &amp; |

<!-- slide: 20 -->

## HTML-编码文本

- &lt;p&gt; &lt;a href=&quot;http://google.com/search?q=marty&amp;ie=utf-8&amp;aq=t&quot;&gt; Search Google for Marty &lt;/a&gt; &lt;/p&gt;
- HTML
- <p> <a href="http://google.com/search?q=marty&ie=utf-8&aq=t"> Search Google for Marty </a> </p>
- output
- 在网页中，要照原样显示含有html标签的文本，我们需要对那些特定字符进行转义，使用相应的转义字符（如上例）。

<!-- slide: 21 -->

## 计算机代码: <code>

- code: 一段简短的计算机代码(通常会通过固定宽度的字体呈现出来)
- <p> The <code>ul</code> and <code>ol</code> tags make lists. </p>
- HTML
- The ul and ol tags make lists.
- output

<!-- slide: 22 -->

## 预编排文字: <pre>

- 一大段预编排的文字(块元素)
- <pre>
- Steve Jobs speaks loudly
- reality distortion
- Apple fans bow down
- </pre>
- HTML
- Steve Jobs speaks loudly
- reality distortion
- Apple fans bow down
- output
- 显示时会保留空格和回车
- 以默认的等宽度字体显示
- 如果我们把它包含在code标签里面,它看起来会是怎样的?

<!-- slide: 23 -->

## 概要

- 更多HTML元素
- 更多基础的CSS
- CSS实践

<!-- slide: 24 -->

## 样式分组

- p, h1, h2 {
- color: green;
- }
- h2 {
- background-color: yellow;
- }
- CSS
- This paragraph uses the above style.
- output
- 一种样式可以选择多个元素, 由逗号分隔
- 单独的元素也可以拥有自己的样式 (例如上面的h2)
- This h2 uses the above style.

<!-- slide: 25 -->

## CSS的文本属性

| 属性 | 描述 |
|---|---|
| text-align | 文本的水平对齐方式 |
| text-decoration | 文本的修饰, 例如下划线 |
| line-height, word-spacing, letter-spacing | 文本的间隔 |
| text-indent | 每一段落的首字符缩进 |
| 完整的文本属性列表 |  |

<!-- slide: 26 -->

## text-align

- text-align 可以是 left, right, center, 或者 justify (两端对齐, 并使各行长度相等)


```css
blockquote { text-align: justify; }
h2 { text-align: center; }
```
输出：粗体居中标题 **The Emperor's Quote**，正文引用为斜体、两端对齐。

[TO LUKE SKYWALKER] The alliance... will die. As will your friends. Good, I can feel your anger. I am unarmed. Take your weapon. Strike me down with all of your hatred and your journey towards the dark side will be complete.



<!-- slide: 27 -->

## text-decoration

- 可以是
- 可以组合其效果:
  - text-decoration: overline underline


```css
p {
    text-decoration: underline;
}
```
输出（下划线）：This paragraph uses the style above.


`overline`（上划线）, `line-through`（~~删除线~~）,
`blink`
, or `none`

<!-- slide: 28 -->

## list-style-type 属性

- ol { list-style-type: upper-roman }
- CSS
- 可能的值: none : 没有标记
  - disc (default), circle, square
  - decimal : 1, 2, 3, etc.
  - decimal-leading-zero : 01, 02, 03, etc.
  - lower-roman : i, ii, iii, iv, v, etc.
  - upper-roman : I, II, III, IV, V, etc.
  - lower-alpha : a, b, c, d, e, etc.
  - upper-alpha : A, B, C, D, E, etc.
  - lower-greek : alpha, beta, gamma, etc.
  - 其它: hebrew, armenian, georgian, cjk-ideographic, hiragana, katakana, hiragana-iroha, katakana-iroha

<!-- slide: 29 -->

## 概要

- 更多HTML元素
- 更多基础的CSS
- CSS实践

<!-- slide: 30 -->

## Body 样式

- 要把一种样式应用到网页中的整个body, 你需要写一个body元素的选择器
- 避免让你手动为每一个元素添加样式
- body { font-size: 16px; }
- CSS

<!-- slide: 31 -->

## 层叠样式表

- 它被称为层叠样式表是因为元素的属性以以下的顺序 层叠 在一起:
  - 浏览器的默认样式
  - 外部样式表文件 (在<link>标签里面)
  - 内部样式表 (在网页头的<style>标签里面)
  - 行内样式 (HTML 元素的样式属性)

<!-- slide: 32 -->

## 继承样式

- 当多种样式应用到某一个元素时, 它们是可以被继承的
- 一个更紧密匹配的规则可以覆盖一个更通用的继承而来的规则
- 不是所有的属性都是可以被继承的(注意上面的链接颜色)


```css
body { font-family: sans-serif; background-color: yellow; }
p { color: red; background-color: aqua; }
a { text-decoration: overline underline; }
h2 { font-weight: bold; text-align: center; }
```
输出背景为黄色，标题黑色粗体居中：
**This is a heading.**
正文红色字、aqua背景，Previous slides 为带上、下划线链接：
A styled paragraph. Previous slides are available on the web site.
- a bulleted list



<!-- slide: 33 -->

## 冲突的样式

- 当两种样式为同一个属性设定了冲突的值时, 后一个样式会取得更高的优先级
- (稍后我们会学到特殊的样式, 它们可以覆盖通用的样式)


```css
p, h1, h2 { color: blue; font-style: italic; }
h2 { color: red; background-color: yellow; }
```
输出：第一段蓝色斜体 “This paragraph uses the first style above.”
第二行标题为黄色背景、红色粗斜体 “This heading uses both styles above.”



<!-- slide: 34 -->

## W3C CSS 验证器

- jigsaw.w3.org/css-validator/
- 检查你的CSS, 确保它符合官方CSS规格
- 比浏览器严格,  因为浏览器可能正确的渲染畸形的CSS
- <p>
- <a href="http://jigsaw.w3.org/css-validator/check/referer">
- <img src="http://jigsaw.w3.org/css-validator/images/vcss"
- alt="Valid CSS!" />
- </a>
- </p>
- HTML
- output
W3C CSS ✓

<!-- slide: 35 -->

## CSS 的背景属性

| 属性 | 描述 |
|---|---|
| background-color | 背景色 |
| background-image | 背景图 |
| background-position | 相对于元素的背景位置 |
| background-repeat | 背景是否/如何被重复 |
| background-attachment | 背景是否随页面滚动 |

<!-- slide: 36 -->

## background-image

- 背景图/颜色充满元素的内容区域


```css
body {
    background-image: url("images/draft.jpg");
}
```
输出：斜写的 DRAFT 水印图在页面横纵方向重复平铺，正文如下：
This is the first paragraph
This is the second paragraph...
It occupies 2 lines


背景图 draft.jpg：白底中央以浅灰色向右下斜排 “DRAFT”，用于背景平铺例子。
- draft.jpg

<!-- slide: 37 -->

## background-repeat

- 可以是repeat (默认), repeat-x, repeat-y, 或者no-repeat


```css
body {
    background-image: url("images/draft.jpg");
    background-repeat: repeat-x;
}
```
输出：DRAFT 水印只沿水平方向重复，正文如下：
This is the first paragraph
This is the second paragraph...
It occupies 2 lines



<!-- slide: 38 -->

## background-position

- 值由两部分组成, 每一个可以是top, left, right, bottom, center, 以百分数或者px, pt 为单位的长度.
- 值可以是负数, 以指定超出左/上边界的长度


```css
body {
    background-image: url("images/draft.jpg");
    background-repeat: no-repeat;
    background-position: 370px 20px;
}
```
输出：DRAFT 水印只显示一处，坐标为 370px 20px。正文如下：
This is the first paragraph
This is the second paragraph...
It occupies 2 lines



<!-- slide: 39 -->

## 收藏夹图标(“favicon”)

- 在head部分里面的link标签, 能够为网页指定一个图标
- IE6: 这种方法是无效的; 必须在服务器根目录放置一个ico格式并且命名为favicon.ico的文件(指导)


```html
<link href="filename" type="MIME type" rel="shortcut icon" />
<link href="yahoo.gif" type="image/gif" rel="shortcut icon" />
```
Output: Microsoft Internet Explorer 中 Yahoo! 地址栏 `http://www.yahoo.com/` 及收藏夹 Yahoo! 条目前显示相应网站图标；其他收藏条目 TV Guide Online - [TV Listings]、MSN Tech & Gadgets - Internet 也各显示其图标。



<!-- slide: 40 -->

## 总结

- 更多HTML元素
  - meta
  - dl, dt, dd
  - blockquote, q
  - HTML字符实体, HTML编码文本
  - code, pre
- 更多基础的CSS
  - 样式分组
  - 注释
  - 文本属性: text-align, text-decoration
  - 列表样式类型

<!-- slide: 41 -->

## 总结

- CSS实践
  - body 样式
  - 层叠 vs. 继承
  - 冲突处理
  - W3C CSS 验证器
  - 背景属性: background-image, background-repeat, background-position
  - 收藏夹图标
- 所有HTML标签的列表: http://www.w3schools.com/tags/default.asp

<!-- slide: 42 -->



|Tag|Description|
|---|---|
|`<!--...-->`|Defines a comment|
|`<!DOCTYPE>`|Defines the document type|
|`<a>`|Defines a hyperlink|
|`<abbr>`|Defines an abbreviation or an acronym|
|`<acronym>`|Not supported in HTML5. Use `<abbr>` instead. Defines an acronym|
|`<address>`|Defines contact information for the author/owner of a document|
|`<applet>`|Not supported in HTML5. Use `<embed>` or `<object>` instead. Defines an embedded applet|
|`<area>`|Defines an area inside an image map|
|`<article>`|Defines an article|
|`<aside>`|Defines content aside from the page content|
|`<audio>`|Defines embedded sound content|
|`<b>`|Defines bold text|
|`<base>`|Specifies the base URL/target for all relative URLs in a document|
|`<basefont>`|Not supported in HTML5. Use CSS instead. Specifies a default color, size, and font for all text in a document|
|`<bdi>`|Isolates a part of text that might be formatted in a different direction from other text outside it|
|`<bdo>`|Overrides the current text direction|



<!-- slide: 43 -->



|Tag|Description|
|---|---|
|`<big>`|Not supported in HTML5. Use CSS instead. Defines big text|
|`<blockquote>`|Defines a section that is quoted from another source|
|`<body>`|Defines the document's body|
|`<br>`|Defines a single line break|
|`<button>`|Defines a clickable button|
|`<canvas>`|Used to draw graphics, on the fly, via scripting (usually JavaScript)|
|`<caption>`|Defines a table caption|
|`<center>`|Not supported in HTML5. Use CSS instead. Defines centered text|
|`<cite>`|Defines the title of a work|
|`<code>`|Defines a piece of computer code|
|`<col>`|Specifies column properties for each column within a `<colgroup>` element|
|`<colgroup>`|Specifies a group of one or more columns in a table for formatting|
|`<data>`|Adds a machine-readable translation of a given content|
|`<datalist>`|Specifies a list of pre-defined options for input controls|
|`<dd>`|Defines a description/value of a term in a description list|
|`<del>`|Defines text that has been deleted from a document|
|`<details>`|Defines additional details that the user can view or hide|
|`<dfn>`|Specifies a term that is going to be defined within the content|



<!-- slide: 44 -->



|Tag|Description|
|---|---|
|`<dialog>`|Defines a dialog box or window|
|`<dir>`|Not supported in HTML5. Use `<ul>` instead. Defines a directory list|
|`<div>`|Defines a section in a document|
|`<dl>`|Defines a description list|
|`<dt>`|Defines a term/name in a description list|
|`<em>`|Defines emphasized text|
|`<embed>`|Defines a container for an external application|
|`<fieldset>`|Groups related elements in a form|
|`<figcaption>`|Defines a caption for a `<figure>` element|
|`<figure>`|Specifies self-contained content|
|`<font>`|Not supported in HTML5. Use CSS instead. Defines font, color, and size for text|
|`<footer>`|Defines a footer for a document or section|
|`<form>`|Defines an HTML form for user input|
|`<frame>`|Not supported in HTML5. Defines a window (a frame) in a frameset|
|`<frameset>`|Not supported in HTML5. Defines a set of frames|
|`<h1> to <h6>`|Defines HTML headings|
|`<head>`|Contains metadata/information for the document|



<!-- slide: 45 -->



|Tag|Description|
|---|---|
|`<header>`|Defines a header for a document or section|
|`<hr>`|Defines a thematic change in the content|
|`<html>`|Defines the root of an HTML document|
|`<i>`|Defines a part of text in an alternate voice or mood|
|`<iframe>`|Defines an inline frame|
|`<img>`|Defines an image|
|`<input>`|Defines an input control|
|`<ins>`|Defines a text that has been inserted into a document|
|`<kbd>`|Defines keyboard input|
|`<label>`|Defines a label for an `<input>` element|
|`<legend>`|Defines a caption for a `<fieldset>` element|
|`<li>`|Defines a list item|
|`<link>`|Defines the relationship between a document and an external resource (most used to link to style sheets)|
|`<main>`|Specifies the main content of a document|
|`<map>`|Defines an image map|
|`<mark>`|Defines marked/highlighted text|
|`<meta>`|Defines metadata about an HTML document|
|`<meter>`|Defines a scalar measurement within a known range (a gauge)|



<!-- slide: 46 -->



|Tag|Description|
|---|---|
|`<nav>`|Defines navigation links|
|`<noframes>`|Not supported in HTML5. Defines an alternate content for users that do not support frames|
|`<noscript>`|Defines an alternate content for users that do not support client-side scripts|
|`<object>`|Defines a container for an external application|
|`<ol>`|Defines an ordered list|
|`<optgroup>`|Defines a group of related options in a drop-down list|
|`<option>`|Defines an option in a drop-down list|
|`<output>`|Defines the result of a calculation|
|`<p>`|Defines a paragraph|
|`<param>`|Defines a parameter for an object|
|`<picture>`|Defines a container for multiple image resources|
|`<pre>`|Defines preformatted text|
|`<progress>`|Represents the progress of a task|
|`<q>`|Defines a short quotation|
|`<rp>`|Defines what to show in browsers that do not support ruby annotations|
|`<rt>`|Defines an explanation/pronunciation of characters (for East Asian typography)|
|`<ruby>`|Defines a ruby annotation (for East Asian typography)|
|`<s>`|Defines text that is no longer correct|



<!-- slide: 47 -->



|Tag|Description|
|---|---|
|`<samp>`|Defines sample output from a computer program|
|`<script>`|Defines a client-side script|
|`<section>`|Defines a section in a document|
|`<select>`|Defines a drop-down list|
|`<small>`|Defines smaller text|
|`<source>`|Defines multiple media resources for media elements (`<video>` and `<audio>`)|
|`<span>`|Defines a section in a document|
|`<strike>`|Not supported in HTML5. Use `<del>` or `<s>` instead. Defines strikethrough text|
|`<strong>`|Defines important text|
|`<style>`|Defines style information for a document|
|`<sub>`|Defines subscripted text|
|`<summary>`|Defines a visible heading for a `<details>` element|
|`<sup>`|Defines superscripted text|
|`<svg>`|Defines a container for SVG graphics|
|`<table>`|Defines a table|
|`<tbody>`|Groups the body content in a table|
|`<td>`|Defines a cell in a table|
|`<template>`|Defines a container for content that should be hidden when the page loads|
|`<textarea>`|Defines a multiline input control (text area)|



<!-- slide: 48 -->



|Tag|Description|
|---|---|
|`<tfoot>`|Groups the footer content in a table|
|`<th>`|Defines a header cell in a table|
|`<thead>`|Groups the header content in a table|
|`<time>`|Defines a specific time (or datetime)|
|`<title>`|Defines a title for the document|
|`<tr>`|Defines a row in a table|
|`<track>`|Defines text tracks for media elements (`<video>` and `<audio>`)|
|`<tt>`|Not supported in HTML5. Use CSS instead. Defines teletype text|
|`<u>`|Defines some text that is unarticulated and styled differently from normal text|
|`<ul>`|Defines an unordered list|
|`<var>`|Defines a variable|
|`<video>`|Defines embedded video content|
|`<wbr>`|Defines a possible line-break|



<!-- slide: 49 -->

## 所有CSS的列表



- CSS Syntax
- CSS Selectors
- CSS How To
- CSS Comments
- CSS Colors
- CSS Backgrounds
- CSS Borders
- CSS Margins
- CSS Padding
- CSS Height/Width
- CSS Box Model
- CSS Outline
- CSS Text
- CSS Fonts
- CSS Icons
- CSS Links
- CSS Lists
- CSS Tables
- CSS Display
- CSS Max-width
- CSS Position
- CSS Z-index
- CSS Overflow
- CSS Float
- CSS Inline-block
- CSS Align




- CSS Combinators
- CSS Pseudo-class
- CSS Pseudo-element
- CSS Opacity
- CSS Navigation Bar
- CSS Dropdowns
- CSS Image Gallery
- CSS Image Sprites
- CSS Attr Selectors
- CSS Forms
- CSS Counters
- CSS Website Layout
- CSS Units
- CSS Specificity
- CSS !important
- CSS Math Functions

## CSS Advanced
- CSS Rounded Corners
- CSS Border Images
- CSS Backgrounds
- CSS Colors
- CSS Color Keywords
- CSS Gradients
- CSS Shadows
- CSS Text Effects
- CSS Web Fonts




- CSS 3D Transforms
- CSS Transitions
- CSS Animations
- CSS Tooltips
- CSS Style Images
- CSS Image Reflection
- CSS object-fit
- CSS object-position
- CSS Masking
- CSS Buttons
- CSS Pagination
- CSS Multiple Columns
- CSS User Interface
- CSS Variables
- CSS Box Sizing
- CSS Media Queries
- CSS MQ Examples
- CSS Flexbox




## CSS Responsive
- RWD Intro
- RWD Viewport
- RWD Grid View
- RWD Media Queries
- RWD Images
- RWD Videos
- RWD Frameworks
- RWD Templates



<!-- slide: 50 -->

## 练习

- 在一个网页中列出我们在这个课程中学过的所有html标签和css属性,并且解释它们的用途和用法
  - dl, dt, dd 用于定义
  - blockquote, q 用于引用 w3 school 的语句
  - code, pre 用于例子
  - 把样式写在一个单独的css文件中

<!-- slide: 51 -->

## 阅读资料

- http://en.wikipedia.org/wiki/XHTML
- http://en.wikipedia.org/wiki/Cascading_Style_Sheets
- 第1~8章, Web Programming with HTML, XHTML, and CSS http://my.ss.sysu.edu.cn:8080/display/W2PSC/References+and+Books
- 所有HTML标签的列表: http://www.w3schools.com/tags/default.asp
- HTML字符实体的列表: http://www.w3schools.com/tags/ref_entities.asp
- XHTML 1.1 说明. http://www.w3.org/TR/xhtml11/
- XHTML 1.1 元素参考: http://www.w3.org/2007/07/xhtml-basic-ref.html
- W3 所有 CSS 属性的列表: http://www.w3.org/TR/CSS21/propidx.html
- W3 CSS 2.1 规格: http://www.w3.org/TR/CSS21/
- 各种操作系统的字体: http://www.apaddedcell.com/web-fonts

<!-- slide: 52 -->



Web 2.0概念图：
- 数据/内容：Hard to Recreate Data，Enrichment & Annotation，Copyrighted & IP Content，Unique Formulas，Software That Gets Better The More People Use it。
- 界面与服务：Face（HTML, Ajax, Flash, etc.）；OpenSim；Services/API（RSS, REST, SOAP, JSON, etc.）；user control、small pieces、permalinks。
- 用户及交互：people、World-Wide Web；各层与人通过 HTTP/TCP stream 进行 two-way interaction（双向交互）；数据通过 HTTP 连接服务及 mash-up。
- 特征关键词：trust、tagging、beta、unintended uses、user contributions、effortless scalability、radical decentralization、customer self-service、mass service of micromarkets、software as a service、right to remix、participation。
- 应用/技术示例：blogs、wikis、VOIP、podcasting、filtering、sharing、social search、collaboration、social bookmarking、RIAs、Ajax、SSE、RoR、BitTorrent、KatrinaList、Wikipedia、Skype。


- 谢谢!
