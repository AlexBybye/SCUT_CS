---
source_id: compiler-principles-040
course_id: compiler_principles
title: "微信图片_2025-06-24_074818"
original_file: "学科资料/编译原理/复习ppt和知识点/微信图片_2025-06-24_074818_420.png"
document_role: note
year: 2025
locator_type: none
---

# 微信图片_2025-06-24_074818



下面是四种参数传递方式的分析：

~~~pascal
program ParameterPassingDemo;
var
  A,B: integer;
procedure P(X,Y,Z);
begin
  Y := Y + 1;
  Z := Z + X;
end P;
begin
  A := 2;
  B := 3;
  P(A + B, A, A);
  writeln('最终A的值为：', A);
end.
~~~

1. 传名（Name Passing）：传递表达式本身，每次使用参数时动态计算值。初始A=2、B=3；调用P(A+B,A,A)，X绑定到表达式A+B，Y和Z绑定到变量A。Y:=Y+1等价于A:=A+1，A=3；Z:=Z+X等价于A:=A+(A+B)，此时A=3、B=3，A=3+6=9。结果A=9。
2. 传地址（Reference Passing）：传递变量地址，形参直接操作实参内存。初始A=2、B=3；调用时X通过值传递（因A+B是临时表达式），X=5；Y/Z通过地址传递指向A。Y:=Y+1通过地址修改A，A=3；Z:=Z+X，X=5（已计算），通过地址修改A，A=3+5=8。结果A=8。
3. 传值（Value Passing）：传递变量值的副本，形参修改不影响实参。初始A=2、B=3；调用时X=5、Y=2、Z=2（均为值的副本）；修改Y和Z的副本，不影响A。结果A=2。
4. 值结果传递（Value-Result Passing）：调用时传值，返回时传结果（覆盖实参）。初始A=2、B=3；调用时X=5、Y=2、Z=2（值传递）；过程执行Y=3、Z=7（修改副本）；返回时Y的结果(3)覆盖A，A=3；Z的结果(7)再次覆盖A，A=7。结果A=7。


