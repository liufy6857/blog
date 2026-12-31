---
title: "08-2-3-ORM"
date: 2019-12-29T15:54:22+00:00
lastmod: 2019-12-29T15:54:22+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "cqu901"
yuque_url: "https://www.yuque.com/duduniao/python/cqu901"
weight: 27
---
## 1. ORM介绍

对象关系映射（Object Relational Mapping，简称ORM）模式是一种为了解决面向对象与关系数据库存在的互不匹配的现象的技术。ORM在业务逻辑层和数据库层之间充当了桥梁的作用。几乎所有的软件开发过程中都会涉及到对象和关系数据库。在用户层面和业务逻辑层面，我们是面向对象的。当对象的信息发生变化的时候，我们就需要把对象的信息保存在关系数据库中。

### 1.1. ORM优势

ORM解决的主要问题是对象和关系的映射。它通常将一个类和一张表一一对应，类的每个实例对应表中的一条记录，类的每个属性对应表中的每个字段。

ORM提供了对数据库的映射，不用直接编写SQL代码，只需操作对象就能对数据库操作数据。让软件开发人员专注于业务逻辑的处理，提高了开发效率。

### 1.2. ORM劣势

ORM的缺点是会在一定程度上牺牲程序的执行效率。

ORM的操作是有限的，也就是ORM定义好的操作是可以完成的，一些复杂的查询操作是完成不了。

---

## 2. Django ORM

### 2.1. 配置数据库信息

```
# 如果使用django创建并操作数据表，需要给予以下权限：
SELECT, INSERT, UPDATE, DELETE, CREATE, DROP, REFERENCES, INDEX, ALTER
```

```python
# settings.py
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'books',
        'USER': 'django',
        'PASSWORD': 'Django.1992!@#',
        'HOST': '172.16.24.20',
        'PORT': 3306
    }
}

# 并且需要指定连接mysql的模块，一般用pymysql
# 通常这一段会加在项目的 __init__.py ，而不是夹杂在 settings.py 中
import pymysql
pymysql.install_as_MySQLdb()
```

### 2.2. Model

在Django中model是你数据的单一、明确的信息来源。它包含了你存储的数据的重要字段和行为。通常，一个模型（model）映射到一个数据库表。

Model 中类、对象、属性和数据表对应关系：

![](img_001.webp)

#### 2.2.1. 在Model中定义数据表

```python
# 在APP的 models.py 中定义
from django.db import models
class Publisher(models.Model):  # 类 --> 表
    name = MinCharField(max_length=64, unique=True, db_index=True)  # 属性-->字段 
    insert_time = models.DateTimeField(auto_now_add=True)
    update_time = models.DateTimeField(auto_now=True)
```

```
# 创建好 Publisher 后，在项目目录中执行以下指令，创建数据表
python manage.py makemigrations         # 创建数据库差异文件
python manage.py migrate                # 应用数据库差异文件到数据库中
```

```
注意点：
1.  表名：
    默认生成的表名称为 app_classname，如上述案例生成的表名为: books_publisher
    如果需要自定义表名称，需要在当前类中添加新的类 Meta，设置db_table属性
    
2.  id
    默认会增加一个自增ID为主键，如果主动指定了主键，则不会生成自增ID
    mysql> desc books_publisher;
    +-------------+-------------+------+-----+---------+----------------+
    | Field       | Type        | Null | Key | Default | Extra          |
    +-------------+-------------+------+-----+---------+----------------+
    | id          | int(11)     | NO   | PRI | NULL    | auto_increment |
    | name        | char(64)    | NO   | UNI | NULL    |                |
    | insert_time | datetime(6) | NO   |     | NULL    |                |
    | update_time | datetime(6) | NO   |     | NULL    |                |
    +-------------+-------------+------+-----+---------+----------------+

3.  迁移记录
    执行 makemigrations 后，在app内的migrations目录下会生成以序号开头的差异文件
    执行 migrate 会检查数据库中的django_migrations会记录当前执行过的迁移文件，重点关注app为当前app名称的数据行
    如果不小心修改的数据库中的表结构，需要执行以下步骤重新应用迁移文件：
    (1) 删除本地差异文件, 即migrations下差异文件
    (2) 删除django_migrations中当前app的迁移文件历史记录
    (3) 重新执行 makemigrations 和 migrate
```

```python
# models.py 中自定义表名称
class Test(models.Model):
    name = MinCharField(max_length=15, db_index=True)

    class Meta:
        db_table = "test_table"

'''
mysql> show tables like "%test%";
+------------------------+
| Tables_in_orm (%test%) |
+------------------------+
| test_table             |
+------------------------+
'''
```

#### 2.2.2. ORM中常用字段

```
1.  CharField
    对应varchar，必须提供max_length参数。max_length表示字符的长度。

2.  DateField
    对应date，日期格式为YYYY-MM-DD，相当于Python中的datetime.date的实例。

3.  DatetimeField
    对应datetime，日期格式为YYYY-MM-DD HH:MM[:ss[.uuuuuu]][TZ]，相当于Python中的datetime.datetime的实例。

4.  IntegerField
    对应int，整形
    
5.  AutoField
    对应int，自增整形，必填参数primary_key=True

6.  BooleanField
    对应布尔类型
    
7.  TextField
    对应longtext，长文本类型

8.  DecimalField
    十进制浮点数
    
9.  UUIDField
    对应char(32)的字符串
```

更多的字段类型：[https://docs.djangoproject.com/en/1.11/ref/models/fields/#field-types](https://docs.djangoproject.com/en/1.11/ref/models/fields/#field-types)

#### 2.2.3. 自定义的字段

```python
# 常用的两个自定义字段，直接在 models.py中定义
class MinCharField(models.Field):
    """
    定义 char 类型的字符串，性能更好
    """
    def __init__(self, max_length, *args, **kwargs):
        self.max_length = max_length
        super().__init__(max_length=max_length, *args, **kwargs)

    def db_type(self, connection):
        return 'char(%s)' % self.max_length


class TinyInt(models.Field):
    """
    定义 tinyint 整形
    """
    def db_type(self, connection):
        return 'tinyint'

# 使用方式：
class Author(models.Model):
    name = MinCharField(max_length=15, db_index=True)
    level = TinyInt()
    insert_time = models.DateTimeField(auto_now_add=True)
    update_time = models.DateTimeField(auto_now=True)
```

#### 2.2.4. 字段参数

```
max_length          在字符串类中中，需要指定字符串长度
auto_now            在时间和日志字段类型中可以使用，执行create()和obj.save()时自动更新时间
                    如果使用update(),则需要指定该字段为值为django.utils.timezone.now()才能更新
auto_now_add        在时间和日志字段类型中可以使用，执行create()时自动更新时间

primary_key         数据库中字段是否为主键
null                数据库中字段是否可以为空
blank               表单中是否允许用户输入为空，一般和 null 一起使用
default             数据库中字段的默认值
db_index            数据库中字段是否可以建立索引
unique              数据库中字段是否可以建立唯一索引
db_column           数据库中字段的列名

unique_for_date     数据库中字段【日期】部分是否可以建立唯一索引
unique_for_month    数据库中字段【月】部分是否可以建立唯一索引
unique_for_year     数据库中字段【年】部分是否可以建立唯一索引

verbose_name        Admin中显示的字段名称

editable            Admin中是否可以编辑
help_text           Admin中该字段的提示信息
choices             Admin中显示选择框的内容，用不变动的数据放在内存中从而避免跨表操作
                    如：gf = models.IntegerField(choices=[(0, '何穗'),(1, '大表姐'),],default=1)

error_messages      自定义错误信息（字典类型），从而定制想要显示的错误信息；
                    字典健：null, blank, invalid, invalid_choice, unique, and unique_for_date
                    如：{'null': "不能为空.", 'invalid': '格式错误'}

validators          自定义错误验证（列表类型），从而定制想要的验证规则
                    from django.core.validators import RegexValidator
                    from django.core.validators import EmailValidator,URLValidator,DecimalValidator,\
                    MaxLengthValidator,MinLengthValidator,MaxValueValidator,MinValueValidator
                    如：
                        test = models.CharField(
                            max_length=32,
                            error_messages={
                                'c1': '优先错信息1',
                                'c2': '优先错信息2',
                                'c3': '优先错信息3',
                            },
                            validators=[
                                RegexValidator(regex='root_\d+', message='错误了', code='c1'),
                                RegexValidator(regex='root_112233\d+', message='又错误了', code='c2'),
                                EmailValidator(message='又错误了', code='c3'), ]
                        )
```

更多字段参数：[https://docs.djangoproject.com/en/1.11/ref/models/fields/#field-options](https://docs.djangoproject.com/en/1.11/ref/models/fields/#field-options)

#### 2.2.5. Meta参数

```
db_table  # 指定表名
unique_together = (("driver", "restaurant"),)  # 联合唯一索引
index_together = [["pub_date", "deadline"],]   # 联合索引
```

更多Meta参数：[https://docs.djangoproject.com/en/1.11/ref/models/options/#model-meta-options](https://docs.djangoproject.com/en/1.11/ref/models/options/#model-meta-options)

#### 2.2.6. 外键和多对多关系

```
1.  ForeignKey
    说明：外键，即一对多关系
    参数：
        to              # 指定要关联的表名
        to_field=None   # 默认是主键
        on_delete=None  # 设置删除父表中数据时，子表的行为，属性可以是以下几种：
            models.CASCADE      # 级联删除
            models.DO_NOTHING   # 引发错误IntegrityError
            models.PROTECT      # 引发错误ProtectedError
            models.SET_NULL     # 设置字段的值为null（前提FK字段需要设置为可空）
            models.SET_DEFAULT  # 设置字段的值为默认值（前提FK字段需要设置默认值）
            models.SET          # 设置字段的值为指定的值: models.SET(value)
            
        crelated_name=None          # 反向操作时，使用的字段名，用于代替“表名_set”
        related_query_name=None     # 反向操作时，使用的连接前缀，用于替换“表名”
        limit_choices_to=None       # 在Admin或ModelForm中显示关联数据时，提供条件
        db_constraint=True          # 是否在数据库中创建外键约束
        
2.  ManyToManyField(RelatedField)
    说明：多对多关系，会单独创建一张表来保持两个表主键之间的关系
    参数：
        to                          # 要进行关联的表名
        crelated_name=None          # 反向操作时，使用的字段名，用于代替“表名_set”
        related_query_name=None     # 反向操作时，使用的连接前缀，用于替换“表名”
        limit_choices_to=None       # 在Admin或ModelForm中显示关联数据时，提供的条件
        symmetrical=None            # 仅用于多对多自关联时，symmetrical用于指定内部是否创建反向操作的字段
 
        through=None                # 自定义第三张表时，使用字段用于指定关系表
        through_fields=None         # 自定义第三张表时，使用字段用于指定关系表中那些字段做多对多关系表
        db_constraint=True          # 是否在数据库中创建外键约束
        db_table=None               # 默认创建第三张表时，数据库中表的名称
```

### 2.3. ORM数据库操作

#### 2.3.1. 构造ORM语句练习环境

```python
# 1. 在项目中，创建一个目录，如orm
# 2. 新建一个 .py 文件，内容如下：

import os
import django

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bookportal.settings")
django.setup()
from books import models
```

#### 2.3.2. 单表的增删改查

```
1.  查询所有数据
    SQL: models.Publisher.objects.all()
    RES: QuerySet，由对象构成的列表，每个对象就是一行数据
    
2.  查询增加过滤条件
    SQL: models.Author.objects.filter(level=1)
    RES: QuerySet，由对象构成的列表，每个对象就是一行数据
    
3.  查询特定行
    SQL: models.Author.objects.get(level=1)
    RES: object，即一行数据
         当查询结果为多个时报错：books.models.MultipleObjectsReturned
         当查询结果为零个时报错：books.models.DoesNotExist
         
4.  删除数据
    SQL: models.Publisher.objects.get(pk=13).delete()
    SQL: models.Author.objects.filter(level=1).delete()
    RES: 删除一个或多个对象
    
5.  插入数据
    SQL: models.Author.objects.create(name="牛顿", level=7)
    RES: 使用create()创建对象
    
6.  更新数据
    (1) 使用update
        SQL: models.Publisher.objects.filter(pk=12).update(name="北京邮电大学出版社")
        SQL: models.Author.objects.all().update(level=8)
        RES: 不支持单个对象，即get()无法使用.update
             update()是跳过ORM执行执行SQL语句，因此当无法自动更新属性为 auto_now 的字段
             使用 update() 修改 auto_now 字段需要指定该字段的值
             
    (2) 对指定对象更新数据
        SQL: obj = models.Author.objects.get(name="牛顿")
             obj.level = 9
             obj.save()
        RES: 对特定的对象修改其属性，然后保存。
             即使不修改任何字段，只执行 obj.save() 方法也能自动修改 auto_now 时间
```

- 查询数据

```python
import os
import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bookportal.settings")
django.setup()
from books import models

# 1. 查询所有数据
ret = models.Publisher.objects.all()
print(ret, type(ret))
print('------------------------------------------')
# for obj in ret:
#     print(type(obj), obj.name, obj.insert_time, obj.update_time)

# 2. filter
ret = models.Author.objects.filter(level=1)
print(ret, type(ret))
print('------------------------------------------')
# for obj in ret:
#     print(type(obj), obj.name, obj.insert_time, obj.update_time)

# 3. get
ret = models.Publisher.objects.get(name="中央民族大学出版社")
print(ret, type(ret))
```

```
"C:\Program Files\Python3\python.exe" E:/OneDrive/学习/计算机/02-Python/04-Projects/bookportal/ORM_SQL/单表的增删改查.py
<QuerySet [<Publisher: Publisher object>, <Publisher: Publisher object>, <Publisher: Publisher object>, <Publisher: Publisher object>, <Publisher: Publisher object>, <Publisher: Publisher object>, <Publisher: Publisher object>]> <class 'django.db.models.query.QuerySet'>
------------------------------------------
<QuerySet []> <class 'django.db.models.query.QuerySet'>
------------------------------------------
Publisher object <class 'books.models.Publisher'>
```

- 更新数据

```python
import os
import django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "bookportal.settings")
django.setup()
from books import models

# 1. 使用update()批量更新数据
models.Publisher.objects.filter(pk=12).update(name="清华大学出版社")
models.Author.objects.all().update(level=6)

# 2. 使用save()更新单个对象数据
obj = models.Author.objects.get(name="牛顿")
obj.level = 3
obj.save()

# 3. 使用update() 更新 auto_now 字段方法
from datetime import datetime
print("修改前：", models.Author.objects.get(pk=12).update_time)
models.Author.objects.filter(pk=12).update(name="薛定谔")
print("update修改后：", models.Author.objects.get(pk=12).update_time)
models.Author.objects.filter(pk=12).update(name="麦克斯韦", update_time=datetime.now())
print("update修改updatetime后：", models.Author.objects.get(pk=12).update_time)

# 4. 使用save() 更新 auto_now 字段方式
print("修改前：", models.Author.objects.get(pk=12).update_time)
obj = models.Author.objects.get(pk=12)
obj.name = "薛定谔"
obj.save()
print("修改后：", models.Author.objects.get(pk=12).update_time)
```

```
"C:\Program Files\Python3\python.exe" E:/OneDrive/学习/计算机/02-Python/04-Projects/bookportal/ORM_SQL/单表的增删改查.py
修改前： 2019-12-27 13:52:47.427529+00:00
update修改后： 2019-12-27 13:52:47.427529+00:00
update修改updatetime后： 2019-12-27 13:59:21.144025+00:00

修改前： 2019-12-27 14:02:55.353072+00:00
修改后： 2019-12-27 14:03:11.864181+00:00
```

#### 2.3.3. 常用查询语句

```
1.  查询结果为对象列表的语句
    (1) all()
        SQL: models.Author.objects.all()
        RES: 查询所有对象
        
    (2) filter()
        SQL: models.Author.objects.filter(level=6)
        RES: 查询符合条件的对象，可以跟多个条件
        
    (3) exclude()
        SQL: models.Author.objects.exclude(level=6)
             models.Author.objects.all().exclude(level=6)
             models.Author.objects.filter(level=6).exclude(pk=3)
        RES: 从查询结果(对象列表)中排除符合条件的对象，.all() 加不加没区别
        
    (4) order_by()
        SQL: models.Author.objects.order_by("level", "id")
             models.Author.objects.filter(level=6).exclude(pk=3).order_by("-id")
        RES: 可以指定多个字段名称，默认正序排列，加"-"表示倒序
             
    (5) reverse()
        SQL: models.Author.objects.order_by("pk").reverse()
        RES: 只对执行过order_by()的语句有效，未执行order_by()的语句不能反转
        
    (6) values()
        SQL: models.Author.objects.values()
             models.Author.objects.filter(level=6).values("id", "name")
        RES: 每个对象是列表中的一个元素，每个对象都是一个字典，字段名为key，属性为value
             未指定字段名的情况，获取对象的所有字段，涉及字段名的情况下，仅获取对应的字段值
    
    (7) values_list()
        SQL: models.Author.objects.values_list()
             models.Author.objects.filter(level=6).values_list("id", "name")
        RES: 每个对象是列表中的一个元素，每个对象都是一个元组
             未指定字段名的情况，获取对象的所有字段，涉及字段名的情况下，仅获取对应的字段值
    
    (8) distinct()
        SQL: models.Author.objects.values("level").distinct()
        RES: 对结果集去重，一般配合values()或者values_list()使用
        
2.  查询结果为对象的语句
    (1) get()
        SQL: models.Author.objects.get(pk=1)
        RES: 只能查数据库中唯一存在的数据
             当查询结果为多个时报错：books.models.MultipleObjectsReturned
             当查询结果为零个时报错：books.models.DoesNotExist
    
    (2) first()
        SQL: models.Author.objects.first()
             models.Author.objects.filter(level=6).values("pk", "name").first()
        RES: 查询对象列表中第一个元素
    
    (3) last()
        SQL: models.Author.objects.last()
             models.Author.objects.filter(level=6).values("pk", "name").last()
        RES: 查询对象列表中最后一个元素
    
3.  查询结果为数字的语句
    (1) count()
        SQL: models.Author.objects.count()
             models.Author.objects.filter(level=6).count()
        RES: 查询结果集中元素的数量
        
4.  查询结果为布尔值的语句
    (1) exists()
        SQL: models.Author.objects.exists()
             models.Author.objects.filter(level=9).exists()
        RES: 如果结果集不为空，返回True，反之返回False
```

#### 2.3.4. 常用的过滤条件

```
1.  比较的条件
    level=6         # 等于
    level__gt=6     # 大于
    level__gte=6    # 大于等于
    level__lt=6     # 小于
    level__lte=6    # 小于等于
    
2.  范围
    level__in=[1, 3, 6]     # 值在列表中
    level__range=[1, 6]     # 值在闭区间中
    
3.  字符串相似度
    name__contains='abc'       # 包含
    name__icontains='abc'      # 包含，忽略大小写  
    name__startswith='abc'     # 判断开头
    name__istartswith='abc'    # 判断开头，忽略大小写
    name__endswith='abc'       # 判断结尾
    name__iendswith='abc'      # 判断结尾，忽略大小写
    
    hire__year='2020'          # 判断年份，月份和日期采用contain判断
    
    addr__isnull=False         # 判断字段为空
```

### 2.4. 复杂操作

测试数据和表结构：

```python
# models.py
from django.db import models


class MinCharField(models.Field):
    """
    定义 char 类型的字符串，性能更好
    """
    def __init__(self, max_length, *args, **kwargs):
        self.max_length = max_length
        super().__init__(max_length=max_length, *args, **kwargs)

    def db_type(self, connection):
        return 'char(%s)' % self.max_length


class TinyInt(models.Field):
    """
    定义 tinyint 整形
    """
    def db_type(self, connection):
        return 'tinyint'


class Publisher(models.Model):
    name = MinCharField(max_length=64, unique=True, db_index=True)
    insert_time = models.DateTimeField(auto_now_add=True)
    update_time = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name


class Book(models.Model):
    id = MinCharField(max_length=15, primary_key=True)
    name = MinCharField(max_length=64, db_index=True)
    published_time = models.DateField()
    price = models.DecimalField(max_digits=5, decimal_places=2, db_index=True)
    pub = models.ForeignKey("Publisher", on_delete=models.CASCADE)
    insert_time = models.DateTimeField(auto_now_add=True)
    update_time = models.DateTimeField(auto_now=True)
    author = models.ManyToManyField("Author")

    def __str__(self):
        return self.name


class Author(models.Model):
    name = MinCharField(max_length=15, db_index=True)
    level = TinyInt()
    insert_time = models.DateTimeField(auto_now_add=True)
    update_time = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name
```

```sql
INSERT INTO `books_author` VALUES (1,'霍金',8,'2019-12-22 10:30:10.000000','2019-12-22 10:30:18.000000'),(2,'哥白尼',7,'2019-12-22 10:30:14.000000','2019-12-22 10:30:20.000000'),(3,'辰东',2,'2019-12-22 10:30:16.000000','2019-12-22 10:30:21.000000'),(4,'天蚕土豆',4,'2019-12-22 10:30:17.000000','2019-12-22 10:30:22.000000'),(12,'薛定谔',6,'2019-12-27 13:21:40.266421','2019-12-27 14:03:11.864181'),(13,'爱因斯坦',6,'2019-12-28 03:13:25.231753','2019-12-28 03:13:25.232734'),(14,'麦克斯韦',8,'2019-12-28 03:13:32.387465','2019-12-28 03:13:32.388462'),(15,'泡利',3,'2019-12-28 03:13:49.698349','2019-12-28 03:17:24.309812'),(16,'杨振宁',9,'2019-12-28 03:14:02.152823','2019-12-28 03:17:37.084031'),(17,'玛丽·居里',1,'2019-12-28 03:14:19.475374','2019-12-28 03:14:19.476372');
INSERT INTO `books_book` VALUES ('SN23905102343','天体运行论','2018-01-31',99.99,'2019-12-22 06:28:08.614196','2019-12-22 06:28:08.614196',6),('SN23905102346','玄幻小说写作进阶','2019-12-28',49.99,'2019-12-29 11:58:29.435495','2019-12-29 11:58:29.435495',7),('SN23905883511','时间简史','2019-11-30',109.89,'2019-12-22 08:33:02.301461','2019-12-22 08:33:02.301461',6),('SN39234201232','遮天','2019-12-20',49.99,'2019-12-22 06:49:12.252215','2019-12-27 13:43:07.029337',7),('SN39234201233','玄幻小说写作入门','2015-12-29',49.99,'2019-12-22 08:35:59.899601','2019-12-22 08:35:59.899601',8);
INSERT INTO `books_book_author` VALUES (29,'SN23905102343',2),(34,'SN23905102346',3),(35,'SN23905102346',4),(26,'SN23905883511',1),(33,'SN39234201232',3),(31,'SN39234201233',3),(32,'SN39234201233',4);
INSERT INTO `books_publisher` VALUES (6,'中央民族大学出版社','2019-12-21 15:32:03.696357','2019-12-21 15:32:03.696357'),(7,'北京年鉴社出版','2019-12-21 15:32:17.300424','2019-12-21 15:32:17.300424'),(8,'北京工业出版社','2019-12-21 15:32:20.903537','2019-12-21 15:32:20.903537'),(9,'合肥工业出版社','2019-12-26 14:19:23.007496','2019-12-26 14:19:23.008492'),(10,'北京大学出版社','2019-12-26 15:07:56.501879','2019-12-26 15:07:56.502874'),(11,'北京航空航天大学出版社','2019-12-26 15:08:05.788787','2019-12-26 15:08:05.788787'),(12,'清华大学出版社','2019-12-26 15:08:13.255748','2019-12-26 15:08:13.255748');
```

#### 2.4.1. 一对多查询

一对多查询，其实就是通过外键连接的两张表之间的联表查询，原生SQL语句操作比较简洁，使用左右内三种连接方式就可以实现。在ORM中，外键联表查询实现方式比较繁琐，分为正向查询和反向查询两种。正向查询就是指从子表查父表信息，反向查询只通过父表查子表信息。

```
1.  正向查询：Book --> Publisher
    (1) 查询《时间简史》的出版社
        obj = models.Book.objects.get(name="时间简史").pub  # object
    
    (2) 查询 中央民族大学出版社 出版书籍
        (a) 子查询
            obj = models.Book.objects.filter(pub=models.Publisher.objects.get(name="中央民族大学出版社"))  # QuerySet
        
        (b) 联表查询(field__name表示外键字段)
            obj = models.Book.objects.filter(pub__name="中央民族大学出版社")  # QuerySet
    

2.  反向查询：Publisher --> Book
    (1) 查询《时间简史》的出版社
        属性的优先级：related_query_name__field > related_name__field > 表名称__field
        (a) 当book表的pub字段没有设置 related_query_name 和 related_name 时
            obj = models.Publisher.objects.filter(book__name="时间简史")  # QuerySet
            
        (b) 当book表的pub字段设置 related_name=books 时
            obj = models.Publisher.objects.filter(books__name="时间简史")  # QuerySet

        (c) 当book表的pub字段设置 related_query_name=book_r 时
            obj = models.Publisher.objects.filter(book_r__name="时间简史")  # QuerySet
        

    (2) 查询 中央民族大学出版社 出版书籍
        属性优先级：related_name > 表名称_set
        (a) 当book表的pub字段没有设置 related_name 时，使用默认的 book_set
            obj = models.Publisher.objects.get(name="中央民族大学出版社").book_set
            print(obj, type(obj))               # RelatedManager
            print(obj.all(), type(obj.all()))   # QuerySet

        (b) 当book表的pub字段设置 related_name="books" 时，book_set 无法使用，需要使用 books
            obj = models.Publisher.objects.get(name="中央民族大学出版社").books.all()  # QuerySet
```

#### 2.4.2. 多对多查询

多对多查询，涉及三张表之间的查询，查询的结果集为关系管理对象。

```
1.  正向查询 Book --> Author
    (1) 查询 玄幻小说写作入门 的作者
        ret = models.Book.objects.get(name="玄幻小说写作入门").author.all()
        print(ret, type(ret))
        
    (2) 查询 辰东 写的书籍
        ret = models.Book.objects.filter(author__name="辰东")
        print(ret, type(ret))

2.  反向查询 Author --> Book
    (1) 查询 玄幻小说写作入门 的作者
        ret = models.Author.objects.filter(book__name="玄幻小说写作入门")
        print(ret, type(ret))

    (2) 查询 辰东 写的书籍
        ret = models.Author.objects.get(name="辰东").book_set.all()
        print(ret, type(ret))

3.  反向查询 Author --> Book
    在books表的 author 字段增加：related_name="books", related_query_name="book_r"
    (1) 查询 玄幻小说写作入门 的作者
        ret = models.Author.objects.filter(book_r__name="玄幻小说写作入门")
        print(ret, type(ret))
        
    (2) 查询 辰东 写的书籍
        ret = models.Author.objects.get(name="辰东").books.all()
        print(ret, type(ret))
```

#### 2.4.3. 一对多增删改

```
1.  删除
    (1) 删除子表(book)中数据
        models.Book.objects.filter(name="遮天").delete()
        
    (2) 删除父表(publisher)中数据
        因为设置 book 中的 pub 属性 on_delete=models.CASCADE，会造成级联删除
        models.Publisher.objects.filter(name="北京工业出版社").delete()
        
2.  增加
    (1) 使用 pub_id 来指定出版社的主键
        data = ('SN39234201232', '遮天', 49.99, '2019-12-20', 7)
        models.Book.objects.create(id=data[0], name=data[1], price=data[2], published_time=data[3], pub_id=data[4])
    
    (2) 使用 publisher 对象做外键关联字段
        pub_obj = models.Publisher.objects.get(name="清华大学出版社")
        data = ('SN39234201233', '玄幻小说写作入门', 49.99, '2015-12-29', pub_obj)
        obj = models.Book.objects.create(id=data[0], name=data[1], price=data[2], published_time=data[3], pub=pub_obj)

3.  修改
    非外键字段修改同单表字段修改方式一致，此次仅针对外键字段修改：
    (1) 直接指定 pub_id
        from django.utils import timezone
        models.Book.objects.filter(pk="SN39234201233").update(pub_id=11, update_time=timezone.now())

    (2) 使用对象更新 pub 
        from django.utils import timezone
        pub_obj = models.Publisher.objects.get(name="北京年鉴社出版")
        models.Book.objects.filter(pk="SN39234201233").update(pub=pub_obj, update_time=timezone.now())
```

#### 2.4.4. 多对多增删改

```
django 中的多对多关系中原始的两张表之间没有依赖关系，因此要通过手动管理第三张表中的数据
1.  新增多对多关系: add()
    relate_obj = models.Book.objects.get(name="玄幻小说写作入门").author  # 多对多关系管理对象
    author_objs = [models.Author.objects.get(name="辰东"), models.Author.objects.get(name="天蚕土豆")]
    relate_obj.add(*author_objs)  # 可以是 obj 也可以是 pk，如：relate_obj.add(1)
    
2.  更新多对多关系: set()
    relate_obj = models.Book.objects.get(name="玄幻小说写作入门").author
    relate_obj.set((models.Author.objects.get(name="辰东"),))  # 传递可迭代对象
    
3.  移除多余的对应关系: remove()
    relate_obj = models.Book.objects.get(name="玄幻小说写作入门").author
    relate_obj.remove(models.Author.objects.get(name="辰东")) 

4.  清空对应关系: clear()
    relate_obj = models.Book.objects.get(name="玄幻小说写作入门").author
    relate_obj.clear()
```

#### 2.4.5. 分组与聚合

```
1.  聚合函数
    from django.db.models import Avg, Min, Max, Count
    ret = models.Book.objects.aggregate(Avg("price"), Min("price"), Max("price"), Count("price"))
    print(ret)
    ---
    {'price__avg': 71.97, 'price__min': Decimal('49.99'), 'price__max': Decimal('109.89'), 'price__count': 5} <class 'dict'>
    
2.  分组方式
    orm 中分组方式比较繁琐：取对象列表的 values --> 使用分组函数annotate --> 使用values拼接结果:
    
    ret = models.Book.objects.values("pub__name").annotate(pub_count=Count("pub__name")).values("pub__name", "pub_count")
    print(ret, type(ret))
    ---
    <QuerySet [{'pub__name': '中央民族大学出版社', 'pub_count': 2}, {'pub__name': '北京年鉴社出版', 'pub_count': 3}]> <class 'django.db.models.query.QuerySet'>
```

#### 2.4.6. F & Q 查询

```
1.  F查询
    之前使用的filter和get条件，都是和确定的变量进行比较，
    如果要和这个对象其它字段比较的话，就得先获取要比较的值，然后再用原有的方式去操作,
    如查询销量大于剩余库存的数据、价格在当前基础上增加10块钱等...
    
    (1) 案例：中央民族大学出版社 的书籍统一降价10元：
        (1) 方式一:
            objs = models.Book.objects.filter(pub__name="中央民族大学出版社")
            for obj in objs:
                current_price = obj.price
                obj.price = current_price - 10
                obj.save()
                
        (2) 使用F查询
            from django.db.models import F
            models.Book.objects.filter(pub__name="中央民族大学出版社").update(price=F("price")-10, update_time=timezone.now())
            
    (2) 案例：中央民族大学出版社 的书籍统一修改名称：
        直接使用字符串拼接 F("name")+"(第一版)" ，存在问题，需要使用 Concat
        from django.db.models import F, Value
        from django.db.models.functions import Concat
        models.Book.objects.filter(pub__name="中央民族大学出版社").update(name=Concat(F("name"), Value("(第一版)")), update_time=timezone.now())
    
2.  Q查询
    之前使用的filter和get条件是使用 AND 连接多个条件的，当涉及到 或 和 非 就需要Q查询：
    & 与，| 或，~ 非
    (1) 案例：出版社为 北京年鉴社出版 且 价格不超过50元的书籍
        models.Book.objects.filter(Q(pub__name="北京年鉴社出版") & Q(price__lte=50))
        models.Book.objects.filter(pub__name="北京年鉴社出版", price__lte=50) 
        
    (2) 案例：辰东或者土豆写的书
        models.Book.objects.filter(Q(author__name="辰东") | Q(author__name="天蚕土豆"))
```

### 2.5. 事务

在执行一组关联的SQL语句时，为了确保原子性，通常需要使用事务来约束，方法如下：

```python
from django.db import transaction

try:
    with transaction.atomic():
        models.Book.objects.filter(name="玄幻小说写作进阶").update(price=55)
        models.Publisher.objects.create(name="清华大学出版社")
        obj = models.Publisher.objects.get(name="清华大学出版社")
        models.Book.objects.filter(name="玄幻小说写作进阶").update(pub=obj)
        models.Book.objects.get(name="玄幻小说写作")
except Exception as e:
    print(e)
```

### 2.6. 其它

#### 2.6.1. 控制台输出SQL语句

```
# settings.py 中增加以下配置
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'handlers': {
        'console':{
            'level':'DEBUG',
            'class':'logging.StreamHandler',
        },
    },
    'loggers': {
        'django.db.backends': {
            'handlers': ['console'],
            'propagate': True,
            'level':'DEBUG',
        },
    }
}
```
