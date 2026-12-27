---
source_id: mobile-application-development-005
course_id: mobile_application_development
title: "实验3案例"
original_file: "学科资料/移动应用开发/andriod四次实验内容/3/实验3案例.pdf"
document_role: note
year: 
locator_type: page
---

# 实验3案例

<!-- page: 1 -->

华南理工大学
《移动应用开发 - Android》课程实验3案例

1. NewsAPP 新闻列表应用
一个简易版的新闻应用，要求兼容手机和平板用于展示新闻。在平板和手机上展示
的效果分别如下图所示。
本案例的示例代码简单，只涉及列表显示、详情显示。数据库操作部分需自行设计
并实现。

![image](../_visuals/e50f98b2144d3497de6a8ed902945cc53253e23b88dfbc604ebc1f30a282df32.png)

Nexus 10 API 33。屏幕左侧列表依次显示 This is news title 1 至 This is news title 22。右侧标题 This is news title 8；正文“This is news content 8”重复显示。左右布局由垂直分隔线区分。



![image](../_visuals/4526d505970d7eeb8422a531c3db9b3636390360e30ff23fd18e2560a6c27e3d.png)

Nexus 6P API 30。两个界面的应用标题都是 My Application；左侧界面 9:43，列表 This is news title 1 至 This is news title 11；右侧界面 9:44，标题 This is news title 8，正文“This is news content 8”重复显示。状态栏 LTE，底部 Android 导航键。



<!-- page: 2 -->

2. CriminalIntent APP

功能：用于“办公室吐槽”的随手记，记录队友们一些令人厌烦的行为，比如：把脏
盘子放在休息室里、打印完文件后不加纸就离开公用打印机等等。
CriminalIntent APP 中记录的内容包括行为名称（标题）、日期、详情和照片等。
用户还可以从其联系方法中识别出这人是谁，并通过电子邮件或其他方式通知。
CriminalIntent APP 的用户界面是如下图所示的列表：主屏幕显示所有记录，用户
可以添加新的行为，也可以选中某现有的行为，以便查看和编辑其详细信息。
本案例的示例代码涉及数据库、⽹络数据获取、第三⽅API等内容，易错。有兴趣
的同学可参考，本实验中只需要实现列表显示、详情显示、数据库操作部分。

![image](../_visuals/8c0609817f4c2eba6f8611268d3b99cfd92609feab4b54bd8ca2a1dd1d2caf27.png)

CriminalIntent 应用列表与详情并列示例。
列表：unprofessional dishes in storage room（Sat May 11 02:54:30 GMT+08:00 2019）；toxic lunch in copy room（02:54:39）；messy sink at reception desk、unproductive sink in copy room、dirty sink at reception desk、overflowing dry erase board at reception desk、unproductive shoes in copy room、unproductive garbage can in storage room（均 Sat May 11 02:54:54 GMT+08:00 2019）；overflowing dry erase board in bathroom。已解决条目显示手铐图标。
详情：TITLE，unprofessional dishes in storage room，照片缩略图及拍照按钮；DETAILS，SAT MAY 11 02:54:30 GMT+08:00 2019，Solved（勾选），CHOOSE SUSPECT，SEND CRIME REPORT。



<!-- page: 3 -->

3. Sunflower APP
功能：展示花园的植物
用户界面的主屏幕显示所有植物，用户可以选中某植物，查看其详细信息。也可以
选中植物，放入自己的花园。
本案例的示例代码涉及数据库、⽹络数据获取、第三⽅API等内容，易错。有兴趣
的同学可参考，本实验中只需要实现列表显示、详情显示、数据库操作部分。

![image](../_visuals/ed121a487d9d5d9f23f4a503353fef22ef7356a8356fad4ffa8415608fba077a.png)

Sunflower 应用实物界面。MY GARDEN（选中）与 PLANT LIST 标签。两个植物卡片：Sunflower 和 Apple，均 Planted Aug 31, 2019；Last Watered Aug 31, 2019；分别 water in 3 days. 与 water in 30 days.。


