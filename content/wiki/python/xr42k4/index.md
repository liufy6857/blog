---
title: "04-3-内置方法/反射"
date: 2020-02-20T03:28:16+00:00
lastmod: 2020-02-20T03:28:16+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "xr42k4"
yuque_url: "https://www.yuque.com/duduniao/python/xr42k4"
weight: 9
---
## 1. 常用的内置方法/属性

### 1.1. __new__()

```
1.	__new__() 的功能
    在实例化过程中，第一步就是开辟对象的内存空间，这个开辟空间的事情就是由 __new__() 做的
    通常不需要修改 __new__() 函数，使用 Object 中的 __new__() 即可

2.	单实例和多实例类
    单实例类：无论创建多少次，都是指向的同一个实例的内存空间
    多实例类：每次创建新实例，都是开辟一个新的内存空间
```

```python
class A:
    """多实例"""
    pass


a1, a2 = A(), A()
print('a1 == a2 -->', a1 == a2)  # a1 == a2 --> False


class B:
    """单实例"""
    __obj = None

    def __new__(cls):
        if not cls.__obj:
            cls.__obj = object.__new__(cls)
        return cls.__obj


b1, b2 = B(), B()
print('b1 == b2 -->', b1 == b2)  # b1 == b2 --> True
```

### 1.2. __getattr__()

```
当未查找到实例的属性时，返回 __getattr__() 中的内容
```

```python
class A:
    def __init__(self, name):
        self.name = name

    def __getattr__(self, item):
        return 'Error'


a = A('张三')
print(a.age)
print(a.get_info())
```

"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day07/OOP/04-oop.py

```
Error
Traceback (most recent call last):
  File "E:/App_data/pycharm/learn/day07/OOP/04-oop.py", line 35, in <module>
    print(a.get_info())
TypeError: 'str' object is not callable
```

### 1.3. __call__()

```
正常情况下，实例化( obj = ClassName() )一个 obj 后，无法执行直接执行 obj()
而 __call__() 就是将实例本身也变成一个可调用的对象，返回 __call__() 中的内容
```

```python
class A:
    def __init__(self, name):
        self.name = name

    def __call__(self, *args, **kwargs):
        return '实例：%s' % self


a = A('张三')
print(a())
```

"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day07/OOP/04-oop.py

```
实例：<__main__.A object at 0x0000026BA8382A08>
```

### 1.4. __str__()/__repr__()

```
1.  __str__()
    对于一个实例 obj 而言，使用 print(obj) 或者 str(obj)，会将实例的内存地址打印出来。
    使用 __str__() 后， str(obj) 和 print(obj) 将返回 __str__() 中返回值
2.	__repr__()
	指定 __repr__() 后，在调用 repr(obj)时将返回 __repr__() 中的返回值
```

```python
class A:
    def __init__(self, name):
        self.name = name

    def __str__(self):
        return "这是 __str__ 中的实例%s" % self.name

    def __repr__(self):
        return "这是 __repr__ 中的实例%s" % self.name


a = A('张三')
print(a)
print(str(a))
print(repr(a))
```

"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day07/OOP/04-oop.py

```python
这是 __str__ 中的实例张三
这是 __str__ 中的实例张三
这是 __repr__ 中的实例张三
```

### 1.5. __dict__

```
obj.__dict__ 以字典的方式返回用户的属性，适合在不同情况下对返回结果进行封装。
由于直接使用 __dict__ 不美观，会考虑自定义内部方法来实现，并且用@property装饰该方法
```

```python
class Test:
    def __init__(self):
        self.name = 'zhangsan'
        self.age = 18
        self.birth = '1995-11-12'

    @property
    def dict(self):
        return self.__dict__

zhangsan = Test()
zhangsan.age = 24
zhangsan.sal = 10000

print(zhangsan.__dict__, type(zhangsan.__dict__))
print(zhangsan.dict, type(zhangsan.dict))
```

```
{'name': 'zhangsan', 'age': 24, 'birth': '1995-11-12', 'sal': 10000} <class 'dict'>
{'name': 'zhangsan', 'age': 24, 'birth': '1995-11-12', 'sal': 10000} <class 'dict'>
```

---

## 2. 反射

### 2.1. 反射的方法

```
1.  getattr()
    format: getattr(object, name[, default]) -> value
    man:    将字符串 name 转为 属性或者方法的变量名，常用于对用户输入的内容进行处理
            执行 getattr(x,'y',z) 时，如果存在 x.y 则返回 x.y的值，否则返回 z
            如果不指定 z ，当不存在 x.y 时会报错 AttributeError

2.  hasattr()
    format: hasattr(obj, name)
    man:    查找 obj 对象是否有 name 属性，如果有返回 True，否则返回 False
```

### 2.2. 反射案例

#### 2.2.1. 对类的属性反射

```python
# Author: 轻课-何应生
class ClassName:
    def __init__(self, name):
        self.name = name

    def run(self):
        return "这是实例%s的run函数" % self.name


obj = ClassName('张三')
print(getattr(obj, 'name'))     # 反射实例属性
# print(getattr(obj, 'run()'))  # 错误方式，不能将 () 放到里面
print(getattr(obj, 'run')())    # 反射实例方法
print(getattr(obj, 'run()', 'Error'))  # 设置默认值 Error
```

"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day07/OOP/05-oop.py

```
张三
这是实例张三的run函数
Error
```

#### 2.2.2. 对模块的属性反射

```python
import time
for i in ['ret', 'time', 'localtime']:
    if hasattr(time, i):
        res = getattr(time, i)
        print('time的%s属性:%s' % (i, res))
    else:
        print('time的没有%s属性' % i)
```

"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day07/OOP/05-oop.py

```
time的没有ret属性
time的time属性:<built-in function time>
time的localtime属性:<built-in function localtime>
```

#### 2.2.3. 全局名称空间中属性反射

```python
import sys
file_name = sys.argv[0]

for k, v in sys.modules.items():
    if str(v).find(file_name) != -1:
        print(k, ";", v)
# 在所有模块中，文件名对于的内存地址：__main__ ; <module '__main__' from 'E:/App_data/pycharm/learn/day07/OOP/05-oop.py'>
# 而 __name__ 就是获取名称空间的名称，在全局范围内就是 '__mian__'


def func(): return func.__name__


print(getattr(sys.modules['__main__'], 'file_name'))
print(getattr(sys.modules[__name__], 'func')())
```

"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day07/OOP/05-oop.py

```
__main__ ; <module '__main__' from 'E:/App_data/pycharm/learn/day07/OOP/05-oop.py'>
E:/App_data/pycharm/learn/day07/OOP/05-oop.py
func
```
