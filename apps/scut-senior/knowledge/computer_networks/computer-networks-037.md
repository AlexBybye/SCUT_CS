---
source_id: computer-networks-037
course_id: computer_networks
title: "20230509_第5章 导学_20230619170405"
original_file: "学科资料/计算机网络（全英&普通）/复习PPT/计算机网络课程PDF/20230509_第5章 导学_20230619170405.pdf"
document_role: note
year: 2023
locator_type: page
---

# 20230509_第5章 导学_20230619170405

<!-- page: 1 -->

1

第5章 网络层（导学）

袁华，hyuan@scut.edu.cn

华南理工大学计算机科学与工程学院

广东省计算机网络重点实验室



<!-- page: 2 -->

网络层的位置和功能

主要功能：如何将源机数据包一路送到目目

机器。

2



CCNL　广东省计算机网络重点实验室
Communication & Computer Network Lab of GD





**Comparing TCP/IP with OSI**

|TCP/IP Model|Category|OSI Model (corresponding layers)|
|---|---|---|
|Application|Protocols|Application, Presentation, Session (Application Layers)|
|Transport|Protocols|Transport (Data Flow Layers)|
|Internet|Networks|Network (Data Flow Layers)|
|Network Access|Networks|Data Link, Physical (Data Flow Layers)|



<!-- page: 3 -->

源 和 目的 之间

通信网络

3



CCNL　广东省计算机网络重点实验室
Communication & Computer Network Lab of GD



Carrier's equipment 内的 Router 为 A、B、C、D、E，链路为 A–B、A–C、B–D、C–D、C–E、D–E。H1/Process P1 接入 A，E 接到 F；F 和 H2/Process P2 接同一 LAN。 Packet 1 位于链路 A–C 上。

<!-- page: 4 -->

对应的通信网络的结构P278~280

虚电路网络（Virtual-circuit subnet）

在连接建立的时候选路（Select a path）

每个分组携带一个连接号（connection-number）

当通信完成后，连接拆除

数据报网络（Datagram subnet）

每个数据报携带目的地址

每个报文独立寻径、乱序到达

4



CCNL　广东省计算机网络重点实验室
Communication & Computer Network Lab of GD



<!-- page: 5 -->

无连接的服务—数据报网络

jam

5



CCNL　广东省计算机网络重点实验室
Communication & Computer Network Lab of GD





Carrier's equipment 内的 Router 为 A、B、C、D、E，链路为 A–B、A–C、B–D、C–D、C–E、D–E。H1/Process P1 接入 A，E 接到 F；F 和 H2/Process P2 接同一 LAN。 Packet 4 位于 A–B，Packet 3 位于 A–C，Packet 2 位于 C–E，Packet 1 位于 E–F。

路由表：

|Dest.|A's table initially (Line)|A's table later (Line)|C's table (Line)|E's table (Line)|
|---|---|---|---|---|
|A|-|-|A|C|
|B|B|B|A|D|
|C|C|C|-|C|
|D|B|B|D|D|
|E|C|B|E|-|
|F|C|B|E|F|



<!-- page: 6 -->

面向连接的服务-虚电路网络P270~280

Lable Switch

6

Lable Switch



CCNL　广东省计算机网络重点实验室
Communication & Computer Network Lab of GD





Carrier's equipment 内的 Router 为 A、B、C、D、E，链路为 A–B、A–C、B–D、C–D、C–E、D–E。H1/Process P1 接入 A，E 接到 F；F 和 H2/Process P2 接同一 LAN。 另外 H3/Process P3 接入 A。Packet 4、Packet 3 位于 A–C，Packet 2 位于 C–E，Packet 1 位于 E–F。
虚电路转发表：
|Router|In|Out|
|---|---|---|
|A|H1:1|C:1|
|A|H3:1|C:2|
|C|A:1|E:1|
|C|A:2|E:2|
|E|C:1|F:1|
|E|C:2|F:2|



<!-- page: 7 -->

两种通信网络的比较


虚电路网络


 通过路径选择后建立连接


 到终点后毋需重新排序


 每个分组不需带目的地址，但带虚电路号（较短）


 主机工作量少，差错检查、流量控制对用户透明。


数据报网络


 网络工作简单，通信费用低。


 每个分组分别选择最佳路径，健壮性较好


 到终点后需重新排序


 差错控制和排序工作由协议高层（主机）完成


 每个分组必须带目的地址，路径选择灵活。

7



CCNL　广东省计算机网络重点实验室
Communication & Computer Network Lab of GD



<!-- page: 8 -->

比较表P280

比较项目
数据报网络（无连接服务）
虚电路网络（面向连接服务）

建立电路
不需要
要求

地址信息
每个分组含完整的SA和DA
每个VC包含一个很短的VC号
码

每个VC都要求路由器建立表项

状态信息
路由器不保留任何连接状态信
息

路由
每个分组独立选择路由
每个分组沿建立VC时确定的路
由

所有经过失效R的VC都终止

路由器失效影响
没有，只有系统崩溃时丢失分
组

服务质量

总资源（带宽、缓存）足够的
情况下，采用提前给每个VC分
配资源的方法，很容易实现
拥塞控制

很难实现

8



CCNL　广东省计算机网络重点实验室
Communication & Computer Network Lab of GD



<!-- page: 9 -->

问题

虚电路网络是否不需要进行路径选择？

（path-select 、routing algorithm)?

9



CCNL　广东省计算机网络重点实验室
Communication & Computer Network Lab of GD



<!-- page: 10 -->

主要内容

10



CCNL　广东省计算机网络重点实验室
Communication & Computer Network Lab of GD





## 网络层：将分组从源一路送到目的
- 被路由协议
  - IPv4：分组、地址
  - IPv6：分组、地址
- 路由选择
  - IGP：距离矢量路由 DV、链路状态路由 LS
  - BGP
- 其它：IP相关、服务质量 QoS



<!-- page: 11 -->

被路由协议

IPv4

第一代互联网的核心协议之一

IPv6

第二代互联网的核心协议之一

任何一台设备，必须具有IP地址，怎么查看

IP地址呢？

11



CCNL　广东省计算机网络重点实验室
Communication & Computer Network Lab of GD



<!-- page: 12 -->

IP地址的本质属性

IP地址的表示：32位，点分十进制，天生2层

结构

网络号！

网络前缀！

IP地址定义了一台设备的网络位置，而不仅仅

是一个名字！

全网唯一
网络位置改变了，IP地址必须相应改变！（搬家了）
一台设备可以有多个IP地址（Multihomed）

12



CCNL　广东省计算机网络重点实验室
Communication & Computer Network Lab of GD



<!-- page: 13 -->

IP分类地址

你的IP地址是哪类？

A、B、C三类地址

网络类型
最高字节取值
网络数量
网络容量
网络规模

A
D：0~127
B：0*******
128-2
1600万
大

B
D：128-191
B：10******
1.6万
6.5万
中

C
D：192-223
B：110*****
200万
254
小

有类地址的问题：极大的浪费！

13



CCNL　广东省计算机网络重点实验室
Communication & Computer Network Lab of GD



<!-- page: 14 -->

各类IP地址的占比

American Registry
for Internet Numbe

A类网络地址数最少

（128个），但总

数最多，126 ⅹ

（224-2）

施乐

DEC
HP

MIT

14



CCNL　广东省计算机网络重点实验室
Communication & Computer Network Lab of GD





IANA IPv4 地址空间分配网页中可见条目：

|Prefix|Designation|Date|
|---|---|---|
|000/8|IANA - Local Identification|1981-09|
|001/8|APNIC|2010-01|
|002/8|RIPE NCC|2009-09|
|003/8|Administered by ARIN|1994-05|
|004/8|Level 3 Parent, LLC|1992-12|
|005/8|RIPE NCC|2010-11|
|006/8|Army Information Systems Center|1994-02|
|007/8|Administered by ARIN|1995-04|
|008/8|Administered by ARIN|1992-12|
|009/8|Administered by ARIN|1992-08|
|010/8|IANA - Private Use|1995-06|
|011/8|DoD Intel Information Systems|1993-05|
|012/8|AT&T Bell Laboratories|1995-06|
|013/8|Administered by ARIN|1991-09|
|014/8|APNIC|2010-04|
|015/8|Administered by ARIN|1994-07|
|016/8|Administered by ARIN|1994-11|
|017/8|Apple Computer Inc.|1992-07|
|018/8|Administered by ARIN|1994-01|



<!-- page: 15 -->

IPv4地址数排名：第二

人均约0.2个，而美国4、5个人拥有一个IP

15



CCNL　广东省计算机网络重点实验室
Communication & Computer Network Lab of GD





|項次|國家|202102|202101|202012|202011|202010|202009|
|---|---|---|---|---|---|---|---|
|1|美國|1615279712|1615464288|1614306912|1610092544|1610265856|1610075392|
|2|中國大陸|344414464|344413952|344408576|344374016|344896768|340703744|
|3|日本|190005504|190004224|189992448|190119168|190086656|190087424|
|4|德國|123839104|123833472|123787392|124521856|124344960|124254336|
|5|英國|113375096|113357176|114504824|114552088|114624024|114640408|
|6|南韓|112475136|112474624|112473088|112483584|112483584|112482560|
|7|巴西|87182592|87112960|87115008|87115776|87115520|87113216|
|8|法國|82413584|82404368|82368528|82709520|82725648|82709520|
|9|加拿大|69713664|69847040|69753856|69510144|69509376|69494528|
|10|義大利|54989632|54986560|54950976|55045952|55028032|55014208|



全球区域 Internet 地址注册机构图：ARIN（北美）；LACNIC（拉丁美洲）；RIPE NCC（欧洲、俄罗斯及西亚区域）；AFRINIC（非洲）；APNIC（亚洲及太平洋地区）。

<!-- page: 16 -->

可是，中国网民人数第一！

2022年6月，中国网民人数10.5亿！

地址缺口巨大！

16



CCNL　广东省计算机网络重点实验室
Communication & Computer Network Lab of GD





|#|Country or Region|Internet Users 2020 Q1|Internet Users 2000 Q4|Population, 2020 Est.|Population 2000 Est.|Internet Growth 2000 - 2020|
|---|---|---|---|---|---|---|
|1|China|854,000,000|22,500,000|1,439,062,022|1,283,198,970|3,796%|
|2|India|560,000,000|5,000,000|1,368,737,513|1,053,050,912|11,200%|
|3|United States|313,322,868|95,354,000|331,002,651|281,982,778|328%|
|4|Indonesia|171,260,000|2,000,000|273,523,615|211,540,429|8,560%|
|5|Brazil|149,057,635|5,000,000|212,392,717|175,287,587|2,980%|
|6|Nigeria|126,078,999|200,000|206,139,589|123,486,615|63,000%|
|7|Japan|118,626,672|47,080,000|126,854,745|127,533,934|252%|
|8|Russia|116,353,942|3,100,000|145,934,462|146,396,514|3,751%|
|9|Bangladesh|94,199,000|100,000|164,689,383|131,581,243|94,199%|
|10|Mexico|88,000,000|2,712,400|132,328,035|2,712,400|3,144%|

（原图 Mexico 的 2000 年人口与用户数相同，此处按原图照录。）



<!-- page: 17 -->

特殊的IP地址

32位全为0：0.0.0.0  （P349）


这个主机、这个网络，短暂用作源

路由器指定的默认路由
32位全为1：255.255.255.255  Flood Broadcast


限制广播地址、本地广播
主机部分全为0，如172.16.0.0  网络地址
主机部分全为1，如172.16.255.255  Direct

Broadcast

路由器用于直接广播
127.*.*.*  环回地址 Lookback
169.254.*.*，非正常地址

17



CCNL　广东省计算机网络重点实验室
Communication & Computer Network Lab of GD



<!-- page: 18 -->

寻址（Addressing）

IP寻址

MAC寻址

18



CCNL　广东省计算机网络重点实验室
Communication & Computer Network Lab of GD





**Addressing: Network and Host**

|Network|Host|
|---|---|
|1|1, 2, 3|
|2|1|
|3|1|

路由器三侧接口地址为 1.1、2.1、3.1，Network 1 上两台计算机主机地址为 1.2 和 1.3。
- Network Address - Location part used by the router
- Host Address - Specific port or device on the network



<!-- page: 19 -->

两种寻址方式的比较

适用的网络范围不同，MAC寻址只适合于小型网络；

所依赖的地址结构不同，MAC是平面地址，IP是结构

化、层次化地址，其本身携带了位置信息；

所处的OSI模型层数不同；

地址数目的限制，IP地址正在耗尽，而MAC地址暂无

耗尽的危险；

两种地址的格式不一样。

19



CCNL　广东省计算机网络重点实验室
Communication & Computer Network Lab of GD



<!-- page: 20 -->

Any Question？

20



CCNL　广东省计算机网络重点实验室
Communication & Computer Network Lab of GD


