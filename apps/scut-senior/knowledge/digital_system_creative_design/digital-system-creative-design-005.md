---
source_id: digital-system-creative-design-005
course_id: digital_system_creative_design
title: "昇腾MindSpore作业描述参考"
original_file: "学科资料/数字系统创意设计/深度学习-口罩识别/深度学习-口罩识别/昇腾MindSpore作业描述参考.pdf"
document_role: note
year: 
locator_type: page
---

# 昇腾MindSpore作业描述参考

<!-- page: 1 -->

             昇腾MindSpore 实例开发报告

1.华为昇腾AI 芯片

如今飞速发展的深度神经网络对芯片算力的需求日益严苛，为了适应算力提速及针
对深度神经网络进行特殊优化的要求，华为昇腾AI芯片的出现正是为了解决上述问题。
昇腾芯片具有强大的算力及在在硬件体系结构上对于深度神经网络进行了特殊的优化。
它的其中几个特性如下：
架构：
华为昇腾AI 芯片采用自研华为达芬奇架构。达芬奇架构基于ARM 架构，是华为自研的
面向AI 计算特征的全新计算架构，本质上是为了适应AI 领域的常见应用和算法。因
此其应用更具有针对性也更为高效。
计算单元：
计算单元是AI Core 中提供强大算力的核心单元,相当于AI Core 的主力军。AI Core 计
算单元主要包含矩阵计算单元、向量计算单元、标量计算单元和累加器。华为昇腾AI 芯
片集成丰富的计算单元，提高AI 计算完备度和效率，进而扩展该芯片的适用性。
可扩展性：
华为昇腾AI 芯片由于采用了模块化的设计,可以很方便地通过叠加模块的方法提高后
续芯片的计算力。各个模块间通过基于 CHI 协议的片上环形总线相连, 实现模块间的
数据连接通路并保证数据的共享和一致性。
2.MindSpore AI 计算框架

MindSpore 是端边云全场景按需协同的华为自研AI 计算框架，提供全场景统一API，
为全场景AI 的模型开发、模型运行、模型部署提供端到端能力。MindSpore 采用端-边
-云按需协作分布式架构、微分原生编程新范式以及AI Native 新执行模式，实现更好
的资源效率、安全可信。
特性：
开发门槛大大降低：
相比于TensorFlow、PyTorch  等流行深度学习框架，MindSpore 最大的特点就是开发
门槛大大降低，提高开发效率，这样可以显著减少模型开发时间。MindSpore 带来了简
单的开发体验，灵活的调试模式，充分发挥硬件潜能，全场景快速部署。
具体架构：
MindSpore 框架架构总体分为MindSpore 前端表示层、MindSpore 计算图引擎和
MindSpore 后端运行时三层。
· MindSpore 前端表示层（MindExpression，简称ME）
该部分包含Python API、MindSpore IR（Intermediate representation，简称IR）、
计算图高级别优化（Graph High Level Optimization，简称GHLO）三部分。
o Python API 向用户提供统一的模型训练、推理、导出接口，以及统一的数据处理、增
强、格式转换接口。
o GHLO 包含硬件无关的优化（如死代码消除等）、自动并行和自动微分等功能。

<!-- page: 2 -->

o MindSpore IR 提供统一的中间表示，MindSpore 基于此IR 进行pass 优化。
· MindSpore 计算图引擎（GraphEngine，简称GE）
该部分包含计算图低级别优化（Graph Low Level Optimization，简称GLLO）、图执行。
o GLLO 包含硬件相关的优化，以及算子融合、Buffer 融合等软硬件结合相关的深度优
化。
o 图执行提供离线图执行、分布式训练所需要的通信接口等功能。
· MindSpore 后端运行时
该部分包含云、边、端上不同环境中的高效运行环境。

3.口罩识别案例开发说明

3.1 开发环境建立

1.先按照教程创建好了自己的桶（obs）

2.建立好文件夹框架



华为云控制台 → 对象存储服务 → 桶列表。

桶名：mask-detection-jc；存储类别：标准存储；区域：华北-北京四；数据冗余存储策略：单AZ存储；存储用量：91.02 MB；对象数量：1,020；创建时间显示2021/11/06 13:11…（其余在截图截断）。操作：修改存储类别、删除。可创建99个桶。



<!-- page: 3 -->

3.1.1 建立和上传数据集

1.往train 文件夹中上传训练集

2.往test 文件夹中上传测试集

华为云控制台 → 对象存储服务 → mask-detection-jc → 对象 → jc-mask/data。对象列表包含两个文件夹：`test`、`train`。界面提供上传对象、新建文件夹、恢复、更多及对象名前缀搜索；目录行提供分享、复制路径、更多等操作。顶部显示多版本控制未启用、存储类别标准存储。

华为云OBS桶 mask-detection-jc 内训练集路径 `jc-mask/data/train/`。原图可见15条对象，名称均显示截断为 `02-03_video03-…`；全部为标准存储、未加密。依次可见文件大小（KB）：329.29、322.05、331.42、2.77、324.92、329.82、332.50、2.99、328.17、2.56、3.22、3.22、317.67、3.22、321.50。最后修改时间为2021/11/06 13:25:28及13:25:27（具体后缀截断）；操作下载、分享、更多。

<!-- page: 4 -->

3.扩充数据集
（i）创建自己上传的一个文件夹，并上传要扩充的图片。

（ii）在Modelart 中创建数据集，并进行标注。



华为云OBS桶 mask-detection-jc 内测试集路径 `jc-mask/data/test/`。全部可见对象为标准存储、未加密，操作包括下载、分享、更多。

| 显示名称（按原图截断） | 大小 | 最后修改时间（按图显示） |
|---|---:|---|
| 9a504fc2d5628… | 166.24 KB | 2021/11/13 08:55:08 |
| 6-160QQ20P92… | 212.49 KB | 2021/11/13 08:55:08 |
| 201877215445… | 15.66 KB | 2021/11/13 08:55:08 |
| jDvhaN.jpg | 1.42 MB | 2021/11/09 22:47:50 |
| hilens_2_-0000… | 42.89 KB | 2021/11/09 17:49:02 |
| 02-02_video12-… | 426.84 KB | 2021/11/09 17:48:58 |
| J_video3_clip1-f… | 385.20 KB | 2021/11/09 17:48:57 |
| 02-03_video01-… | 150.57 KB | 2021/11/09 17:48:57 |
| H_gate_frames… | 107.60 KB | 2021/11/09 17:48:57 |
| 02-03_video03-… | 120.58 KB | 2021/11/09 17:48:57 |
| H_gate_frames… | 113.09 KB | 2021/11/09 17:48:57 |
| hilens_2_-0000… | 40.79 KB | 2021/11/09 17:48:57 |



华为云 OBS 对象存储控制台，桶 mask-detection-jc，目录 jc-mask/data/me。显示“任务完成（成功10个，失败0个）”。多版本控制未启用，存储类别标准存储。可上传对象、新建文件夹、下载及分享对象。可见八项均为标准存储、未加密，最后修改时间2021/11/25 00:11:19；大小依次为315.64 KB、187.27 KB、155.78 KB、128.46 KB、111.69 KB、108.14 KB、130.96 KB、68.97 KB。

<!-- page: 5 -->

（iii）将标注数据集导出到train 中

![必要图示](../_visuals/34ca13dafc0f2fca935b349e63fb19237f8c7e474600e93babfac9ece13002b9.png)

ModelArts 数据集 dataset-eff4，正在标注第8/10张图。照片中佩戴口罩者有三类矩形标注：person（蓝色）、face（紫色）、mask（绿色）。右侧“当前文件标签”列出 mask、face、person，可编辑、删除；完成后保存，可切换上一张/下一张。



![必要图示](../_visuals/47527ec5381ed668445ac59b8017aea6962a3d8e2edbb7604e6bf02cc9ec688c.png)

ModelArts 第3/10张图的目标检测标注。两名人物分别标记 person、face，佩戴口罩者还标记 mask。右侧当前文件标签列表有 face、person、mask、face、person 共5项，标注完成后保存。



<!-- page: 6 -->

3.1.2 选择运算处理器平台

选择华为昇腾AI 处理器进行运作。

3.1.3 编辑器说明

1.创建notebook

2.上传代码文件

ModelArts 数据集 dataset-eff4，全部10、未标注0、已标注10。标签统计：face 12、mask 10、person 13（3类）。可添加图片、删除图片、同步数据源、自动分组、导出，启动智能标注并查看智能标注历史。智能标注任务详情显示创建时间2021/11/25 16:18:00 GMT+08:00。难例提示：数据初始预测结果错误时建议批量选中难例数据，进行数据分析和增强，解决模型深层次问题。数据来源：推理数据采集，指模型部署成功后获得实际推理数据。诊断显示难例0。

ModelArts → 开发环境 → Notebook。实例 notebook-e55b，状态停止；镜像 tensorflow1.15-mindspore1.3.0-cann5...；规格 Ascend: 1*Ascend910 | CPU: 24核；创建时间2021/11/06 15:50:47 GMT+...。操作：打开、启动、停止、删除。最多可创建10个 Notebook，当前还可以创建9个。运行中的 Notebook 正在产生费用，不使用时需及时停止；设置自动停止后注意剩余运行时间。

<!-- page: 7 -->

3.在代码块2 中改变data 路径

总结：在notebook 中上传代码文件十分方便，且能方便连接自己之前所创建的

桶。



JupyterLab 根目录文件列表：

|名称|最后修改时间|
|---|---|
|src|19 days ago|
|somas_meta|12 days ago|
|kernel_meta|an hour ago|
|data|5 minutes ago|
|main.ipynb|5 minutes ago|

选中 main.ipynb。





JupyterLab 中 main.ipynb 的 YOLOv3 训练设置（24 vCPU + 96 GiB，MindSpore-python3.7-aarch64）：

```python
# ----------yolov3 train --------------------------
cfg = edict({
    "distribute": False,
    "device_id": 0,
    "device_num": 1,
    "dataset_sink_mode": True,

    "lr": 0.001,
    "epoch_size": 300,
    "batch_size": 32,
    "loss_scale": 1024,

    "pre_trained": None,
    "pre_trained_epoch_size": 0,

    "ckpt_dir": "./ckpt",
    "save_checkpoint_epochs": 1,
    "keep_checkpoint_max": 1,

    "data_url": 'obs://mask-detection-jc/jc-mask/data/',
    # "train_url": 's3://yyq-2/DATA/code/yolov3/yolov3_out/',
})
if os.path.exists(cfg.ckpt_dir):
    shutil.rmtree(cfg.ckpt_dir)
data_path = './data/'
if not os.path.exists(data_path):
    mox.file.copy_parallel(src_url=cfg.data_url, dst_url=data_path)

mindrecord_dir_train = os.path.join(data_path,'mindrecord/train')

print("Start create dataset!")
# It will generate mindrecord file in args_opt.mindrecord_dir,and the file name is yolo.mindrecord.
prefix = "yolo.mindrecord"
cfg.mindrecord_file = os.path.join(mindrecord_dir_train, prefix)
if os.path.exists(mindrecord_dir_train+'/'+prefix):#!!!!
    print('The mindrecord file had exists!')
else:
    image_dir = os.path.join(data_path, "train") #!!!!
    if not os.path.exists(mindrecord_dir_train):
```
（此截图末尾被截断，续见下一张。）



<!-- page: 8 -->

3.2 构建数据集说明

在先前数据集基础上增添自己的图片：



续：YOLOv3 的数据准备与训练。

```python
if os.path.exists(mindrecord_dir_train+'/'+prefix):#!!!!
    print('The mindrecord file had exists!')
else:
    image_dir = os.path.join(data_path, "train") #!!!!
    if not os.path.exists(mindrecord_dir_train):
        os.makedirs(mindrecord_dir_train)
    print("Create Mindrecord.")
    data_to_mindrecord_byte_image(image_dir, mindrecord_dir_train, prefix, 1)
    print("Create Mindrecord Done, at {}".format(mindrecord_dir_train))
    # if you need use mindrecord file next time, you can save them to yours obs.
    #mox.file.copy_parallel(src_url=args_opt.mindrecord_dir_train, dst_url=os.path.join(cfg.data_url,'mindspore/train'))

main(cfg)
# mox.file.copy_parallel(src_url=cfg.ckpt_dir, dst_url=cfg.train_url)
```

执行输出：
```text
Start create dataset!
Create Mindrecord.
Create Mindrecord Done, at ./data/mindrecord/train
The epoch size: 15
Create dataset done!
```

多条重复警告：mindspore/common/_decorator.py:33 中 TensorAdd 从版本1.1起已弃用，会在未来版本移除，应改用 Add。开始训练 YOLOv3，第一轮因计算图编译较慢。

|epoch|step|loss|
|---:|---:|---:|
|10|15|234.1071|
|20|15|152.87166|
|30|15|112.56261|



![必要图示](../_visuals/6d0a2eb8d1389b46407d3f7b9edeffabd2c704bb41819732e9909f6f129f2fe3.png)

数据集标注示例：佩戴口罩者的 person、face、mask 三个类别分别用矩形框标出；画面中央人物上半张脸已经用黑色涂画遮盖。



![必要图示](../_visuals/92d7abde8b02336f0097c8f3e4253ecf2e640086b82076f107e7aaadbb7380e6.png)

数据集标注示例：未佩戴口罩者，标注 person 和 face 两类，不标注 mask。中央照片上半张脸已经用黑色涂画遮盖。



<!-- page: 9 -->

3.3 训练模型

3.3.1  训练代码说明


main.ipynb：训练和测试入口文件；


config.py：配置文件；


yolov3.py : yolov3 网络定义文件；


dataset.py: 数据预处理文件；


utils.py: 工具类文件；

3.3.2  训练过程说明

1.训练过程中loss 的变化。

可以看见，随着epoch 的增加，loss 有比较明显的下降趋势，但随着epoch 的

增大，loss 就会趋向于某个固定值，上下波动。

2.epoch_size & batch_size 的改变对运行时间的影响

观察到的现象：
epoch_size 的增加对训练时间的增加基本上是线性的，而如果调大batch_size，
则会使训练时间大大增加。
学习心得：



Start train YOLOv3, the first epoch will be slower because of the graph compilation.

|epoch|step|loss|
|---:|---:|---:|
|10|15|234.1071|
|20|15|152.87166|
|30|15|112.56261|
|40|15|97.20223|
|50|15|79.41844|
|60|15|62.26241|
|70|15|40.32389|
|80|15|41.39818|
|90|15|43.943684|
|100|15|50.158424|





训练输出续：

|epoch|step|loss|
|---:|---:|---:|
|100|15|50.158424|
|110|15|49.16987|
|120|15|53.075577|
|130|15|40.24592|
|140|15|46.448975|
|150|15|36.471695|
|160|15|43.967144|
|170|15|47.56786|
|180|15|35.945976|
|190|15|50.033905|
|200|15|39.679398|



<!-- page: 10 -->

经过网上搜索资料，大致了解了epoch_size 和batch_size 的具体含义。
首先定义：
梯度下降
这是一个在机器学习中用于寻找最佳结果（曲线的最小值）的迭代优化算法。
梯度的含义是斜率或者斜坡的倾斜度。
下降的含义是代价函数的下降。
算法是迭代的，意思是需要多次使用算法获取结果，以得到最优化结果。梯度下
降的迭代性质能使欠拟合的图示演化以获得对数据的最佳拟合。
机器学习中，往往数据量非常庞大，在这种情况下，一次性将数据输入计算机是
不可能的。因此，为了解决这个问题，我们需要把数据分成小块，一块一块的传
递给计算机，在每一步的末端更新神经网络的权重，拟合给定的数据。
Batch_size 是每次喂给模型的样本数量。
batchsize 的正确选择是为了在内存效率和内存容量之间寻找最佳平衡。

适当的增加Batchsize 的优点：

1.通过并行化提高内存利用率。

2.单次epoch 的迭代次数减少，提高运行速度。（单次epoch=（全部训练样本
/batchsize） / iteration =1）

3.适当的增加Batch_Size，梯度下降方向准确度增加，训练震动的幅度减小。

Epoch_size 是训练所有样本总的次数（即每个样本被训练的次数相当于
iteration）。
  在神经网络中传递完整的数据集一次是不够的，而且我们需要将完整的数据
集在同样的神经网络中传递多次。仅仅更新权重一次或者说使用一
个 epoch 是不够的。随着 epoch 数量增加，神经网络中的权重的更新次数
也增加，曲线从欠拟合变得过拟合。
经验总结：
对于epoch_size 选择：

不幸的是，这个问题并没有正确的答案。对于不同的数据集，答案是不一样
的。但是数据的多样性会影响合适的 epoch 的数量。

可以先设定一个固定的Epoch 大小（100 轮）

一般当模型的loss 不再持续减小，且精度不在10 轮内提升，就可以提前停止
训练了。（设置条件来停止epoch）

对于batch_size 的选择:

<!-- page: 11 -->

相对于正常数据集，如果Batch_Size 过小，训练数据就会非常难收敛，从而导
致underfitting。

增大Batch_Size，相对处理速度加快。

增大Batch_Size，所需内存容量增加（epoch 的次数需要增加以达到最好结
果）。

这里我们发现上面两个矛盾的问题，因为当epoch 增加以后同样也会导致耗时
增加从而速度下降。因此我们需要寻找最好的batch_size。

3.4 测试

3.4.2 测试过程说明

按顺序跑代码3 和代码4，跑代码4 的时候要注意改ckpt 的路径。

熟悉操作后，多次改变epoch_size 和batch_size 的值，观察结果的不同。

3.4.3 测试结果说明

以下展示了我在多次调整参数的情况下测试结果

*epoch_size=60 batch_size=32

 训练效果不佳，只识别了几个人，口罩完全没能识别出来。

![必要图示](../_visuals/448f8572568b867af8816c593484db88213ad4f8d64d8b1ba67b509bc002a756.png)

推理控制台输出：total images num: 8；Processing, please wait a moment. 第一幅图是2020-02-01入口行人；第二幅图是2020-02-03闸门行人，显示红色检测框及蓝色类别/置信度文字。



<!-- page: 12 -->

*epoch_size=100 batch_size=32

 效果比60 的好了一些，能识别出口罩，多人的也能识别出来了。

*epoch_size=100 batch_size=42

 尝试着调整了以下batch_size 的取值（后面知道了batch_size 一般取2 的幂

次），最直观的感受就是训练时间大大增长了。但效果却适得其反，仅识别出了

几个，效果远没有32 时候的好。

![必要图示](../_visuals/ed5c0a7ec066546d9ad72f9b0d4e8f6e99cee4eeeda14a5866c43e20d6d142cb.png)

推理控制台输出：total images num: 8；Processing, please wait a moment. 第一幅结果图入口区域三名行人有红色检测框，第二幅闸门区域多名行人有红框；蓝色文本为检测类别及得分。



![必要图示](../_visuals/663f820261875cf1aa10ffe917990d4442fb93cde918cc676b9eaead243ed794.png)

![必要图示](../_visuals/1927c1c3dc683e1564dc5584bb1abe4fa69db444585421b6cb829e14fd5ea8e2.png)

连续推理结果：上方为东门人群图的底部；中间为2018-02-27行人队列与车辆场景，前方部分行人被检测；下方为同类监控场景的检测图。



<!-- page: 13 -->

*epoch_size=200 batch_size=32

 效果非常好，多人的都识别出来了，而且识别的精确度也提升了很多。

*300 35

 效果与上面差不多，还不错。

![必要图示](../_visuals/f2f37f6c2c6c3451804f24aaa63dd4fea7224542e4df1b4ebdd66eeb53e93746.png)

![必要图示](../_visuals/0e93744ce9095adac947e37286bc581f5bdb316a1e6cc1d8d4bccbddbd3424b4.png)

多目标推理结果：2018-02-27入口监控场景的两张图，多人呈纵向队列，检测结果由红色矩形框和蓝色的 person/face 等类别、置信度文本标明。



![必要图示](../_visuals/836bde6a7c4a7509f5e18a9328bd691b11e45a53bfd29635a801de02583c5752.png)

main.ipynb 推理输出：同一入口监控的两张图，多人排队行走，红框定位目标、蓝字显示类别和置信度，存在相邻框及标签重叠。



<!-- page: 14 -->

*扩充了自己增加的数据集，epoch_size=300 batch_size=32

 总体效果还算不错，自己上传的合照能识别到多人。但自拍那张未能识别到口

罩。

4. 总结

     经过了大概20 天断断续续的完成该项目，令我收获颇丰，主要

体现在以下几个方面：

1. 对华为云平台的操作更加熟悉。

本次口罩识别项目全程在华为云平台上完成，从桶的创建，到数

据集的扩充标记，再到notebook 编辑器的运行，虽然过程中遇到

了一些由于不熟悉所造成的困难，但总体来说华为云平台的操作

十分简单易懂，且易上手。让几近小白的我在经过了一两次操作

后选择已经能熟练的运用华为云平台。同时也让我有机会了解到

了类似于华为昇腾AI 芯片及MindSpore 计算框架的优势与如今的

应用领域，了解到了许多华为自研产品的发展情况以及国内对应

领域的技术难点，为今后的学习拓展了眼界。

2. 对人工智能及机器学习算法的初步认识。

此次口罩识别项目，涉及到了许多人工智能的相关知识有，虽然

我们都有了给定的代码，我们只需调整其中的几个参数，对于现

![必要图示](../_visuals/3bbf1506d27463654a7e99a653d3e56b1467b3fa6c378ba164b264b75e83cdb4.png)

JupyterLab main.ipynb 推理结果。左侧 ckpt 目录可见 YOLOv3 的 .ckpt 和 .meta 文件。上方为室内多名戴口罩者检测图，下方为单名戴口罩者检测图，均有红框及蓝色预测类别/置信度。



<!-- page: 15 -->

阶段的自己而言，想要完全理解代码细节也显然不现实。但着并

不影响我初步了解人工智能入门知识的兴趣。正如前文提到的梯

度下降、epoch、batch_size 的定义，都是我自己在网上搜索的资

料，虽然没有相关的先导知识。但通过阅读相关博客，也浅显的了

解到了许多人工智能的基础知识，这也将为我以后真正深入学习

人工智能提供了很多基础知识。以实践带动学习，我想这是我在

此次口罩识别项目的最大收获。

最后，感谢华为云平台给我们提供的此次免费学习机会，让我们

有机会了解到了许多前沿的技术和知识。同时也感谢老师与助教

姐姐的耐心的解答疑惑，感谢！
