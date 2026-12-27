---
source_id: mobile-application-development-008
course_id: mobile_application_development
title: Exp_1_1_2026
original_file: "学科资料/移动应用开发/andriod四次实验内容/1/Exp_1_1_2026.pdf"
document_role: note
year: 2026
locator_type: page
---

# Exp_1_1_2026

<!-- page: 1 -->

移动应⽤开发(Android)

实验1-1

zhjing@scut.edu.cn
教案及提交作业：lms.scutnc.cn





<!-- page: 2 -->

⽬标

• 1. 创建 Android 开发环境

• 2. 了解并熟悉启动 Activity

• 3. 了解基本的 UI 元素使⽤



<!-- page: 3 -->

任务

• 1.  创建 Android 开发环境

• 运⾏第1个 HelloWorld App (不⽤写⼊实验报告)

• 在模拟器或者真机上运⾏，确定开发环境安装正常

• 2.  三选一实验：

• 实现案例 GeoQuiz App，增加⾳乐播放功能，运⾏

• 实现本教案中的 “WriteNumberGame” ，运⾏

• 运⾏ Android 某官⽅案例，并分析其结构



<!-- page: 4 -->

1. Android 开发环境





<!-- page: 5 -->

Android 开发环境

developer.android.com

• 1.  JDK,  Android SDK

• java —version

• 2. IDE:  Android Studio

• developer.android.google.cn

• 3. 创建并运⾏ HelloWorld App



<!-- page: 6 -->

Project WriteNumberGame





<!-- page: 7 -->

Project WriteNumberGame

•
步骤 1: 使⽤ Empty Activity 模板创

建 WriteNumberGame 项⽬

•
步骤 2：设计启动界⾯

•
5秒后，跳转到主界⾯

来⾃<<Android项⽬开发实战⼊⻔>>



![image](../_visuals/fd9ddf04d7e23df88ad2e7ef1dc8cc2d6071c8bb3791d92347b6451be858283f.jpg)

《欢乐写数字》启动画面视觉素材：粉底，彩色标题「欢乐写数字」，图中数字1、2、3、7、8、9，云朵、雨滴及底部小装饰。



![image](../_visuals/0c19c300afd967bc53afdbab99375dbfeee5cae7ede8e500958f78b63a6ddfab.png)

《欢乐写数字》主菜单效果：橙色背景；黄色主题面板，标题「欢乐写数字」，数字2、3、4和彩笔图案；下方居中播放（开始）按钮，左下静音按钮、右下音乐图标按钮。



<!-- page: 8 -->

步骤 2: Launch to the Start Activity

• 1. 导⼊必需资源(resources).

• 2. 修改 layout.

• 3. 使 activity 全屏.





<!-- page: 9 -->

1. 导⼊资源(resources)

• 如果有较多图⽚，则创建新⽬录：
(resource directory)

• copy+paste



Android Studio 项目树 `app` → `res`；右键 New → Android resource directory（选中）。菜单中的其他选项：Kotlin File/Class、Android resource file、Sample Data directory；上层另有 Link C++ Project with Gradle、Cut。编辑器显示 MainActivity / onCreate()。

<!-- page: 10 -->

1. 导⼊资源(resources)

• drawable ⽬录⾥的⽂件：

• xml

• png

• jpg…

play_btn.xml，⽂件中的btn_play*.png 在⽬录res/mipmap下

<?xml version="1.0" encoding="utf-8"?>
<selector xmlns:android="http://schemas.android.com/apk/res/android">
    <item android:drawable="@mipmap/btn_play1" android:state_focused="false" android:state_pressed="false" />
    <item android:drawable="@mipmap/btn_play2" android:state_focused="false" android:state_pressed="true" />
    <item android:drawable="@mipmap/btn_play2" android:state_focused="false" android:state_pressed="true" />
</selector>





资源树：
```text
res/
  drawable/
    about_btn.xml
    ic_launcher_background.xml
    ic_launcher_foreground.xml
    ic_search_black_24dp.xml
    play_btn.xml
```



<!-- page: 11 -->

2. 修改 layout

• activity_main.xml

• background etc.

• 在模拟器上运⾏项⽬

• LinearLayout





布局 XML 截图（第一行命名空间右边缘截断）：
```xml
<?xml version="1.0" encoding="utf-8"?>
<android.support.constraint.ConstraintLayout xmlns:android="h[右端截断]"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@mipmap/start_bg"
    tools:context="com.example.jan.gamenumber.MainActivity">

    <TextView
        android:layout_width="wrap_content"
        android:layout_height="wrap_content"
        android:text="Hello World!"
        app:layout_constraintBottom_toBottomOf="parent"
        app:layout_constraintLeft_toLeftOf="parent"
        app:layout_constraintRight_toRightOf="parent"
        app:layout_constraintTop_toTopOf="parent" />
</android.support.constraint.ConstraintLayout>
```



<!-- page: 12 -->

3. 检查 Manifest ⽂件





AndroidManifest.xml 可见片段：
```xml
<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android"
    package="com.example.jan.gamenumber">
    <application
        android:allowBackup="true"
        android:icon="@mipmap/ic_launcher"
        android:label="GameNumber"
        android:roundIcon="@mipmap/ic_launcher_round"
        android:supportsRtl="true"
        android:theme="@style/AppTheme">
        <activity
            android:name=".MainActivity"
            android:theme="@android:style/Theme.NoTitleBar.Fullscreen">
            <intent-filter>
                <action android:name="android.intent.action.MAIN" />
                <category android:name="android.intent.category.LAUNCHER" />
            </intent-filter>
        </activity>
```
（图片底部截断。）



<!-- page: 13 -->

步骤 4. The Main Game Activity

• 4. 从启动 Activity 跳转到 主 Activity.

• 5. 设计对应的 layout.





<!-- page: 14 -->

4. 从启动 Activity 跳转到 主 Activity

• 刚才是启动界⾯，再创建新的空 Activity 作

为游戏的主界⾯，提供游戏功能.

• 启动界⾯ 5秒后跳转，转变为游戏主界⾯

• 确保模拟器上运⾏⽆误



<!-- page: 15 -->





```java
public class MainActivity extends Activity {
    @Override
    protected void onCreate(Bundle savedInstanceState) {
        super.onCreate(savedInstanceState);
        setContentView(R.layout.activity_main);
        Timer timer = new Timer();
        TimerTask timerTask = new TimerTask() {
            @Override
            public void run() {
                startActivity(new Intent(MainActivity.this, Main2Activity.class));
                finish();
            }
        };
        timer.schedule(timerTask, 5000);
    }
```
截图中的 packageContext: 和 delay: 是 IDE 参数名称提示，并非 Java 源码。



在 Android Studio 的 `app/java/com.example.jan.gamenumber` 包上右键 → New → Activity → Empty Activity（高亮）。可见 Activity 模板还包括 Gallery、Android TV Activity、Android Things Empty Activity、Android Things Peripheral Activity、Basic Activity、Blank Wear Activity、Bottom Navigation Activity、Fullscreen Activity、Login Activity、Master/Detail Flow、Navigation Drawer Activity、Scrolling Activity、Settings Activity、Tabbed Activity。New 菜单还包括 Java Class、Kotlin File/Class、Android resource file/directory、Sample Data directory、File、Scratch File、Package、C++ Class、C/C++ Source File、C/C++ Header File、Image Asset、Vector Asset、Singleton、Edit File Templates、AIDL、Android Auto。

<!-- page: 16 -->





## TimerTask
```java
public abstract class TimerTask extends Object implements Runnable
```
继承：java.lang.Object → java.util.TimerTask。
A task that can be scheduled for one-time or repeated execution by a Timer.





## Summary
Protected constructors:
- `TimerTask()` — Creates a new timer task.

Public methods:
- `boolean cancel()` — Cancels this timer task.
- `abstract void run()` — The action to be performed by this timer task.



<!-- page: 17 -->

5. 设计对应的 layout

• 图⽚放⼊ drawable or mipmap.

• R.drawable.pic1; R.mipmap.pic2

• 创建新的 raw 资源⽬录，⽤于保存⾳乐⽂件

• 创建⽤于游戏主界⾯ MainActivity2 类对应的 layout

• button-1: (onPlay) 跳转到 Digit-Selection 界⾯.

• button-2: (onAbout) 跳转到 About 界⾯.

• button-3: (onMusic) ⽤于 Play or Stop ⾳乐.



<!-- page: 18 -->

<?xml version="1.0" encoding="utf-8"?>
<RelativeLayout xmlns:android="http://schemas.android.com/apk/res/android"
    xmlns:app="http://schemas.android.com/apk/res-auto"
    xmlns:tools="http://schemas.android.com/tools"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:background="@mipmap/main_bg"
    tools:context="com.example.jan.gamenumber.Main2Activity">

    <Button
        android:layout_width="90dp"
        android:layout_height="90dp"
        android:layout_above="@+id/btn_music"
        android:layout_centerHorizontal="true"
        android:background="@drawable/play_btn"
        android:onClick="onPlay"/>
    <Button
        android:layout_width="90dp"
        android:layout_height="90dp"
        android:id="@+id/btn_music"
        android:layout_alignParentBottom="true"
        android:layout_margin="10dp"
        android:background="@mipmap/btn_music1"
        android:onClick="onMusic" />
    <Button
        android:layout_width="60dp"
        android:layout_height="60dp"
        android:id="@+id/btn_music2"
        android:layout_alignParentBottom="true"
        android:layout_alignParentRight="true"
        android:layout_margin="10dp"
        android:background="@mipmap/btn_music1"
        android:onClick="onAbout" />
</RelativeLayout>



![image](../_visuals/4ea434a674f438ab0ecfd6cea7e2d9f82b490813a846e6c25249035d2245ed2e.png)

主菜单布局设计预览：与橙色《欢乐写数字》界面一致，顶部黄色标题面板、开始按钮、下方音乐图标；画面额外叠加绿色对角约束/辅助线和中心标记，展示编辑界面的布局关系。



<!-- page: 19 -->

步骤 5. 要启动的其它 Activities

• 7. 创建 Digit-Selection Activity 和 About Activity.

• 8. 设计 Digit-Selection Activity 对应的界⾯.

• 9. 设计 About Activity 对应的界⾯.

• 10. 从游戏主界⾯ Activity 跳转到这2个 Activity.

• 11. 在项⽬⾥播放⾳乐.





<!-- page: 20 -->

7. 创建 Digit-Selection 和 About Activity

• ⽤ Empty Activity 模板创建 SelectActivity

• ⽤ Empty Activity 模板创建  AboutActivity



项目 Java 类结构：`app/java/com.example.jan.gamenumber/` 包含 `AboutActivity`、`Main2Activity`、`MainActivity`、`SelectActivity`。

<!-- page: 21 -->

8/9. 设计对应的界⾯

• 将图⽚放⼊ drawable 或 mipmap ⽬录

• 将⾳乐⽂件 (mp3) 放⼊ raw 资源⽬录写
layout:

• activity_about.xml

• activity_select.xml

• 加⼊各种需要的控件



布局文件 `res/layout/`：`activity_about.xml`、`activity_main.xml`、`activity_main2.xml`、`activity_select.xml`。

<!-- page: 22 -->

10. 从主界⾯跳转到2个界⾯

• SelectActivity: onPlay()

• AboutActivity: onAbout()

public class Main2Activity extends AppCompatActivity {

… …
public void onAbout(View view) {
    startActivity(new Intent(Main2Activity.this,AboutActivity.class));

}

public void onPlay(View view) {
    startActivity(new Intent(Main2Activity.this,SelectActivity.class));

}
… …
}



<!-- page: 23 -->

11. 在项⽬⾥播放⾳乐

• 功能描述：

• 1. ⽤户点击按钮时，播放或者停⽌⾳乐

• onMusic

• 2. 当⽤户启动项⽬，⾃动播放⾳乐。



<!-- page: 24 -->

public class Main2Activity extends AppCompatActivity {

… …
  static boolean isPlay=true;  //Music playing status
  MediaPlayer mediaPlayer;  //Music player object
  Button music_btn;  //Music playing button

@Override
protected void onCreate(Bundle savedInstanceState) {
    super.onCreate(savedInstanceState);
    setContentView(R.layout.activity_main2);
    music_btn=(Button)findViewById(R.id.btn_music);
    PlayMusic();

}

public void onMusic(View view) {
    if(isPlay){
        if(mediaPlayer!=null){
            mediaPlayer.stop();
            music_btn.setBackgroundResource(R.mipmap.btn_music2);
            isPlay=false;
        }
    }else {
        PlayMusic();
        music_btn.setBackgroundResource(R.mipmap.btn_music1);
        isPlay=true;
    }

}
… …
}



<!-- page: 25 -->

11. 在项⽬⾥播放⾳乐

• 3. 当其它 Activity 启动，⾃动停⽌播放

• 4. 当主界⾯出现，重新播放⾳乐





```java
private void PlayMusic() { // 播放背景音乐方法
    // 创建音乐播放器对象并加载播放音乐文件
    mediaPlayer = MediaPlayer.create(this, R.raw.start_music);
    mediaPlayer.setLooping(true); // 设置音乐循环播放
    mediaPlayer.start(); // 启动播放音乐
}
```



<!-- page: 26 -->

public class Main2Activity extends AppCompatActivity {

… …
@Override
protected void onStop() {
    super.onStop();
    if(mediaPlayer!=null){
        mediaPlayer.stop();
    }

}

@Override
protected void onDestroy() {
    super.onDestroy();
    if(mediaPlayer!=null){
        mediaPlayer.stop();
        mediaPlayer.release();
        mediaPlayer=null;
    }

}

@Override
protected void onRestart() {
    super.onRestart();
    if(isPlay==true){
        PlayMusic();
    }

Activity LifeCycle

}
… …
}



<!-- page: 27 -->





## MediaPlayer
added in API level 1
```java
public class MediaPlayer extends Object implements VolumeAutomation
```
继承：java.lang.Object → android.media.MediaPlayer。
Summary: Nested Classes | Constants | Fields | Ctors | Methods | Protected Methods | Inherited Methods.
MediaPlayer class can be used to control playback of audio/video files and streams. An example on how to use the methods in this class can be found in VideoView.



<!-- page: 28 -->

通过本实验，学习

• 1. 界⾯跳转功能

• 2. 定时功能

• 3. ⾳乐播放功能

• 4. 界⾯之间的数据传递


