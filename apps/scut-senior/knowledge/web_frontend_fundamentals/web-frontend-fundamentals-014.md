---
source_id: web-frontend-fundamentals-014
course_id: web_frontend_fundamentals
title: "Lecture 4 Page Sections and the CSS Box Model"
original_file: "学科资料/web开发前端技术基础/ppt/Lecture 4 Page Sections and the CSS Box Model.ppt"
document_role: note
year: 
locator_type: slide
---

# Lecture 4 Page Sections and the CSS Box Model

<!-- slide: 1 -->

## Lecture 4网页区域和 CSS 盒子模型

- Web Programming
- School of Computer Science and Engineering,
- South China University of Technology

<!-- slide: 2 -->

## 概述

- 更多 CSS知识
- 样式化网页区域
- 布局介绍

<!-- slide: 3 -->

## HTML 的id 属性

- 允许你给网页上任一个元素分配一个唯一的ID
- 每个ID必须唯一；在网页中只能定义一次
- <p>Spatula City! Spatula City!</p> <p id="mission">Our mission is to provide the most spectacular spatulas and splurge on our specials until our customers <q>esplode</q> with splendor!</p>
- HTML
- Spatula City! Spatula City!
- Our mission is to provide the most spectacular spatulas and splurge on our specials until our customers esplode with splendor!
- output

<!-- slide: 4 -->

## 链接到Web 网页的某个区域

- 一个链接目标可以以#开头，以ID名称结束
- 浏览器会加载指定页面，并跳转到给定ID的元素处
- <p>Visit <a href= “http://www.textpad.com/download/index.html#downloads"> textpad.com</a> to get the TextPad editor.</p> <p><a href="#mission">View our Mission Statement</a></p>
- HTML
- Visit textpad.com to get the TextPad editor.
- View our Mission Statement
- output

<!-- slide: 5 -->

## CSS ID 选择器

- 仅对拥有ID为 mission 的段落应用样式规则
- 元素也可被明确地指定为 p#mission { … }
- #mission {
- font-style: italic;
- font-family: "Garamond", "Century Gothic", serif;
- }
- HTML
- Spatula City! Spatula City!
- Our mission is to provide the most spectacular spatulas and splurge on our specials until our customers esplode with splendor!
- output

<!-- slide: 6 -->

## HTML 的类(class) 属性

- 使用类，可以选定一组元素并为该组元素应用样式规则
- 不同于 id, 一个 class 名称可以在网页中被多次使用
- <p class="shout">Spatula City! Spatula City!</p>
- <p class="special">See our spectacular spatula specials!</p>
- <p class="special">Today only: satisfaction guaranteed.</p>
- HTML
- Spatula City! Spatula City!
- See our spectacular spatula specials!
- Today only: satisfaction guaranteed.
- output

<!-- slide: 7 -->

## CSS 类选择器（class selector）

- 为拥有任何类为special 的元素 或者 类为shout 的p 元素应用相应的样式规则


```css
.special {
  background-color: yellow;
  font-weight: bold;
}
p.shout {
  color: red;
  font-family: cursive;
}
```
Output:
- Spatula City! Spatula City!（红色）
- See our spectacular spatula specials!（黄色背景、粗体）
- Today only: satisfaction guaranteed.（黄色背景、粗体）



<!-- slide: 8 -->

## 多重类属性

- 一个元素可以拥有多个类属性 (用空格分隔开)


```html
<h2 class="shout">Spatula City!  Spatula City!</h2>
<p class="special">See our spectacular spatula specials!</p>
<p class="special shout">Satisfaction guaranteed.</p>
<p class="shout">We'll beat any advertised price!</p>
```
Output:
- Spatula City! Spatula City!（默认黑色粗体标题）
- See our spectacular spatula specials!（黄色背景、黑色粗体）
- Satisfaction guaranteed.（黄色背景、红色粗体）
- We'll beat any advertised price!（红色）



<!-- slide: 9 -->

## CSS  伪类

| 类 | 描述 |
|---|---|
| :active | 向被激活或被选择的元素添加样式 |
| :focus | 向拥有键盘输入焦点的元素添加样式 |
| :hover | 当鼠标悬浮在元素上方时，向元素添加样式 |
| :link | 向未被访问的链接添加样式 |
| :visited | 向已被访问的链接添加样式 |
| :first-letter | 向元素中的文本的首字母添加样式 |
| :first-line | 向元素中的文本的第一行添加样式 |
| :first-child | 向元素的第一个子元素添加样式 |



```css
a:link    { color: #FF0000; }      /* unvisited link */
a:visited { color: #00FF00; }      /* visited link */
a:hover   { color: #FF00FF; }      /* mouse over link */
```
Output: Buy early, buy often!（带下划线的链接）。



<!-- slide: 10 -->

## 概述

- 更多 CSS知识
- 样式化网页区域
- 布局介绍

<!-- slide: 11 -->

## 网页区域化的目的

- 为了对网页中的单个元素 , 组元素, 文本区域 添加样式
- 为了创造跟复杂的网页布局 (后来)


示例页面在 Mozilla Firefox 中打开，`Web 2.0 Programming`。大块浅绿色主区域左侧浮动黄色 News 卡片（Homework 1 Assigned!；Course Selection is end!，重复三次）；中间为 **SE-805 Web 2.0 Programming**。右侧独立青色黑边框 Course Resources：Lecture Notes、Labs、Homeworks、Reference Books（蓝色链接）。章标题白字蓝底，图片在正文右侧浮动，正文环绕图片与新闻栏。

Welcome to the SE-805 course - Web 2.0 Programming. This course is for sophomore or junior students of Software School of SYSU.

### Chapter 1 Internet and WWW
We created the same Web working environment for each participant in both sessions, including a computer with a 19 screen with the following software installed: Windows XP Professional, Firefox with MB, Microsoft Instant Messenger (MIM), and Windows Office 2003. We instructed the participants that they could use any available tools to assist them in their tasks, including pen and paper (provided). On June 29, a week before the beginning of the first session, we held a 20 minute training session of the MB for the participants in G2 and G3 according to their different configurations (with or without MT support) and asked them to practice using the MB during the following week. They reported their tasks created in MB in their practices, G2 (=4.47, =.79), G3 (=4.02, =.47). First Session In the first session, all participants were required to complete 5 tasks, and the manager (experimenter) launched these tasks one by one at 10 minute intervals by sending MIM group messages and delivering the required documents to all participants. All these tasks had been completed by the researchers in a pilot study to estimate the time needed for each task. The results showed that about 142 minutes were required to complete all tasks, which means that the participants were not likely to finish all of these tasks in a single experiment session. It is worth emphasizing here that although we asked participants to resume and complete these tasks in the second session, we did not inform them of this until the start of the second session.

### Chapter 2 Basic HTML & CSS
We created the same Web working environment for each participant in both sessions, including a computer with a 19 screen with the following software installed: Windows XP Professional, Firefox with MB, Microsoft Instant Messenger (MIM), and Windows Office 2003. We instructed the participants that they could use any available tools to assist them in their tasks, including pen and paper (provided). On June 29, a week before the beginning of the first session, we held a 20 minute training session of the MB for the participants in G2 and G3 according to their different configurations (with or without MT support) and asked them to practice using the MB during the following…（截图下缘截断）。附图微小字幕不可辨。



<!-- slide: 12 -->

## 网页区域: <div>

- 一个用来指示网页中某个逻辑区域的标签
- 默认没有显示外观，但你可以为其添加样式


a section or division of your HTML page (block)
```html
<div class="shout">
  <h2>Spatula City!  Spatula City!</h2>
  <p class="special">See our spectacular spatula specials!</p>
  <p>We'll beat any advertised price!</p>
</div>
```
Output：标题、段落均红色；第二行黄色背景、粗体；标题粗体。



<!-- slide: 13 -->

## 内联区域: <span>

- 没有显示的外观，但你可以为其添加样式或者ID，应用在span里面的文本
- <span>是一个行内标签，用来组合行内的多个元素。
- 可是, 我们何时要使用<div>, <span>, 何时使用<p>, <h1>呢?
- div占用的位置是一行。
- span占用的是内容有多宽就占用多宽的空间距离。


an inline element used purely as a range for applying styles
```html
<h2>Spatula City!  Spatula City!</h2>
<p>See our <span class="special">spectacular</span> spatula specials!</p>
<p>We'll beat <span class="shout">any advertised price</span>!</p>
```
Output：Spatula City! Spatula City!（黑色粗体标题）；See our **spectacular** spatula specials!（spectacular 黄色背景、粗体）；We'll beat any advertised price!（any advertised price 红色）。



<!-- slide: 14 -->

## CSS 上下文选择器

- 只有当网页中的选择器2(selector2)在选择器1(selector1 )里面时应用给定的属性(properties)
- selector1 selector2 {
- properties
- }
- CSS
- selector1 > selector2 {
- properties
- }
- CSS
- 只有当网页中的选择器2(selector2)直接被选择1(selector1 )包含时应用给定的属性(properties)      (选择器2的标签紧随选择器1的标签，中间不夹带其它标签 )

<!-- slide: 15 -->

## 上下文选择器 示例



```html
<p>Shop at <strong>Hardwick's Hardware</strong>...</p>
<ul>
  <li>The <strong>best</strong> prices in town!</li>
  <li>Act while supplies last!</li>
</ul>
```
```css
li strong { text-decoration: underline; }
```
Output：Shop at **Hardwick's Hardware**...
- The **best** prices in town!（best 加下划线）
- Act while supplies last!



<!-- slide: 16 -->

## 更多复合示例



```html
<div id="ad">
  <p>Shop at <strong>Hardwick's Hardware</strong>...</p>
  <ul>
    <li class="important">The <strong>best</strong>
    prices in town!</li>
    <li>Act <strong>while supplies last!</strong></li>
  </ul>
</div>
```
```css
#ad li.important strong { text-decoration: underline; }
```
Output：Shop at **Hardwick's Hardware**...
- The **best** prices in town!（best 加下划线）
- Act **while supplies last!**（粗体无下划线）



<!-- slide: 17 -->

## CSS 层叠

- 浏览器的样式表优先级最低.
- 用户的样式表优先于浏览器的样式表.
- 网页制作者的样式表优先于用户跟浏览器的样式表 .
- (X)HTML 的样式属性优先级高于任何定义在样式表中的样式规则.
- 在一个样式表中，当发生冲突时，指定最详细明确的样式规则生效.

<!-- slide: 18 -->

## 选择器特征值

- CSS 选择器的特征值是形如abcd  的四位数
- 对于变量a ，如果该样式采用(X)HTML样式属性指定的话，记为1 ，否则记为0 。
- 统计出选择器中ID属性的个数，把值赋给b 。
- 把选择器中属性的个数，伪类的个数，类名的个数求和，结果赋给  c.
- 统计选择器中元素名的个数，将其值赋给 d.
- 忽略伪元素.
- 当两个样式规则拥有同样的特征值，后一个出现的起作用
- 最后，带有!important  的样式规则拥有最高优先级


```css
body {
    font-size: 24px;
}
p {
    background: lightblue !important;
}
p {
    background: none;
}
```
The !important rule takes precedence.



<!-- slide: 19 -->

## 选择器特征值

| 选择器 | 选择器类型 | 特征值 |
|---|---|---|
| * | Universal Selector | 0000 <br>(a = 0, b = 0, c = 0, d = 0) |
| li | 元素名 | 0001 <br>(a = 0, b = 0, c = 0, d = 1) |
| ul li | 元素名 | 0002 <br>(a = 0, b = 0, c = 0, d = 2) |
| div h1 + p | 元素名 | 0003 <br>(a = 0, b = 0, c = 0, d = 3) |
| input[type=’text’] | 元素名 + 属性 | 0011 <br>(a = 0, b = 0, c = 1, d = 1) |
| .someclass | 类名 | 0010 <br>(a = 0, b = 0, c = 1, d = 0) |
| div.someclass | 元素名 + 类名 | 0011 <br>(a = 0, b = 0, c = 1, d = 1) |
| div.someclass.someother | 元素名 + 类名 + 类名 | 0021 <br>(a = 0, b = 0, c = 2, d = 1) |
| #someid | ID名 | 0100 <br>(a = 0, b = 1, c = 0, d = 0) |
| div#someid | 元素名 + ID名 | 0101 <br>(a = 0, b = 1, c = 0, d = 1) |
| style (attribute) | 样式(属性) | 1000 <br>(a = 1, b = 0, c = 0, d = 0) |

<!-- slide: 20 -->

## CSS 继承

- 许多CSS规则的属性可以被相应规则的孩子元素继承，但有的却不可以。
- 可以被继承的属性类型: text, color, and font
- 不可以被继承的属性类型: border, margin, padding
- 对于具体应用，所有的直接或继承的样式规则的作用是一样的
- 如果你不记得一个属性是否可继承, 最好通过测试来验证下, 而不是通过Google搜索和 W3-School的教程

<!-- slide: 21 -->

## 概述

- 更多CSS知识
- 样式化网页区域
- 布局介绍

<!-- slide: 22 -->

## CSS 的盒子模型

CSS box model：从外到内为 Margin（外边距）、Border（边框）、Padding（内边距）及 Content container（内容容器）。Width 与 Height 为内层内容区的宽、高；Margin 介于外侧虚线与边框之间；Padding 介于边框与内容容器的边界（Boundary of content container）之间。
- 为了方便布局, 每个元素包括:
  - 该元素的实际内容
  - 环绕元素的边框
  - 在内容跟边框之间的内边距(内部)
  - 在边框与其他内容之间的外边距(外部)
- 宽度(width) = 内容宽度+ 左/右内边距+ 左/右外边距高度(height) =内容宽度+ 上/下 内边距+ 上/下外边距

<!-- slide: 23 -->

## 文档浮动– 块元素

块级元素示意：浏览器窗口内有六个依次纵向排列的、等宽矩形块，分别为 `h1`、`h2`、`p`、`h2`、`p`、`p`。每个块独占一行，段落块比标题块高。

<!-- slide: 24 -->

## 文档浮动– 内联元素

行内元素示意：浏览器窗口中的一个 `p` 块内，第一行依次是 `text`、`em`、`text`，第二行依次是 `text`、`a`、`text`。每个行内元素仅占自身内容宽度，在行中水平排列并随可用宽度换行。

<!-- slide: 25 -->

## 文档浮动– 更大的示例



浏览器页面中从上到下排列四个块：
- h1：第一行 text；第二行 text。
- h2：text。
- p：第一行 text、em、text；第二行 text、a、text。
- p：第一行 text、img；第二行 text、a。
每个块及内部元素各有自己的矩形边界。



<!-- slide: 26 -->

## CSS 边框的属性



```css
h2 { border: 5px solid red; }
```
输出：“This is a heading.”（红色5px实线边框）。

| property | description |
|---|---|
| border | thickness/style/size of border on all 4 sides |

- thickness（厚度）：以 px、pt、em 或 thin、medium、thick 指定。
- style（样式）：none、hidden、dotted、dashed、double、groove、inset、outset、ridge、solid。
- color：指定方式同前面的文字和背景色。



<!-- slide: 27 -->

## 更多边框(border)属性

| 属性 | 描述 |
|---|---|
| border-color, border-width, border-style | 设置边框在四个方向的属性 |
| border-bottom, border-left, border-right, border-top | 设置边框在特定方向的所有属性 |
| border-bottom-color, border-bottom-style, border-bottom-width, border-left-color, border-left-style, border-left-width, border-right-color, border-right-style, border-right-width, border-top-color, border-top-style, border-top-width | 设置边框在特定方向的属性 |
| 完整边框属性列表 |  |

<!-- slide: 28 -->

## 边框(border) 例子2

- 边框的每个方向上的属性都可以单独设置
- 如果你省略一些属性设置，它们将被设置为默认值 (例如上面例子中的 border-bottom-width)


```css
h2 {
    border-left: thick dotted #CC0088;
    border-bottom-color: rgb(0, 128, 128);
    border-bottom-style: double;
}
```
输出：This is a heading. 左侧为厚紫红色点线，下侧为青绿色双线。



<!-- slide: 29 -->

## CSS 内边距(padding)的属性

| 属性 | 描述 |
|---|---|
| padding | 四个方向都设置内边距 |
| padding-bottom | 设置下内边距 |
| padding-left | 设置左内边距 |
| padding-right | 设置右内边距 |
| padding-top | 设置上内边距 |
| 完整内边距属性列表 |  |

<!-- slide: 30 -->

## 内边距 例子 1



```css
p { padding: 20px; border: 3px solid black; }
h2 { padding: 0px; background-color: yellow; }
```
输出：
- This is the first paragraph：3px黑框，20px内边距。
- This is the second paragraph：同上。
- This is a heading：黄色背景，0px内边距。



<!-- slide: 31 -->

## 内边距 例子 2

- 每个方向上的内边距都可以被单独设置
- 要注意的是内边距的背景色跟其所在元素的背景色相同


```css
p {
    padding-left: 200px; padding-top: 30px;
    background-color: fuchsia;
}
```
输出：两段各自为fuchsia背景，文字距左边200px、上边30px。
This is the first paragraph
This is the second paragraph



<!-- slide: 32 -->

## CSS 外边距属性

| 属性 | 描述 |
|---|---|
| margin | 设置4个方向上的外边距 |
| margin-bottom | 仅设置底部外边距 |
| margin-left | 仅设置左方外边距 |
| margin-right | 仅设置右方外边距 |
| margin-top | 仅设置顶部外边距 |
| 完整外边距属性列表 |  |

<!-- slide: 33 -->

## 外边距 例子1

- 注意到外边距总是透明的(它们不包含所在元素的背景色。)


```css
p {
    margin: 50px;
    background-color: fuchsia;
}
```
输出：两段各自背景fuchsia，背景色区域外保留50px外边距：
This is the first paragraph
This is the second paragraph



<!-- slide: 34 -->

## 外边距 例子2

- 每个方向上的外边距可被单独设置


```css
p {
    margin-left: 8em;
    background-color: fuchsia;
}
```
输出：两段粉紫色背景左边缘距离容器8em：
This is the first paragraph
This is the second paragraph



<!-- slide: 35 -->

## CSS 尺寸属性

| 属性 | 描述 |
|---|---|
| width, height | 设置元素的宽度跟高度<br>(仅对块元素) |
| max-width, max-height, min-width, min-height | 设置元素的最大/最小 尺寸 |



```css
p { width: 350px; background-color: yellow; }
h2 { width: 50%; background-color: aqua; }
```
输出：宽350px、黄色背景的段落“This paragraph uses the first style above.”；父容器宽度50%、aqua背景的标题“An h2 heading”。



<!-- slide: 36 -->

## 中间对齐一个块元素: 自动化(auto) 边缘

- 如果宽度(width) 被设定，效果会较好 (否则, 可能出现占据整个网页宽度的情况)
- 在块元素内设置内联元素的中央对齐，
- 使用：  text-align: center


```css
p {
    margin-left: auto;
    margin-right: auto;
    width: 750px;
}
```
输出：固定宽750px、左右自动外边距实现居中。
Lorem ipsum dolor sit amet, consectetur adipisicing elit, sed do eiusmod tempor incididunt ut labore et dolore magna aliqua.



<!-- slide: 37 -->

## 总结

- 更多CSS知识
  - HTML 属性: id, class
  - 多重类
  - 伪类
- 样式化网页区域
  - 网页区域化的目的
  - div, span
  - CSS 上下文选择器
  - CSS 层叠 和 继承
- 布局介绍
  - 盒子模型, 文档浮动
  - 边框,内边距, 外边距的属性
  - 尺寸的属性

<!-- slide: 38 -->

## 练习

- 完成我们这次课程的例子
  - 原始例子可从这里下载
  - 最后效果应该如下所示:


示例网页：深蓝色背景，顶部左侧站点名称 programme（design by CSS Templates），右侧导航 Home、Blog、Photos、About、Links、Contact。左侧白色主内容区、右侧深蓝侧栏 CATEGORIES（Leture Notes、Labs、Homeworks）。

**Welcome to Programme**

This is Programme, a free, fully standards-compliant CSS template designed by FreeCssTemplates for CSS Templates. This free template is released under a Creative Commons Attribution 3.0 license, so you're pretty much free to do whatever you want with it (even use it commercially) provided you keep the links in the footer intact. Aside from that, have fun with it :)

Sed lacus. Donec lectus. Nullam pretium nibh ut turpis. Nam bibendum. In nulla tortor, elementum ipsum. Proin imperdiet est. Phasellus dapibus semper urna. Pellentesque ornare, orci in felis. Donec ut ante. In id eros. Suspendisse lacus turpis, cursus egestas at sem.

July 07, 2010 Posted by Someone — Read More | Comments

**Lorem ipsum sed aliquam**

Sed lacus. Donec lectus. Nullam pretium nibh ut turpis. Nam bibendum. In nulla tortor, elementum vel, tempor at, varius non, purus. Mauris vitae nisl nec metus placerat consectetuer. Donec ipsum. Proin imperdiet est. Phasellus dapibus semper urna. Pellentesque ornare, orci in consectetuer hendrerit, urna elit eleifend nunc, ut consectetuer nisl felis ac diam. Etiam non felis. Donec ut ante. In id eros. Suspendisse lacus turpis, cursus egestas at sem. Mauris quam enim, molestie in, rhoncus ut, lobortis a, est.



<!-- slide: 39 -->

## 进阶阅读

- W3C CSS2 Specification:  http://www.w3.org/TR/REC-CSS2/
- W3Schools CSS2 Reference: http://www.w3schools.com/css/css_reference.asp
- W3Schools CSS Tutorial: http://www.w3schools.com/css/default.asp
- Chapter 3, 4, 7, 8, and 11 of Beginning CSS Cascading Style Sheets for Web Design, second edition
- http://www.barelyfitz.com/screencast/html-training/css/positioning/
- http://www.quirksmode.org/css/display.html
- http://en.wikipedia.org/wiki/User-centered_design
- http://www.stcsig.org/usability/newsletter/9807-webguide.html

<!-- slide: 40 -->



Web 2.0概念图：
- 数据/内容：Hard to Recreate Data，Enrichment & Annotation，Copyrighted & IP Content，Unique Formulas，Software That Gets Better The More People Use it。
- 界面与服务：Face（HTML, Ajax, Flash, etc.）；OpenSim；Services/API（RSS, REST, SOAP, JSON, etc.）；user control、small pieces、permalinks。
- 用户及交互：people、World-Wide Web；各层与人通过 HTTP/TCP stream 进行 two-way interaction（双向交互）；数据通过 HTTP 连接服务及 mash-up。
- 特征关键词：trust、tagging、beta、unintended uses、user contributions、effortless scalability、radical decentralization、customer self-service、mass service of micromarkets、software as a service、right to remix、participation。
- 应用/技术示例：blogs、wikis、VOIP、podcasting、filtering、sharing、social search、collaboration、social bookmarking、RIAs、Ajax、SSE、RoR、BitTorrent、KatrinaList、Wikipedia、Skype。


- Thank you!
