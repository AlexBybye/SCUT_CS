---
source_id: artificial-intelligence-intro-009
course_id: artificial_intelligence_intro
title: "AI-第1章 绪论"
original_file: "学科资料/人工智能导论/神之华工官方PPT，爱来自密歇根大学/AI-第1章 绪论.pptx"
document_role: note
year: 
locator_type: slide
---

# AI-第1章 绪论

<!-- slide: 1 -->

- 韦佳
- 华南理工大学 计算机科学与工程学院 B3-301
- Email：csjwei@scut.edu.cn
- Webpage: http://www.scholat.com/weijia
- 人工智能导论
- A Guide to Artificial Intelligence
A.I. — ARTIFICIAL INTELLIGENCE（人工智能）。




<!-- slide: 2 -->

- 作者：鲍军鹏，张选平
- 书名：人工智能导论（第2版）
- 出版社：机械工业出版社
- 出版年：2020
- 书号：ISBN978-7-111-66052-1
- 教材
普通高等教育系列教材：《人工智能导论》（第2版），鲍军鹏、张选平 编著。机械工业出版社（CHINA MACHINE PRESS）。提供电子课件：http://www.cmpedu.com。

<!-- slide: 3 -->

- 参考书
- 马少平，人工智能，清华大学出版社，2004
- 周志华，机器学习，清华大学出版社，2016
- 邱锡鹏，神经网络与深度学习，机械工业出版社，2020
- Hung-yi Lee, Machine Learning, National Taiwan University
- Fei-Fei Li, CS231n: Convolutional Neural Networks for Visual Recognition, Stanford University

<!-- slide: 4 -->

## 成绩组成

- 课程作业（30%）
  - 搜索算法：A*算法实践
  - 机器学习：决策树算法实践
  - 深度学习：深度神经网络实践（百度飞桨创新实践基地）（最后一次课安排小组展示）
- 期末考试（70%）
  - 闭卷

<!-- slide: 5 -->


- 1.1 什么是人工智能
- 1.2 人工智能发展简史
- 1.3 人工智能研究方法
- 1.4 人工智能研究及应用领域
- 第一章 绪论

图示两个神经元之间的信号传递。左侧为突触前细胞（Presynaptic cell），组成及标签包括树突（Dendrites）、细胞体（Cell body）、细胞核（Nucleus）、轴丘（Axon hillock）、轴突（Axon）和髓鞘（Myelin sheath）。信号沿轴突向右（Signal direction），到达突触末梢（Synaptic terminals），经突触（Synapse）传递给右侧突触后细胞（Postsynaptic cell）的树突/细胞体，右侧神经元的轴突再继续沿图中红箭头方向传导。
三维聚类散点示意图：许多样本点在三维空间中分为八个不同颜色的类别，图例依次为 cluster1、cluster2、cluster3、cluster4、cluster5、cluster6、cluster7、cluster8。


<!-- slide: 6 -->

- 什么是智能？
  - 现代汉语词典：
    - 智慧和才能；
    - 经高科技处理，具有人的某些智慧和能力。
  - 牛津高阶英语词典（OXFORD ADVANCED LEARNER‘S DICTIONARY）：
    - 以逻辑的方式学习、理解、思考事物的能力
    - The ability to learn understand and think in a logical way about things.
- 1.1.1 关于智能
人工神经网络示意：由五个蓝绿色输入节点、两层各四个浅灰节点、五个橙色输出节点组成，相邻层之间用连线表示网络连接。左侧拟人化屏幕表示计算机。
人机交互示意图：计算机屏幕中央显示齿轮，左侧用户头像和消息气泡、右侧机器人头像和消息气泡，表示用户与计算机智能系统进行交流。

<!-- slide: 7 -->

- 知识理论
- 强调知识对于智能的重要意义和作用，认为智能行为取决于知识的数量及其一般化的程度。
- 智能就是在巨大搜索空间中迅速找到一个满意解的能力。
- 例如下棋。在人工智能的发展史中有重要影响。发展出了知识工程、专家系统等等。

智能系统示意图：Sensing（感知） → Decision maker（决策者）；Knowledge（知识） → Decision maker（决策者）；Decision maker（决策者） → Action（行动）。


<!-- slide: 8 -->

- 思维理论
- 来自认知科学（Cognitive Science）。
- 认为智能的核心是思维。
- 人的一切智慧或者智能都来自于大脑的思维活动，人类的一切知识都是人们思维的产物。因而通过对思维规律与方法的研究有望揭示智能的本质。
认知实验场景示意：一名受试者佩戴带多个电极和导线的头帽，面向显示三维街道环境的计算机屏幕，并操作键盘与鼠标。

神经元网络示意：多个具有树突状分支的神经元相连接，连接处以光点突出显示。

<!-- slide: 9 -->

- 进化理论
- MIT的Brooks教授提出。
- 人的本质能力是在动态环境中的行走能力，对外界事务的感知能力，维持生命和繁衍生息的能力。因此智能是某种复杂系统所浮现的性质。
- 该理论的核心是用控制取代表示，从而取消概念、模型及显式表示的知识。否定抽象对于智能及智能模拟的必要性，强调分层结构对于智能进化的可能性与必要性。
进化过程的剪影插图：从猿状四肢行走逐渐演化为直立行走的人，最后为坐在办公椅上、使用多种工具的人。


<!-- slide: 10 -->

- 对人工智能的定义
- 麦卡锡（John McCarthy）：
  - 人工智能就是要让机器的行为看起来像是人所表现出的智能行为一样。
- 尼尔逊（Nilsson）：
  - 人工智能是关于人造物的智能行为，包括知觉、推理、学习、交流和在复杂环境中的行为。
- 巴尔（Barr）和费根鲍姆（Feigenbaum）：
  - 人工智能属于计算机科学的一个分支，旨在设计智能的计算机系统，也就是说，对照人类在自然语言理解、学习、推理问题求解等方面的智能行为，设计的系统应呈现出与之类似的特征。

<!-- slide: 11 -->

- 本书认为
- 人工智能就是研究如何使一个计算机系统具有像人一样的智能特征，使其能模拟、延伸、扩展人类智能。
- 通俗地讲，人工智能就是研究如何使得计算机会听、说、读、写、学习、推理，能够适应环境变化，能够模拟出人脑思维活动。
- 人工智能就是要使计算机能够像人一样去思考和行动，完成人类能够完成的工作，甚至在某些方面比人更强。

<!-- slide: 12 -->

- 最终目标
  - 造出一个像人一样具有智能，会思维和行动的计算机系统。
- 强人工智能
  - 机器可以有知觉，有自我意识。
- 弱人工智能
  - 机器只不过看起来像是智能的，不会有自主意识。
- 1.1.2 人工智能的研究目标
科幻影视中的人形机械机器人动态画面，背景为闪光、火焰等虚构动作场景，用于说明关于具有类似人类能力的人工智能形象。
Boston Dynamics 人形机器人搬运物体的演示：机器人面对标记“10 lbs”的箱子，将箱子抬起并放到货架上，视频中可见其不同姿态及 Boston Dynamics 水印。

<!-- slide: 13 -->

- 图灵测试（1）
- 英国数学家Alan M.Turing在1950年发表的“计算机与智能(Computing Machinery and Intelligence)”论文中提出了“图灵测试”。
- 他被誉为“人工智能之父”。
- Turing测试第一次给出了检验计算机是否具有智能的哲学说法。
图示：一个封闭纸箱（包装箱），箱体上有防潮及循环回收标志。
图示：一名面带笑容的人物头像（黑白表情漫画）。
图示：一个封闭纸箱（包装箱），箱体上有防潮及循环回收标志。
图示：台式计算机（机箱与显示器），显示器前放着放大镜。
图示：一位穿着中国古代长袍、头戴冠帽、手持羽扇的古装人物线描。
图示：一张印有多行文字的文档纸页（文字仅作为图标背景，无法逐字辨认）。
图示：微信（WeChat）绿色双消息气泡图标。
图示：一张印有多行文字的文档纸页（文字仅作为图标背景，无法逐字辨认）。
图示：微信（WeChat）绿色双消息气泡图标。
？
- 哪一个是人，哪一个是机器？
？
图示：蓝色和橙色两条连续变化的波形曲线交叠显示，无坐标轴或数值标注。
图灵测试示意图：三者由竖直隔板彼此隔开。左边是一名坐在计算机前的真人，中间为桌前使用计算机的询问者（戴眼镜、学位帽），右边是一个坐在计算机前的人形木偶（用作机器参与者的形象）；询问者经各自计算机交流，而不能直接看到左右参与者。
Alan M. Turing（艾伦·图灵）肖像。

<!-- slide: 14 -->

- 图灵测试（2）
- Q:你的14行诗的首行为“你如同夏日”，你不觉得“春日”更好吗?
- A:它不合韵。
- Q: “冬日”如何？它可是完全合韵的。
- A:它确是合韵，但没有人愿被比为“冬日”。
- Q:你不是说过匹克威克先生让你能想起圣诞节吗？
- A:是的。
- Q:圣诞节是冬天的一个日子，我想匹克威克先生对这个比喻不会介意吧。
- A:我认为你不够严谨，“冬日”指的是一般的冬天的日子，而不是某个特别的日子，如圣诞节。

<!-- slide: 15 -->

- 对图灵测试的质疑
- ——JOHN R. SEARLE
- Mills Prof. Of the Philosophy of Mind and Language at University of California，Berkeley
- 一个不懂汉语的人A，一个充分详细的汉语问答手册。
- 不计查手册的时间代价。
- 给A一个使用汉语提出的问题，A通过汉语符号的比对使用手册，给出回答。
- Searle问，如果A通过查手册做出的回答与懂汉语的人一样，A懂汉语吗？



<!-- slide: 16 -->



四格漫画（CommitStrip.com）：

1. 推介者展示机器人：“Take a look at our brand new robot, it’s full of artificial intelligence!” “You won’t believe how intelligent it is!”
2. 参观者询问：“Does it really have AI inside? Based on a neuronal approach or...” 推介者：“Yes yes! Exactly! There are some really complex algorithms in there, you can trust me!”
3. 参观者打开机器人的外壳：“OK let’s take a look at what’s in the torso!” 推介者：“Heeeeyyyyy!”
4. 打开的机器人内部掉出大量标有 IF 的蓝色方块。参观者：“Grr, I knew it. It’s just ‘IFs’. Hundreds and hundreds of IFs…” “Don’t talk to me about AI…”



<!-- slide: 17 -->

OpenAI — CHATGPT

<!-- slide: 18 -->

- 深蓝(Deep Blue)——IBM公司的RS/6000SP
- 北京时间1997年5月12日凌晨4点50分，美国纽约公平大厦，当IBM公司的“深蓝”超级电脑将棋盘上的一个兵走到C4的位置上时，国际象棋世界冠军卡斯帕罗夫(Kasparov)对“深蓝”的人机大战落下帷幕，“深蓝”以3.5：2.5的总比分战胜卡斯帕罗夫。
- 96年2月第一次比赛结果：
- “深蓝”：胜、负、平、平、负、负
- 2：4（负）
- 97年5月第二次比赛结果：
- “深蓝”：负、胜、平、平、平、胜
- 3.5:2.5（胜）
- “深蓝”的技术指标：
  - 32个CPU
  - 每个CPU有16个协处理器
  - 每个CPU有256M内存
  - 每个CPU的处理速度为200万步/秒

<!-- slide: 19 -->

- DeepMind（谷歌）公司的AlphaGo
- 2016年3月人工智能系统AlphaGo以4比1的总比分战胜人类围棋世界冠军李世石九段。
- 2017年5月在中国乌镇围棋峰会上， AlphaGo以3比0的总比分战胜世界排名第一围棋世界冠军柯洁九段。

AlphaGo — Lee Sedol。围棋比赛现场：棋桌前两名参与者对弈，桌牌分别标识 AlphaGo（英国旗帜）与 Lee Sedol（韩国旗帜），后方为工作人员。

<!-- slide: 20 -->

- “深蓝”和“AlphaGo”有智能吗？
- 媒体与大众
  - “可以有”
- 科学家
  - “部分具有”
  - 与人的全面智能相比还有较大差距
AlphaGo — Google DeepMind。漫画描绘佩有 AlphaGo 标志的机器人和携围棋棋盘、棋子的人物对照。

![image](../_visuals/c4353f6d66f2528c2ae15f81291957fffb9d89503aaf68d976e61c412dd15a02.png)

从下至上：围棋局面输入；Policy network 与 Value network 两路网络；棋盘上的两种输出分布示意；树搜索阶段 Selection、Expansion、Simulation、Backpropagation；最终棋盘上以红色标记所选位置。



<!-- slide: 21 -->

- 人工智能的近期目标
- 使现有的计算机系统更聪明、更有用，使它不仅能做一般的数值计算及非数值信息处理，而且能运用知识处理问题，能模拟人类的部分智能行为，成为人类的智能化辅助工具。
AI：Computer Vision、Robotics、Communication、Programming、Gaming、Music、Technology、Medical Science。

<!-- slide: 22 -->

- 人工智能的发展到目前为止经历的四个阶段
- 第一阶段：孕育（1956年之前）
- 第二阶段：形成（1956～1969）
- 第三阶段：发展（1970～2005）
- 第四阶段：深化（2006年至今）
- 1.2 人工智能发展简史
- 公元前384—322
- 1956
- 1561—1626
- Aristotle，
- 三段论
- F. Bacon，
- 归纳法
- 1950
- A. Turing ，
- 图灵测试
- Dartmouth大学 ，
- AI学科成立
- 1969
- Minsky，
- Perceptron
- 1977
- Feigenbaum，
- 知识工程
- 1986
- Rumelhart，
- BP算法
- 2006
- G. E. Hinton，
- 深度学习
- 1995
- Vapnik，
- SVM
- 2016
- DeepMind，
- AlphaGo
- IBM，
- 深蓝
- 1997
- 2012
- Alex Krizhevsky，AlexNet

<!-- slide: 23 -->

- 孕育（1956年之前）
- Aristotle (公元前384—322) 在《工具论》中提出形式逻辑。
- Bacon (1561—1626)在《新工具》中提出归纳法。
- 1642：法国数学家帕斯卡发明了第一台机械计算器—帕斯卡加法器，开创了计算机械的时代。
- Leibnitz (1646—1716) 研制了四则计算器，提出了“通用符号”和“推理计算”的概念，使形式逻辑符号化，可以说是“机器思维”研究的萌芽。
- Boole (1815—1864)创立了布尔代数，他在《思维法则》一书中，首次用符号语言描述了思维活动的基本推理法则。

<!-- slide: 24 -->

- 孕育（1956年之前）
- 1936: 图灵提出了“图灵机”概念——一种理想计算机的数学模型。
- 1943：美国神经生理学家W.McCulloch and W.Pitts提出了M-P模型，奠定了人工神经网络发展的基础。
- 1946: ENIAC （Electronic Numerical Integrator and Calculator）
- 1950: Alan Turing的文章“Computing Machinery and Intelligence”提出图灵测试。
- 19世纪以来，数理逻辑、自动机理论、控制论、信息论、仿生学、计算机、心理学等科学技术的进展，为人工智能的诞生，准备了思想、理论和物质基础。

<!-- slide: 25 -->

- 孕育（1956年之前）
- 在50年代，计算局限在数值处理，例如，计算弹道等。
- 1950年，Shannon完成了第一个下棋程序，开创了非数值计算的先河。
- Newell, Simon, MaCarthy and Minsky等均提出以符号为基础的计算。

- Shannon

<!-- slide: 26 -->

Dartmouth College；校徽文字 DARTMOUTH，VOX CLAMANTIS IN DESERTO，1769。图片为 Dartmouth College 校园建筑。
- 形成（1956—1969）
- 1956夏: 麦卡锡(McCarthy)等10人正式提出了“人工智能” 这一术语。
- 1956：赛缪尔(Samuel)研制出了具有自学习能力的跳棋程序。1959年，Samuel的跳棋程序打败他本人。1962年，打败Connecticut洲的跳棋冠军。
- 1958：美籍华人王浩在IBM－740机器上用3～5分钟证明了《数学原理》中有关命题演算的全部定理(220条)。1965年，鲁宾逊(Robinson)提出了归结原理，为定理的机器证明作出了突破性贡献。
- 1960: Newell, Shaw和Simon研制出了通用问题求解器GPS。
- 1960: McCarthy在MIT研制出了人工智能语言 LISP。
- 1965：Stanford的费根鲍姆开展了专家系统DENDRAL的研究，并于1968年投入使用。这是一个分析化合物分子结构的专家系统。

<!-- slide: 27 -->

- 形成（1956—1969）——盲目乐观
- 1958: Newell和Simon的四个预测
  - 十年内，计算机将成为世界象棋冠军
  - 1997年“深蓝”才第一次击败国际象棋世界冠军
  - 十年内，计算机将发现或证明有意义的数学定理
  - 1976年美国数学家Kenneth Appel等人在三台大型机上完成了四色定理证明。1977年我国数学家吴文俊提出了一种几何定理机械化证明方法
  - 十年内，计算机将能谱写优美的乐曲
  - 十年内，计算机将能实现大多数的心理学理论
The New Yorker（杂志封面漫画）：一名张嘴的人把白色口罩戴在眼睛上。

<!-- slide: 28 -->

- 发展（1970—2005）——打击
- 一个笑话（英俄翻译）：
- The spirit is willing but the flesh is week.
- （心有余而力不足）
- The vodka is strong but meat is rotten.
- （伏特加酒虽然很浓，但肉是腐烂的）
- 出现错误的原因：
- Spirit：
  - 1）精神
  - 2）烈性酒、酒精
- 结论：
- 必须理解才能翻译，而理解需要知识
Machine VS Human — Translation（机器与人类翻译对照）；机器一侧的人头轮廓中以齿轮表示内部机制，人类一侧则以大脑表示。

<!-- slide: 29 -->


- 发展（1970—2005）——打击
- 1966: ALPAC的负面报告造成美国政府取消对机器翻译的资助。
- 1969: Minsky 和 Papert的感知机报告造成美国政府取消对神经网络研究的资助。
- 1973: James Lighthill爵士的负面报告使得英国政府取消对AI研究的资助。
  - “人工智能研究是不成功的，不值得政府资助。”


<!-- slide: 30 -->

- Minsky的批评
- 1969年，Minsky出版Perceptron一书。
- 一方面，他批评感知机无法解决非线性问题，例如， XOR问题。而复杂性信息处理应该以解决非线性问题为主。
- 另一方面，几何方法应该代替分析方法作为主要数学手段。
- 在以后的二十年，感知机的研究方向被忽视。
- 基于符号的知识表示成为主流。
- 基于逻辑的推理成为主要研究方向。

- Minsky

<!-- slide: 31 -->

- 发展（1970—2005）——锲而不舍
- 1977: SRI启动 PROSPECTOR 工程
  - 帮助地质专家探测和解释矿物
  - 1978年发现钼矿脉(molybdenum vein)
- 1977: Edward Feigenbaum正式提出知识工程作为一门学科
  - 在1977年IJCAI会议上
- 1980: John McDermott的XCON专家系统
  - 用于配置 VAX 机器系统

用于 XCON 专家系统相关背景说明的 VAX 计算机设备照片（依据邻近正文）：由 CRT 显示器、键盘及立式计算机机箱构成。
照片：手指向屏幕，画面上叠加“xCon”字样。屏幕对话框顶部标题“Mission: Impossible III”，可见“Watch Now”“Add To Watchlist”“OK”等界面文字。

<!-- slide: 32 -->

- 发展（1970—2005）——重大突破
  - 1982年，J．Hopfield提出了可用作联想存储器的互连网络，这个网络称为Hopfield网络模型。Hopfield网络比较成功地求解了货郎担问题。
  - 1986年，Rumelhart发现了BP算法，导致感知机之类的研究重新兴起。 BP算法解决了多层前馈网络的学习问题。
  - 存在问题：
    - 理论依据
    - 解决大规模问题的能力
  - 1995: Vapnik提出SVM
八个未标号的黄色圆形节点沿圆周分布，节点之间为黑色连线，无方向箭头或权重标注；图示为八节点全连接网络。


神经网络（2 个输入、2 个隐藏节点、2 个输出）：

- 输入节点 $i_1=0.05,\ i_2=0.10$。
- 隐藏层节点 $h_1,h_2$；每个输入节点均连至两个隐藏节点。图中权重标签为 $w_1=0.15$（上方水平连线）、$w_2=0.20$、$w_3=0.25$（两个交叉连线的标签）、$w_4=0.30$（下方水平连线）。
- 输出节点 $o_1,o_2$，右侧蓝字分别为 0.01、0.99；两个隐藏节点均连至两个输出节点。图中权重标签 $w_5=0.40$（上方水平连线）、$w_6=0.45$、$w_7=0.50$（两个交叉连线的标签）、$w_8=0.55$（下方水平连线）。
- 偏置：常数节点 1 接隐藏层，标签 $b_1=0.35$；另一个常数节点 1 接输出层，标签 $b_2=0.60$。

两对交叉连接上的标签在原图中不贴在明确的边上，不凭位置推测权重归属。


![image](../_visuals/8ebf22ff615dbbac14e1bfb37db16dc4a824001f6f444bf8b42ac908c413c506.png)

图轴：$J(\theta_0,\theta_1)$、$\theta_0$、$\theta_1$。彩色三维曲面表现目标函数的峰谷，两条带黑色离散迭代点的路径分别沿曲面朝低谷变化。


![image](../_visuals/855a8b47cc1562d56292af49aba54dff321f4ae8164deb2fe5859c26ad130819.png)

图中两类样本以红色、蓝色空心圆表示；黑色实线为 Separating hyperplane，平行黑色虚线分别穿过两类的 Support vectors（橙色圈标出，双方各三个），蓝色双箭头示意 Margin（间隔）。



<!-- slide: 33 -->



卷积神经网络结构图（两条并行的上下分组，每组标注如下，连接方式在图中以红虚线或实线表示）：

| 位置 | 图中尺寸及节点数 | 操作标记 |
|---|---|---|
| 输入 | $224\times224\times3$ | 图中蓝色方框 $11\times11$；Stride of 4 |
| 卷积特征组1 | 上下各 $55\times55\times48$ | 蓝色小方框 $5\times5$；之后标注 Max Pooling |
| 卷积特征组2 | 上下各 $27\times27\times128$ | 蓝色小方框 $3\times3$；之后标注 Max Pooling |
| 卷积特征组3 | 上下各 $13\times13\times192$ | 蓝色小方框 $3\times3$ |
| 卷积特征组4 | 上下各 $13\times13\times192$ | 蓝色小方框 $3\times3$ |
| 卷积特征组5 | 上下各 $13\times13\times128$ | 之后标注 Max Pooling |
| 全连接1 | 上下各 2048 | Dense |
| 全连接2 | 上下各 2048 | Dense |
| 输出 | 1000 | Dense |

图中上、下两组由部分交叉卷积连接与后续全连接层连接，最终合并输出1000维。


- 深化（2006年至今）——广泛深入
- 2006:辛顿（Geoffrey E. Hinton）提出了深度学习（Deep Learning）概念，突破了人工神经网络解决模式识别问题的瓶颈。
- 2012:Alex Krizhevsky提出AlexNet网络。
- 2016:AlphaGo战胜人类围棋世界冠军李世石九段。
- 2022：ChatGPT
- 。。。

OpenAI — CHATGPT

<!-- slide: 34 -->

- 人工智能的未来
  - 网络技术的发展给AI带来无限机会
    - 5G，物联网，云计算，边缘计算，元宇宙
  - 大数据中的数据挖掘与知识发现
    - 大模型，多模态，联邦学习
  - AI的可解释性与实用化

数字化展演场景示意：发光的虚拟熊猫角色在带彩色流线的舞台上移动，周边大型屏幕展示人物影像。
自动驾驶示意：驾驶位人物正在阅读书籍，汽车自行沿道路向前行驶；挡风玻璃显示“Self-Driving”和“48 mph”，中控屏显示导航路径与标记。

深度学习与智能应用通信示意：左侧 Deep learning 脑状图案及卫星、无线信号与中心通信基站（A）相连；基站向右侧的 Self-driving（自动驾驶）、Smartphone（智能手机）、Homecare/healthcare robot（家庭护理／医疗机器人）及其他联网机器人设备提供无线连接。右侧还有飞行器、汽车及人与服务终端，虚线表示智能设备和应用系统的连接。

<!-- slide: 35 -->

- 1.3.1 人工智能研究的特点
- 交叉学科
  - 综合性、理论性、实践性、应用性都很强
- 与传统的计算机软件系统相比
  - 以知识为主要研究对象；
  - 大多采用启发式（Heuristics）方法而不用穷举的方法来解决问题；
  - 一般都允许出现不正确结果。
- 1.3 人工智能研究方法

<!-- slide: 36 -->

- 符号主义（Symbolicism）
  - 基于物理符号系统假设和有限合理性原理的人工智能学派。
- 联结主义（Connectionism）
  - 基于神经元及神经元之间的网络联结机制来模拟和实现人工智能。
- 行为主义（Actionism）
  - 基于控制论和“感知——动作”型控制系统的人工智能学派。
强化学习交互示意：agent（智能体，图中为狗）→ environment（环境，图中为人）：actions（行动）；environment → agent：rewards（奖励）、observations（观测）。


强化学习 Agent—Environment 示意图：

- Environment（环境）$\longrightarrow$ Agent（图示为神经网络）：State $s_t$（状态）、Reward $r_t$（奖励）。
- Agent $\longrightarrow$ Environment：Action $a_t$（动作）。

构成连续循环的状态／奖励反馈和动作交互。


- 1.3.2 人工智能的研究途径

<!-- slide: 37 -->



知识图谱示例：中心节点 user。所有图中箭头从 user 指向下列属性目标：

| 关系 | 目标 |
|---|---|
| date_of_birth | November 17 1991 |
| place_of_birth | New York City |
| parents | Rosa |
| profession | software engineer |
| employment_history | Microsoft |
| spouse | Am…（原图右缘已截断） |
| children | Alex |
| children | Eileen |


医学知识图谱局部：左侧节点为“...onstrictive ...ericarditis”（左缘裁切），中心节点为 dyspnea（呼吸困难），右侧节点为“pulmonar... hypertensio...” （右缘裁切）。左右两个蓝色概念节点均与中心橙色 dyspnea 节点通过标注 symptom（症状）的边相连。三节点还分别延伸虚线边至图外。
- 物理符号系统假设（ Newell和Simon，1976）
  - 物理符号系统具有必要且足够的方法来实现普通的智能行为。
  - 把智能问题都归结为符号系统的计算问题，把一切精神活动都归结为计算。
  - 所以人类的认识过程就是一种符号处理过程，思维就是符号的计算。
- 有限合理性原理（Simon）
  - 人类之所以能在大量不确定、不完全信息的复杂环境下解决那些难题，其原因在于人类采用了启发式搜索的试探性方法来求得问题的有限合理解。
- 1. 符号主义

<!-- slide: 38 -->



知识图谱局部（Barack Obama 为中心实体）：

- Barack Obama — hasGender — male
- Barack Obama — hasFamilyName — …bama（左缘裁切）
- Barack Obama — hasGivenName — Barack
- Barack Obama — label@zh — 贝拉克·奥巴马
- Barack Obama — wasBornOnDate — 日期节点（图像上缘裁切）
- Barack Obama — wasBornIn → Honolulu
- Barack Obama — isPoliticianOf → United States
- Barack Obama — isMarriedTo → 图外未显示实体
- Honolulu — locatedIn → United States
- Hawaii — hasCapital → Honolulu
- Hawaii — locatedIn → United States

图中其余边和节点延伸至画面外，未显示可辨认名称。


- 一个物理符号系统的符号操作功能主要有：
  - 输入、输出、储存、复制符号；建立符号结构，即确定符号间的关系，在符号系统中形成符号结构；条件性迁移，依赖已经掌握的符号继续完成行为。
  - 任何一个系统，如果能够表现出智能的话，一定能执行上述六种功能；反过来，如果任何系统具有以上六种功能，它就能表现出智能。
- 符号主义观点认为：
  - 知识是信息的一种形式，是构成智能的基础。人工智能的核心问题是知识表示、知识推理和知识运用。
- 从功能上对人脑进行模拟
  - 在自动推理、定理证明、机器博弈、自然语言处理、知识工程、专家系统等方面取得了显著成果。
  - 但是“常识”问题，不确定事物的表示和处理问题是需要解决的难题。
- “传统的人工智能”或者“经典的人工智能”

<!-- slide: 39 -->

- 2. 联结主义
- 人类智能的物质基础是神经系统，其基本单元是神经元
  - 搞清楚人脑的结构及其信息处理机理和过程，就有望揭示人类智能的奥秘。从而真正实现人类智能在机器上的模拟。
- 神经网络具有独特优势
  - 以分布式的方式存储信息，以并行方式处理信息，具有很强的鲁棒性和容错性，可具有实现自组织、自学习能力。
- 从结构上对人脑进行模拟
  - 适合于模拟人脑形象思维，能够快速得到近似解，便于实现人脑的低级感知功能。
  - 在图像处理、模式识别、机器学习等方面具有相当优势。
  - 不适合于模拟人类的逻辑思维过程，其基础理论研究也有很多难点。
- 目前最主流的途径，即深度学习
![image](../_visuals/cb12c7069425e2a8e2d9a2fec520c6e1d60c8f848b8c191ba51ea2571a1036ba.png)

生物神经元连接示意：A（黄色）、B（蓝色）、C（紫红色）三个神经元，标注 Dendrite（树突）、Axon（轴突）、Axon Terminal（轴突末端）及 Synapse（突触）。A 和 B、B 和 C 之间构成突触连接；右下圆形放大图展示突触间隙两侧结构及微小颗粒。


多层神经网络示意图：从左到右五层，节点数依次为 5（红色圆形）、6（青色方形）、7（橙色三角形）、6（绿色菱形）、5（蓝色六边形）。相邻层之间密集连线，左端和右端分别接入层外的输入/输出线。

<!-- slide: 40 -->

- 3. 行为主义
- 1991年MIT的Brooks提出了无需知识表示的智能和无需推理的智能
  - 智能只是在与环境交互作用中才表现出来，不应采用集中式的模式，而是需要具有不同的行为模式与环境交互，以此来产生复杂行为。
  - 智能取决于感知和行为，取决于对外界复杂环境的适应，而不是表示和推理。
- 基本观点：
  - 知识的形式化表达和模型化方法是人工智能的重要障碍之一；
  - 智能取决于感知和行动，应直接利用机器对环境作用后，以环境对作用的响应为原型；
  - 智能行为只能体现在世界中，通过周围环境交互表现出来；
  - 人工智能可以象人类智能一样逐步进化，分阶段发展和增强。
- 从行为上模拟和体现智能
  - 模拟人在控制过程中的智能活动和行为特性，如自寻优、自适应、自学习、自组织等，来研究和实现人工智能。
  - 在智能控制、机器人领域获得了很多成就。
- 行为主义学派的兴起表明控制论、系统工程的思想将进一步影响人工智能的发展

<!-- slide: 41 -->

- 1．部分著名期刊
- Artificial Intelligence
- Artificial Intelligence Review
- Journal of AI Research
- Machine Learning
- Journal of Machine Learning Research
- IEEE Trans on Pattern Analysis and Machine Intelligence
- International Journal of Computer Vision
- AI Magazine
- Applied Artificial Intelligence
- Computational Intelligence
- IEEE Trans on Neural Networks
- IEEE Trans on Systems，Man & Cybernetics， Part A & B
- Neural Networks
- Pattern Recognition
- Robotica
- 1.3.3 人工智能研究资源

<!-- slide: 42 -->

- 2．部分著名会议
- IJCAI： International Joint Conference on AI (since 1969)
- AAAI： American Association for AI National Conference (since 1980)
- ICML： International Conference on Machine Learning (since 1984)
- NIPS： Neural Information Processing Systems (since 1987)
- ACL： Annual Meeting of the Association for Computational Linguistics (since 1963)
- CVPR： IEEE Conference on Computer Vision and Pattern Recognition (since 1988)
- ICCV： International Conference on Computer Vision (since 1987)
- ICLR： International Conference on Learning Representations (since 2013)
- SIGIR： ACM SIGIR Conference on Information Retrieval (since 1971)
- KDD： ACM SIGKDD Conference on Knowledge Discovery and Data Mining (since 1995)
- SIGMOD： ACM SIGMOD International Conference on Management of Data (since 1975)
- ICDM： IEEE International Conference on Data Mining (since 2001)
- ECAI： European Conference on AI (since 1974)
- ECML： European Conference on Machine Learning (since 1986)
- IAAI： Innovative Applications of AI (since 1989)
- ICTAI： IEEE Conference on Tools with AI (since 1989)
- ICNN/IJCNN： International (Joint) Conference on Neural Networks (since 1989)
- UAI： Conference on Uncertainty in AI (since 1985)
- ICPR： International Conference on Pattern Recognition (since 1989)
- AGENTS： International Conference on Autonomous Agents (since 1997)

<!-- slide: 43 -->

- 模式识别（Pattern Recognition）
  - 人工智能最早研究的领域之一。
  - “模式”是指在一类事物中可被区分的、具有典型性的代表事物。
  - 对给定事物进行鉴别和分类，将其归入与之相同或相似的模式中。
- 自然语言处理（Natural Language Processing）
  - 研究如何使计算机能够理解、生成、检索自然语言（包括语音和文本），从而实现人与计算机之间用自然语言进行有效交流。
- 1.4 人工智能研究及应用领域
What can I help you with?（有什么可以帮您？）下方为多彩交叠的语音波形。


<!-- slide: 44 -->



LSTM 模型示意：

$$
\text{DATA}\to \operatorname{LSTM}(A)\overset{h_{(A)}}{\longrightarrow}\operatorname{LSTM}(B)\overset{h_{(B)}}{\longrightarrow}\operatorname{Softmax}\to(P_{Buy},P_{Sell}).
$$

DATA 数据块标注 Batch size（批大小）和 # features（特征数）。LSTM(A) 上方有虚线指向堆叠的 LSTM 内部单元小示意（门控结构）；第二个 LSTM 的输出 $h_{(B)}$ 经过 Softmax 得到 $P_{Buy}$ 和 $P_{Sell}$。


- 机器学习（Machine Learning）与数据挖掘
  - 研究如何使计算机能够模拟或实现人类的学习功能，从大量的数据中发现规律，提取知识，并在实践中不断地完善、增强自我。
- 人工神经网络（Artificial Neural Network）与深度学习（Deep Learning）
  - 以联结主义研究人工智能的方法，以对人脑和自然神经网络的生理研究成果为基础，抽象和模拟人脑的某些机理、机制，实现某方面的功能。
- 1.4 人工智能研究及应用领域
二维分类散点图：横轴刻度约为 -2 至 6、纵轴约为 -2 至 10。蓝色圆点大体分布在左上方，红色圆点大体分布在右下方，中间有部分重叠；一条灰色倾斜虚线从左下延伸至右上，展示线性的分类边界。
二维非线性分类散点图：横轴从约 -1 至 6，纵轴从 -1.0 至 1.0。蓝色圆点与红色十字点分别呈上下交错的弧状／月牙形聚集分布，相互嵌套而非形成可由一条直线简单分开的两块区域。
卷积神经网络图像分类示意：输入是一张鸟的图像；多个逐渐缩小的特征图堆叠依次经过 Convolution + ReLU + Max Pooling（卷积＋ReLU＋最大池化），这一段标为 Feature Extraction in multiple hidden layers（多隐层特征提取）。随后 Flatten 后进入图示 Fully Connected Layer（全连接层），末端为 Classification in the output layer（输出层分类），示例选中类别 Bird（鸟）。图中输入图像及中间特征图的小蓝框表示对应局部区域。

<!-- slide: 45 -->

- 问题求解（Problem Solving）与博弈（Game Playing）
  - 人工智能最早的实践应用之一：下棋程序。
  - 通过搜索的方法寻找目标解的一个合适操作序列，并满足问题的各种约束。
- 多智能体（Multi Agent）
  - 源于分布式人工智能研究。
  - 研究在逻辑或物理上分散的智能系统之间如何相互协调各自的智能行为，实现问题的并行求解。
- 1.4 人工智能研究及应用领域
电子游戏应用示意图片：玩家双手握住游戏手柄。


多智能体强化学习示意：Agent 1、…、Agent N 共享同一个 Environment（环境）。

- Agent 1 输出动作 $a_t^{(1)}$ 到 Environment；环境返回给 Agent 1 的状态、奖励分别为 $s_{t+1}^{(1)},r_{t+1}^{(1)}$。
- Agent N 输出动作 $a_t^{(N)}$ 到 Environment；环境返回给 Agent N 的状态、奖励分别为 $s_{t+1}^{(N)},r_{t+1}^{(N)}$。
- 中间的其他智能体用省略号表示。各智能体的动作共同输入同一环境，再接收各自的状态与奖励。



<!-- slide: 46 -->

- 专家系统（Expert System）
  - 对人类专家求解问题的过程进行建模，对知识进行合理表示，然后运用推理技术来模拟通常由人类专家才能解决的问题，达到具有与专家同等解决能力的水平。
- 计算机视觉（Computer Vision）
  - 研究如何用计算机实现或模拟人类视觉功能。
- 1.4 人工智能研究及应用领域
专家系统示意：Human Expert（领域专家） → Knowledge Engineer（知识工程师） → 专家系统 → User (May not be an expert)（用户，可能并非专家）。专家系统框内自上而下为 Knowledge Base（知识库） ↔ Inference Engine（推理机） ↔ Interface（接口）；相邻模块均双向连接。
![image](../_visuals/bb9436519ad00fb8e8c9fca43dbf699adbf13971be538e09cdac1a807a379962.png)

行人图像分割示意：街道照片中多个相互部分遮挡的行人分别被不同的橙、红、黄绿、绿色区域覆盖；背景汽车、建筑和道路保持原照片。



![image](../_visuals/5431e0b080b88a5414ede6648acc2cc08b5bf4a36e434e76f1fa1262d6b54df3.png)

目标检测街景示例：橙色框标识 car（车辆）、绿色框标识 person（行人）、品红色框标识 bicycle（自行车），不同类别框可在骑车者等场景中重叠。



<!-- slide: 47 -->

- 自动定理证明（Automatic Theorem Proving）
  - 研究如何把人类证明定理的过程变成能在计算机上自动实现符号演算的过程，就是让计算机模拟人类证明定理的方法，自动实现像人类证明定理那样的非数值符号演算过程。
- 智能控制（Intelligent Control）
  - 人工智能和自动控制相结合的产物，是自动控制的最新发展阶段，主要研究适用于复杂系统的控制理论和技术。
- 1.4 人工智能研究及应用领域

带屏幕和按键的温控器示例：屏幕显示 14:32、TU、23.1°C 及定时和温度模式图标。按键标签 Day、Hour、Min、Pgm、Clear、Mode Return；另有太阳、月亮、电源及上/下方向按钮。

<!-- slide: 48 -->

- 机器人学（Robotics）
  - 在电子学、人工智能、控制论、系统工程、精密机械、信息传感、仿生学以及心理学等多种学科和技术的基础上形成的一种综合性技术学科。
- 人工生命（Artificial Life）
  - 用计算机等人造系统演示、模拟、仿真具有自然生命系统特征的行为。
- 1.4 人工智能研究及应用领域





<!-- slide: 49 -->

- 01
- 02
- 03
- 机器学习（Machine Learning）
- 人工智能中最火热的研究领域之一
- 深度学习（Deep Learning）
- 最火热的机器学习方法之一
- 人工智能（Artificial Intelligence）
- 融汇工学、数学、医学、认知学等很多学科的一个交叉学科
- 当前几个火热的术语
- 人工智能


- 机器学习
![image](../_visuals/f977d548a0736ddcb6b7d8862834534e75cd5942884426b6da6f476a0b0356ec.jpg)

机器学习的聚类示意：各色散点形成多个簇，每簇以黑点标记中心。原图分辨率不足以精确读取全部坐标或恢复原始数据。


- 深度学习
深度学习分类示意：左侧为猫、狗等动物的图像集合；网络由输入层 $x_1,\ldots,x_6$ 与偏置 $+1$，第一隐藏层 $h_1^{(1)},\ldots,h_4^{(1)}$ 与偏置 $+1$，第二隐藏层 $h_1^{(2)},h_2^{(2)},h_3^{(2)}$ 与偏置 $+1$，以及三个输出节点组成。相邻层为全连接（分别用绿、红、黄线表示）。输出标签为 $P(y=0\mid x)$、$P(y=1\mid x)$、$P(y=2\mid x)$；第一输出旁为猫图标，第三输出旁为狗图标。
电子邮件分类/垃圾邮件过滤示意：多封信件中，一封被突出显示，箭头指向垃圾桶，表示将判定为垃圾邮件的信件移除。

<!-- slide: 50 -->

- 本章完
