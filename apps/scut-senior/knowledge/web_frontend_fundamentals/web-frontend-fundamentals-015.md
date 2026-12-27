---
source_id: web-frontend-fundamentals-015
course_id: web_frontend_fundamentals
title: "Lecture 5 Floating and Positioning(C)"
original_file: "学科资料/web开发前端技术基础/ppt/Lecture 5 Floating and Positioning(C).ppt"
document_role: note
year: 
locator_type: slide
---

# Lecture 5 Floating and Positioning(C)

<!-- slide: 1 -->

## 第五讲 浮动与定位

<!-- slide: 2 -->

## 概要

- 浮动元素
- 缩放与定位
- 邪恶的IE
- 思考 …
  - 声明式编程
  - 以用户为中心的设计

<!-- slide: 3 -->

## CSS float 属性

- 从正常的文件流中移出; 浮动元素下方的内容将会环绕它


```css
img.headericon {
    float: right;    width: 130px;
}
```
输出（Borat 为链接，右上图像宽130px，文字环绕）：
Borat Sagdiyev (born July 30, 1972) is a fictional Kazakhstani journalist played by British-Jewish comedian Sacha Baron Cohen. He is the main character portrayed in the controversial and successful film Borat: Cultural Learnings of America for Make Benefit Glorious ...



| 属性 | 描述 |
|---|---|
| float | 悬停的方向; 可以是left, right 或者 none(默认) |

<!-- slide: 4 -->

## float元素图解



页面中：
- h1 内有 text。
- 右侧浮动的虚线 div id="sidebar" 内独立三行 text、text、text，占据 h1 和第一个 p 右部。
- 第一个 p 的左区：第一行 text、em；第二行 text、a、text；第三行 text。
- 第二个 p：第一行 text、img；第二行 text、a。
第二段位于浮动侧边栏下方。



<!-- slide: 5 -->

## 常见的 float 错误: 缺少width

- 浮动的块元素必须要有width属性
  - 如果浮动元素的宽度没有指定, 它将会占用整个页面宽度. 这样, 就没有内容可以环绕它.


- I am not floating, no width：未浮动、不指定宽度，青绿色块横跨容器。
- I am floating right, no width：向右浮动、不指定宽度，红色块贴右并按文字宽度缩小。
- I am not floating, 45% width：未浮动，宽45%，青绿色块靠左。
- I am floating right, 45% width：向右浮动，宽45%，红色块靠右，与前一块同一行。



<!-- slide: 6 -->

## clear 属性

| 属性 | 描述 |
|---|---|
| clear | 不允许浮动的元素跟这个元素重叠;<br>可以是left, right, 或者none(默认) |



```css
p { background-color: fuchsia; }
h2 { clear: right; background-color: yellow; }
```
输出：左侧fuchsia段落，右侧浮动Homestar Runner图像，标题清除右浮动，整行黄色背景并位于图像下方。

Homestar Runner is a Flash animated Internet cartoon. It mixes surreal humour with references to 1980s and 1990s pop culture, notably video games, classic television and popular music.

**My Homestar Runner Fan Site**



<!-- slide: 7 -->

## Clear 图解

- div#sidebar { float: right; }
- p { clear: right; }
- CSS


页面中：
- h1 内有 text。
- 右侧浮动的虚线 div id="sidebar" 内独立三行 text、text、text，占据 h1 和第一个 p 右部。
- 第一个 p 的左区：第一行 text、em；第二行 text、a、text；第三行 text。
- 第二个 p：第一行 text、img；第二行 text、a。
第二段位于浮动侧边栏下方。




顶部 h1（内部 text）左侧，右上虚线框 div id="sidebar"（其中三行 text、text、text）。
第一个 p 整块移到 sidebar 下方，横跨页面宽度，第一行 text、em、text、a，第二行 text。
第二个 p 位于第一个下面，第一行 text、img，第二行 text、a。



<!-- slide: 8 -->

## 常见的错误: 容器太短



```html
<p><img src="images/homestar_runner.png" alt="homestar runner" />
  Homestar Runner is a Flash animated Internet cartoon.
  It mixes surreal humour with ....</p>
```
```css
p { border: 2px dashed black; }
img { float: right; }
```
输出：Homestar Runner is a Flash animated Internet cartoon. It mixes surreal humour with ....
右侧浮动图片高于文字段落，段落底部虚线边框不能包围图片。

We want the p containing the image to extend downward so that its border encloses the entire image.


- 我们想让p元素向下延伸, 使其边框能够完全包住整个图片

<!-- slide: 9 -->

## overflow 属性

| 属性 | 描述 |
|---|---|
| overflow | 指明当一个元素的内容太大的时候该怎么做; 可以是auto, visible, hidden, scroll, 或者 inherit |



```css
p { border: 2px dashed black;
    overflow: hidden; }
```
输出：Homestar Runner is a Flash animated Internet cartoon. It mixes surreal humour with ....
右侧浮动图片被段落完整的黑色虚线边框包围。



<!-- slide: 10 -->

## 多列布局



```html
<div>
  <p>first paragraph</p>
  <p>second paragraph</p>
  <p>third paragraph</p>
  Some other text that is important
</div>
```
```css
p { float: right; width: 20%; margin: 0.5em;
    border: 2px solid black; }
div { border: 3px dotted green; overflow: hidden; }
```
输出：绿色点线 div 容器包围四块内容，从左到右为 Some other text that is important、third paragraph、second paragraph、first paragraph，三个段落各有黑色实线边框。



<!-- slide: 11 -->

## 概要

- 浮动元素
- 缩放与定位
- 邪恶的IE
- 思考 …
  - 声明式编程
  - 以用户为中心的设计

<!-- slide: 12 -->

## position 属性

| 属性 | 取值 | 描述 |
|---|---|---|
| position | static | 默认位置 |
|  | relative | 相对于正常位置进行相对定位 |
|  | absolute | 相对于所包含 的元素进行绝对定位 |
|  | fixed | 相对于浏览器窗口进行绝对定位 |
| top, bottom, left, right | 与盒子四边的距离 |  |

- div#ad {
- position: fixed;
- right: 10%;
- top: 45%;
- }
- CSS

<!-- slide: 13 -->

## Absolute 定位

- 从正常的文件流中移出(跟float相似)
- 以包含它的块元素为参考进行相对定位(假如该块元素也是用absolute或者relative定位)
- 真正的位置由 top, bottom, left, right 的值决定
- 通常应该指定一个 width 属性
- #menubar {
- position: absolute;
- left: 400px;
- top: 50px;
- }
- CSS
页面自上而下为 div id="area1"、div id="area2"、p。另有 div id="menubar" 矩形浮在右上区域，跨越 area1 与 area2 的分界线，上部与 area1 重叠，下部与 area2 重叠。

<!-- slide: 14 -->

## Relative 定位

- 以absolute定位的元素通常参照整个页面的四角进行定位
- 为了避免以absolute定位的元素参照其他元素的四角进行定位, 把用absolute 定位的元素封装在一个用 relative 定位的元素里面
- #area2 { position: relative;}
- CSS
页面自上而下为 div id="area1"、div id="area2"、p。div id="menubar" 矩形位于 area2 内的右侧区域，不与 area1 或 p 重叠。

<!-- slide: 15 -->

## Fixed 定位

- 从正常的文件流中移出(跟float相似)
- 相对于浏览器窗口进行定位
  - 甚至当用户滚动页面时, 元素仍会留在同样的位置
- #menubar {
- position: fixed;
- left: 400px;
- top: 50px;
- }
- CSS
页面窗口显示顶端一块部分裁切的区域及两个 p 块；div id="menubar" 保持在右上区域，覆盖顶部区域下部和上方 p 区域右侧，不随下方 p 改变位置。

<!-- slide: 16 -->

## 对齐 vs. 浮动 vs. 定位

- 首先, 使用 align 进行布局
  - 水平对齐: text-align
    - 用在块元素上; 它对齐在其内部的内容 (不只是文本, 但不是元素本身)
  - 垂直对齐: vertical-align
    - 用在行内元素上, 它垂直地对齐它自己与它包含的元素
- 如果 alignment 不凑效, 尝试使用 float
- 如果 float 不凑效, 尝试使用 position
  - absolute / fixed 定位是最后的解决方法, 并且不应被过度利用
- 更多布局的例子

<!-- slide: 17 -->

## 关于行内盒模型的细节

- size 属性 (width, height, min-width, 等.) 会被行内盒模型忽视
- margin-top 和 margin-bottom 会被忽视, 但 margin-left 和margin-right 则不会
- 块元素盒模型的 text-align 属性控制它里面行内盒模型的水平位置
  - text-align 并不会对齐页面上的块元素
- 每一个行内盒模型的 vertical-align 属性会使它在其块元素中保持对齐

<!-- slide: 18 -->

## vertical-align 属性

- 可以是 top, middle, bottom, baseline (默认), sub, super, text-top, text-bottom, 或者长度值 或者 使用 %
  - baseline属性指的是与非悬挂字母的底部对齐
图示单词 Type 的 baseline（基线）：水平线通过 T、y、p、e 的主体字形下沿，y、p 的下伸部分越过基线；箭头指向该水平线。

| 属性 | 描述 |
|---|---|
| vertical-align | 指定一个行内元素应该如何垂直对齐.该属性定义行内元素的基线相对于该元素所在行的基线的垂直对齐. |

<!-- slide: 19 -->

## vertical-align 例子



```html
<p style="background-color: yellow;">
<span style="vertical-align: top; border: 1px solid red;">
Don't be sad! Turn that frown
<img src="images/sad.jpg" alt="sad" /> upside down!
<img style="vertical-align: bottom" src="images/smiley.jpg" alt="smile" />
Smiling burns calories, you know.
<img style="vertical-align: middle" src="images/puppy.jpg" alt="puppy" />
Anyway, look at this cute puppy; isn't he adorable!  So cheer up,
and have a nice day.  The End.
</span></p>
```
输出：黄色背景、红边框的跨行文本，sad、smiley 与 puppy 三个图像分别处于默认、bottom 和 middle 对齐位置；完整正文与上述代码同。



<!-- slide: 20 -->

## 常见错误: 图片下的空白

- 即使 padding 和 margin 都是 0, 图片下面仍然有红色的空白
- 这是因为图片垂直对齐于这个段落的基线(不同于底部)
- 设定为 bottom 的 vertical-align 属性可以解决这个问题 (也可以把line-height 设为 0px)


```html
<p style="background-color: red; padding: 0px; margin: 0px">
<img src="images/smiley.png" alt="smile" />
</p>
```
输出：红色背景区域横跨容器，左侧为黄色笑脸图；图像下方仍可见窄红色区域，内外边距均设置为0px。



<!-- slide: 21 -->

## display 属性

- 值: none, inline, block, run-in, table, table-caption, …
  - 不是所有的浏览器都支持所有的类型(从这个网址上可以查到http://www.quirksmode.org/css/display.html )
- 尽量少用, 因为它会彻底地改变网页的布局
- h2 { display: inline; background-color: yellow; }
- CSS
- output
- This is another heading
- This is a heading

| 属性 | 描述 |
|---|---|
| display | 设定元素该呈现为CSS盒模型中的哪种类型 |

<!-- slide: 22 -->

## display 属性

display中inline-flex和flex区别


display: flex 将对象作为弹性伸缩盒显示

display: inline-flex 将对象作为内联块级弹性伸缩盒显示




flex：父元素的尺寸不会跟随子元素尺寸动态调整，不设置时默认是100%

inline-flex：则会使父元素尺寸跟随子元素们的尺寸动态调整



<!-- slide: 23 -->

## 以行内的方式显示块元素

- 列表和其它块元素可以以行内的方式显示
  - 从左到右在同一行上显示
  - 宽度由内容决定(块元素占据整个页面的宽度)


```html
<ul id="topmenu">
  <li>Item 1</li>
  <li>Item 2</li>
  <li>Item 3</li>
</ul>
```
```css
#topmenu li {
  display: inline;
  border: 2px solid gray;
  margin-right: 1em;
}
```
输出：Item 1、Item 2、Item 3 横向排列，分别带灰色边框，右侧间距1em。



<!-- slide: 24 -->

## visibility 属性

- hidden 元素仍然会占据屏幕的空间, 但是不会显示出来
  - 把 display 设为 none 则不会占据任何空间
- 可以用来显示/隐藏页面上的HTML内容, 作为对事件的响应
- p.secret { visibility: hidden }
- CSS
- output

| 属性 | 描述 |
|---|---|
| visibility | 设定一个元素是否应该显示在屏幕上; 可以是 visible (默认) 或者 hidden |

<!-- slide: 25 -->

## 概要

- 浮动元素
- 缩放与定位
- 邪恶的IE
- 思考 …
  - 声明式编程
  - 以用户为中心的设计

<!-- slide: 26 -->

## 邪恶的 IE

- IE对于网页设计者和开发者是一个痛苦, 因为它跟W3C的标准不兼容, 而且大部分是故意的
- 奇怪的IE盒模型
- float时会有双倍的外边距
- 当块元素在一个浮动元素下面
- 时, 它会有偏移
- 透明的png (IE 6.0)


标准盒模型与旧IE盒模型对比：
- 两个模型从外至内均为 Margin → Border → Padding → Content。
- 上图（标准盒模型）蓝色width箭头只覆盖Content。
- 下图（旧IE盒模型）相同width箭头跨越Content、Padding和Border，Content宽度相应更小。
- 蓝色竖直虚线说明两模型标称width相同。



<!-- slide: 27 -->

## 邪恶的 IE

- 有大量的变通方法可以使用, 但最好的是用条件注释装载一个特定的IE样式表
- gt, lt, gte, lte
- <!--[if IE 7]>
- According to the conditional comment this is Internet Explorer
- <![endif]-->
- <!--[if gte IE 5]>
- According to the conditional comment this is Internet Explorer 5 and up
- <![endif]-->
- XHTML

<!-- slide: 28 -->

## 概要

- 浮动元素
- 缩放与定位
- 邪恶的IE
- 思考 …
  - 声明式编程
  - 以用户为中心的设计

<!-- slide: 29 -->

## 声明式编程

- 声明式编程是一种表达计算的逻辑而没有描述它的控制流的编程范式.
- DSL: SQL, CSS, HTML, WPDL, …
  - 它们在软件开发中是相同的逻辑
  -  提取相同的逻辑
  -  创造一门能规范地描述它们的语言
  -  证明或者验证这种语言
  -  用这种语言去描述其它逻辑
  -  改变这种语言使它能适应更多的场合
- DSL的好处 – 使逻辑客观化
  - 容易编码和调试
  - 可扩展性和可维护性
  - 重用性
  - …

<!-- slide: 30 -->

## 概要

- 浮动元素
- 缩放与定位
- 邪恶的IE
- 思考 …
  - 声明式编程
  - 以用户为中心的设计

<!-- slide: 31 -->

## 什么是设计?

- 设计是规划每个对象和系统创建的基础。
  - 作为动词, “设计”指一个产品, 结构, 系统, 或者原件有意识地从无到有的开发计划.
  - 作为名词, “设计”被用来指最终的计划(解决方案)，例如建议, 绘画, 模型, 描述等，或者指经过设计流程后，实现该计划而获得的最终产品的效果

<!-- slide: 32 -->

## 什么是设计?

建筑设计示例：带有精细彩色马赛克图案的拱形天花板和立柱，装饰繁复。无文字标注。
工业设计示例：由多层弧形金属灯罩构成的吊灯，以向下和反射方式分布暖色照明，简洁外形。
服装设计示例：历史女装正背视图，收紧腰身的系带衣身和长裙；用于比较形式与使用者体验。


twAitter beta 社交网站应用界面（用户界面设计示例）。
顶部：account home、about、blog、contact、Logout (@ericwangqing)。
左侧功能项：Account Home、Tweet Calendar、Scheduled Messages、Follow Management、Settings。
主面板：chi2010 / CHI 2010；Followers: 277，Following: 163，Updates: 33；Bio: (none)；following。
动态面板 ericwangqing，refresh；chi2010 New this year! #chi2010 Super Early Bird Registration, 10% off Early Bird, by Dec 31. http://www.chi2010.org/attendi...；8:44 PM Dec 9th from web。


- 设计是关于我们想要什么, 而不是如何得到

<!-- slide: 33 -->

## 以用户为中心的设计

- 宽泛地说, 以用户为中心的设计 (UCD) 是一门设计哲学 ，也是一个设计过程. 在这个设计过程中的每一个阶段, 界面或者网页必须针对终端用户的需要, 想法和限制去考虑和设计.
- 以用户为中心的设计可以看做一个多阶段问题的解决过程.它不仅需要设计者去分析和预测用户可能会如何使用这个界面, 而且需要根据现实世界中用户的行为来检验他们的猜测是否正确.

<!-- slide: 34 -->

## 常见UCD过程

- 1) 与实际用户或者潜在的终端用户交流, 以找出他们面对的困难, 通常与某个特定的问题有关.
- 2) 找出潜在解决方法的原型.
- 3) 与用户测试这个原型是否有效, 如何有效或者无效.
- 4) 迭代进行原型设计和测试, 重复第2和第3步.
- 5) 根据你的最佳解决方法, 得出一个严密的用户研究(可选, 但推荐)


(Optional, but recommended)
以用户为中心设计流程：
1. Problem Identification and End-User Research
2. Prototyping
3. User Testing
4. Iterative Prototyping（2与3之间循环，原型与用户测试反复迭代）
5. User Study of Solution
整条流程由左向右。



<!-- slide: 35 -->

## UCD – 网页: 目的

- 谁是网页的用户?
- 用户的任务和目的是什么?
- 用户对于网页的体验层次是多少?反之亦然.
- 用户需要网页提供什么功能?
- 用户需要什么信息?它们应该以什么形式提供?
- 用户认为网页应该如何工作?

<!-- slide: 36 -->

## UCD – 网页: 元素

- 可见性
  - 网页的精神模型
  - 重要的元素应该被明确强调
  - 用户应该能一眼就能知道他们能或者不能在网站上做什么
- 易用性
  - 用户应该能够快速和轻松地在网页上找到所需的信息(导航, 搜索, 内容表格, 明确标识的部分, 页码, 代码着色等)
- 易读性
  - 文本应该容易阅读的(例如不应该太长或者太短)
- 语言
  - 清晰, 有效的

<!-- slide: 37 -->

## UCD – 网页: 修辞情境

- 观众
  - 将会使用这个网页的人 (年龄, 地理位置, 种族, 性别, 受教育程度等)
- 目的
  - 这个网页将会被如何使用, 并且观众使用这个网页想要完成的事情(例如购买一件产品, 推销想法, 完成一个任务, 建议, 还有各种劝说)
- 来龙去脉
  - 这种情况发生的环境.
    - 怎样的情况会产生对这个网页的需求?
    - 来龙去脉也包括 这种情况中的社会或者文化因素

<!-- slide: 38 -->

## 总结

- 浮动元素
  - float, clear, overflow
- 缩放与定位
  - 定位(absolute, relative, fixed)
  - 对齐 vs. 浮动 vs. 定位
  - 行内盒模型, vertical-align
  - display, visibility
- 邪恶的IE
- 声明式编程 –DSL的灵魂
- 以用户为中心的设计
  - 设计, UCD
  - UCD 过程
  - UCD – 网页: 目的, 元素, 修辞情境

<!-- slide: 39 -->

## 练习

- 最流行的网页字体是什么, 为什么?
- 现代网页中, 什么是常见布局元素?
- 为什么 “css + div” 风格的布局比 “table” 风格好?
- 一般来说, 建立一个网站/Web应用的第一步是做什么?
- 还有, 我们如何评价一个网页的设计, 它的哪一个属性是最重要的?

<!-- slide: 40 -->

## 阅读资料

- W3C CSS2 规范:  http://www.w3.org/TR/REC-CSS2/
- W3 Schools CSS2 指南: http://www.w3schools.com/css/css_reference.asp
- W3 Schools CSS 指南: http://www.w3schools.com/css/default.asp
- Beginning CSS Cascading Style Sheets for Web Design, second edition (在Wiki上)的第3, 4, 7, 8, 和11章http://www.barelyfitz.com/screencast/html-training/css/positioning/
- http://www.quirksmode.org/css/display.html
- http://en.wikipedia.org/wiki/User-centered_design
- http://www.stcsig.org/usability/newsletter/9807-webguide.html

<!-- slide: 41 -->



Web 2.0概念图：
- 数据/内容：Hard to Recreate Data，Enrichment & Annotation，Copyrighted & IP Content，Unique Formulas，Software That Gets Better The More People Use it。
- 界面与服务：Face（HTML, Ajax, Flash, etc.）；OpenSim；Services/API（RSS, REST, SOAP, JSON, etc.）；user control、small pieces、permalinks。
- 用户及交互：people、World-Wide Web；各层与人通过 HTTP/TCP stream 进行 two-way interaction（双向交互）；数据通过 HTTP 连接服务及 mash-up。
- 特征关键词：trust、tagging、beta、unintended uses、user contributions、effortless scalability、radical decentralization、customer self-service、mass service of micromarkets、software as a service、right to remix、participation。
- 应用/技术示例：blogs、wikis、VOIP、podcasting、filtering、sharing、social search、collaboration、social bookmarking、RIAs、Ajax、SSE、RoR、BitTorrent、KatrinaList、Wikipedia、Skype。


- 谢谢!
