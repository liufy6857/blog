---
title: "03-1-自定义函数"
date: 2021-04-15T03:16:02+00:00
lastmod: 2021-04-15T03:16:02+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "wmtrrs"
yuque_url: "https://www.yuque.com/duduniao/python/wmtrrs"
weight: 2
---
## 1. 函数的定义

函数的作用是将一个功能代码块封装起来，用于其它的代码进行调用，从而简化冗余的代码块，也让代码结构更加清晰。函数中的代码仅仅在函数调用的时候才执行，其它时候不会执行。

自定义函数的格式:

```python
def func_name([arg, ...]):
    """
    Description: xxx
    :param arg: xxx
    :return: xxx
    """
    coding
    return [res]
```

- 函数名

与变量名的命名方式一致，在全局作用域中会读取函数的地址和名称，但是不会执行函数中的代码

- 形参(形式参数)

在定义函数时的参数称为形式参数，简称形参。形参是可选的，形参的分为 位置参数、默认参数和不定长参数

- 注释

在编程规范中，一个函数代表一个功能模块。每个功能模块都需要有自己的注释，注释主要包括三个方面:

- 函数功能的描述
- 各个参数的含义和数据类型要求
- 返回值的含义和数据类型

- 函数代码块

真正实现函数功能的内部代码

- 返回值

函数的返回值是可选的，一般建议采用返回值替代 print()。返回值存在以下四种情况：

- 没有 return 语句，此时返回值为 None
- 只有 return ，此时返回主为 None
- return res，只返回一个值 res
- return res1, res2，返回(res1, res2)的元组

---

## 2. 函数的参数

函数的参数分为量种，一种是在定义函数时使用的形参，另一种是在调用函数时实际传递的参数(实参)

### 2.1. 实参

在函数的调用时传入的参数称为实际参数，简称实参。实参有两种传递方法：位置传参和关键词传参。

```python
def func01(a, b, c):
    return '%s --> %s -->%s' % (a, b, c)


print(func01(1, 2, 3))  # 按照位置传参时，实参与形参的位置时一一对应的
print(func01('x', c='xxx', b='xx'))  # 按关键词传参时，关键词传参必须写在位置传参的参数之后
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day03/03-func.py

```
1 --> 2 -->3
x --> xx -->xxx
```

### 2.2. 形参

在函数中定义的参数为形式参数，简称形参。形参又分为 位置参数、默认参数、不定长参数三种类型.

#### 2.2.1. 位置参数

指定参数的个数，且不使用默认值的形参称之为位置参数。这种函数在接收实参时要求所有形参都接收到了值。

```python
def func01(a, b, c):
    return '%s --> %s -->%s' % (a, b, c)

 
print(func01(1, 2, 3))
print(func01('x', c='xxx', b='xx'))
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day03/03-func.py

```
1 --> 2 -->3
x --> xx -->xxx
```

#### 2.2.2. 默认参数

可以对形参设置默认值，当默认参数未接收到实参的值时，将使用默认值。这种一般用在参数值相对固定的场景种。默认参数放在位置参数之后，否则按位置传递实参时会在位置参数之前赋值给默认参数，是的默认参数不起作用。

```python
def func01(a, b, c=5):
    return '%s --> %s -->%s' % (a, b, c)


print(func01(1, 2, 3))  # 当 c 接收到实参时使用实参
print(func01(10, 11))   # 当 c 未接收到实参时使用默认值
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day03/03-func.py

```
1 --> 2 -->3
10 --> 11 -->5
```

#### 2.2.3. 接收不定长位置传参

用于接收位置参数之外按照位置连续的传递进来的实参，接收进来的参数会被转换成 args 元组中的元素。虽然形参的名称是可以随意取的，但是约定俗成使用 *args 表示，其中 args 是接收到的是形参组成的元组。使用 *args 的场景常见于各类模块和装饰器种

```python
def my_sum(*args):
    """
    :param args: one or more number args,require float or int type
    :return: sum of args
    """
    print('接收到的参数：', args)
    res = 0
    for i in args:
        res += i
    return res


print(my_sum(1, 2, 3, 4, 5, 6))
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day03/03-func.py

```
接收到的参数： (1, 2, 3, 4, 5, 6)
21
```

#### 2.2.4. 接收不定长关键词传参

用于接收不定长的关键词实参，通常使用 **kwargs 作为形参名，kwargs 会将关键词参数保存为字典格式。各种形参的约定俗成的排序是： 位置参数, *args, 默认参数, **kwargs

```python
def student_info(sid, **kwargs):
    """
    :param sid: student id, 11 integer.
    :param kwargs: student arg, score or others.
    :return: None
    """
    print('sid:', sid)
    print('kwargs:', kwargs)
    return


student_info(20190903170, arg=18, addr='ChiZhou')
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day03/03-func.py

```
sid: 20190903170
kwargs: {'arg': 18, 'addr': 'ChiZhou'}
```

---

## 3. 函数的返回值

函数的返回值是使用 return res 格式实现，当代码执行到return 时退出当前函数。在写函数时，使用 return 代替print() 函数。

### 3.1. 返回值为None

在不使用 return 语句或者只有一个 return 空语句时，返回值为 None

```python
def return_func(num):
    res = 0
    for i in range(1, 100):
        res += i
        if i == num:
            return  # 单个 return 返回 None， 没有 return 返回 None


print(return_func(10))   ## 可以满足if 条件，执行 return
print(return_func(101))  ## 无法满足if 条件，不执行 return
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day03/03-func.py

```
None
None
```

### 3.2. 返回值不为None

放 return 返回多个值时，返回的值会被组成一个元组。常见的方式是使用多个变量通过解包的方式读取返回值。

```python
def return_func(num):
    res = 0
    for i in range(1, 100):
        res += i
        if i == num:
            return res
    return i, res


print(return_func(10))
print(return_func(101))
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day03/03-func.py

```
55
(99, 4950)
```

---

## 4. 函数的作用域

Python的代码在执行中，会划分全局和局部的名称空间(Namespace)，不同名称空间中的变量作用域不同。

### 4.1. 名称空间

Python 代码在运行过程中，会先在内置名称空间中加载内置的方法，如 open()、len() 等。再从前到后读取代码行，将代码读到全局名称空间中。当执行函数时，会再开辟一块内存区域叫做局部名称空间。内置名称空间、全局名称空间、局部名称空间三者成嵌套关系。

![image.png](img_001.webp)

### 4.2. 作用域

#### 4.2.1. 变量的引用

- 当前名称空间中的变量名优先级最高
- 引用当前名称空间中的不存在的变量时，程序会逐级向上级名称空间查找是否存在同名的变量，如果存在则返回，不存在则报错
- 当前名称空间不能引用低级别名称空间中的变量，即全局名称空间不能引用局部名称空间中的变量

```python
a, b = (1, 2)


def func_name():
    a = 'a'
    c = 'c'
    print(a, '-->', b)  # 此处的a为局部变量，因为当前名称空间中的变量优先级最高。b 是全局变量


func_name()
print(a, '-->', b)
print(c) # 当前名称空间不能引用低级名称空间中的变量，NameError: name 'c' is not defined
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day03/04-func.py

```
Traceback (most recent call last):
a --> 2
  File "E:/App_data/pycharm/learn/day03/04-func.py", line 13, in <module>
1 --> 2
    print(c)
NameError: name 'c' is not defined
```

#### 4.2.2. 变量的修改

- 当前名称空间无法直接修改上级名称空间中的变量
- 当局部名称空间需要修改全局名称空间中的变量时，需要使用 global 声明变量为全局变量
- 当存在多层函数嵌套时，如果需要修改上一层 函数 名称空间中的变量，则需要使用 nonlocal声明变量不是局部变量

```python
var1, var2, var3 = [1, 2, 3]


def func01():
    # var1 += 1  # UnboundLocalError: local variable 'var1' referenced before assignment
    global var2
    var2 += 1
    var4, var5, var6 = [4, 5, 6]
        
    def func02():
        # var4 += 1  # UnboundLocalError: local variable 'var4' referenced before assignment
        nonlocal var5
        var5 += 1

    func02()
    print('var1=%s;var2=%s;var3=%s;var4=%s;var5=%s;var6=%s' % (var1, var2, var3, var4, var5, var6))


func01()
```

E:\App_data\pycharm\learn\venv\Scripts\python.exe E:/App_data/pycharm/learn/day03/04-func.py

```python
var1=1;var2=3;var3=3;var4=4;var5=6;var6=6
```

尽可能避免在函数中使用 global 和 nonlocal 修改当前作用域之外的变量，这样可以降低代码的混乱程度。如果需要全局变量，可以采用以下方式：

```python
def func(n):
    return n+1


var = 1
var = func(var)
```
