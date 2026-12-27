---
source_id: computer-networks-045
course_id: computer_networks
title: "20230613_第7章_应用层_20230619170620"
original_file: "学科资料/计算机网络（全英&普通）/复习PPT/计算机网络课程PDF/20230613_第7章_应用层_20230619170620.pdf"
document_role: note
year: 2023
locator_type: page
---

# 20230613_第7章_应用层_20230619170620

<!-- page: 1 -->

第七章 应用层

袁华：hyuan@scut.edu.cn

华南理工大学计算机科学与工程学院

广东省计算机网络重点实验室



<!-- page: 2 -->

第六章回顾

数据段在哪里传输？

通信五元组包含哪些元素？

套接字指的是什么？

UDP提供什么样的数据段传输服务？

TCP提供什么样的数据段传输服务？

TCP怎么保证可靠？

TCP的发送窗口怎么确定？

TCP的持续定时器用来做什么？



TCP/IP Model：自上而下为Application、Transport、Internet、Network Access。图右侧将上两层归入Protocols，下两层归入Networks。

<!-- page: 3 -->

第七章预习

计科1班：81%

网工班：80%





第7章 应用…；主观题1：100%，答题率76%，平均分10/10。温馨提示：网页版（changjiang.yuketang.cn）批改主观题更便捷。
|客观题号|正确率|答题率|平均分|
|---|---:|---:|---:|
|1|87%|80%|1.7/2|
|2|67%|79%|1.3/2|
|3|63%|79%|1.3/2|
|4|80%|79%|1.6/2|
|5|55%|79%|1.1/2|
|6|95%|79%|1.9/2|



总人数91；已完成70，已查看4，未查看17。

总人数76；已完成57，已查看4，未查看15。



第7章 应用…；主观题1：100%，答题率80%，平均分10/10。
|客观题号|正确率|答题率|平均分|
|---|---:|---:|---:|
|1|97%|81%|1.9/2|
|2|74%|81%|1.5/2|
|3|58%|81%|1.2/2|
|4|82%|81%|1.6/2|
|5|77%|81%|1.5/2|
|6|95%|80%|1.9/2|



<!-- page: 4 -->

主要内容

域名解析系统（Domain Name System）

重要的应用

电子邮件E-mail

万维网World wide web

文件传输ftp

远程登陆telnet

多媒体Multimedia

Web2.0

……





**Comparing TCP/IP with OSI**

|TCP/IP Model|Category|OSI Model (corresponding layers)|
|---|---|---|
|Application|Protocols|Application, Presentation, Session (Application Layers)|
|Transport|Protocols|Transport (Data Flow Layers)|
|Internet|Networks|Network (Data Flow Layers)|
|Network Access|Networks|Data Link, Physical (Data Flow Layers)|



<!-- page: 5 -->

为什么需要域名?（弹幕）

为什么需要域名系统?（弹幕）



<!-- page: 6 -->

域名在域名树上（域名空间）

标签（Label）：域名树上的每个节点有个字符串，称为标签。最

大63个字符





DNS域名树示例（由根向下）：
- 通用顶级域：aero、com、edu、gov、museum、org、net、…。
  - com → cisco → eng。
  - edu → uchicago → cs、eng；cs → noise。
  - org → acm、ieee；acm → jack、jill。
- 国家或地区顶级域：au、jp、uk、us、nl、…。
  - au → edu → edu（原图标注）。
  - jp → ac、co；ac → keio → cs；co → nec → csl。
  - nl → vu、oce；vu → cs、law；cs → filts、fluit。



<!-- page: 7 -->

域名和标签有什么关系？

root

域名由标签构成，不超过255个

字符

cn

cn.

从左到右：低级到高级

edu

edu.cn.

两种域名

FQDN：Full Qualified Domain

scut.edu.cn.

scut

Name，完全合格域名，也叫绝对域名

PQDN：Patially Qualified Domain

cs

cs.scut.edu.cn.

Name，部分合格域名，也叫相对域名



<!-- page: 8 -->

域名和Zone

域名是域名空间的一棵子树。

Zone：域名服务器负责或拥有权威的那部分域名空间。

来自：Behrouz A.Forouzan/Sophia C. Fegan《TCP/IP Protocol Suite》



DNS域（Domain）与区（Zone）示意：Root下有顶级域com等分支；com的完整子树构成Domain（图中虚线大边界）。com节点及其未委派部分由独立Zone管理；其下的mhhe子树另划为一个Zone，其边界与该子域的Domain重合（Zone and domain）。

<!-- page: 9 -->

域名服务器

Zone中主服务器 （服务器安放在哪里？）

Zone中还必须有备份服务器

根域服务器：13台（a,b,c…...,m）

代表整个域名空间

域名服务器

权威记录

缓存记录：不权威（具有时效）



<!-- page: 10 -->

域名服务器的主要功能P481

提供域名解析服务：将域名映射为资源记录（A类型、

AAAA类型）

解析方法

递归解析（recursive）

迭代/反复（iterative）





|Type|Meaning|Value|
|---|---|---|
|SOA|Start of authority|Parameters for this zone|
|A|IPv4 address of a host|32-Bit integer|
|AAAA|IPv6 address of a host|128-Bit integer|
|MX|Mail exchange|Priority, domain willing to accept email|
|NS|Name server|Name of a server for this domain|
|CNAME|Canonical name|Domain name|
|PTR|Pointer|Alias for an IP address|
|SPF|Sender policy framework|Text encoding of mail sending policy|
|SRV|Service|Host that provides it|
|TXT|Text|Descriptive ASCII text|



<!-- page: 11 -->

教材上的一个解析例子P484

递归查询 (递归解析、迭代/反复解析)

Flits.cs.vu.nl 想查询 noise.cs.uchicago.edu的IP地址

怎
优
化
？





发起方 flits.cs.vu.nl 向本地名称服务器 cs.vu.nl 查询 noise.cs.uchicago.edu。流程：
1. 发起方→本地服务器：noise.cs.uchicago.edu。
2. 本地服务器→根名称服务器 a.root-servers.net：query。
3. 根服务器→本地服务器：edu。
4. 本地服务器→edu名称服务器 a.edu-servers.net：query。
5. edu服务器→本地服务器：uchicago.edu。
6. 本地服务器→芝加哥大学名称服务器：query。
7. 芝加哥大学服务器→本地服务器：cs.uchicago.edu。
8. 本地服务器→芝加哥大学计算机系名称服务器：query。
9. 计算机系服务器→本地服务器：128.135.24.19。
10. 本地服务器→发起方：128.135.24.19。



<!-- page: 12 -->

优化方法

高速缓存—减少查询环节，提高效率

上例中，本域中的另一台主机如果查询同一个域名，则马上可得到结果

上例中，本域中的另一台主机如果查询另一个域名，如

galah. cs.uchicago.edu ，则可直接发送到权威域名服务器得到权威记录

缺点：缓存中的内容不具有权威性



<!-- page: 13 -->

DNS消息传递

Port=53
Port=53

Resolver In Client
DNS Name Server

UDP
UDP
TCP
TCP

？

query

Reply(512Byte)



<!-- page: 14 -->

什么时候使用TCP?

UDP报文超过512Bytes

对首次请求响应，返回参数TC置位

再请求，建立TCP连接，将数据流分段发送

从(second)服务器的数据更新

主、从 服务器间建立TCP连接

进行批量数据流传输





DNS报文头长12字节，每行32位（前16位为0～15，后16位为16～31）。
|前16位|后16位|
|---|---|
|标识|标志|
|问题数|资源记录数|
|授权资源记录数|额外资源记录数|
其后可变长字段依次为：查询问题；回答（资源记录数可变）；授权（资源记录数可变）；额外信息（资源记录数可变）。



<!-- page: 15 -->

弹幕讨论：查询丢了怎么办？



<!-- page: 16 -->

弹幕讨论：一个大型网站，一个域名对应着一堆IP地址，

DNS解析哪个IP地址？



<!-- page: 17 -->

DNS是否存在不安全的因素？

ICANN诞生前，TLD主要由IANA的Prof. John Postel负责

10台在美国，2欧，1亚（1主在美）

不满商业化，开始“分裂”

Internet  society 信任Postel

Jon Postel 于1998年劫持了根域服务器

可能的攻击点：泛洪查询、伪造应答、缓存。。。。。





<!-- page: 18 -->

No.3习题58% 和 63%

标签的级别就是反应路径的信息

Web服务器在scut三级域名下





单选题（2分）
No.3 在域名“www.scut.edu.cn”中，下面哪个是域名树上最低级的域名标签？
A. cn
B. scut
C. www
D. edu



<!-- page: 19 -->

投票
最多可选3项

除了DNS，你每天用得最多的应用是什么？

微信/QQ

A

新闻网站

B

联机游戏

C

MOOC学习，提交作业等

D

抖音/快手/B站
E

电子邮件
F

搜索引擎
G

写博客，输出类
H

其它
I

提交



<!-- page: 20 -->

主要内容

域名解析系统（Domain Name System）

重要的应用

电子邮件E-mail

万维网World wide web

文件传输ftp

远程登陆telnet

多媒体Multimedia

Web2.0

……





**Comparing TCP/IP with OSI**

|TCP/IP Model|Category|OSI Model (corresponding layers)|
|---|---|---|
|Application|Protocols|Application, Presentation, Session (Application Layers)|
|Transport|Protocols|Transport (Data Flow Layers)|
|Internet|Networks|Network (Data Flow Layers)|
|Network Access|Networks|Data Link, Physical (Data Flow Layers)|



<!-- page: 21 -->

电子邮件 （email 伊妹儿）P488

文本邮件 到 多媒体邮件P490

822
5322
MIME

两大构成

MTA

UA





电子邮件传输：发送方用户代理 → 消息传输代理 → 接收方消息传输代理（邮箱） → 接收方用户代理。
三个阶段：1. 邮件提交；2. 消息传输（SMTP）；3. 最后投递。



<!-- page: 22 -->

回顾：邮件的发、收

SMTP：运行于

MTA之间

POP3：运行于用户

和服务器之间

都构建在TCP之上

服务端口：25/110





发件人用户代理的SMTP客户经TCP连接，使用SMTP向发送方邮件服务器的SMTP服务器发送邮件；发送方邮件服务器另有SMTP客户，经TCP连接以SMTP将邮件发至接收方邮件服务器的SMTP服务器。接收方邮件服务器有POP3服务器，由收件人用户代理的POP3客户经TCP连接读取邮件。

下图1～6步：1 发件人在用户代理撰写/提交邮件；2 通过SMTP发送给发送方邮件服务器；3 邮件缓存；4 通过SMTP发送至接收方邮件服务器；5 将邮件存于用户邮箱；6 接收者通过POP3读取邮件。



<!-- page: 23 -->

POP3 vs. IMAP





|Feature|POP3|IMAP|
|---|---|---|
|Where is protocol defined|RFC 1939|RFC 2060|
|TCP port used|110|143|
|Where is e-mail stored|User's PC|Server|
|Where is e-mail read|Off-line|On-line|
|Connect time required|Little|Much|
|Use of server resources|Minimal|Extensive|
|Multiple mailboxes|No|Yes|
|Who backs up mailboxes|User|ISP|
|Good for mobile users|No|Yes|
|User control over downloading|Little|Great|
|Partial message downloads|No|Yes|
|Are disk quotas a problem|No|Could be in time|
|Simple to implement|Yes|No|
|Widespread support|Yes|Growing|



<!-- page: 24 -->

能上网即可用

Webmail  P499

无须配置，浏览器即可

容量有限



Web邮件示例：华南理工大学电子邮箱登录页面，浏览器通过Web访问邮件系统，网页包含用户名、密码输入和登录按钮。左侧为学校六十周年校庆宣传图片。

<!-- page: 25 -->

No.5的正确率：77% & 55%

考察点：IMAP的特点





单选题（2分）
No.5 电子邮件系统中，如果客户经常移动办公，需要随时读取邮件，客户和服务器之间更适合采用下面哪个协议？
A. SMTP
B. IMAP
C. POP3
D. MIME



<!-- page: 26 -->

主要内容

域名解析系统（Domain Name System）

重要的应用

电子邮件E-mail

万维网World wide web

文件传输ftp

远程登陆telnet

多媒体Multimedia

Web2.0

……





**Comparing TCP/IP with OSI**

|TCP/IP Model|Category|OSI Model (corresponding layers)|
|---|---|---|
|Application|Protocols|Application, Presentation, Session (Application Layers)|
|Transport|Protocols|Transport (Data Flow Layers)|
|Internet|Networks|Network (Data Flow Layers)|
|Network Access|Networks|Data Link, Physical (Data Flow Layers)|



<!-- page: 27 -->

WWW的组成部分

资源，Web页面，Resource (html)

统一资源定位器：URL

万维

网
区别？

通信协议HTTP（HTTPS）

因特

网
Internet

互联

HTTPs（443端口，TCP）

网
联系？
WWW

证书

协商加密

Hash防篡改



<!-- page: 28 -->

Web的体系结构 P504

超级链接

服务器



Web浏览示意：Web浏览器向Web服务器发出HTTPS请求，并接收HTTPS响应，呈现Web页面。网页所需的对象可以来自其他服务器（如fonts.gstatic.com），这些对象可涉及文档、程序、数据库；浏览器也可能与广告、跟踪器等服务（如google-analytics.com）交换数据。

<!-- page: 29 -->

HTTP请求和应答

基于TCP连接

非持续式：一根TCP连接上，一个http请

求和响应（比如，1个页面，页面上10个图

形，需要11根tcp连接）

持续式：一个tcp连接上，可以多个http

请求和响应（只需要一根tcp连接）



HTTP非持久连接时序：万维网客户端发起TCP连接，与万维网服务器完成一次往返（RTT）；随后客户端发送HTTP请求报文，再经过一次RTT取得HTTP响应报文，之后花费传输文档的时间，直到整个文档收到。总耗时示意为2 RTT加文档传输时间。

<!-- page: 30 -->

客户端：浏览器

最重要的工作：处理、解释和显示 收到的HTTP响应

插件（内嵌代码）

外挂程序（轻装，只需要调用）



图7-20：(a) 浏览器插件：插件位于浏览器进程内部；(b) 辅助应用程序：浏览器与辅助应用程序作为彼此连接的两个独立进程。

<!-- page: 31 -->

多线程Web服务器 P510

头端 承受 压力



多线程Web服务器结构：客户发送请求到服务器前端模块；前端模块将请求分配给多个处理模块（线程），每个处理线程与共享缓存双向连接；缓存再与一个或多个磁盘双向连接。处理结果由前端模块返回给客户。

<!-- page: 32 -->

服务器端（续）

客户的TCP连接中止于前端，所以应答也必须经过前端 (a)

一种解决的方法是TCP移交，TCP端点被传递给处理节点 ，所以应

答可以直接向客户端发送 (b)





服务器前端与处理节点的通信模式：
(a) 1 From client→Front end；2 Front end→Processing node；3 Processing node→Front end；4 Front end→To client。
(b) 1 From client→Front end；2 Front end→Processing node；3 Processing node直接→To client。



<!-- page: 33 -->

问题来了：P518

不同的用户登录同一个web服务器，想获得不同的资源：个性化

服务

一个电子商城，服务器如何跟踪购物车上的项目？

一个门户网站，如何向定制的用户推送不同的信息？

可能的答案：IP地址

不可行



<!-- page: 34 -->

Cookie P518

一个小于4kB的命名串

当客户请求时，web服务器除了应答外，附送一个cookie，存储

在客户机磁盘

客户再访问同一个web服务器时，同时发送cookie

服务器辨识出该用户，并得到它关心的一些信息

方便的同时，是否侵犯了用户的隐私？

同学问：cookie和session有什么区别？



<!-- page: 35 -->

关于web代理

No proxy server……

源点服务器

这条链路上
的时延很大

校园网

浏览器
R1
R2

2 Mb/s
因特网

所有万维网通信量

都经过这条链路



<!-- page: 36 -->

有了web代理之后

源点服务器

校园网

浏览器
R1
R2

2 Mb/s
因特网

校园网的高速缓存

（代理服务器）

同学问：web代理与CDN有什么不同？（小节7.5.3）



<!-- page: 37 -->

CDN（7.5.3）

内容分发网络（CDN，Content Delivery Network）



CDN结构：CDN源服务器把内容分发到悉尼、波士顿、阿姆斯特丹等CDN节点。悉尼节点向两个全球客户提供页面，波士顿节点向四个客户提供页面，阿姆斯特丹节点向三个客户提供页面。客户从CDN节点获取页面，而无需每次访问源服务器。

<!-- page: 38 -->

关于VPN…….

虚拟私网 Virtual Private Network

在公用网络上建立专用网络，进行加密通讯。在企业网络中有广

泛应用。

通过一个公用互联网络建立一个临时的、安全的连接，是一条穿

过混乱的公用网络的安全、稳定隧道。

翻墙又是…….





<!-- page: 39 -->

多媒体应用

网上直播

VOD：Video on demand

视频会议

电视转播

远程教育

协同工作

中国移动飞信



<!-- page: 40 -->

多媒体应用相关的协议

Source from Open MASH Multicast Workshop





多媒体网络协议栈：
- application，应用层：
  - signaling（信令）：H.323→TCP；MGCP/Megaco→TCP或UDP；SDP/SIP→TCP（虚线）或UDP；RTSP→TCP（虚线）或UDP。
  - quality of service（服务质量）：reservation（预留）RSVP→UDP；measurement（测量）RTCP→UDP。
  - media transport（媒体传输）：media encaps. (H.261, MPEG)→RTP→UDP。
- transport（传输层）：TCP、UDP。
- network（网络层）：IPv4、IPv6，接受TCP与UDP。
- link（链路层）及physical（物理层）：IPv4/IPv6→PPP→Sonet；→AAL3/4→ATM；→AAL5→ATM；→Ethernet；→PPP→V.34。
图右侧将应用层标为application daemon，其下协议层标为kernel。



<!-- page: 41 -->

CiscoTele-Presence



远程视频会议实物示例：会议室有环形桌、多块大屏显示其他地点的参会者，现场参会者可通过视频及音频与远程会议室交互。

<!-- page: 42 -->

华为智真



视频会议室示例：前方多块大屏同步显示远端会议成员，桌面有终端显示设备和控制设备，供本地参会者进行远程多媒体通信。

<!-- page: 43 -->

基于H.323标准的视频会议



集中式多媒体会议：会议终端T3的媒体通过R3、R1所在IP网络传往MCU（多点控制单元），红色虚线标注From T3 to MCU。MCU接收/转发，将数据通过R1/R2等转发至T1、T2与T4。图中通往T1的上方虚线标作From MCU to T2，通往T2的下方虚线标作From MCU to T1（二者为原图标注交叉）；T4方向标作From MCU to T4。

<!-- page: 44 -->

基于组播/MBone的视频会议



IP组播会议：会议主席连接会议终端T1，图中文字“创建会议组G，T1和T3加入G”。T3经R3向组地址G发送数据（From T3 to G），组内通过IP网络广播/组播，虚线显示R3向R1及R2分发；图中各终端分支T1、T2、T4亦标注From T3 to G（按图保留，不额外推断成员资格）。

<!-- page: 45 -->

音频和视频应用

音频格式

Mp3/midi/WAV

视频格式

Mpeg1/mpeg2/mpeg4

H.261/H.263/H.264

Wmv

real



<!-- page: 46 -->

P2P应用  P554

完全不同于C/S或B/S的应用

Peer to Peer

Peer= client + server

Peer越多，Server越多，client感觉越爽

对等网络（P2P网络）

结构化

Chord

非结构化



BitTorrent / 对等节点交换过程：1. 获得种子文件；2. 从跟踪器处获得对等节点；3. 对等节点之间交易块。图中多个对等节点通过多条双向数据连接形成P2P网络；种子对等节点拥有内容源，可提供文件块；还标注非抑制的对等节点和内容源。

<!-- page: 47 -->

小结

应用层的最大应用：DNS？

普及应用：Web/WWW

经典应用

E-mail、远程登陆、文件传输

其它应用：

流媒体、双师课堂。。。。。。

新兴应用。。。。。。

P2P应用



<!-- page: 48 -->

Thanks！


