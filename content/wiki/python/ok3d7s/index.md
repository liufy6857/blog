---
title: "03-4-匿名函数和递归"
date: 2020-03-12T13:21:28+00:00
lastmod: 2020-03-12T13:21:28+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "ok3d7s"
yuque_url: "https://www.yuque.com/duduniao/python/ok3d7s"
weight: 5
---
## 1. 三元运算符

三元运算符就是将简单的 if .. else 语句简写而已, 对于一些逻辑非常简单的判断时可以使用的, 如比大小, 布尔值判断, 奇偶性判断等.

```python
a, b = [1, 10]

if a > b:
    print(a)
else:
    print(b)

print(a) if a > b else print(b)
```

---

## 2. 列表表达式

在一些需要按照简单规则生成列表的场景中, 列表表达式可以简化操作. 但是在实际项目中, 对于超过两层 for 循环或者超过两个 if 判断的列表生成规则, 不建议使用列表表达式, 而是使用 append() 来实现, 目的是提高代码可读性.

```python
# 生成100以内奇数且能被7整除的数平凡组成的列表
lst1 = [x**2 for x in range(1, 100, 2) if x % 7 == 0]
print(lst1)

# 将所有包含两个 'e' 或 'l' 的名字组成新的列表
names = [['Tom', 'Billy', 'Jefferson', 'Andrew', 'Wesley', 'Steven', 'Joe'],
         ['Alice', 'Jill', 'Ana', 'Wendy', 'Jenifer', 'Sherry', 'Eva']]
new_names = [x for sub_names in names for x in sub_names if (x.count('e') + x.count('l')) == 2]
print(new_names)
```

---

## 3. 匿名函数

所谓匿名函数是指没有指定函数名的函数, 并不是没有函数名. 也成为 lambda 表达式.lambda 表达式格式如下:

```python
lambda args: coding  # 多个参数用","分割, coding中直接是包含返回值的代码块,匿名函数不需要return语句
```

匿名函数的使用场景: 对于一些非常简单的功能函数, 如 三元表达式,根据通项公式求和等场景

```python
func = lambda x: x**2
print(func.__name__)  # 并不是没有函数名，而是函数名属性为 <lambda>

func01 = lambda n: n*(n+1)//2 if type(n) == int else 'TypeError'
print(func01(100))
print(func01("100"))
```

---

## 4. 递归

递归是函数自身包含了对自身的调用，在使用递归时，必须要加限制条件，否则会形成死循环，并且在递归深度到达1000次左右出现报错。

递归时，函数会开辟新的内存空间调用自己，新的内存空间再开辟新的内存空间调用自己，如此反复。

递归和循环的功能有一些类似之处，但是递归相对于循环而言，根据消耗内存，执行效率也更加缓慢。在实际编程场景中，如果可以使用循环解决问题，那么不建议使用递归。

### 4.1. 兔子数列问题

```python
# Author: 轻课-何应生
# 递归练习 -- 兔子数列
"""
    F(1)=1，F(2)=1, F(n)=F(n-1)+F(n-2) (n>=3，n∈N*)
    通项公式： F(n)=(1/√5)*{[(1+√5)/2]^n - [(1-√5)/2]^n}
    兔子数列通项公式是使用无理数表示自然数的一个典型案例
"""
import time


def func01(n):  # 使用递推公式的思路
    if n <= 2:
        return 1
    else:
        return func01(n-1) + func01(n-2)


def func02(n):
    x, y = 1, 1
    for i in range(1, n+1):
        if i > 2:
            y, x = x+y, y
    return y


start = time.time()
print("递归方法: res=%s, realtime=%s" % (func01(40), time.time()-start))
start = time.time()
print("for循环方法: res=%s, realtime=%s" % (func02(40), time.time()-start))
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe homework-02.py

```
递归方法: res=102334155, realtime=21.696515560150146
for循环方法: res=102334155, realtime=0.0
# 从实验来看，循环的方式比递归的效率高很多，随着递归的层级越多，差异越大
```

### 4.2. 列表遍历问题

```python
def func(arg):
    for i in arg:
        if type(i) is list:
            func(i)
        else:
            print(i)


lst = ['a1', 'a2', ['a11', 'a22', ['b11', 'b22', ['ccc', 'ddd']]]]
func(lst)
```

### 4.3. 文件遍历问题

```python
# Author: 轻课-何应生
# 对指定目录下文件实现遍历
import os


def list_file(path):
    if os.path.isdir(path):
        for i in os.listdir(path):
            list_file(os.path.join(path, i))
    else:
        print(path)


list_file(r'E:\App_data\pycharm\learn\day03')
```
