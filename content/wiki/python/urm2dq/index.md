---
title: "04-2-OOP特性"
date: 2021-01-10T01:09:50+00:00
lastmod: 2021-01-10T01:09:50+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "urm2dq"
yuque_url: "https://www.yuque.com/duduniao/python/urm2dq"
weight: 8
---
## 1. 继承

当多个类中有相同的属性或者方法时，将这些相同的属性和方法抽出来放到一个新的类中，其它类通过这个新的类来复用相同的方法和属性，这称为继承。如下面的案例：

```python
class Animal:
    # 将玩家和怪物共有的属性提取到同一个方法中
    def __init__(self, name, hp, attack, speed):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.speed = speed

    def show_info(self):
        return 'name: %s, hp: %s, attack: %s, speed: %s' % (self.name, self.hp, self.attack, self.speed)


class Monster(Animal):
    def __init__(self, resume_hp, name, hp, attack, speed):
        self.resume_hp = resume_hp
        Animal.__init__(self, name, hp, attack, speed)


class Player(Animal):
    def __init__(self, san, stomach, name, hp, attack, speed):
        self.stomach = stomach
        self.san = san
        Animal.__init__(self, name, hp, attack, speed)


m1 = Monster(5, 'bearger', 3000, 150, 6)
p1 = Player(300, 200, 'wx-78', 400, 10, 6)
print(m1.show_info())
print(p1.show_info())
```

### 1.1. 继承的原理

```
1.	相关名词
		在上述案例中，将 Monster 和 Player 共同点抽象出来形成一个新的类 Animal 类。
    其中 Animal 时 Monster 和 Player 的父类、或者基类
    Monster 和 Player 称为 Animal 的子类或者派生类
    在Python 3.x中Object类是所有类的默认父类

2.	类指针
		当 Player 和 Monster 类继承 Animal 类时，在Player和Monster类空间中存储的类指针执行Animal类
    当属性和方法在Player和Monster中找不到时，会去Animal中寻找
    
3.	对象指针和类指针
		p1 对象中存在指向Player类的对象指针，Player中存在指向Animal的类指针，Animal中存在指向Object的类指针
    当 p1在自己的空间中找不到方法时会去Player中寻找，Player中找不到时会去Object中找
    创建对象也一样，当Player找不到属性和方法时，会去父类找，一层一层往上，直到顶层
```

### 1.2. 单继承

```
1.	单继承和多继承
    只拥有一个父类的继承关系被成为单继承，有多个父类的继承关系称为多继承
2.	单继承
    当子类没有父类同名方法时，将直接继承父类的方法。
    当子类拥有父类方法时，子类的对象在调用方法时会优先使用子类的方法，这个与类指针优先级有关。
    当子类调用父类方法时，可以使用 parent.func() 或者 super().func() 来实现
3.	使用 parent.func()
    该方法时直接通过类名称完成调用，因此需要传递 self 参数
4.	使用 super().func()
    super().func() 中的super()是默认传递子类名称和self参数的，因此可以不传递参数
```

```python
class Animal:
    def __init__(self, name, hp, attack, speed):
        self.name = name
        self.hp = hp
        self.attack = attack
        self.speed = speed

    def show_info(self):
        return 'name: %s, hp: %s, attack: %s, speed: %s' % (self.name, self.hp, self.attack, self.speed)


class Monster(Animal):
    def __init__(self, resume_hp, name, hp, attack, speed):
        self.resume_hp = resume_hp
        Animal.__init__(self, name, hp, attack, speed)

    def show_info(self):
        ret = Animal.show_info(self)
        return ret + ', resume_hp: %s' % self.resume_hp


class Player(Animal):
    def __init__(self, san, stomach, name, hp, attack, speed):
        self.stomach = stomach
        self.san = san
        super(Player, self).__init__(name, hp, attack, speed)


class Boos(Monster):
    def __init__(self, resume_hp, name, hp, attack, speed, skill):
        self.skill = skill
        super().__init__(resume_hp, name, hp, attack, speed)

    def show_info(self):
        ret = super().show_info()
        return ret + ', skill: %s' % self.skill


m1, p1, b1 = Monster(5, 'pigman', 250, 33, 6), Player(300, 200, 'wx-78', 400, 10, 6), Boos(15, 'bearger', 250, 33, 6, 'boom')
print(m1.show_info())
print(p1.show_info())
print(b1.show_info())
```

"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day07/OOP/02-oop.py

```
name: pigman, hp: 250, attack: 33, speed: 6, resume_hp: 5
name: wx-78, hp: 400, attack: 10, speed: 6
name: bearger, hp: 250, attack: 33, speed: 6, resume_hp: 15, skill: boom
```

### 1.3. 多继承

#### 1.3.1. 多继承的优先级问题

![图片2.png](img_001.webp)

```
Python的多继承一般用的不多，主要是在Python3和Python2中多继承寻址策略不同，导致结果可能大相径庭
---
1.	图一的继承关系：
		Class A: pass
    Class B(A): pass
    Class C(A): pass
    Class D(B,C): pass
    
2.	图二的继承关系：
		Class A: pass
    Class B(A): pass
    Class C(A): pass
    Class D(B): pass
    Class E(C): pass
    Class F(D,E): pass
---
1.	在Python2和Python3中继承策略
		在Python2中，深度优先。一条路走到底，然后才走另一条路，
    在Python3中，广度优先。在满足能遍历所有父类情况下，优先在同级别寻址。
    Python3中，使用 ClassName.mro() 可以查看当前的继承优先级
    
2.	图一优先级分析
    Python2: B,A,C
    Python3: B,C,A
    
3.	图二优先级分析
		Python2: D,B,A,E,C
    Python3: D,B,E,C,A
    
4.	Python3 中 super() 在多继承中按照 mro 顺序执行
```

```python
class A:
    def run(self):
        print('Class A')


class B(A):
    def run(self):
        super(B, self).run()
        print('Class B')


class C(A):
    def run(self):
        super(C, self).run()
        print('Class C')


class D(B, C):
    pass


d = D()
d.run()
print(D.mro())
```

"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day07/OOP/02-oop.py

```
Class A
Class C
Class B
[<class '__main__.D'>, <class '__main__.B'>, <class '__main__.C'>, <class '__main__.A'>, <class 'object'>]
```

#### 1.3.2. 经典类和新式类

```
1.	Object的继承
		在Python3中，默认父类就是Object类，因此可以说所有类都是Object的直接或者间接的派生类
    在Python2中，如果要继承Object类，必须要明确指明，即： Class A(Object): pass

2.	新式类和经典类
		Python2 中不继承Object的类是经典类
		Python2 中继承Object的类是新式类
```

### 1.4. 类方法的约束

在实际代码维护中，为了保证不同人写的插件具备相同的方法，会采用一些软件方式来约束对方写的方法。如CMDB数据采集插件中，无论哪一种插件都必须要写 process() 方法，方便入口函数调用。为了实现这个约束，可以考虑两个方法：

- 通过入口函数抛出异常来约束：调用方法时报错

```python
class A:
    def process(self):
        raise NotImplementedError('process must be rewrite')

class B(A):
    pass

bbb = B()
bbb.process()  # 假设该调用为入口函数
```

```
Traceback (most recent call last):
  File "e:/OneDrive/学习/计算机/02-Python/04-Projects/04-notes/day17-dfango/a.py", line 9, in <module>
    bbb.process()
  File "e:/OneDrive/学习/计算机/02-Python/04-Projects/04-notes/day17-dfango/a.py", line 3, in process
    raise NotImplementedError('process must be rewrite')
NotImplementedError: process must be rewrite
```

- 使用抽象类来约束：实例化时报错

```python
import abc
class A(metaclass=abc.ABCMeta):
    @abc.abstractmethod 
    def process(self):
        pass

class B(A):
    pass

bbb = B()
```

```
Traceback (most recent call last):
  File "e:/OneDrive/学习/计算机/02-Python/04-Projects/04-notes/day17-dfango/a.py", line 11, in <module>
    bbb = B()
TypeError: Can't instantiate abstract class B with abstract methods process
```

---

## 2. 封装

在面向对象编程中，无论是属性还是方法，都可以在外部进行动态的修改和查看，这种操作对部分比较敏感的数据来说不合适，比如随意修改用户名或者随意查看用户密码等隐私信息。于是在面向对象中，将部分比较敏感的属性隐藏起来，无法通过属性名直接访问，同时程序提供 get 方法查看信息和 set 方法设置属性，这样就增加了数据的安全性。

### 2.1. 属性和方法的隐藏

```
1.	语法
		隐藏属性和方法的语法一致，都是通过双下滑线开头但不以双下滑线结尾，如 __name, __func()

2.	隐藏的原理
		实际上并不是真的把属性和方法隐藏了，只是在外界调用时，将方法和属性的名称修改了而已
    在哪个类中隐藏的，就在那个类中把 _ClassName 添加到隐藏属性和方法前面了
```

```python
# Author: 轻课-何应生
# 此案例中，可以看到 外界无法直接使用 __ 开头属性和方法，但是类内部却可以
# 通过查看类的信息发现，隐藏的方法和属性名称变成了 _ClassName 加上隐藏类和属性的方法名
class Student:
    __my_list = [1, 2, 3, 4]

    def __init__(self, sid, name):
        self.__sid = sid
        self.name = name

    def __info(self):
        return (self.__sid, self.name, self.__my_list)

s1 = Student(2019091206, '张三')
# print(s1.__sid)  # AttributeError: 'Student' object has no attribute '__sid'
# print(s1.__my_list)  # AttributeError: 'Student' object has no attribute '__my_list'
print(Student.__dict__)
print(s1.__dict__)
print(s1._Student__sid)
print(s1._Student__my_list)
print(s1._Student__info())
```

"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day07/OOP/03-oop.py

```
{'__module__': '__main__', '_Student__my_list': [1, 2, 3, 4], '__init__': <function Student.__init__ at 0x000001F7A557A288>, '_Student__info': <function Student.__info at 0x000001F7A557A318>, '__dict__': <attribute '__dict__' of 'Student' objects>, '__weakref__': <attribute '__weakref__' of 'Student' objects>, '__doc__': None}
{'_Student__sid': 2019091206, 'name': '张三'}
2019091206
[1, 2, 3, 4]
(2019091206, '张三', [1, 2, 3, 4])
```

### 2.2. 规范接口调用

#### 2.2.1. 普通方式

```python
class Student:
    """
    1.  学号、姓名和成绩是无法直接修改的
    2.  可以通过get_student_info接口查看学号、姓名和成绩
    3.  如果需要修改成绩，必须得成绩符合规范，且只能由管理员来实现成绩录入
    """
    def __init__(self, sid, name):
        self.__sid = sid
        self.__name = name
        self.__score = None

    def get_student_info(self):
        return self.__sid, self.__name, self.__score

    def set_score(self, score, username):
        if username == 'admin' and str(score).isdigit() and int(score) in range(101):
            self.__score = int(score)
            res = True
        else:
            res = False
        return res


s1 = Student('201909120622', '张三')  # 创建实例 s1 
print(s1.get_student_info())
s1.set_score('97', '201909120622')    # 张三自己无权修改成绩
print(s1.get_student_info())
s1.set_score('59', 'admin')           # 管理员可以修改成绩
print(s1.get_student_info())
```

"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day07/OOP/03-oop.py

```python
('201909120622', '张三', None)
('201909120622', '张三', None)
('201909120622', '张三', '59')
```

#### 2.2.2. 使用 property() 规范接口

```
Format: property(fget=None, fset=None, fdel=None, doc=None)
Man:    fget	获取属性的方法
        fset	设置属性的方法，接收元组作为参数，不支持返回值
        fdel	删除属性的方法
        doc	    文档说明
        
        在类中使用 info=property(func1[,func2[,func3][,doc=str]]定义一个info属性
        obj.info	                执行 fget 函数
        obj.info=(xxx,…)	        执行 fset 函数
        del obj.info	            执行 fdel 函数
        help(Class.info)	        获取 doc 文档
        print(Class.info.__doc__)	获取 doc 文档
---
property() 函数在调用被隐藏的方法时特别有用，需要注意的是fset函数的形参是元组
```

```python
class Student:
    """
    1.  学号、姓名和成绩是无法直接修改的
    2.  可以通过get_student_info接口查看学号、姓名和成绩
    3.  如果需要修改成绩，必须得成绩符合规范，且只能由管理员来实现成绩录入
    """
    def __init__(self, sid, name):
        self.__sid = sid
        self.__name = name
        self.__score = None

    def __get_student_info(self):
        return self.__sid, self.__name, self.__score

    def __set_score(self, request):
        score, username = request
        if username == 'admin' and str(score).isdigit() and int(score) in range(101):
            self.__score = int(score)

    student_score = property(fget=__get_student_info, fset=__set_score)


s1 = Student('201909120622', '张三')  # 创建实例 s1
print(s1.student_score)
s1.student_score = ('97', '201909120622')   # 张三自己无权修改成绩
print(s1.student_score)
s1.student_score = ('59', 'admin')           # 管理员可以修改成绩
print(s1.student_score)
```

"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day07/OOP/03-oop.py

```
('201909120622', '张三', None)
('201909120622', '张三', None)
('201909120622', '张三', 59)
```

#### 2.2.3. 使用@property规范接口

```
1.	@property 用途
		将方法变成也属性一样调用，而不需要添加 (),使得在部分场景中语义上根据通顺
    通过和setter配合，形成一个可以规范接口的装饰器
    
2.	@preperty装饰器使用
		使用 @property 来装饰方法 func01()后，可以使用 obj.func01 直接执行 func01() 函数
    使用 @func01.setter 来装饰新的方法 func01()后，可以使用 obj.func01=xxx 来给新的func01()传值
```

```python
class Student:
    """
    1.  学号、姓名和成绩是无法直接修改的
    2.  可以通过get_student_info接口查看学号、姓名和成绩
    3.  如果需要修改成绩，必须得成绩符合规范，且只能由管理员来实现成绩录入
    """
    def __init__(self, sid, name):
        self.__sid = sid
        self.__name = name
        self.__score = None

    @property
    def student_info(self):
        return self.__sid, self.__name, self.__score

    @student_info.setter
    def student_info(self, request):
        score, username = request
        if username == 'admin' and str(score).isdigit() and int(score) in range(101):
            self.__score = int(score)


s1 = Student('201909120622', '张三')  # 创建实例 s1
print(s1.student_info)
s1.student_info = ('97', '201909120622')
print(s1.student_info)
s1.student_info = ('59', 'admin')
print(s1.student_info)
```

"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day07/OOP/03-oop.py

```
('201909120622', '张三', None)
('201909120622', '张三', None)
('201909120622', '张三', 59)
```

---

## 3. 多态

```
在Python语法中，基本不需要强调多态的概念，因为Python在传参时对形参类型没有要求。此处不再赘述。
```
