---
source_id: web-frontend-fundamentals-009
course_id: web_frontend_fundamentals
title: "Lecture 16 Mashup"
original_file: "学科资料/web开发前端技术基础/ppt/Lecture 16 Mashup.ppt"
document_role: note
year: 
locator_type: slide
---

# Lecture 16 Mashup

<!-- slide: 1 -->

## Lecture 16 Mashup

<!-- slide: 2 -->

## 概要

- Mashup基础
- Web API
- Google API

<!-- slide: 3 -->

## Mashups = 重新混合的数据

- 数据 + API接口(金融数据（股票、期货、债券等）整合接口，如：Tushare等，东方财富网等网站平台)
- 数据 + 其它数据
- 数据 + 功能（分析、统计、挖掘等）
- 一个 mashup 是一个网页或者应用程序，它从两个或以上数据源获取数据并将数据、显示和功能整合在一起，产生一个新的服务.

<!-- slide: 4 -->

## 为什么需要Mashups ?

- “我们都知道，人们的创造力是无限的。世界上到处都是拥有创造性的人, 成千上万,他们通过有别于我们的思维方式，运用现有的基础平台来创造新东西.”
- –文特·瑟夫


左侧：iGoogle、KML、aggregator、gadget。
右侧可见：dynamic、documents、feeds、maps、gears、mapplet、social graph、aggregator、iGoogle、graph、contacts、atomput…（裁切）、android、offline、theme、base、opensocial、ajax、search history、gadgets、geo-tagged、Google、ad、UI、notebook、gwt、map、mashup、youtube、charts、sync tool、deskto…（裁切）。另有Android机器人及其他服务标识。



<!-- slide: 5 -->

## 文特·瑟夫

- 文顿·瑟夫，现为Google副总裁兼首席互联网顾问。许多人把文顿·瑟夫看作“互联网之父”之一，他是TCP/IP协议和互联网架构的联合设计者之一。在1994年加入MCI之前，文顿·瑟夫曾担任国家研究计划(CNRI)公司的副总裁。1994年12月，《人物》杂志将文顿·瑟夫选为当年“25个最令人着迷的人”之一。

<!-- slide: 6 -->

## 聚合型Mashup

  - 将各种各样相关的网页的信息组合在一个页面上.
  - 更多的信息+更少的点击量 =  更快乐的网页浏览者
  - 示例: http://www.originalsignal.com, http://doggdot.us, http://reader.google.com
Originalsignal 聚合网页截图。顶部 Web、Technology、World、Business、Ente…；Web 2.0 | Digg | Buzz | 15 Blogs | Search。并列栏目 TechCrunch（Google TV - An Awesome Prank；Adobe's Apollo Provides New Ground For…）和 Mashable（MyBlogLog Integrate…；YouTube Users Get P…）。展示多个来源的信息聚合于一个页面。
digg、slashdot、del.icio.us → diggdot.us（now called diggdot.us；why the name change?）。1 new story since your last visit。New **Government Seeks Dismissal of Spy Suit**。截图集中显示多个网站的信息源和新新闻条目，文章摘要细字及截断内容不补写。
Google Reader：左侧 Home、All Items、Starred Items、Shared Items、Add subscription、All subscriptions；右侧 All Items，示例标题 Re: Google Map Off-Center of Containing DIV；提供订阅源列表及聚合阅读内容。其余微小正文不可可靠辨认。

<!-- slide: 7 -->

## 搜索/ 搜索整合型Mashup

  - 搜索型: 让你从API搜索数据
  - 搜索整合型: 让你仅搜索一次,就能马上从多个搜索引擎/API 获取数据.
  - 示例: http://pulpsite.net/zontube/
ZonTubeβ — See Amazon music with YouTube videos / Amazon & YouTube mush-up site。US (amazon.com)、UK (amazon.co.uk)、Japan (amazon...)；Search 输入框及 search 按钮。Categories：Alternative Rock、Blues、Broadway & Vocalists、Children's Music、Christian & Gospel、Classic Rock、Classical、Country。TopSellers：Not Too Late - Norah Jones；Wincing the Night Away - The Shins；Not Too La…（右侧截断）。
Music Mash。输入 whenever wherever，选项 song/lyrics，Go。Found all matching results. WHENEVER, WHEREVER: SHAKIRA。来源标签 Lyrics、YouTube、Rhapsody、Yahoo!。列表：Live Off The Record - Whenever, Wherever；Laundry Service - Whenever, Wherever；Laundry Service - Suerte (Whenever, Wherever)。Google，Gadgets powered by Google。

<!-- slide: 8 -->

## 可视化Mashup

  - 可视化: 获取相关数据并用一种新颖有意思的可视化方式来显示 (例如. 云, 地图)
  - 示例: http://imagine-it.org/amazong/vissimweb.htm, http://www.coverpop.com, http://mathias.cianci.free.fr/
![image](../_visuals/661938cf551ecbb371cfeb1dcac6f30f6518eff30bca24bb19a482e2b147be44.png)

可视化Mashup示例：把商品图片按关联关系组织成以中心商品为根的放射状多层网络；内部节点发出多条连接线，外部各扇区显示对应的关联封面。对应讲义示例 imagine-it.org/amazong/vissimweb.htm；图中文字尺寸不足以辨读。


![image](../_visuals/19cf4e1946b8b1798ee66d93a1f02fc19cadc3595918b1b64de85d194a4f5036.png)

Coverpop：将大量封面图片排成密集、色彩分区的拼贴地图，在局部选中一件商品时放大显示封面及商品信息。原始低分辨率截图浮层细字不可靠辨读。


![image](../_visuals/9b9f60fb556d30e4bd099849f60aaa19650d6bf6785cb4f2abdd79e0db0b7869.png)

Feat Way；Find path from Christina Aguilera to…；图中说明：This Graph represents the complete path from Christina Aguilera to Celine Dion。灰色图区域由连接线及若干中间音乐人节点构成从两位音乐人之间的路径。中间节点细字不可可靠识读。



<!-- slide: 9 -->

## 地图类Mashup

  - 从其它数据来源(包括用户!)获取地理信息并绘制在地图上
  - 地理信息可以是经度/纬度，也可以仅仅是一个地址，城市或被地理API编码的地名，这些都很常见
  - 示例: http://www.81nassau.com/apnews/, http://www.bikely.com, http://imagine-it.org/mashplanet/
美国东部地图上以红色标记针表示新闻地点，右边列出对应新闻，带可折叠类别 Sports、Business、Technology、Strange。地图标注 Minnesota、Wisconsin、Michigan、Chicago、Detroit、New York、Pennsylvania、Ohio、Virginia、North Carolina、South Carolina、Georgia、Florida 等。地图叠加新闻地理信息，实现地理化信息聚合。
Bikely地图Mashup示例：地图上叠加红色骑行路线、绿色定位标记。可见道路编号1834、50、540、70，Wildwood Green Golf Course。红线从左侧向中部定位点，向南穿过540号道路，再延向东南。
MashPlanet：世界地图上有多个地理标记；点击标记后弹出包含缩略图和信息的黑色内容面板；右侧为各种内容分类，底部为搜索/筛选控件。示范地图Mashup叠加来自不同来源的数据。原图低分辨率，微小分类及详情不补写。

<!-- slide: 10 -->

## 手机类Mashup

  - 从API/订阅源获取在线数据 ，然后用跟手机兼容的格式存入
  - 由于很多奇特的web2.0网页无法在手机上显示 (AJAX) ，但是人们仍想能够快速地获得他们要的信息，这便带来了迫切的需求。
- 示例: http://www.411sync.com/cgi-bin/search_api?query=mydigg+txttester, http://www.411sync.com/cgi-bin/search_api?query=daily, http://www.frucall.com
411sync — Info Anywhere, Anytime。Search Results：网页显示一系列蓝色结果链接，每条下方有简短摘要，并提供热门关键词和订阅选项。呈现在线数据以简明列表格式返回，便于手机查看。
411sync — Info Anywhere, Anytime。Enter Search Query，搜索输入框、选择菜单及搜索按钮；Back to 411sync map；Search Results。结果按列表排列，各有文字描述与缩略图，例如蓝色场景、球形彩色物体、动物照片。
Frucall，1-888-DO-FRUCALL。Hear online prices on your cell phone. It's just a phone call away. Call to see how it works. Register Now；It's FREE! 图中并列条形码、手机用户及手机实物，说明可用手机获取商品在线价格。其余微小正文不可可靠辨读。

<!-- slide: 11 -->

## 游戏类Mashup

  - 让玩家猜测一个web对象相关的更多信息 (照片, 好友, 地图线索)
  - 我个人最喜欢的类型 ☺
  - 示例: http://imagine-it.org/flickr/PhotoMunchrs.html, http://imagine-it.org/google/wordhunter.htm, http://imagine-it.org/flickr/flicktionary.htm, http://www.facebook.com
PhotoMunchrs。NEW GAME、HI SCORES；目标词 FEATHER。5×5照片网格中包含与目标词相关或不相关的素材，绿色怪物标记在其中一格；底部 SCORE 0、LEVEL 1、LIVES（三个图标）。照片Mashup猜词游戏示例。说明小字无法可靠辨认。


WordHunter Xtreme。NEW GAME；High Score: 87；Game Over!；Score 20。

| | | | | |
|---|---|---|---|---|
|W|A|N|S|X|
|N|N|H|U|I|
|S|H|B|U|O|
|A|M|L|S|I|
|I|H|A|U|X|

SUBMIT WORD；词列表 BLAH、SHAM、HAM、SAM、NAH、HAR。HAR - sarcastic laugh - way better than lol… (UrbanDictionary)。


![image](../_visuals/3aedce8654e83af299552481092e325373da947c070829cae3f594c1a7c3ad4a.png)

Flicktionary，CATEGORY: COMPOUND WORDS，start new game，35 seconds left。上方蓝天田野照片被红叉划去，下方动物照片 + 房屋照片作为复合词猜测线索。原截图题目说明小字无法可靠辨认。


Facebook好友照片猜测型游戏示例：顶部绿色数字36，下方提示及若干好友照片候选卡片，其中第二张呈蓝色选中状态；通过好友信息或照片猜测答案。原图低分辨率，具体题面和人名不可辨认。

<!-- slide: 12 -->

## 其它类型的Mashup

- 还有许许多多让数据 和API糅合的方法.
- 浏览以下网址参见其他人的做法： http://programmableweb.com


|Mashup类别|占比|
|---|---:|
|mapping|20%|
|music|14%|
|video|12%|
|social|10%|
|photo|8%|
|weather|8%|
|travel|8%|
|lyrics|6%|
|microblogging|6%|
|Voice|6%|

来源：ProgrammableWeb.com 08/04/08。



<!-- slide: 13 -->

## 概要

- Mashup基础
- Web API
- Google API

<!-- slide: 14 -->

## 定义: API ... Web API

- Application   (应用)
- Programming(程序)
- Interface 	(接口)


- Web APIs =
- 使用 http(s) 进行传输的API

<!-- slide: 15 -->

## API 类型

- HTTP协议
- 插件(Plugin)
- 可视化(Visual)
- REST | RPC

<!-- slide: 16 -->

## API 类型: HTTP :: RPC

- fooInstance->addNumbers(2, 3);
- <?xml version="1.0"?>
- <methodCall>
- <methodName>Foo.addNumbers</methodName>
- <params>
- <param><value><int>2</int></value></param>
- <param><value><int>3</int></value></param>
- </params>
- </methodCall>
- fooInstance.addNumbers(2, 3);
↓
↓

- PHP

- XML(Network)

- C++

<!-- slide: 17 -->

## API 类型: HTTP :: RPC


- http://api.flickr.com/services/rest/?method=flickr.photos.search&text=pamela+fox

- <rsp stat="ok">
- <photos page="1" pages="2" perpage="100" total="159">
- <photo id="3461223826" owner="37370984@N07" secret="6d0bbbbfa3" server="3512" farm="4" title="Pamela Fox - mapping, red dot fever" ispublic="1" isfriend="0" isfamily="0" />
- <photo id="3461224220" owner="37370984@N07" secret="7365fecf34" server="3605" farm="4" title="Pam pam pam" ispublic="1" isfriend="0" isfamily="0" />
- <photo id="3459126604" owner="44124396772@N01" secret="c54c15ee4b" server="3608" farm="4" title="pamela" ispublic="1" isfriend="0" isfamily="0" />
- </photos>
- </rsp>

<!-- slide: 18 -->

## API 类型: HTTP :: SOAP


- <?xml version="1.0" encoding="utf-8" ?>
- <s:Envelope xmlns:s="http://www.w3.org/2003/05/soap-envelope" xmlns:xsi="http://www.w3.org/1999/XMLSchema-instance" xmlns:xsd="http://www.w3.org/1999/XMLSchema" >
- <s:Body>
- <x:FlickrResponse xmlns:x="urn:flickr">
- [escaped-xml-payload]
- </x:FlickrResponse>
- </s:Body>
- </s:Envelope>
- http://www.flickr.com/services/rest/?method=flickr.test.echo&format=soap&foo=bar

<!-- slide: 19 -->

## API 类型: HTTP :: REST

图示以绿色立方体表示一个独立的资源。
图示以绿色立方体表示一个独立的资源。
图示为绿色立方体，表示另一个资源。
- 应用程序状态和功能 被抽象为离散的资源
- 通过URL，可以访问资源.
- /blog/posts/1234
- 资源共享一个传输状态的统一接口.
- HTTP://
- GET
- POST
- PUT
- DELETE

<!-- slide: 20 -->

## API 类型: HTTP :: REST

蓝色虚线矩形表示 Feed 的边界。
- Feed
绿色立方体资源图标。
绿色立方体资源图标。
绿色立方体资源图标。
绿色立方体资源图标。
绿色立方体资源图标。
绿色立方体资源图标。
- 入口
- GET
- POST
- PUT
- DELETE

<!-- slide: 21 -->

## API 类型: HTTP :: REST


- <?xml version="1.0" encoding="utf-8" ?>
- <catalog_title>
- <id>
- http://api.netflix.com/catalog/titles/series/70023522/seasons/70023522
- </id>
- <title short="The Office: Season  1" regular="The Office: Season 1"/>
- <release_year>2005</release_year>
- <runtime>8700</runtime>
- ...
- </catalog_title>
- http://api.netflix.com/catalog/titles/series/70023522/seasons/70023522

<!-- slide: 22 -->

## API 类型: 可视化

图示为旧式浏览器窗口，页面显示区域为空白。
![image](../_visuals/c29d7bc1291adf059d9fe2339564f673e5f583c2fbaad8fae151c8fc66dae56a.png)

图示：Wellington（惠灵顿）地区的地图，以道路、地名和标注展示 API 地图可视化。道路编号 1、2；标出 Wellington、Kelburn、Mount Victoria、Miramar、Seatoun、Karori 等地。




**Multimedia Slideshow Creators**

Best Online Remixing Tools

1. let's get your IMAGES
2. music
3. finalize

add more · add text · rotate · spotlight · delete · continue

界面由图片列表和编辑操作区组成，用于混合在线多媒体。




**Embed this video**

Copy the code below and paste it into your website.

Preview your embedded video

Click and Drag to select the full Embed Code of your Vimeo Video. Press Ctrl + "C" to copy the code to your clipboard.

Rush Hour London — from Chris Season

LIKE · SHARE · EMBED · HD IS OFF

HD embedding disabled by the owner. Text link will be shown once embedded.

Customize size, color, and other options

Control your player with Vimeo Plus

选中的嵌入代码可见 `type="application/x-shockwave-flash"`、`allowfullscreen="true"`、`allowscriptaccess="always"`、`width="400" height="225"`、`http://vimeo.com/6017188`；其余代码因文本框截断不补写。



<!-- slide: 23 -->

## API 类型: 可视化


- <script type="text/javascript" src="http://videocallroom.oovoo.com/oovoorooms.js">
- </script>
- <script type='text/javascript'>
- roomProps.roomID = '60D56CE75A321CE3E01230144F7E8E22';
- roomProps.width = '795';
- roomProps.height = '640'
- roomProps.backgroundColor = '#666666';
- roomProps.captionText = 'Best room ever';
- roomProps.captionColor = '#FFFFFF';
- var myRoom = CreateRoom();
- </script>
三人视频通话可视化：Linda、Jenny、Robert 三个并排视频窗口；下方为 ▶ Play 按钮。

<!-- slide: 24 -->

- API 类型: 可视化 - 展览与监控
![image](../_visuals/37292285e17c38546602e770ee1653583d45edb10c4e472b7e2ffcc6ffc4752b.png)

展览中心 | 监控指挥中心 | 会议室大屏 | 车间看板

展览中心：智能数据大屏，中央为三维城市，左右为统计图表、指标和信息面板。



<!-- slide: 25 -->

- API 类型: 可视化 - 高铁可视化监管
![image](../_visuals/7ed4b72ee91b6c6db2b041908333632885a219a0a70f4c0fcb021634d79177bd.png)

铁公联大数据可视化平台（图题）。图示中央为中国及周边地图和红色地理标记，两侧布置数据指标、列表及柱状图；上方布置汇总指标。小字不足以可靠辨认。


- 国家与区域监管控制中心

<!-- slide: 26 -->

![image](../_visuals/a819e040036e31be5acaf3a1718586d4b49f73b0c195b7564940f28ee421bc44.png)

多屏可视化大屏实例：多组统计图、趋势图、指标、拓扑图、仪表盘和表格并列；小字因摄影分辨率不可可靠识读。


- API 类型: 可视化 - 高铁可视化监管

<!-- slide: 27 -->

- API 类型: 可视化 - 高铁可视化监管
![image](../_visuals/4663ac32566b93b1291c92bdd969fd86f53f564d2478ce571db2059b21c332d0.png)

**长株潭城际铁路线路图**（往常益长高铁）

06:39

上行（麓谷、长沙西方向）：S6854，S7802。下行（株洲南、湘潭方向）：S7901，S6901，S7903，S6903，S7905。

长株潭城际铁路全长105千米，共设站24座，连接了湖南省长沙、株洲、湘潭三座城市。

图例：CRH6F-A、CRH6F、CJ6、CRH2A、CRH3C；车次（上行）、车型、车次（下行）。

线路经开福寺、长沙、树木岭、香樟路、湘府路、洞井、先锋、芙蓉南、暮云，向湘潭、株洲南方向分叉；图中有列车标记和地铁换乘标识。



<!-- slide: 28 -->

## API 类型: 插件



Facebook 插件示例。导航：Home · Profile · Friends · Inbox 1。

Glogster BETA — poster yourself

Pimp your profile with Glogster.com app!

Widgets: VIEW MY GLOGS (View larger on Facebook)。右侧其他小工具包括 Last.fm Music（Play radio）和 Lucky Cat。




**Block Mobsters**

**Are you sure you want to block this app?**

Mobsters

Start a Mob with your friends. Rise from a petty thief to Mafia Don. Rule MySpace!

more info

Once Blocked:

- You will not receive any invites or communications from this app in the future.
- This app will not be able to access any of your info.
- If you currently have this app installed, it will be uninstalled.

You can unblock an app in Applications Settings at any time.

Block | Cancel




NETVIBES – Welcome Home

示例为可定制的聚合门户，将多个插件以三列面板组织在同一页面：网络状态/联系人、财经报价、任务列表；Web 搜索、Gmail、新闻、股票查询；天气、短视频搜索和其他输入工具。



<!-- slide: 29 -->

## 插件

- 插件(Plug-in,又称addin、add-in、addon或add-on,又译外挂)是一种遵循一定规范的应用程序接口编写出来的程序。其只能运行在程序规定的系统平台下（可能同时支持多个平台），而不能脱离指定的平台单独运行。因为插件需要调用原纯净系统提供的函数库或者数据。
- 现在很多软件都有插件，插件有无数种。例如在IE中，安装相关的插件后，WEB浏览器能够直接调用插件程序，用于处理特定类型的文件。
- 插件的定位是开发实现原纯净系统平台、应用软件平台不具备的功能的程序，其只能运行在程序规定的系统平台下（可能同时支持多个平台），而不能脱离指定的平台单独运行。因为插件需要调用原纯净系统提供的函数库或者数据。

<!-- slide: 30 -->

## API 类型: 插件


- <widget:preferences>
- <preference name="hellowho" type="text" label="Hello who ?"
- defaultValue="World" />
- </widget:preferences>
- <title>Title of the Widget</title>
- <script type="text/javascript">
- widget.onLoad = function() {
- var who = widget.getValue('hellowho');
- widget.setBody('<p>Hello ' + who + '!</p>');
- }
- </script>


NETVIBES – Welcome Home

示例为可定制的聚合门户，将多个插件以三列面板组织在同一页面：网络状态/联系人、财经报价、任务列表；Web 搜索、Gmail、新闻、股票查询；天气、短视频搜索和其他输入工具。



<!-- slide: 31 -->

## 概要

- Mashup 基础
- Web API
- Google API

<!-- slide: 32 -->

## Google API

- HTTP
- 插件(plugins)
- 可视化(Visual)
- REST | RPC
- Google 的数据API
- 关键词广告 API
- 地理编码API
- Google Map API
- Google 视觉化API
- Google 图表 API
- Google Web 元素
- OpenSocial 小工具
- 电子表格 小工具
- Wave小工具/ 机器人

<!-- slide: 33 -->

## Google API: Google Map的API


地图界面：MAP TYPE（可选择地图类型，三个图标）；ZOOM IN、ZOOM OUT（放大、缩小）。背景为卫星地图。
![image](../_visuals/c822a86e79207baeccf065e362f8fc01cbc4b0ae5a7a3ecd2468aef3ab378254.jpg)

地图 Mashup 示例：Das Bermuda-Dreieck（百慕大三角）；EURO 2008（欧洲足球赛地图）；Weltstädte mit Flagge（世界城市及旗帜）；TAPS: Trans Alaska Pipeline（跨阿拉斯加输油管线）。


![image](../_visuals/5f8798e8bf33eacd4193b41faf2db7836ea51c1f308d9edc6fd102d5bce73e19.png)

Google 地图热力图示例：北美地图上叠加红、黄两色热力点，展示不同区域的密度。地图模式：Map、Satellite、Hybrid、Terrain；左侧缩放与方向控件。


Google Maps API示例：芝加哥（Chicago, IL）城市地图，若干紫色位置标记和红色A标记，蓝、绿、红等路线叠加。A标记的信息窗：Address: Chicago, IL；Get directions: To here - From here；Search nearby - Save to My Maps。
- 迷你地图
- JS 地图的 API
- Flash地图的API
- 静态地图的API
- 地图数据的API

<!-- slide: 34 -->

## Google API: Google Map的API

- TrendsMap

<!-- slide: 35 -->

## Google API: Google Wave的API

Google Wave API 中 Robot（机器人）概念的示意插画：金属机器人外观，双臂抬起；无代码或参数。
Google Wave API 的小工具（Gadget）概念示意：蓝色应用窗格内有饼图、柱状图、表格及仪表盘四种组件。


Google Wave 嵌入结构：
- Your awesome website. 网页中内嵌 A very interesting wave.
- 嵌入区由 `<script src=...>` 加载 Chromeless Wave Client。
- Chromeless Wave Client ←→ Wave Server（双向通信）。



<!-- slide: 36 -->

## Google API: Google Wave的API


- public class MaileyBotServlet extends AbstractRobotServlet {
- public void processEvents(RobotMessageBundle bundle) {
- Wavelet wavelet = bundle.getWavelet();
- sendEmail(wavelet.getTitle());
- }
- public void sendEmail(String title) {
- Message msg = new MimeMessage(session);
- msg.addRecipient(Message.RecipientType.TO,
- new InternetAddress("pamela.fox@gmail.com"));
- msg.setSubject("the wave " + title + " was updated");
- Transport.send(msg);
- }
- }

<!-- slide: 37 -->

## Google API: Google Wave的API

- Emoticony (表情符号)
- Cards

<!-- slide: 38 -->

## Google API: Google Data的API

Google Data APIs 示意：Google云状标志周围有 Blogger、YouTube，以及日历、文档、照片、联系人、地图、图表等服务图标，表示通过Data APIs访问多种服务。

<!-- slide: 39 -->

## Google API: Google Docs的API


- POST /feeds/documents/private/full
- <entry xmlns="http://www.w3.org/2005/Atom">
- <category scheme="http://schemas.google.com/g/2005#kind"
- term="http://schemas.google.com/sites/2008#folder" label="folder"/>
- <title>New Folder</title>
- </entry>

<!-- slide: 40 -->

## Google API: Google Docs的API

- Docs 编辑器
- 不需要安装相关的编辑器软件就能实现在线编辑相关文件。

<!-- slide: 41 -->

- 华工邮箱提供PPT、DOC等文档在线API
华南理工大学邮箱在线文档预览示例：Lecture 16 Mashup.ppt（3.39M），邮件标题 New PPT 16。预览课件标题“华工邮箱提供PPT、DOC等文档在线API”，内嵌页面标题“Google API: Google Docs的API”，链接“Docs 编辑器”。South China University of Technology。

<!-- slide: 42 -->

## 总结

- Mashup 基础
  - 定义
  - 类型: 聚合,搜索/搜索聚合, 可视化, 地图,手机, …
  - Web API
- HTTP::RPC, HTTP::SOAP, HTTP::REST
  - 可视化(Visual)
  - 插件(Plugin)
- Google API
  - 地图, Google Wave, 数据, Docs, ...

<!-- slide: 43 -->

## 练习

- 写一个简单的Google Map 的应用程序,一个显示我们学校(South China University of Technology)地图的网页
  - 通过Google搜索获取我们学校的经度纬度
  - 使用Google Maps JavaScript API V3
  - 按照以下教程的步骤： Google Map Javascript API V3 Tutorial

<!-- slide: 44 -->

## 阅读材料

- Mashup (web混合应用程序) http://en.wikipedia.org/wiki/Mashup_%28web_application_hybrid%29
- 可编程的Web http://www.programmableweb.com/
- Google Ajax APIs http://code.google.com/apis/ajax/
- Google Maps API 家族 http://code.google.com/apis/maps/index.html
- 创造你的第一个地图 http://code.google.com/apis/maps/articles/yourfirstmap.html
- Google Maps API 教程 http://econym.org.uk/gmap/

<!-- slide: 45 -->



Web 2.0概念图：
- 数据/内容：Hard to Recreate Data，Enrichment & Annotation，Copyrighted & IP Content，Unique Formulas，Software That Gets Better The More People Use it。
- 界面与服务：Face（HTML, Ajax, Flash, etc.）；OpenSim；Services/API（RSS, REST, SOAP, JSON, etc.）；user control、small pieces、permalinks。
- 用户及交互：people、World-Wide Web；各层与人通过 HTTP/TCP stream 进行 two-way interaction（双向交互）；数据通过 HTTP 连接服务及 mash-up。
- 特征关键词：trust、tagging、beta、unintended uses、user contributions、effortless scalability、radical decentralization、customer self-service、mass service of micromarkets、software as a service、right to remix、participation。
- 应用/技术示例：blogs、wikis、VOIP、podcasting、filtering、sharing、social search、collaboration、social bookmarking、RIAs、Ajax、SSE、RoR、BitTorrent、KatrinaList、Wikipedia、Skype。


- Thank you!
