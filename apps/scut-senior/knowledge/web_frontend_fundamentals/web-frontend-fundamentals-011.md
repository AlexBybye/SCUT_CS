---
source_id: web-frontend-fundamentals-011
course_id: web_frontend_fundamentals
title: "Lecture 18 MVC"
original_file: "学科资料/web开发前端技术基础/ppt/Lecture 18 MVC.ppt"
document_role: note
year: 
locator_type: slide
---

# Lecture 18 MVC

<!-- slide: 1 -->

## Lecture 18

MVC 设计模式

<!-- slide: 2 -->

## MVC设计模式

- 设计原则
- 设计模式
- MVC模式
- MVC模式的优缺点
- MVC设计案例

<!-- slide: 3 -->

## 设计原则



1、单一职责原则（Single Responsibility Principle）：每个方法或类应当有且仅有一个改变的理由。这意味着每个方法或类应当做一件事情，或者只有一项职责。
2、开闭原则（Open Close Principle） 开闭原则就是说对扩展开放，对修改关闭。
3、里氏代换原则（Liskov Substitution Principle）里氏代换原则中说，任何基类可以出现的地方，子类一定可以出现。




4、接口隔离原则（Interface Segregation Principle）这个原则的意思是：使用多个隔离的接口，比使用单个接口要好。
5、依赖倒转原则（Dependence Inversion Principle）针对接口编程，依赖于抽象而不依赖于具体。



<!-- slide: 4 -->

## 设计模式



Patterns，顾名思义，具有某种重复性规律的方案。
定义1：Design Patterns，就是设计过程中可以反复使用的、可以解决特定问题的设计方法。
定义2：Design Pattern is a solution to a problem in a context. 也就是说，设计模式是针对特定上下文的特定问题的解决方案，这种解决方案被抽象化、模版化，就是设计模式。


设计模式是前人留下的经验，相当于武侠小说中的武林秘籍，所谓的编程语言，就是内功招式。其实设计模式的核心就是高内聚，低耦合。

<!-- slide: 5 -->

## MVC设计模式



MVC模式（Model-View-Controller）是软件工程中的一种软件架构模式，把软件系统分为三个基本部分：模型（Model）、视图（View）和控制器（Controller）。
MVC模式的目的是实现一种动态的程式设计，使后续对程序的修改和扩展简化，并且使程序某一部分的重复利用成为可能。
除此之外，此模式通过对复杂度的简化，使程序结构更加直观。



<!-- slide: 6 -->

## MVC设计模式

- 传统Web开发模式与MVC模式的比较


- 传统web开发模式基本上分为视图、业务逻辑2层，是水平方向的划分。
- MVC模式是物理性的划分为3层，是垂直方向的划分。



<!-- slide: 7 -->

## MVC设计模式



MVC=Model+View+Controller
- 模型(Model) — 模型持有所有的数据、状态和程序逻辑，是应用程序的核心。
- 视图(View) — 代表用户交互界面，用来显示数据。
- 控制器(Controller) — 负责转发请求，对请求进行处理。



<!-- slide: 8 -->

## MVC设计模式



MVC模式关系：
1. View → Controller：用户请求（虚线，事件）
2. Controller → Model：改变状态（实线，方法调用）
3. Controller → View：改变显示（实线）
4. Model → View：通知改变（虚线，事件）
5. View → Model：状态查询（实线）
图例：实线为方法调用，虚线为事件。



<!-- slide: 9 -->

## MVC设计模式



## Model2-基于MVC模式的架构
浏览器 → (1 请求) → Servlet（控制器）；Servlet → (2 实例化，虚线) → JavaBean（模型）；Servlet → (3 向下) → JSP（视图）；JavaBean ←→ 企业数据库；JSP → (5 响应) → 浏览器。Servlet、JSP、JavaBean 位于同一虚线框内，企业数据库位于独立虚线框内。



<!-- slide: 10 -->

## 常用于MVC开发的语言与工具



MVC 框架举例（课件所列）
- PHP: FleaPHP, CakePHP, Joomla
- JAVA: Struts, Spring
- Python: Django, Quixote
- Ruby: Ruby On Rails


- (SSH)

<!-- slide: 11 -->

## MVC设计模式和SSH框架的关系

- SSH：是指struts2,spring,hibernate，是三种被封装的框架，是框架模式的实现，SSH是一种经典的MVC模式
- SSH：集成SSH框架的系统从职责上分为四层：表示层、业务逻辑层、数据持久层和域模块层，以帮助开发人员在短期内搭建结构清晰、可复用性好、维护方便的Web应用程序。
  - Struts作为系统的整体基础架构，负责MVC的分离，在struts框架的模型部分，控制业务跳转；
  - Hibernate框架对持久层提供支持；
  - Spring做管理，管理struts和hibernate。

<!-- slide: 12 -->

## MVC设计模式和SSH框架的关系

- 具体做法是：用面向对象的分析方法根据需求提出一些模型，将这些模型实现为基本的java对象，然后编写基本的DAO（Data Access Objects）接口，并给出Hibernate的实现，采用Hibernate架构实现的DAO类来实现java类与数据库之间的转换和访问，最后由spring做管理，管理struts和hibernate。

<!-- slide: 13 -->

## MVC设计模式和SSH框架的关系

- 系统的基本业务流程
  - 在表示层中，首先通过jsp页面实现交互界面，负责接收请求（request）和传送响应（response），然后struts根据配置文件(strtus-config.xml)将ActionServlet接收到的请求委派给相应的Action处理。
  - 在业务层中，管理服务组件的Spring IOC容器负责向Action提供业务模型【Model】组件和该组件的协作对象数据处理【DAO】组件完成业务逻辑，并提供事物处理、缓冲池等容器组件以提升系统性能和保证数据的完整性。
  - 在持久层中，依赖于hibernate的对象化映射和数据库交互，处理DAO组件请求的数据，并返回处理结果。

<!-- slide: 14 -->

## MVC设计模式和SSH框架的关系

- MVC三层架构：模型层、控制层和视图层。
  - 模型层，用hibernate框架让javaBean在数据库生成表及关联，通过对javaBean的操作来对数据库进行操作；
  - 视图层，用jsp模板把页面展现给用户以及提供与用户的交互；
  - 控制层，用strust框架来连接数据层和视图层的接收、处理、发送数据并控制流程。
  - 而spring框架粘和了hibernate和struts,透明的管理了整个架构，提供IOC容器使代码松耦合以及AOP框架的切面功能等等。

<!-- slide: 15 -->

## MVC框架模式与SpringMVC框架

- springMVC框架是基于Java的实现了MVC框架模式的请求驱动类型的轻量级框架。前端控制器是DispatcherServlet接口实现类，映射处理器是HandlerMapping接口实现类，视图解析器是ViewResolver接口实现类，页面控制器是Controller接口实现类。

<!-- slide: 16 -->

## MVC框架模式与SpringMVC框架



Spring MVC 请求处理流程：
1. 浏览器 → DispatcherServlet：HTTP请求。
2. DispatcherServlet → HandlerMapping：寻找处理器；DispatcherServlet与 `<servlet-name>servlet.xml` 以虚线连接（配置）。
3. DispatcherServlet → Controller：调用处理器。
4. Controller → xxxService：调用模型处理业务。
5. Controller → ModelAndView → DispatcherServlet：得到处理结果。
6. DispatcherServlet → ViewResolver：处理视图映射。
7. DispatcherServlet → Model → View (JSP, JSTL, PDF..)：将模型数据传给View显示。
8. View → 浏览器：HTTP响应。


- SpringMVC的工作流程

<!-- slide: 17 -->

## SpringMVC的工作流程

- （1）客户端请求提交到前端控制器DispatcherServlet；
- （2）前端控制器DispatcherServlet查找一个或者多个映射处理器HandlerMapping，从而确定调用哪个页面控制器Controller对请求进行处理；
- （3）DispatcherServlet将请求提交给Controller；
- （4）Controller根据业务逻辑对请求进行处理，并返回ModelAndView；
- （5）DispatcherServlet查找一个或者多个ViewResolver，得到ModelAndView指定的视图view，并将model中的数据传入视图view中进行渲染；
- （6）DispatcherServlet将渲染后的视图返回响应；

<!-- slide: 18 -->

## SpringMVC的工作流程

- DispatcherServlet是Spring MVC的核心，它负责协调SpringMVC的各个组成部分对所有的Http请求进行处理，其主要工作如下：
- （1）截获符合特定格式的Http请求；
- （2）初始化DispatcherServlet上下文对应的WebApplicationContext，并将其与业务层、持久层的WebApplicationContext关联起来；
- （3）初始化Spring MVC的各个组件，并装配到DispatcherServlet中；

<!-- slide: 19 -->

## B/S系统下的MVC和SpringMVC的设计模式对比



## B/S下MVC设计模式
客户端与控制器、模型、视图关系：
1. 客户端 → C控制器(Controller)：请求 request。
2. C控制器 → M模型(model)：使用模型处理（数据处理、逻辑处理等，service, pojo, dao）。
3. M模型 → C控制器：返回处理结果。
4. C控制器 → V视图(view)：视图渲染、填充 Request 域。
5. C控制器 → 客户端：响应 response。
C控制器承担接收请求、返回响应。
原图标注日期：2018年12月28日，星期五，14:11。



<!-- slide: 20 -->

## B/S系统下的MVC和SpringMVC的设计模式对比



springMVC原理图（2018年12月28日，星期五，14:26，Sirm23333）。

C控制器(Controller)：前端控制器 DispatcherServlet，接收请求、返回响应。
M模型(model)：处理器映射器 HandlerMapping、处理器适配器 HandlerAdapter、Handler处理器。
V视图(view)：视图view、视图解析器 View resolver。

1. 客户端→DispatcherServlet：请求request。
2. DispatcherServlet→HandlerMapping：请求查找Handler。
3. HandlerMapping→DispatcherServlet：返回Handler执行链HandlerExecutionChain。
4. DispatcherServlet→HandlerAdapter：请求执行Handler。
5. HandlerAdapter→Handler处理器：执行Handler。
6. Handler处理器→HandlerAdapter：返回ModelAndView。
7. HandlerAdapter→DispatcherServlet：返回ModelAndView。
8. DispatcherServlet→View resolver：请求视图解析。
9. View resolver→DispatcherServlet：返回view。
10. DispatcherServlet→view：填充Request域，视图渲染。
11. DispatcherServlet→客户端：响应response。



<!-- slide: 21 -->

## JSP + Servlet + JavaBean的MVC



- JSP作为视图，只用于显示。
- Servlet作为控制器，所有的请求、跳转都由servlet完成。
- 业务逻辑部分由javabean完成。


- 流程：

<!-- slide: 22 -->

## JSP + Servlet + JavaBean的MVC

- 技术要点：


视图上用javabean来传递数据：

```jsp
<jsp:useBean id="user" scope="request" class="com.yidaba.bean.UserBean">
```

在servlet中完成具体的业务逻辑。保存执行结果，并把数据派发到视图。

```java
request.setAttribute("messages",ret);
Requestdispatcher
    rd=request.getRequestDispatcher("index.jsp");
Requestdispatcher.forward(request,response);
```

在jsp中通过`reuest.getAttribute("messages")`来接收这个数据，也可以通过标签（taglib）来接收这个数据，比如 `<html:text property="UserBean.age">`。（原图变量及大小写按原样转录。）



<!-- slide: 23 -->

## JSP + Servlet + JavaBean的MVC

- 结构图：


MVC Design Pattern. BROWSER、Servlet Container、EIS。
1. BROWSER→(Controller) Servlet: Request。
2. Servlet→(Model) Java Bean: Instantiate。
3. Servlet↔(View) JSP: Redirect。
4. JSP↔Java Bean：模型与视图交互；Java Bean↔EIS（企业信息系统）。
5. JSP→BROWSER: Response。



<!-- slide: 24 -->

## MVC设计模式优缺点



## MVC的优点
1）分工明确：使用MVC可以把数据库开发、程序业务逻辑开发、页面开发分开，每一层都具有相同的特征，方便以后的代码维护。方便多开发人员间的分工。
2）松耦合：视图层和业务层分离，这样就允许更改视图层代码而不用重新编译模型和控制器代码，同样，一个应用的业务流程或者业务规则的改变只需要改动MVC的模型层即可。



<!-- slide: 25 -->

## MVC设计模式优缺点



3）重用性高：视图控制模型分离，提高代码重用性。

4）可移植性：因为模型是独立于视图的，所以可以把一个模型独立地移植到新的平台工作。需要做的只是在新平台上对视图和控制器进行新的修改。



<!-- slide: 26 -->

## MVC设计模式优缺点



## MVC的缺点
1）清晰的构架以代码的复杂性为代价，对小项目优可能反而降低开发效率。（保留原图文字。）
2）运行效率相对较低。
3）控制层和表现层有时会过于紧密，导致没有真正分离和重用。



<!-- slide: 27 -->

## MVC设计模式

MVC本质上是解耦，让UI和逻辑、数据分离。
MVC设计模式是一个很好创建软件的途径，它所提倡的一些原则，像数据和显示互相分离可能比较好理解。但是如果你要隔离模型、视图和控制器的组件，你可能需要重新思考你的程序，尤其是程序的构架方面。如果你肯接受MVC，并且有能力应付它所带来的额外的工作和复杂性，MVC将会使你的软件在健壮性、代码重用和结构方面上一个新的台阶。

<!-- slide: 28 -->

## MVC设计案例一

基于SSH架构的网上商城系统


MVC实例——网上商城系统

基于JavaEE的多层体系结构：浏览器↔Web服务器↔数据库服务器。Web服务器内部自上而下为显示层、业务逻辑层、数据访问层、持久化层。

项目树：
```text
src
  cpacm.action
  cpacm.dao
  cpacm.pojo
  cpacm.service
  applicationContext.xml
  log4j.properties
  struts.xml
JRE System Library [JavaSE-1.7]
Apache Tomcat v7.0 [Tomcat7]
Struts2
Hibernate-3.6.10
WebRoot
```



<!-- slide: 29 -->

## MVC设计案例一

基于SSH架构的网上商城系统


MVC实例——网上商城系统。MVC基于JavaEE的应用模型图。

浏览器↔Web服务器中的 Controller Servlet/Action 和 VIEW `*.jsp/*.html`（显示层）；Controller↔VIEW。Controller↔Model，Model包含业务逻辑（业务层）和数据访问（数据层），数据访问↔数据库服务器。



<!-- slide: 30 -->

## MVC设计案例一

基于SSH架构的网上商城系统


视图：BLUE SKY 蓝天在线｜用户登录。
登录界面的主要字段：请输入用户名/手机号/邮箱、请输入用户名、密码输入框、请输入验证码（示例验证码5C97）、换一个、记住我、忘记密码？、登录、QQ登录。如果您还没有蓝天在线帐号，立即注册。
配图文字：看不懂？？赶紧登录去学习吧！



<!-- slide: 31 -->

## MVC设计案例一

基于SSH架构的网上商城系统


控制器

```java
// 用户和密码正确，添加会话
// 此处调用Model的对象
if (userService.loginUser(un, ps)) {
    session.removeAttribute("userName");
    session.setAttribute("userName", un);
    session.setAttribute("nonMessageCount",
        list.size());
    // struts通过预先设置好的struts.xml，跳转到显示层
    return SUCCESS;
} else {
    result = "用户名或密码错误！";
    ctx.getSession().put("loginCount", loginCount);
    ctx.put("message", result);
    return ERROR;
}
```



<!-- slide: 32 -->

## MVC设计案例一

基于SSH架构的网上商城系统


模型

```java
// 判断用户登录状态
public boolean loginUser(String username, String
password) {
    User user = userDao.findByUsername(username);
    if (user != null &&
        user.getPassword().equals(MD5Main(password))) {
        return true;
    } else {
        return false;
    }
}
```



<!-- slide: 33 -->

## MVC设计案例二：在线班级管理系统

- 存在三种对象：学生，教师，管理员；
- 分别能实现登录，教师能实现注册；
- 教师能对学生进行删除修改等操作，管理员可查看所有信息等权限。
- m：为与项目有关所创建的对象和类，如学生类。
- v：用户所看到的界面。
- c：后台控制，实现对不同的对象有不同的权限操作信息

<!-- slide: 34 -->

## MVC设计案例二：在线班级管理系统

- 学生类（M）：
- public class Student
- {
- privateStringrollNo;
- privateString name;
- publicStringgetRollNo()
- {
- return rollNo;
- }
- publicvoid setRollNo(String rollNo)
- {
- this.rollNo= rollNo;
- }
- public String getName(){
- return name;
- }
- public void setName(String name){
- this.name= name;
- }
- }

<!-- slide: 35 -->

## MVC设计案例二：在线班级管理系统

- 视图（V）
- public class StudentView{
- publicvoid printStudentDetails(String studentName,String studentRollNo){
- System.out.println("Student: ");
- System.out.println("Name: "+ studentName);
- System.out.println("Roll No: "+ studentRollNo);
- }
- }

<!-- slide: 36 -->

## MVC设计案例二：在线班级管理系统

- 控制器（C）
- public class StudentController{
- private Student model;
- private StudentView view;
- public StudentController(Student model,StudentView view){
- this.model= model;
- this.view= view;
- }
- public void setStudentName(String name){
- model.setName(name);
- }
- public String getStudentName(){
- return model.getName();
- }
- public void setStudentRollNo(String rollNo){
- model.setRollNo(rollNo);
- }

<!-- slide: 37 -->

## MVC设计案例二：在线班级管理系统

- public String getStudentRollNo(){
- return model.getRollNo();
- }
- public void updateView(){
- view.printStudentDetails(model.getName(),   	model.getRollNo());
- }
- }

<!-- slide: 38 -->

## 金融业量化系统架构



上层应用平台：量化投资平台。
- 量化投资管理系统：量化投资程序化交易系统、量化投资决策系统、量化投资策略系统、量化投资分析系统。

底层国内金融系统的数据平台向上提供支持：
- 数据：股票板块、财务报表数据；股票数据（A股、B股）；基金数据（上海、深圳）；指数数据（上海、深圳）；国内债券市场数据；商品期货市场数据。
- 支持模块：文件支持模块、目录支持模块、算法支持模块、参数支持模块。



<!-- slide: 39 -->

- 股票市场
- 上海市场
- 深圳市场
- 中小板
- 创业板
- 科创板
- 期货市场
- 中金所
- 大商所
- 郑商所
- 上海金属
- 上海能源
- 各类报表
- 各类板块
- 各类数据库文件
- 各种粒度的数据
- 各种不同的参数

<!-- slide: 40 -->

文件支持模块、目录支持模块、算法支持模块、参数支持模块。
股票板块、财务报表数据；股票数据（A股、B股）；基金数据（上海、深圳）；指数数据（上海、深圳）；国内债券市场数据；商品期货市场数据。

<!-- slide: 41 -->

## 各类不同应用：量化系统

量化投资管理系统包括量化投资程序化交易系统、量化投资决策系统、量化投资策略系统、量化投资分析系统。

<!-- slide: 42 -->

## MVC设计案例三



模型(Model)－模型持有所有的数据、状态和程序逻辑，是应用程序的核心。
视图(View)－代表用户交互界面，用来显示数据。
控制器(Controller)－负责转发请求，对请求进行处理。


- MVC都可以是复杂的结构，复杂的模型、复杂的控制器、复杂的视图

<!-- slide: 43 -->

## SSH框架

- SSH（struts+spring+hibernate）是目前较流行的一种Web应用程序开源集成框架，用于构建灵活、易于扩展的多层Web应用。集成SSH框架的系统从职责上分为四层：表示层、业务逻辑层、数据持久层和域模块层(实体层)。
- 表示层：通过JSP页面实现交互界面，负责传送请求(Request)和接收响应(Response)，然后Struts根据配置文件(struts-config.xml)将ActionServlet接收到的Request委派给相应的Action处理。
- 业务层：管理服务组件的Spring IoC容器负责向Action提供业务模型(Model)组件和该组件的协作对象数据处理(DAO)组件完成业务逻辑，并提供事务处理、缓冲池等容器组件以提升系统性能和保证数据的完整性。
- 持久层：依赖于Hibernate的对象化映射和数据库交互，处理DAO组件请求的数据，并返回处理结果。


SSH架构分层：
- UI Layer：Struts - MVC；Struts Action, ActionForm, JSP, struts-config.xml, etc。
- Business Layer：Spring；Transactions；Hibernate Session Management；Business Service Classes。
- Persistence Layer：Hibernate；DataSource/Connection Pool；Query Language Support and other Hibernate services。

UI Layer↔Business Layer：ServiceLocator；Business Layer↔Persistence Layer：DAO Classes。底部 Domain Model Business Objects 横跨三层。



<!-- slide: 44 -->

## Struts介绍

- Struts 是Apache 项目，Struts的前身是Craig R.McClanahan编写的JSP Model2 架构。Struts 在英文中是"支架、支撑"的意思，这表明了 Struts 在Web 应用开发中的巨大作用，采用 Struts 可以更好地遵循 MVC 模式。此外， Struts 提供了一套完备的规范，以及基础类库，可以充分利用 JSP/Servlet 的优点，减轻程序员的工作量，具有很强的可扩展性。
- Struts作为MVC模式的典型实现，对Model、 View和Controller都提供了对应的实现组件，其具体的实现如图所示。
Client→ActionServlet：HTTP Request；ActionServlet→Action：Dispatch；ActionServlet读取struts-config.xml；Action→Model：Invoke；ActionServlet→JSP：Forward；Model→JSP：Get；JSP→Client：HTTP Response。
- Struts框架结构图

<!-- slide: 45 -->

## Struts的下载与安装

- Struts 目前的最新版本是1. 2.9 ，下载和安装 Struts 请按如下步骤进行。
- (1)在浏览器的地址栏输入 http://struts.apache.org/download.cgi，下载Struts最新版struts-2.3.15.1-all.zip。
- (2) 将下载到zip文件解压缩，解压缩后有如下文件结构。
  - contrib: 包含了Struts表达式的依赖类库，如JSTL等类库。
  - lib: 包含Struts 的核心类库，Struts 自定义标签库文件以及数据校验的规则文件等。该文件夹下的文件是Struts 的核心部分。
  - webapps: 该文件夹下包含了几个WAR文件，这些WAR文件都是一个Web应用，包含了Struts的说明文档及范例(struts-documentation文件夹下包含了Struts的API文档，用户指南等文档，而struts-examples夹下则包含了Struts 的各种简单范例)等。将这些文件解压缩。
  - 其他license和readme等文档。
- (3)如果需要Web应用增加Struts的支持，则应该将lib文件夹下的jar文件全部复制到Web应用的WEB-INF/llib路径下。

<!-- slide: 46 -->

## Struts的下载与安装

- (4) 如果需要使用Struts的标签库，应该将lib路径下的TLD文件复制到Web应用的WEB-INF路径下，并在Web应用的web.xml文件中配置对应的标签库。
- (5) 如果需要使用Struts 的数据校验，应将lib 路径下的validator-rules.xml文件复制到WEB-INF路径下。
- (6) 如果需要使用Struts表达式，则应将contrib\struts-el\lib 路径下的jar文件复制到WEB-INF路径下，将对应的TLD文件也复制到WEB-INF路径下，并在web.xml文件中配置对应的标签库。

<!-- slide: 47 -->

## Struts的配置

- Struts框架的应用使开发更加规范、统一。所有的控制器都由两部分组成一一核心控制器与业务逻辑控制器。核心控制器负责拦截用户请求，而业务逻辑控制器则负责处理用户请求。为了让核心控制器能拦截到所有的用户请求，应使用模式匹配的Struts 的核心控制器Servlet的URL。配置Struts 的核心控制器，需要在web.xml文件中增加如下代码:
- <!-- 将Struts的核心控制器配置成标准的Servlet-->
- <servlet>
- <servlet-name>actionSevlet</servlet-name>
- <servlet-class>org.apache.struts.action.ActionServlet</servlet-class>
- </servlet>
- <!一 采用模式匹配来配置核心控制器的URL-→
- <servlet-mapping>
- <servlet-name>actionSevlet</servlet-name>
- <url-pattern>*.do</url-pattern>
- </servlet-mapping>

<!-- slide: 48 -->

## Struts的配置

- 核心控制器ActionServlet由系统提供，负责拦截用户请求。业务控制器用于处理用户请求，Struts 要求业务控制器继承Action，下面是业务控制器LoginAction的源代码:
- public class LoginAction extends Action {
- public ActionForward execute(ActionMapping mapping, ActionForm form,
- HttpServletRequest request, HttpServletResponse response)
- throws Exception {
- String username = request.getParameter("username");
- String pass = request.getParameter("pass");// 出错提示
- String errMsg = "";
- /*校验用户名和密码的代码*/********
- catch (Exception e) {
- request.setAttribute("exception", "业务异常");
- return mapping.findForward("error");
- }
- if (errMsg != null && !errMsg.equals("")) {// 如果出错提示不为空，跳转到input
- request.setAttribute("err", errMsg);
- return mapping.findForward("input");
- } else {
- // 否则跳转到welcome
- return mapping.findForward("welcome");
- }
- }
- }
- }

<!-- slide: 49 -->

## Struts的配置

- 使用时必须将该Action配置在Struts 中，让ActionServlet 了解将客户端请求转发给该Action处理。而这一切都是通过struts-config.xml文件完成的。
- 下面是struts-config.xml文件的源代码:
- <?xml version="1.0" encoding="gb2312"?>
- <!-- Strust配置文件的文件头，包含DTD等信息-->
- <!DOCTYPE struts-config PUBLIC
- '-//Apache Software Foundation//DTD Struts Configuration 1. 2//EN"
- ''http://struts.apache.org/dtds/struts-config_l_2.dtd''>
- <!-- Struts配置文件的根元素-->
- <struts-config>
- <actlon-mappings>
- <!-- 配置Struts的Action. Action是业务控制器-->
- <action path="/login" type="lee.Logi nAction" >
- <' 配置该Action的转-->
- <forward name="welcome" path="/WEB-INF/jsp/welcome.jsp"/>
- <!-- 配置该Action的转-->
- <forward name="error" path="/WEB-INF/jsp/error.jsp"/>
- <!--配置该Action的转发-->
- <forward name="input" path="/login.jsp"/>
- <faction>
- <faction-mappings>
- </struts-config>

<!-- slide: 50 -->

## Spring介绍

- Spring是一个开源框架，Spring是于2003年兴起的一个轻量级的Java 开发框架，由Rod Johnson 在其著作Expert One-On-One J2EE Development and Design中阐述的部分理念和原型衍生而来。它是为了解决企业应用开发的复杂性而创建的。框架的主要优势之一就是其分层架构，分层架构允许使用者选择使用哪一个组件，同时为 J2EE 应用程序开发提供集成的框架。
Spring — Java Application Framework

<!-- slide: 51 -->

## Spring特点

- Spring作为开源的中间件，独立于各种应用服务器，甚至无须应用服务器的支持，也能提供应用服务器的功能，如声明式事务等。Spring 致力于J2EE应用的各层的解决方案，而不是仅仅专注于某一层的方案。可以说Spring是企业应用开发的"一站式"选择，并贯穿表现层、业务层及持久层。然而，Spring并不想取代那些已有的框架，而与它们无缝地整合。
- 总结起来，Spring有如下优点:
- 低侵入式设计，代码污染极低。
- 独立于各种应用服务器，可以真正实现WriteOnce, Run Anywhere的承诺。
- Spring的DI机制降低了业务对象替换的复杂性。
- Spring并不完全依赖于Spring，开发者可自由选用Spring框架的部分或全部。

<!-- slide: 52 -->

## Spring的下载与安装

- (1)登录 http://www.springframework.org 站点，下载 Spring 的最新稳定版。
  - dist: 该文件夹下放Spring 的jar包，通常只需要spring.jar文件即可。该文件夹下还有一些类似spring-Xxx.jar的压缩包，这些压缩包是spring.jar压缩包的子模块压缩包。除非确定整个J2EE应用只需使用Spring的某一方面时，才考虑使用这种分模块压缩包。通常建议使用spring.jar。
  - docs: 该文件夹下包含Spring的相关文档、开发指南及API参考文档。
  - lib: 该文件夹下包含Spring编译和运行所依赖的第三方类库，该路径下的类库并不是Spring必需的，但如果需要使用第三方类库的支持，这里的类库就是必需的。
  - samples: 该文件夹下包含Spring 的几个简单示例，可作为Spring入门学习的案例。
  - src: 该文件夹下包含Spring的全部源文件，如果在开发过程中有地方无法把握，可以参考该源文件，了解底层的实现。
  - test: 该文件夹下包含Spring的测试示例。
  - tiger: 该路径下存放关于JOKI.5的相关内容。
  - 解压缩后的文件夹下，还包含一些关于Spring的license和项目相关文件。

<!-- slide: 53 -->

## Spring的下载与安装

- (2) 将spring.jar复制到项目的CLASSPATH路径下，对于Web应用，将spring.jar文件复制到WEB-INF/1ib路径下，该应用即可以利用Spring框架了。
- (3)通常Spring的框架还依赖于其他的一些jar文件，因此还须将lib下对应的包复制到WEB-INF/lib路径下，具体要复制哪些jar文件，取决于应用所需要使用的项目。通常需要复制cglib， dom4j , jakarta-commons , log4j等文件夹下的jar文件。
- (4) 为了编译Java文件，可以找到Spring的基础类，将spring.jar文件的路径添加到环境变量CLASSPATH中。当然，也可使用ANT工具，但无须添加环境变量。

<!-- slide: 54 -->

## Hibernate

- Hibernate是目前最流行的开放源代码的持久层框架，专注于数据库操作。使用Hibernate框架能够使开发人员从繁琐的SQL语句和复杂的JDBC中解脱出来。它对JDBC进行了非常轻量级的对象封装，使得Java程序员可以随心所欲的使用对象编程思维来操纵数据库。 Hibernate可以应用在任何使用JDBC的场合，既可以在Java的客户端程序使用，也可以在Servlet/JSP的Web应用中使用。
- Hibernate是目前最流行的开源对象关系映射(ORM)框架。Hibernate采用低侵入式的设计，完全采用普通的Java对象(POJO)，而不必继承Hibernate 的某个超类或实现Hibernate的某个接口。因为Hibernate是面向对象的程序设计语言和关系数据库之间的桥梁，所以Hibernate允许程序开发者采用面向对象的方式来操作关系数据库。
- ORM的全称是Object/Relation Mapping，对象/关系映射。ORM也可理解是一种规范，具体的 ORM 框架可作为应用程序和数据库的桥梁。基于ORM框架完成映射后，既可利用面向对象程序设计语言的简单易用性，又可利用关系数据库的技术优势。目前流行的ORM框架有产品有：Hibernate、iBATIS、EntityEJB等。

<!-- slide: 55 -->

## Hibernate

- Hibernate的核心接口一共有5个，分别为:Session、SessionFactory、Transaction、Query和Configuration。这5个核心接口在任何开发中都会用到。通过这些接口，不仅可以对持久化对象进行存取，还能够进行事务控制。
- 1)Session接口:Session接口负责执行被持久化对象的CRUD操作(CRUD的任务是完成与数据库的交流，包含了很多常见的SQL语句。)。但需要注意的是Session对象是非线程安全的。同时，Hibernate的session不同于JSP应用中的HttpSession。这里当使用session这个术语时，其实指的是Hibernate中的session，而以后会将HttpSession对象称为用户session。
- 2）SessionFactory接口:SessionFactory接口负责初始化Hibernate。它充当数据存储源的代理，并负责创建Session对象。这里用到了工厂模式。需要注意的是SessionFactory并不是轻量级的，因为一般情况下，一个项目通常只需要一个SessionFactory就够，当需要操作多个数据库时，可以为每个数据库指定一个SessionFactory。
- 3）Configuration接口:Configuration接口负责配置并启动Hibernate，创建SessionFactory对象。在Hibernate的启动的过程中，Configuration类的实例首先定位映射文档位置、读取配置，然后创建SessionFactory对象。
- 4）Transaction接口:Transaction接口负责事务相关的操作。它是可选的，开发人员也可以设计编写自己的底层事务处理代码。
- 5）Query和Criteria接口:Query和Criteria接口负责执行各种数据库查询。它可以使用HQL语言或SQL语句两种表达方式。

<!-- slide: 56 -->

## Hibernate框架图

- Hibernate作为面向对象编程的对象和传统数据库打交道的中介，需要完成对象到数据库表中数据的相互转换，Hibernate框架图如下所示：


Hibernate结构示意，由上至下：
- Application（TransientObject、Collection）
- Persistent Object
- SessionFactory、Session、Transaction；SessionFactory之下为TransactionFactory、ConnectionProvider
- JNDI、JDBC、JTA
- Database。



<!-- slide: 57 -->

## Hibernate的下载与安装

- Hibernate 目前的最新版本是 3. 1. 2，安装和使用Hibernate请按如下步骤进行:
- 首先登录http://www.hibernate.org网站，下载Hibernate的二进制包 (windows平台下载zip包，Linux平台下载tar包)。
- 解压缩下载的压缩包，在 hibernate-3.1 路径下有个 hibernate3.jar 的压缩文件，该文件是 Hibernate 的核心类库文件。该路径下还有lib路径，该路径包含Hibernate编译和运行的第三方类库。关于这些类库的使用请参看该路径下的readme.txt文件。
- 将必需的 Hibernate 类库添加到 CLASSPATH 里，或者使用 ANT 工具。
- 总之，编译和运行时可以找到这些类即可。在 Web 应用中，则应该将这些类库复制到
- WEB-INF/lib下。

<!-- slide: 58 -->

## 基于SSH的应用开发案例

- 本节所讲的案例就是一所高等院校的一个信息管理系统的简化模型。首先，一个学校成立之初，随着学校的发展，可能会新增加二级学院，另外一方面也可能由于某些原因，学校需要撤掉某些学院，或者需要修改学院的信息（比如学院名字），有时候还可能要查询学校总共有哪些学院。系统的ER图如下：


| 表 | 主键（PK） | 其他字段 |
|---|---|---|
| Student（学生表） | id | studentId, name, sex, birthdate, classId, contact |
| Jclass（班级表） | id | className, academyId |
| Academy（学院表） | id | academyName, schoolId |

关系：
- Student 属于 Jclass（多对一），Student.classId → Jclass.id。
- Jclass 属于 Academy（多对一），Jclass.academyId → Academy.id。


- 系统的ER图

<!-- slide: 59 -->

## 基于SSH的应用开发案例

- 如图，其中register.jsp页面是用做前端显示的。用户可通过此页面，填写学生的基本信息，如姓名、性别、出生年月日等，register.jsp充当的是视图（View）功能。而Student及StudentDao是负责与实际数据库软件打交道的程序，在学生填好register.jsp的信息之后，需要通过StudentDao的数据库操作，把信息更新到数据库中去，其充当的是模型(Model)的功能。而这一切都是在Spring的控制下，进行控制和跳转的，SpringDao和RegisterAction充当的是控制器(Controller)的角色，在整个系统中处于核心的控制功能，从页面的跳转都数据库的更新查询等操作，这一切都是在控制器的控制下进行操作的。


- View：JSP（register.jsp）。
- Model：Hibernate（Student.java、StudentDao.java）。
- Control：Spring（SpringDao、RegisterAction.java）。
- Database：table（Student）。

箭头关系：JSP → Hibernate；Hibernate ↔ Spring；Hibernate → table。



<!-- slide: 60 -->



Web 2.0概念图：
- 数据/内容：Hard to Recreate Data，Enrichment & Annotation，Copyrighted & IP Content，Unique Formulas，Software That Gets Better The More People Use it。
- 界面与服务：Face（HTML, Ajax, Flash, etc.）；OpenSim；Services/API（RSS, REST, SOAP, JSON, etc.）；user control、small pieces、permalinks。
- 用户及交互：people、World-Wide Web；各层与人通过 HTTP/TCP stream 进行 two-way interaction（双向交互）；数据通过 HTTP 连接服务及 mash-up。
- 特征关键词：trust、tagging、beta、unintended uses、user contributions、effortless scalability、radical decentralization、customer self-service、mass service of micromarkets、software as a service、right to remix、participation。
- 应用/技术示例：blogs、wikis、VOIP、podcasting、filtering、sharing、social search、collaboration、social bookmarking、RIAs、Ajax、SSE、RoR、BitTorrent、KatrinaList、Wikipedia、Skype。


- Thank you!
