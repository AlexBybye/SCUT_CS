---
source_id: computer-graphics-001
course_id: computer_graphics
title: "1-Computer Graphics and Applications"
original_file: "学科资料/计算机图形学/1-Computer Graphics and Applications.pdf"
document_role: note
year: 
locator_type: page
---

# 1-Computer Graphics and Applications

<!-- page: 1 -->

计算机图形学与虚拟现实

冼楚华
Email: chhxian@scut.edu.cn
华南理工大学计算机科学与工程学院



<!-- page: 2 -->

课程信息

• 授课老师姓名：冼楚华
• Email: chhxian@scut.edu.cn
• 个人主页：https://chuhuaxian.github.io/
• QQ：89071086 （比较少用，非急事请不要私聊）
• 办公室：B3-202-2
• 课程QQ群（见二维码）



课程 QQ 群：2025计算机图形学@SCUT；群号：134660465。

<!-- page: 3 -->

内容

计算机图形学的源起

计算机图形学的应用

3







<!-- page: 4 -->

1 计算机图形学的起源

软硬件技术发展+ 应用需求

4







黑白太极阴阳鱼图形：圆内由相互嵌合的黑白两部分组成，两部分分别含有相反颜色的小圆点。

<!-- page: 5 -->

从人的视觉说起…





<!-- page: 6 -->

生物智能体

人的感官系统

寒武纪大爆发







人的感官系统示意：中央为头部及大脑，分别与手（触觉）、眼睛（视觉）、口舌（味觉）、鼻子（嗅觉）、耳朵（听觉）相连。

The Origin of Phyla at the “Cambrian Explosion”（寒武纪大爆发期间门类的起源）。坐标纵轴为 # OF PHYLA（门类数量），画有 75 的刻度标记；横轴为 TIME（时间），以 530 mya（5.3 亿年前）及 Present（今日）标记时间。红线在 530 mya 前缓慢上升，随后在标为 Ten million years（1000 万年）的短时间尺度附近陡升到 75 以上，之后逐步下降并在距今时趋缓，终点位于 75 刻度以下。图示底图为古生物。

<!-- page: 7 -->

图像：眼睛/相机成像--搜集场景
的光







相机成像示意：手机相机将前方真实场景（建筑、树林、天空与云彩）呈现在屏幕的取景画面中。

![image](../_visuals/c6dbaf8c43c1f84f8cbc64cd852b633261de7d6d9fc4ce4712c598d73fda1ed8.jpg)

眼睛光学成像示意：外界叶片的 Light rays（光线）经 Cornea（眼角膜）、Pupil（瞳孔）、Lens（晶状体）进入眼球，形成交叉的光路并投向后方 Retina（视网膜）。图中还标注 Iris（虹膜）、Fovea (point of central focus)（凹点／聚焦点）、Blind spot（盲点）、Optic nerve（视神经）。



<!-- page: 8 -->

人眼看到什么？

3D 世界
2D 图像

Point of observation







<!-- page: 9 -->

人眼看到什么？

3D 世界
2D 图像

绘制背景







<!-- page: 10 -->

数字图像的表达与存储

计算机中存

人眼看到

储的

的







![image](../_visuals/dffed91c747b94e056fa9250b938a535d507f076bac712a9e8346e57ef972342.jpg)

图像示例：戴浅色帽子、帽侧有羽毛装饰的女性照片，其下一图放大面部（特别是眼部）的像素格以展示离散采样。



![image](../_visuals/9e967dc0174b685a8168d83bfd9bd10eee9ddb34b13947f9a518d5b05e4213c3.jpg)

原照片面部、眼部的局部放大，并以规则方格展示像素颜色；视觉上可辨别的眉眼及鼻梁由大量独立像素组成。





$$
\begin{bmatrix}
0&3&2&5&4&7&6&9&8\\
3&0&1&2&3&4&5&6&7\\
2&1&0&3&2&5&4&7&6\\
5&2&3&0&1&2&3&4&5\\
4&3&2&1&0&3&2&5&4\\
7&4&5&2&3&0&1&2&3\\
6&5&4&3&2&1&0&3&2\\
9&6&7&4&5&2&3&0&1\\
8&7&6&5&4&3&2&1&0
\end{bmatrix}
$$



<!-- page: 11 -->

我们看到的像素颜色是否可计算？







手机拍摄成像示意：双手持手机相机，手机取景屏显示桌面及物体、后方室内景物，并覆盖纵横网格以分区显示。

取景画面放大：桌面前方有红色物体和支架上的平板屏幕，背景是烛台与亮灯树等室内景物；纵横白线将画面按网格划分为多个区域，展示图像平面与场景的对应。

<!-- page: 12 -->









“What I cannot create, I do not understand”

— Richard Feynman



<!-- page: 13 -->

1988年图灵奖Ivan Sutherland
Computer Graphics(计算机图形学)
Virtual Reality(虚拟现实技术)

2003年图灵奖Alan Kay
面向对象编程：SmallTalk
人机交互:GUI

Renderman: CG Imagery
Jurassic Park, The Lord of the
Rings trilogy, the Star Wars,…

GPU: GLSL, Brook/CUDA

Pat Hanrahan & Ed Catmull

从2019年度图灵奖说起:
13









Bank of England — Fifty Pounds。

图中是带有人物肖像与机器符号背景的50英镑钞票设计，背景可辨表头为 m-config. / Symbol / Operations / Final m-config.。右下角引语："This is only a foretaste of what is to come and only the shadow of what is going to be"。









<!-- page: 14 -->

第一幅在显示器上生成的图像

Ben Laposky

◦人工智能艺术家
◦用示波器(oscilloscope)
控制出现在小显示屏
上的电子波；波浪会
在显示屏上不断地移
动和起伏。

14







历史照片：一名人物坐在配有圆形显示屏及多组旋钮的早期电子显示设备旁。



![image](../_visuals/3d5a590415dfb59fc1c20eba9dfc570e0556758869b79b61e2f01d6bdcd057c1.jpg)

图形实例：黑底白色手风琴状扭转曲面，密排细线和重复的轮廓线共同构成亮暗、空间弯曲及层叠效果。



<!-- page: 15 -->

SAGE (SemiAutomatic Ground Equipment)

Bert Sutherland

◦在SAGE系统上首次用光
笔(light pen)在屏幕
上定位目标
◦SAGE采用向量图形显示









SAGE demonstrated pioneering solutions to the problem of the user interface. The system displayed extremely large amounts of information to its operators using the then-new cathode ray tube; operators could then obtain additional information on aircraft tracks by selecting them with a light gun. Similar techniques are still in use today.

图中配有操作人员使用阴极射线管显示设备和指向式输入装置的历史照片，以及一台圆屏显示器。



BERT SUTHERLAND [ May 10, 1936 - Feb. 18, 2020 ]

<!-- page: 16 -->

“Computer Graphics”名字的由来

William A. Fetter

◦1928~2002, a graphic artist
◦1950s~1960s: Boeing，研究飞机驾驶舱仿真
◦首次设计人体模型
◦1960 首次使用“Computer Graphics”

16









![image](../_visuals/c373ef6d1f46adcbeca543b51eaa0a8b394dd6279b81703cd87ed0e7222682ec.png)

人体线框图：左侧为屈腿坐姿的侧视图，右侧为直立人体正面视图；由轮廓与内部几何线段表现人体外形和姿态。



<!-- page: 17 -->

Sketchpad—人机交互的图形系统

I. Sutherland

◦CMU BS, Caltech MS, MIT Ph.D
◦博士论文Sketchpad: A Man-machine
Graphical Communications System

计算机图形学的奠基之作
1963, Supervised by Claude Shannon
◦1968，在哈佛大学与Bob Sproull一起
发明头盔

A visual thinker (“If I can picture possible solutions, I have
a much better chance of finding the right one”)

17







Ivan Sutherland at the Computer History Museum

<!-- page: 18 -->

18







The Head-mounted Display (aka The Sword of Damocles)。图示早期头戴式显示器，配有位于观察者眼前的双目装置及上方金属连接结构。

早期头戴显示器历史照片的另一视角：观察者站立佩戴头部装置，其上方有连接至天花板的悬挂式机械结构，相邻位置为早期计算设备。

早期交互式计算机绘图设备的历史照片：操作者一手持光笔指向图形显示屏，另一只手使用控制按键；屏幕上显示线框图形。

![image](../_visuals/7ef75fb5b35bcd568e691b678d7b02adcc631e3a3ceb6123a6137364f7980f85.png)

线条肖像图：上方为完整的人脸及发型轮廓，下方并列单独绘制的嘴、眼睛以及没有五官的头部/发型轮廓。



<!-- page: 19 -->

计算机图形学发展中的标志性事件

具体可参看

◦https://blog.csdn.net/oTianLe1234/article/details/115581463
◦https://zhuanlan.zhihu.com/p/107420103

19









**1950s——实验室时代**

- CRT 和光笔开始被应用，出现了第一批展示性质的应用和游戏
- 开始出现图形硬件
- 贤者系统（控制室，半自动防空系统）
- 双人网球（游戏，1958）

**1960s——奠基**

- William Fetter 波音公司，提出“图形学”名词
- 1961，Steve Russell，Spacewar——游戏
- 1962，Pierre Bezier，Paul de Casteljau曲线——贝塞尔曲线
- 1963，图形学开始应用在电影领域——代表作：《力-物质和运动》
- 1963，Sketchpad绘图应用（Ivan Sutherland图形学之父）
- 1966，Sutherland第一个头戴式显示头盔（Head-Mounted-Display）
- 1968，Arthur Appel 光线投射算法（ray casting algorithm）
- 1968，Dave Evans & Sutherland 第一个图形硬件公司
- ACM（Association of Computing Machinery美国计算机协会）成立SIGGRAPH（A Special Interest Group on Graphics）



<!-- page: 20 -->

线框显示(1960s)

光栅化

填充算法

裁剪算法

N
E

QE
P=(xp, yp)

20







<!-- page: 21 -->

线框显示(1960s)

21







![image](../_visuals/a06c09bd1296f91340cba2e13d926fc3e3a4ff9f93f381c1aaac165937cf6a8c.jpg)

一张三维曲面线框图：规则网格线构成多条起伏的波状脊和谷，展示曲面表示和透视视图。



<!-- page: 22 -->

真实感绘制(1970s-1980s)

22







<!-- page: 23 -->

局部光照模型, 1973: Phong lighting model

23







计算机三维图形渲染实例：由黄色长方体、灰色球形关节、圆柱形连杆等简单几何体构成的双足机器人，位于黑色背景、灰色建筑和绿色地面的场景中。

<!-- page: 24 -->

Ray Tracing (1980)

24







![image](../_visuals/09c66676c03433c1db9a607400ffa641639fcd3d0a83079ea1207727d5ba023b.jpg)

计算机图形学的真实感渲染例：静物桌面上的透明玻璃杯、酒杯、带颜色的液体、杯中冰块、骰子和绿色玻璃物件，呈现透明、反射、折射、光照及阴影效果。



<!-- page: 25 -->

Radiosity 1984, BRDF

25







室内设计效果图示例：浅色墙壁、天花板照明、地板、木门、绿植、桌柜等构件组成的住宅走廊与客厅，展示室内空间设计和光照、材质的计算机可视化。

<!-- page: 26 -->

Reyes

Render Everything You Ever Saw (RenderMan)

A road to Point Reyes

26







![image](../_visuals/ad2fef983b6baa9072681b87875de767e0511b9698a2ab4bcdcafba65a5fd866.jpg)

户外真实感渲染例：透视延伸的公路，左右护栏和地形，远处山水与天空，右侧路面积水反射环境，背景有彩虹。



<!-- page: 27 -->

附：S.乔布斯给Pixar的500万美金支票

张心欣:《科学、艺术、天才，一篇计算科学的

史诗，一场兑现的资本盛宴》
https://zhuanlan.zhihu.com/p/121868664

27







历史支票：BANK OF AMERICA / NATIONWIDE SERVICE CENTER / PLEASANT HILL, CALIFORNIA；CASHIER'S CHECK，No. 5379974。DATE February 3, 1986。PAY TO THE ORDER OF PIXAR, INC.，金额 $5,000,000.00。原图手写签名及部分底部机器识别字符不清晰，不作猜测。

<!-- page: 28 -->

1990s

新的曲线曲面表示

◦网格曲面(meshes),
◦细分曲面
◦隐式曲面

绘制

◦体绘制, 基于图象的绘制,
点绘制

可视化(Scientific

visualization)

图形硬件—图形工作站

28







![image](../_visuals/240c6c184b45bd07b12d8a990787a8f52f292853d3b5166455fd648be64d04b8.jpg)

线框网格模型示例：深色背景上以白色三角网格绘制马、鹿头、熊样头部和两只犬类轮廓，展示多边形网格表示不同三维物体的形状。



体绘制/科学可视化示例：半透明显示人体头颈和肩部外形，同时可以观察颅骨、牙齿、锁骨等内部结构。

<!-- page: 29 -->

2000s

数字几何处理

材质(BRDF)编辑

图像与视频编辑

NVIDIA

◦可编程GPU

29







数字几何处理示例：低细节层级的三维模型，图中 LOD=0.000，#Faces=598（面数598）；较少的面使曲面轮廓呈明显多边形折线。

表面材质/贴图示例：左上角为黄蓝相间的重复斑点纹理样本，右侧马形曲面被同种纹理覆盖，体现纹理在复杂三维表面上的映射。

<!-- page: 30 -->

2010s

大数据+可视计算与分析
(Visual computing and analysis)

30







大数据可视计算与分析示例：将大量带头像的节点沿圆周排列，用不同强度的红至黄色曲线连接节点，以展示节点之间的多重关系及强弱差异。

<!-- page: 31 -->

动态几何处理

31







<!-- page: 32 -->

2020s--人工智能驱动的图形学

Radek Grzeszczuk，Demetri Terzopoulos，
Geoffrey Hinton
NeuroAnimator: Fast Neural Network Emulation and
Control of Physics-Based Models.
SIGGRAPH 1998

Ben Mildenhall, Pratul P. Srinivasan, Matthew Tancik,
Jonathan T. Barron, Ravi Ramamoorthi, Ren Ng.
NeRF: Representing Scenes as Neural Radiance Fields
for View Synthesis
ECCV 2020

32







![必要图示](../_visuals/0bd4cdcac6f3aa143762955deded8941269c0ac7471186192b15d11ea6ba683d.png)

2020s人工智能驱动图形学示例。论文截图包含 Ship（船）、Lego（乐高机械）等场景，以及多列不同方法的合成结果和局部细节对比。保留图像用于观察各方法在遮挡、纹理和清晰度方面的表现。



<!-- page: 33 -->

让我们从头开始…….

计算机图形学-像素背后的数学

Computer Graphics (CG)





<!-- page: 34 -->

计算机图形学：从第一性原理生
成画面像素

颜色计算的两大问题

f

场景表征：数据
渲染计算：颜色







![image](../_visuals/a540f424b64298d52732a5589ec865cde02f9750008d5d074e6c54b267c16c00.jpg)

室内场景表征示例：以统一白灰色呈现桌、椅、窗帘、壁炉、吊灯等结构；可见几何外形、阴影与明暗层次，而未呈现物体实际颜色和花纹。与下一幅彩色渲染结果对照。



![image](../_visuals/b34c3fe2e8cdc470b767b1c6f36f1093ce97538cf9c62ac408c381d92a754b45.jpg)

同一室内场景的彩色渲染结果：蓝白格纹窗帘、桌布、瓷器及灯具等表面材质与纹理可见，同时呈现场景照明、阴影及真实感。



<!-- page: 35 -->

表达方式1：面表达及面渲染

场景物体是实体的表面（二维流形曲面）

面表达：二维流形曲面
面渲染：光线反弹路径上的积分







![image](../_visuals/1b73f6821d7c368ed55b8b5dfd8b2e17887122792a306c5038d58bc7fd6d2058.png)

面表达示例：光滑环面（torus）外覆盖绿色控制网格及控制点，呈现曲面与离散控制结构的空间关系。



面表达示例：兔子形状由大量相连的三角形构成，表示分片线性曲面（网格曲面）；用离散顶点及三角面近似连续曲面。

面渲染光线路径示意：观察者的主光线穿过成像平面上的像素，击中圆形物体表面；光线路径由交点继续至三角形物体表面，另一路径经圆形物体内部及第二交点后通向矩形物体。光源与多个表面交点之间通过实线或虚线表示光照连接/可见性路径。

$$L_o(p,\omega_o)=L_e(p,\omega_o)+\int_{\Omega^+}L_i(p,\omega_i)f_r(p,\omega_i,\omega_o)(n\cdot\omega_i)\,d\omega_i$$

<!-- page: 36 -->

场景表达：面表达

场景物体是实体的表面（二维流形曲面）

参数函数曲面
点云
（曲面的离散采

分片线性曲
面（网格曲

隐式函数曲面

面）

样）







![image](../_visuals/1b73f6821d7c368ed55b8b5dfd8b2e17887122792a306c5038d58bc7fd6d2058.png)

面表达示例：光滑环面（torus）外覆盖绿色控制网格及控制点，呈现曲面与离散控制结构的空间关系。



面表达示例：兔子形状由大量相连的三角形构成，表示分片线性曲面（网格曲面）；用离散顶点及三角面近似连续曲面。

<!-- page: 37 -->

面表达的颜色计算：材质

光在表面上会反射、折射

◦材质：光的反射能量计算

渲染计算：某点从四面八方汇聚的光辐射量反射的总和(radiance)

◦渲染方程









表面光反射/折射示意：
- Diffuse（漫反射）：入射光到达表面后向半球内广泛分散，示意图为半圆状反射分布。
- Glossy（光泽反射）：入射光的反射方向主要围绕镜面反射方向分布，形成较窄的反射瓣，图中表面略有起伏。
- Specular（镜面反射）：入射后沿单一镜面方向反射；图中另外绘有穿入介质的折射光线。



光线反弹路径示意：观察者→成像平面像素→圆形物体交点；交点继续连到三角形物体，另一路径沿圆形物体内部经过第二交点到达矩形物体；光源到多个交点的连接以实线与虚线绘制。

$$L_o(p,\omega_o)=L_e(p,\omega_o)+\int_{\Omega^+}L_i(p,\omega_i)f_r(p,\omega_i,\omega_o)(n\cdot\omega_i)\,d\omega_i$$

表面渲染积分示意：以表面点为中心，在其上方半球的各方向考察入射辐射量 $L_i$（蓝色箭头）；通过材质反射函数 $f$（红色分布瓣）决定各方向的反射贡献，并沿观察方向 $v$ 穿过成像平面（image plane）进入观察者。

<!-- page: 38 -->







![image](../_visuals/6f80ddccafe2e5a64d25589c419de8240cfe67ff45243450081351141a8a2c19.jpg)

同一球形材质试样在棋盘格环境中的四种渲染效果（从左至右）：铜色金属光泽、银色金属光泽、透明玻璃般材质、深蓝色光亮材质。可观察高光、环境反射、透射与表面色彩差异。



场景光照渲染示例：拱形石廊与庭院，表现强烈的室外光、暗处的柔和间接照明、建筑表面纹理和透视关系。

汽车渲染示例：深灰色车身位于室内木地板上，车漆反射环境，车窗呈半透明并可见内饰，镀铬格栅和车轮等部位呈金属光泽。

<!-- page: 39 -->

主流：3D模型数据资产的构建流程

制作3D数据复杂的流程：

◦几何数据
◦UV展开
◦贴图（纹理）
◦材质
◦灯光
◦动画
◦…







![image](../_visuals/7c45a8fb3815e3571e218f08606a7cff5b44908452242d0a3142d96fc70d4200.jpg)

3D人物资产构建示例：基础人体多视图网格→人物细化/服装模型→UV展开（各面在二维纹理图中排布）→法线等纹理图与颜色贴图→将贴图和材质应用到模型，得到完整人物多角度渲染结果。



<!-- page: 40 -->

计算机图形学：像素背后世界的仿真计算

建模计算：仿几何之真，再造世界之“形”-- 求精

渲染计算：仿色彩之真，再造世界之“彩”-- 求美

动画计算：仿运动之真，再造世界之“动”-- 求真

建模（设计）

渲染（绘制）

动画（模拟）

Modeling

Rendering

Animation







场景仿真示例：蓝色波浪中的帆船表现水面起伏、波浪反光、船帆和船体的运动效果。

织物模拟与渲染示例：粉红长袖针织毛衣三维模型，体现服装几何、纱线纹理以及织物表面光照。

数字几何示例：马形模型的前部为带表面着色的三角网格，中部为线框三角网格，后部为离散点状采样，展示同一物体的曲面、网格及点云表达。

真实感渲染示例：玻璃杯、彩色液体、玻璃骰子及金属容器等呈现透明折射、反射、亮暗高光及光线透过物体后的综合色彩。

汽车材质与光照渲染：深灰车漆、透明车窗、金属轮毂和格栅、木地板的表面材质及环境照明综合呈现真实感。

<!-- page: 41 -->

仿几何之真，求精

1. 建模计算：再造世界之“形”





<!-- page: 42 -->

丰富几何细节的3D模型







高细节三维模型示例：灰色龙头雕塑，细密鳞片、角、口腔和颈部褶皱均以丰富的三维表面形状表现。

高细节三维角色模型示例：具有明显皮肤皱纹、眉毛、胡须和毛发细节的人形面部。

<!-- page: 43 -->

仿色彩之真，求美

2. 渲染计算：再造世界之“彩”





<!-- page: 44 -->

渲染= 虚拟拍照







渲染示例：室内木质家具、书本、雕像和器皿；窗外阳光进入室内，在物体和桌面上形成不同亮度的光照、阴影及材质反射。

<!-- page: 45 -->

仿运动之真，求真

3. 动画计算：再造世界之“动”





<!-- page: 46 -->

能否计算得到“运动真实”的物体？







运动及布料模拟示例：双臂平展的人体角色穿着长裙，裙摆顺重力垂下并呈自然褶皱。

流体运动模拟示例：三维计算域内，下方红黄火焰向上发展，上方聚成灰色烟团。

<!-- page: 47 -->

统治世界的方程/微分方程









麦克斯韦（J. Clerk Maxwell）的电磁场方程：

$$
\begin{aligned}
\vec{\nabla}\cdot\vec{D}&=\rho\\
\vec{\nabla}\cdot\vec{B}&=0\\
\vec{\nabla}\times\vec{H}&=\vec{j}+\frac{\partial\vec{D}}{\partial t}\\
\vec{\nabla}\times\vec{E}&=-\frac{\partial\vec{B}}{\partial t}
\end{aligned}
$$





牛顿（Isaac Newton）：

$$F=ma$$

$$F=G\frac{m_1m_2}{r^2}$$





爱因斯坦（Albert Einstein）：

$$E=mc^2$$

$$R_{\mu\nu}-\frac12g_{\mu\nu}R=\frac{8\pi G}{c^4}T_{\mu\nu}$$



<!-- page: 48 -->

模拟计算：运动的计算科学

求解微分方程：

刚体：动力学方程

拉格朗日视角
（粒子采样）

欧拉视角
（网格格点采样）

柔体：本构方程

流体：Navier-Stokes
方程







![image](../_visuals/179be167cd805bb88e8e44532f9e1011405ed1e6880128ed4888fea88c3a567d.jpg)

固体网格模拟：图中右侧近平面的矩形网格与左侧明显弯曲下垂的变形网格对照；红点为网格节点，白线为节点间的连接。



流体粒子模拟示意：蓝线划出外围矩形计算区域，区域下部设带斜坡、水平面和右侧竖壁的多边形障碍；密集黄点在水平面上方构成近矩形粒子块，右上靠近外边界处另有一小簇蓝点。

织物模拟与渲染示例：粉红长袖针织毛衣三维模型，体现服装几何、纱线纹理以及织物表面光照。

$$M\ddot{x}+B\dot{x}+Kx=0$$

<!-- page: 49 -->

（例）布料模拟







弹性体布料仿真示例：一名人体模型穿着浅色束腰长外套行走，衣物呈现自然下垂与褶皱。

运动及布料模拟示例：双臂平展的人体角色穿着长裙，裙摆顺重力垂下并呈自然褶皱。

<!-- page: 50 -->

（例）流体模拟：求解N-S (Navier-Stokes)方程

偏微分方程数值解：准（精度）、快（效率

）、大（规模）







流体/表面模拟示例：透明平整矩形表面呈现周围天空、建筑和树木的镜面反射，并透出部分背景。

流体粒子模拟示意：蓝线划出外围矩形计算区域，区域下部设带斜坡、水平面和右侧竖壁的多边形障碍；密集黄点在水平面上方构成近矩形粒子块，右上靠近外边界处另有一小簇蓝点。

<!-- page: 51 -->

真实感模拟：物理级的运动计算

《冰雪奇缘》
《海洋奇缘》







海水运动模拟示例：动画角色位于近岸水中，海浪涌向沙滩，浪花与泡沫清晰，并表现水面高光和水的透明性。

场景仿真示例：蓝色波浪中的帆船表现水面起伏、波浪反光、船帆和船体的运动效果。

迪士尼（©Disney）模拟示例：由细小颗粒质感材料构成的白色城堡模型，放置于平地上，具有塔楼和城墙结构。

迪士尼（Disney）模拟示例：动画人物置于白色平坦长方形表面上，膝部弯曲接触表面，形成可见阴影和接触形态。

<!-- page: 52 -->

图形学、视觉、图像处理

人工智能(AI)

图像处理

(IP)

计算机视觉(CV)

计算机图形学(CG)

52







<!-- page: 53 -->

2 计算机图形学的应用

软硬件技术发展+ 应用需求







计算机图形学工业应用示例：机械系统中皮带绕过多个带轮，模型表现出金属表面和零件结构。

<!-- page: 54 -->

2.1 图形工业

计算机图形学提供直观的信息交流工具，被

广泛地用于各个不同的领域。

◦制造工业(CAD)
◦娱乐业(影视、游戏)
◦数据工业（各种可视化）
◦科学研究（物理仿真、三维重建等）
◦教育、医学、艺术、军事
◦……

应用需求反过来推动图形学的发展，计算机

图形处理已经形成一个巨大的产业。







<!-- page: 55 -->

2.1 CAD/CAM

建筑设计

电路设计

汽车外形设计

飞机外形设计

船舶设计

家用电器等设计

55







CAD/CAM 航空领域应用示例：具有细长机身和外侧竖翼的飞行器模型在地形图像上方展示其整体三维形态。

![image](../_visuals/5ef949174b11624528fdd1295ba97d61f84e85748aab1a7f8b291f7f04b7efef.jpg)

船舶CAD侧视结构示例。原图标注：Funnel（烟囱）、Helipad（直升机停机坪）、Mast（桅杆）、WheelHouse（驾驶室）、Super Structure（上层建筑）、Hul Structure（原图拼写，船体结构）、Laundry Area（洗衣区域）。



汽车CAD模型示例：由白色三维曲线和轮廓线描绘车体外观、车门、车窗及车轮；背景及地面反射可见。

汽车CAD细密线框网格示例：车身、玻璃、轮胎等部位由大量网格线构成，呈透明线框效果；与只显示主要轮廓线的模型相比，更细致地表达三维表面结构。

<!-- page: 56 -->

2.1.1 三维打印(3D printing)

是一种数字化制造技术

◦输入把数字设计三维模型，输出物理实体

增材制造(additive manufacturing）

◦

56
减材(subtractive)
增材(additive)







减材制造（subtractive）示例：数控机床的旋转刀具从材料块中逐层切除材料，形成阶梯状曲面。

减材制造示例：机床刀具在一块材料上进行雕刻加工，形成多层台阶组成的三维形状。

<!-- page: 57 -->

57







<!-- page: 58 -->

打印流程

58









三维打印流程：

1. Input Model（输入模型）
2. Orientation and Positioning（确定方向与位置）
3. Support Structures（支撑结构）
4. Slicing（切片）
5. Path Planning（路径规划）
6. Machine Instructions（机器指令）



图示分层/切片思想：左侧是一个底边为水平直线的半球/圆顶状紫色实心轮廓。箭头指向右侧近似结果，将圆顶沿高度方向均匀切成多条水平层，每层以同宽矩形条带近似对应高度范围；层宽随高度增加而减小，堆叠形成阶梯状轮廓。

<!-- page: 59 -->

医疗

59









3D 打印医疗应用：

- Crowns, copings, bridges（牙冠、牙冠内冠/基底、牙桥）。
- Custom Hearing Aids（定制助听器）；照片展示多件外壳及打印支撑结构。
- Implants（植入物）；照片展示与面部/颌骨形状相关的模型及植入构件。
- Prosthetics（假肢）；照片展示使用下肢假肢者。



<!-- page: 60 -->

汽车

60









- Honeycomb Tires（蜂窝状轮胎）：轮胎内部具有蜂窝孔格结构。
- 3D Printed Ventilation Prototype (High Temperature 3D Printing Material)（3D 打印通风部件原型，使用耐高温3D打印材料）：具有多条横向栅格的白色部件。



<!-- page: 61 -->

建筑

2007.10.11
浙江大学CAD&CG国家重点实验室
61







3D 打印在设计领域的实物实例：左上为带红色屋顶、拱形入口和树木的传统建筑模型；右上为带外部支架和多层结构的现代建筑模型；下方三幅为三种不同外形的白色水龙头及控制部件。

<!-- page: 62 -->

个性化制造…

62







3D 打印鞋类设计示例（六幅图）：黑色网格镂空高跟鞋、金色镂空鞋、荧光黄运动鞋及其鞋底、彩色休闲鞋、带镂空鞋跟骨架的高跟鞋、显示蜂窝/多孔内部结构的荧光黄运动鞋。

3D 打印与艺术造型实例：左图为由弯曲薄片和孔洞构成的抽象雕塑；右图为白色空间网架与连续块状曲面组成的复杂镂空造型模型。

<!-- page: 63 -->

2.2 影视特技、动画、游戏

影视业

◦高质量画面、高艺术水准、大胆的想象
◦大投资、紧迫的拍摄进度







计算机三维动画应用示例：《玩具总动员》（Toy Story）角色群像，可见牛仔、太空英雄、绿色恐龙及三眼外星玩具等角色。

<!-- page: 64 -->

《奇异森林》

影片描述狼孩毛克利的冒险故事……

片中男孩唯一真人表演





影视特效制作现场：绿色摄影棚，背景与地面为连续绿幕，顶上安装多个照明/标记面板，场地内有摄影机和拍摄设备，用于后期合成背景与虚拟对象。

![image](../_visuals/f92da97bbabbdaca2d9709dfb529067cd956accfe83791a333b05a46f098e0af.jpg)

影视合成前的拍摄素材：蓝幕背景上有跟踪标记，穿蓝色服装的辅助者托举演员，后期可去除辅助者并合成虚拟环境和角色。



![image](../_visuals/68bc8502272247a5d945634eedbc42c4dd0743cd716d11df786dbcf8e53f4fee.jpg)

影视合成后的场景：演员位于树林上方，由多个虚拟猿类角色托举，背景、角色、光照与原拍摄辅助者的动作结合。



<!-- page: 65 -->

2.3 计算机游戏

娱乐新形式:‘可怕’地改变了人们的生活？

虚拟空间：玩家深度参与其中

最重要特征：实时交互

是计算机图形

学、特别是图

形硬件发展的

另一个重要推

动力。







![image](../_visuals/0bcf7ed85128f2f4ad642cb02df3a1ff918528c5f04926a2105e75f6e9e5b36e.jpg)

游戏/虚拟环境建模示意：左部展示山坡、房屋等场景的密集三维线框结构，向右逐渐显示有材质、光照、植物和天空的完成渲染。



<!-- page: 66 -->

2.4 可视化与可视分析

帮助直观形象地理解大规模数据所蕴涵的科

学现象和规律

◦数值仿真
◦气象卫星
◦石油勘探
◦遥感卫星
◦医学影像

很难从海量数据中发现其内在规律和变化趋势。







科学/气象可视化应用例：卫星云图展示东亚及邻近海洋区域的陆地、国界/边界线、云层和海面上明显的螺旋形风暴云团。

<!-- page: 67 -->

2.5 辅助医疗

蛋白质结构的显示
可视人

67







![image](../_visuals/3f366f86bf412ace5a3eed98ce6cf2f3146866c7a7488edf63e9389397d42797.jpg)

科学可视化的分子空间模型：以红、蓝色螺旋丝带、绿色内部连接和灰白色原子球体组合呈现分子结构。



医学可视化实例：人体三维解剖模型的正面及侧面视图。身体局部以红色肌肉/组织表现内部结构，其余区域显示外部皮肤。

<!-- page: 68 -->

虚拟内窥镜
https://v.youku.com/v_show/id_XMTYxMTExMTcwOA==.html?spm=a2h0c.8166622.PhoneSokuUgc_1.dscreensh
ot

68







![image](../_visuals/c9b68419d2bb2619a104c45d47969d359800f2f0b5a6a8135fdcffb7943b76ef.png)

医学图形可视化：左图在灰色医学断层背景上以红色显示分割/重建的组织，右图为红橙色内部三维视图并叠加黄绿区域。



<!-- page: 69 -->

2.6 图形用户界面GUI
(Graphics User Interface)

用户与应用软件

进行交互的界面

特点

◦直观(窗口与图标)
◦高效







图形用户界面（GUI）设计示例：一个深色界面组件套件 COMBINATION，包括视频/媒体播放器、用户资料卡、图表、天气、搜索与表单、按钮、菜单、日历、进度条、通知及社交活动模块。

<!-- page: 70 -->

2.7  计算机艺术

世界上第一幅AI (具

体是生成对抗网络
GAN)画作

出自法国一个叫

Obvious的团队

Belamy: 法文Bel

Ami,好朋友

向GAN第一作者Ian

J. Goodfellow致敬

埃德蒙·德·贝拉米肖像-Edmon de Belamy, 2018,10.25

![image](../_visuals/ac2ebf9e45963d34d6a51eb4cada4815e4f681778e4907ece26613147344f8d2.jpg)

埃德蒙·德·贝拉米肖像（原页面标为 Edmon de Belamy, 2018, 10.25）。画框内人物面部及服装轮廓模糊，右下可见数学式样的签名；签名细节在低分辨率图中不可完整辨认。



<!-- page: 71 -->

AIGC:  DALL. E

AIGCOpenAI的DALL. E 2的人物画(2022)

戴珍珠耳环的少女

荷兰画家约翰内斯·维米尔于1665

71







![image](../_visuals/38535e26a509176499aff8a408c1b79dc50db5488b4a7bb65100dd2404930a7f.jpg)

两幅相似构图的少女肖像对照：人物均回头看向观者并佩戴耳饰，左图蓝黄头巾，右图浅色头巾及蓝衣，体现不同生成/表现结果。



![image](../_visuals/60631772c6f272f76bc7c22d59287677e64528d7aa3f0327b39176ecd14b4dae.jpg)

《戴珍珠耳环的少女》原画主题参考图：黑色背景，少女着黄褐色衣服，佩戴蓝黄色头饰和珍珠耳环，转头望向观者。



<!-- page: 72 -->

AIGC：SORA

一位时尚的女士走在东京的街道上，街道上充满了温暖的霓虹

灯和生动的城市标志。她穿着黑色皮夹克、红色长裙和黑
色靴子，手里拿着一个黑色钱

72
https://oss.chiefaso.com/h5/sora2/i.html?self_os=1&platform_id=34&app_id=1121&agency_
id=206&channel_id=13729&msclkid=ec5587bc40a31cb46d01e162a558f4ac







![image](../_visuals/1f7679907ef74e61569a906262f11c09cf3f1eed76f000164e08ead0b66edadf.jpg)

生成/计算机视觉效果示例：夜晚繁华城市街头，一名穿黑外衣红裙的女子行走，周围为行人、彩色灯牌、湿润路面和倒影。



<!-- page: 73 -->

2.8 虚拟现实(Virtual reality, VR)

多感知性

◦视觉、听觉、触觉、味觉、嗅觉等感知

沉浸感

◦用户感到作为主角存在于模拟环境中
◦理想的模拟环境应达到用户难辨真假的程度。

交互性

◦用户可操作虚拟环境内物体，并获得反馈

自主性

◦指虚拟环境中物体依据物理
定律进行动作的程度

73

https://www.bilibili.com/video/BV19b411H7ym?from=search&seid=5092164734619743450







增强现实（AR）/头戴式显示交互概念图：用户佩戴眼前显示设备，手指接触装置；虚拟蓝色透明环状和六边形界面元素叠加在真实观察者前方。

虚拟现实（VR）设备照片：用户佩戴包覆头部的黑色头盔/显示装置，握持控制杆，面前显示器呈现蓝天和云朵的场景。

<!-- page: 74 -->

增强现实(Augmented reality, AR)

真实世界和虚拟世界场景的无缝融合

在三维现实空间中增添虚拟物体

74









<!-- page: 75 -->

第一人称无人机实战……

https://www.zhihu.com/zvideo/180996034

6825392128

75







<!-- page: 76 -->

元宇宙(Metaverse)

尼尔·斯蒂芬森:《雪崩》

◦描绘了一个超现实主义的数字空间元宇宙，被地理
空间阻隔的人们可通过各自“化身”(Avatar) 相互
交往，度过闲暇时光，随意支配自己的收入

扎克伯格：Meta

◦2021年10月，Facebook官宣更名Meta，扎克伯格阐
释自己关于Metaverse（元宇宙）的畅想和愿景

76







实时三维游戏图形应用示例：第一人称视角的城市街道场景，包含近景角色手部、路面、建筑、车辆和远处人物，以及透视与光照效果。

<!-- page: 77 -->

虚拟现实

VR/AR
机器人

影视、游戏

自动驾驶

元宇宙
三维视觉

机器人

广泛的交叉应用

计算机图形学









<!-- page: 78 -->

Acknowledgment

张心欣《科学，艺术，天才，一篇计算科学的史诗，

一场兑现的资本盛宴》
(https://zhuanlan.zhihu.com/p/121868664)

Philipp Slusallek. History of Computer Graphics

(https://graphics.cg.uni-saarland.de/courses/cg1-

2018/slides/CG01b-History_Applications.pdf)

所有资料来自WWW或各种资料数据库, ppt中没有一

一标明出处, 在此一并致谢.

78







<!-- page: 79 -->

本课件部分内容来自于李桂清老师和中

科大刘利刚老师的ppt，在此一并感谢
！

2007.10.11
浙江大学CAD&CG国家重点实验室
79






