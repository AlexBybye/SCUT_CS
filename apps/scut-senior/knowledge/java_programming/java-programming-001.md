---
source_id: java-programming-001
course_id: java_programming
title: "java往年试题"
original_file: "学科资料/Java/java往年试题.docx"
document_role: past_exam
year: 
locator_type: none
---

# java往年试题



诚信应考，考试作弊将带来严重后果！
# 华南理工大学本科生期末考试
2024-2025-1学期《Java程序设计》A卷

注意事项：
1. 开考前请将密封线内各项信息填写清楚；
2. 所有答案须直接答在答题纸上；
3. 考试形式：闭卷；
4. 本试卷共（六）大题，满分100分，考试时间120分钟。

|题号|一|二|三|四|五|六|总分|
|---|---|---|---|---|---|---|---|
|得分||||||||

## 一、单项选择题：共10题，每题2分，共20分。
1. 在Java中，关于构造方法，下列说法错误的是（ ）
A. 构造方法的名称必须与类名相同
B. 构造方法可以带参数
C. 构造方法不可以重载
D. 构造方法绝对不能有返回值

2. 下列说法正确的是（ ）
A. JAVA程序的main方法必须写在类里面
B. JAVA程序中可以有多个main方法
C. JAVA程序中类名必须与文件名一样
D. JAVA程序的main方法中如果只有一条语句，可以不用{}（大括号）括起来

3. 要导入java/awt/event下面的所有类，叙述正确的是？（ ）
A. 只能是 import java.awt.event.*
B. 只能是 import java.awt.*
C. import java.awt.*和import java.awt.event.*都不可以
D. import java.awt.*和import java.awt.event.*都可以

4. 下列关于Java虚拟机的说法不正确的是（ ）
A. Java虚拟机是软件模拟的计算机
B. Java程序的跨平台特性主要是指字节码文件可以在任何具有Java虚拟机环境的计算机或者电子设备上运行
C. Java虚拟机中的Java解释器（java.exe）负责将字节码文件解释成为特定的机器码并执行
D. Java虚拟机的建立不需要针对不同的软硬件平台做专门的实现

5. 关于static说法不正确的是（ ）
A. 可以直接用类名来访问类中静态方法
B. 不可以用对象名来访问类中的静态方法
C. static方法就是没有this的方法
D. 静态代码块仅在类加载时执行一次

6. 下面哪个选项可以在Father的子类中出现？（ ）
```java
class Father {
    protected int method1(int a, int b) {
        return 0;
    }
}
```
A. int method1(int a, int b) {return 0;}
B. private int method1(int a, int b) {return 0;}
C. private int method1(int a, long b) {return 0;}
D. public short method1(int a, int b) {return 0;}

7. 关于对象成员占用内存的说法哪个正确？（ ）
A. 同一个类的对象共用同一段内存
B. 同一个类的对象使用不同的内存段，但静态成员共享相同的内存空间
C. 对象的成员方法不占用内存
D. 对象的成员变量不占用内存

8. 关于容器下面说法正确的是？（ ）
A. 集合(Set)中至多只有一个空对象
B. 列表(List)和集合(Set)存放的元素都是可重复的
C. 映射(Map)的key和value都不可重复
D. 映射(Map)的key和value都可以重复

9. 下列属于引用数据类型的是（ ）
A. int
B. char
C. boolean
D. String

10. 下列关于线程的说法正确的是（ ）
A. 线程和进程没有区别
B. 一个程序内的多线程，每一个线程都有自己独立的内存空间和系统资源
C. 从逻辑的观点来看，多线程意味着一个程序的多行语句同时执行
D. 线程的实现不需要操作系统的支持

## 二、判断题（正确打√，错误打×）：共5题，每题2分，共10分。
1. 匿名类本质上是非静态内部类。（ ）
2. 对于运行时异常，Java编译器允许程序不对它们做出处理。（ ）




（接程序阅读题第2题末尾）
```java
for (i = 1; i < m - 1; i++) {
    for (j = 1; j < m - 1; j++)
        System.out.printf("%" + length + "d", arr[i][j]);
    System.out.println();
}
}
}
```

3. 请给出下列程序的运行结果
```java
class Cup {
    Cup(int marker) {
        System.out.println("Cup(" + marker + ")");
    }
    void f1(int marker) {
        System.out.println("f1(" + marker + ")");
    }
}
class Shelf {
    static Cup cup1 = new Cup(1);
    Shelf() {
        System.out.println("Shelf()");
        cup2.f1(1);
    }
    void f2(int marker) {
        System.out.println("f2(" + marker + ")");
    }
    static Cup cup2 = new Cup(2);
}
class Cupshelf {
    static Cup cup3 = new Cup(3);
    static Cup cup4 = new Cup(4);
    Cupshelf() {
        System.out.println("Cupshelf()");
        cup4.f1(2);
    }
    void f3(int marker) {
        System.out.println("f3(" + marker + ")");
    }
    static Cup cup5 = new Cup(5);
}
public class Initialization {
    static Shelf shelf = new Shelf();
    static Cupshelf cupshelf = new Cupshelf();
    public static void main(String[] args) {
        System.out.println("Creating new Cupshelf1() in main");
        new Cupshelf();
        System.out.println("Creating new Cupshelf2() in main");
        new Cupshelf();
        shelf.f2(1);
        cupshelf.f3(1);
        new Initialization();
    }
}
```

4. 请给出下列程序的运行结果
```java
public class GroupThree {
    private static int count;
    private String name;
    public class Student {
        private int count;
        private String name;
        public void Output(int count) {
            count++;
            this.count++;
            GroupThree.count++;
            GroupThree.this.count++;
            System.out.println(count + " " + this.count + " " +
                GroupThree.count + " " + GroupThree.this.count++);
        }
    }
    public Student aStu()
    // 原照片底部截断
```




（接判断题）
3. 不同包的子类可以访问父类中的protected方法。（ ）
4. 一个接口不能继承多个接口。（ ）
5. 如果父类没有无参的构造方法，则在子类构造方法的首行一定要调用父类某个有参的构造方法。（ ）

## 三、填空题：共10空，每空2分，共20分。
1. 按照线程体在内存中状态的不同，可以将线程分为创建、就绪、运行、___①___和死亡5个状态。
2. 数据流（Stream）是一组有顺序的、有___②___和___③___的字节集合，是对输入和输出的总称和抽象。
3. Java中double类型变量所占位数为___④___。
4. 网络通信的核心是___⑤___。
5. 多线程共享的资源或数据称为___⑥___，每个线程中访问这些资源或数据的代码段称为___⑦___。
6. 在Java的串行化机制中，被串行化的类需要实现___⑧___接口。
7. ___⑨___方法是一种仅有方法头，没有具体方法体和操作实现的方法。不能被当前类的子类重新定义的方法是___⑩___方法。

## 四、简答题：共2题，每题5分，共10分。
1. 当构造一个类的实例时，Java编译器主要完成的三个步骤是什么？
2. 关于类方法的使用，有哪些限制？请写出三条。

## 五、程序阅读题：共4题，每题5分，共20分。
1. 请给出下列程序的运行结果
```java
public class Prog31 {
    public static void main(String[] args) {
        int[] A = new int[] {1, 2, 3, 4, 5, 6, 7, 8, 9};
        print(A);
        System.out.println();
        int[] B = reverse(A);
        print(B);
    }
    private static int[] reverse(int[] A) {
        for (int i = 0; i < A.length / 2; i++) {
            int temp = A[A.length - i - 1];
            A[A.length - i - 1] = A[i];
            A[i] = temp;
        }
        return A;
    }
    private static void print(int[] A) {
        for (int i = 0; i < A.length; i++)
            System.out.print(A[i] + " ");
    }
}
```

2. 请给出下列程序的运行结果
```java
public class TestOne {
    public static void main(String[] args) {
        int n = 4;
        int m = n + 2;
        int[][] arr = new int[m][m];
        int[][] book = new int[m][m];
        for (int i = 0; i < m; i++)
            if (i == 0 || i == m - 1)
                for (int j = 0; j < m; j++) {
                    book[i][j] = 1;
                    book[j][i] = 1;
                }
        int[][] direction = {{0, 1}, {-1, 0}, {0, -1}, {1, 0}};
        int i = 1, j = 0, dir = 0, value = 0;
        while (value < n * n) {
            if (book[i + direction[dir % 4][0]][j + direction[dir % 4][1]] == 0) {
                i += direction[dir % 4][0];
                j += direction[dir % 4][1];
                arr[i][j] = ++value;
                book[i][j] = 1;
            } else
                dir++;
        }
        Integer maxnumber = Integer.valueOf(arr[n / 2 + 1][n / 2 + 1]);
        int length = maxnumber.toString().length() + 2;
        // 后续见第21图
```


