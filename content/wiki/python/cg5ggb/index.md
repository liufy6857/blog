---
title: "04-1-面向对象基础"
date: 2020-02-19T02:01:21+00:00
lastmod: 2020-02-19T02:01:21+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "cg5ggb"
yuque_url: "https://www.yuque.com/duduniao/python/cg5ggb"
weight: 7
---
## 1. 概念

面向对象编程（Object-oriented Programing,OOP) 是指：把一组数据结构和处理它们的方法组成对象（object），把相同行为的对象归纳为类（class），通过类的封装（encapsulation）隐藏内部细节，通过继承（inheritance）实现类的特化（specialization）和泛化（generalization），通过多态（polymorphism）实现基于对象类型的动态分派。

- 类：将一类事物的共同特点抽象出来的一个模版
- 对象：对象是通过模块类创建出来的一个具体事物
- 实例：实例和对象是相同的概念
- 实例化：通过类创建对象的过程称为实例化
- 属性：属性就是变量，类属性就是类的变量
- 方法：方法就是函数，实例方法就是实例的函数

---

## 2. 类和对象

### 2.1. 类的创建和实例化

```
1.  定义类
    类的定义约定类名称为大写字母开头
    
2.  __init__()方法
    __init__()方法为每一个实例进行数据的初始化工作，就是为了给实例创建属于自己的变量
    __init__()方法在实例化过程中自动调用，不需要你手动的来调用
    __init__()方法不允许有返回值，一旦有返回值，那么就报错
    当未指定__init__()方法时，系统会默认使用object的 __init__(self)
    
3.  self指针
    self是一个将方法声明为单独实例工作的参数，self本身就是特指实例，不需要传参数
    每一个加了self的方法或者属性，都只能为自己的实例来工作，调用方法：xxx.var 或 xxx.func(args)
    self是一个约定俗成的形参名，也可以是其它的名字
    
4.  创建实例
    实例的创建格式，name=Class_name(args)，其中args传参给__init__()
    实例的属性调用: name.var
    实例的方法调用: name.func(args)
```

```python
class ClassTest:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def run(self):
        return '%s --> %d' % (self.name, self.age)


xiaoming = ClassTest('小明', 18)
xiaoli = ClassTest('小李', 28)
print(xiaoming.name, '----', xiaoming.age)
print(xiaoming.run())
print(xiaoli.run())
```

python.exe E:/App_data/pycharm/learn/day07/OOP/01-oop.py

```
小明 ---- 18
小明 --> 18
小李 --> 28
```

### 2.2. 类和实例的属性

```
1.  实例的属性
    实例的属性一般在实例方法中定义，格式为: self.xxx
    实例的属性只能在实例化之后被实例访问，是实例私有的，不能被类访问
    
2.  类的属性
    类的变量是所有实例共有的，可以被实例访问，也可以被类直接访问。
    在同名情况下，通过实例访问时，实例变量优先级高于类变量
    
3.  补充点
    类和实例都支持在存活期间动态定义新的变量
    动态添加的类的变量将被所有实例共享，动态添加实例的变量只能被实例所访问
    
4.  访问属性的方式
    访问类属性var：
        ClassName.var
        obj.var，仅在实例不存在var变量时可以
    访问实例属性var：
        obj.var

5.  属性的修改
    类属性的修改：只能通过 ClassName.var 修改
    实例属性修改：只能通过 obj.var 修改
```

```python
# 类和实例属性的访问和修改
class Address:
    city_name = 'Shanghai'
    city_code = '200000'

    def get_info(self):
        # print(city_name,':',city_code)  # 报错; NameError: name 'city_name' is not defined
        print('Address: ', Address.city_name, ':', Address.city_code)
        print('Self: ', self.city_name, self.city_code)


a1 = Address()
a2 = Address()
print(a1.city_name, a1.city_code)
print(a2.city_name, a2.city_code)
print(Address.city_name, Address.city_code)
print('---')
Address.city_code = '200001'
print(a1.city_name, a1.city_code)
print(a2.city_name, a2.city_code)
print(Address.city_name, Address.city_code)
print('---')
a2.city_code = '200002'
print(a1.city_name, a1.city_code)
print(a2.city_name, a2.city_code)  # a2.city_code变成了 200002，类属性不变
print(Address.city_name, Address.city_code)
```

python.exe E:/App_data/pycharm/learn/day07/OOP/01-oop.py

```
Shanghai 200000
Shanghai 200000
Shanghai 200000
---
Shanghai 200001
Shanghai 200001
Shanghai 200001
---
Shanghai 200001
Shanghai 200002
Shanghai 200001
```

```python
# 实例变量的添加和删除，一般不建议动态添加，避免增加代码维护难度
class City:
    def __init__(self, name, code):
        self.city_name = name
        self.city_code = code


a1 = City('Shanghai', 200000)
print(a1.city_name, a1.city_code)
a1.city_code = 200001
print(a1.city_name, a1.city_code)
del a1.city_code
a1.city_gdp = 2023123
print(a1.city_name, a1.city_gdp)
# print(a1.city_code) # AttributeError
```

python.exe E:/App_data/pycharm/learn/day07/OOP/01-oop.py

```
Shanghai 200000
Shanghai 200001
Shanghai 2023123
```

### 2.3. 类和实例方法

```
1.  实例方法
    (1) 只能被实例调用，第一个参数为self
    (2) 同一个类下面不同名称的实例方法之间可以相互调用变量
        
2.  类方法
    在编程场景中，经常会出现一些方法属于特定的类，但是方法调用中却用不到实例 self，这类方法可以不传递self
    通过是否传递 self 将类中的方法区分为实例方法和类方法，类方法又可以分为两种：
    (1) 类方法
        需要使用到类名称的方法，如方法中调用了类变量。
        通常采用装饰器 @classmethod，同时给方法传递参数 cls，cls为当前类名称。
    (2) 静态方法
        如果类方法不使用 @classmethod 装饰，使用 @staticmethod 来装饰，这个方法成为静态方法。
        使用 @staticmethod 来装饰的好处是可以被实例调用，实例传递的第一个 self 实参会被忽略
    (3) 普通方法
        既不适应 @staticmethod 也不使用 @classmethod 装饰的类方法成为普通方法，该方法只能被类调用，实例无法调用。
        因为如果没有形参，实例调用传递的 self 无法被接收。如果有形参 self 将作为第一个实参，就成了实例方法了
        
3.  类和实例动态添加方法
    可行，但是不建议操作！
```

```python
class ClassName:
    var = []

    @classmethod
    def func01(cls):
        cls.var.append('func01')
        print('func01')

    @staticmethod
    def func02():
        ClassName.var.append('func02')
        print('func02')

    def func03():
        ClassName.var.append('func03')
        print('func03')


obj = ClassName()
obj.func01()
obj.func02()
# obj.func03()  # 无法被调用，因为使用 obj 调用时，默认会传递 obj 到 func03
ClassName.func03()
print(ClassName.var)  # ['func01', 'func02', 'func03']
```

### 2.4. 实例化过程

```python
class Circle:
    var = []

    def __init__(self, r):
        self.r = r

    def area(self):
        return 3.14 * self.r ** 2

    @classmethod
    def func01(cls):
        cls.var.append('func01')


c1 = Circle(10)
c2 = Circle(20)
print(c1.var)
c1.var = []
print(c1.var)
```

```
# 上述代码执行过程经历以下步骤：
1.	开辟Circle类空间，在该空间中创建变量 var，创建方法 __init__(), area(), func01()
2.	实例化 c1 过程：
	(1)	开辟 c1 的实例空间
    (2)	将 c1 的内存空间地址传递给 __init__()
    (3)	__init__() 在 c1 空间中创建变量 c1.r 
    (4)	将 c1 的空间地址赋值为 c1 变量名
    (5)	此外，c1 的空间中还存储了对象指针，指向实例化 c1 的类 Circle，至此c1实例化完成
    (6)	c2 也是如此，c2的变量存储在 c2 的空间中
3.	当检索 c1.var 属性时，会先从实例 c1 的实例空间中寻找，如果未找到则通过实例指针想类中寻找
4.	当实例中创建变量 c1.var 时，此时在 c1 实例空间中就找到了 var ，因此不再寻找类中的var
```

---

## 3. 组合

在面向对象中，一个类可能需要用到另一个的实例以用来降低代码量，这种称为组合。如下面的案例：

```python
class Circle:
    """
    定义一个圆的类，提供求圆面积和周长的方法
    """
    def __init__(self, r):
        self.r = r

    def area(self):
        return 3.14 * self.r ** 2

    def perimeter(self):
        return 2 * 3.14 * self.r


class Ring:
    """
    定义一个圆环类，提供求圆环的周长和面积的方法
    """
    def __init__(self, r1, r2):
        self.c1 = Circle(r1)
        self.c2 = Circle(r2)

    def area(self):
        return abs(self.c1.area() - self.c2.area())

    def perimeter(self):
        return self.c1.perimeter() + self.c2.perimeter()


r1 = Ring(10, 20)
print(r1.c1, r1.c2)
print(r1.area(), r1.perimeter())
```

python.exe E:/App_data/pycharm/learn/day07/OOP/01-oop.py

```
<__main__.Circle object at 0x00000161486604C8> <__main__.Circle object at 0x0000016148660508>
942.0 188.4
```
