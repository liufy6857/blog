---
title: "08-2-2-路由 视图 模板"
date: 2019-12-25T04:36:18+00:00
lastmod: 2019-12-25T04:36:18+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "seeyqh"
yuque_url: "https://www.yuque.com/duduniao/python/seeyqh"
weight: 26
---
## 1. 路由

### 1.1. 路由的概述

#### 1.1.1. 路由的格式

```
# urls.py Django 1.x
from django.conf.urls import url
from app import views

urlpatterns = [
    url(regex,func,name),  # 正则表达式匹配URL，func为视图view中的函数，name为别名
    url(regex,include(urls,namespace)) # 正则表达式匹配URL，include实现路由分发
]

# Django 2.x 写法略有不同：https://kinegratii.github.io/2017/09/25/django2-url-path/
```

#### 1.1.2. 路由的匹配方式

```
在urlpatterns列表中，从上到下进行url匹配，直到匹配到合适的内容则执行对应的视图函数
如果匹配到的路由存在下一级路由，则进入下一级urls.py(APP目录下)文件
匹配不到则返回404
```

### 1.2. 分组和命名分组

django的路由中url配置分为两种，一种是静态路由，一种是动态路由。静态路由是指没有涉及到正则表达式的URL匹配格式，动态路由是涉及到正则表达式的路由，正则表达式的路由涉及到正则表达式的分组和命名分组。

```
分组是以正则表达式中的 () 来实现的，() 中捕获的内容作为位置参数传递给视图函数
命名分组是以正则表达式中的 (?P<name>) 来实现的，() 中捕获的内容作为关键字参数传递给视图函数
```

```python
# urls.py
urlpatterns = [
    url(r'^publisher/login/$', views.login),  # 静态路由
    url(r'^publisher/login/(\d+)/(\w+)/$', views.login),  # 动态路由，分组
    url(r'^publisher/login/(?P<name>\w+)/(?P<id>\d+)/$', views.login),  # 动态路由，命名分组
]

# views.py
from django.http.response import JsonResponse
def login(request, *args, **kwargs):
    ret = {"args": args, "kwargs": kwargs}
    return JsonResponse(ret)
```

![image.png](img_001.webp)

![image.png](img_002.webp)

### 1.3. 路由分发

当一个django中存在多个app的时候，为了方便多人协作开发，不通的开发人员写不同的app，每个人在自己负责的app中写 urls.py。项目的urls.py根据请求的url将不同的请求路由到不同app的urls.py中，再根据各个app中urls.py中的路由规则去处理。

```python
# 项目的 urls.py
from django.conf.urls import url, include
urlpatterns = [
    url(r'^publisher/', include('publisher.urls')),
]

# app的urls.py
from django.conf.urls import url
from publisher import views

urlpatterns = [    # 因为根路由中以 publisher/ 结尾，所以app中不能再以/开头
    url(r'^$', views.publisher),
    url(r'^add/$', views.publisher_add),
    url(r'^del/', views.publisher_del),
    url(r'^edit/', views.publisher_edit),
    url(r'^login/$', views.login),
    url(r'^login/(\d+)/(\w+)/$', views.login),
    url(r'^login/(?P<name>\w+)/(?P<id>\d+)/$', views.login),
]
```

### 1.4. URL的别名和反向解析

URL命名是指对路由系统中个URL取别名，不能与命名分组搞混淆。URL取了别名后，其它位置(py文件和模板)直接引用整个别名即可，避免修改一个URL导致，模板和.py文件中都要进行调整和修改。

#### 1.4.1. 静态路由

```python
# 无论 urls.py 中路由的正则部分如何变化，只要name不变，使用 name 作反向解析的代码就不会受到影响

# app 中 urls.py
urlpatterns = [    # 因为根路由中以 / 结尾，所以app中不能再以/开头
    url(r'^$', views.publisher, name="pub_root"),  # pub_root = ^publisher/$
]

# .py 文件对静态路由别名的反向解析
from django.shortcuts import render, redirect, reverse # shortcuts中的reverse是从 django.urls 中导入的
return redirect(reverse("pub_root")) # 将 return redirect("/publisher/") 替换为反向解析别名的方式

# 模板中对静态路由别名的反向解析
{% url 'pub_root' %} 
```

#### 1.4.2. 分组

```python
# 无论 urls.py 中路由的正则部分如何变化，只要name不变，使用 name 作反向解析的代码就不会受到影响
# 分组的动态url在调用的时候，需要传递位置参数

# app 中 urls.py
urlpatterns = [    # 因为根路由中以 publisher/ 结尾，所以app中不能再以/开头
    url(r'^login/(\d+)/(\w+)/$', views.login, name="login_1"),  # 带分组的动态路由
]

# .py 文件中
from django.shortcuts import render, redirect, reverse
data = reverse("login_1", args=["54321", "hello"])  # args为一个可迭代的对象，如元组或列表

# .template文件中
{% url "login_1" "12345" "abcde" %}
```

#### 1.4.3. 命名分组

```python
# 无论 urls.py 中路由的正则部分如何变化，只要name不变，使用 name 作反向解析的代码就不会受到影响
# 分组的动态url在调用的时候，需要传递关键字参数
# 关键字传参也可用使用位置参数代替，不过使用位置参数时需要注意顺序，而关键字传参不需要固定顺序

# app 中 urls.py
urlpatterns = [    # 因为根路由中以 publisher/ 结尾，所以app中不能再以/开头
    url(r'^login/(?P<name>\w+)/(?P<id>\d+)/$', views.login, name="login_2"),  # 带命名分组的动态路由
]

# .py 文件中
from django.shortcuts import render, redirect, reverse
data1 = reverse("login_2", args=["hello", "54321"])
data2 = reverse("login_2", kwargs={"id": "54321", "name": "hello"})

# .template文件中
{% url "login_2" "abcde" "12345"  %}
{% url "login_2" id="12345" name="abcde" %}
```

- 命名分组的案例

```python
# views
from django.conf.urls import url, include
urlpatterns = [
    url(r'^publisher/', include('publisher.urls')),
]

# publisher.urls
from django.conf.urls import url
from publisher import views
urlpatterns = [
    url(r'^login/(?P<name>\w+)/(?P<id>\d+)/$', views.login, name="login_2"),
]

# views.py
def login(request, *args, **kwargs):
    data1 = reverse("login_2", args=["hello", "54321"])
    data2 = reverse("login_2", kwargs={"id": "54321", "name": "hello"})
    return render(request, "publisher/login.html", {"data1": data1, "data2": data2})
```

```html
<!-- login.html -->
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
</head>
<body>
<p>template中: {% url "login_2" "abcde" "12345"  %}</p>
<p>template中: {% url "login_2" id="12345" name="abcde" %}</p>
<p>views.py中: {{ data1 }}</p>
<p>views.py中: {{ data2 }}</p>
</body>
</html>
```

![image.png](img_003.webp)

### 1.5. 名称空间

当一个django中包含了多个APP时，通常采用路由分发的方式来区分不同APP的请求，不同的请求使用不同的URL别名，然而不同APP之间别名很容易冲突，为了避免这情况，采用名称空间对不同APP进行区分。

```python
# 项目的urls.py
urlpatterns = [
    url(r'^books/', include('books.urls', namespace="books")); # 使用namespace做区分
    url(r'^admin/', include('admin.urls', namespace="admin"));
]

# 视图文件中的使用：
def publisher_del(request, pk):
    ret = models.Publisher.objects.filter(pk=pk).exists()
    if ret: models.Publisher.objects.get(pk=pk).delete()
    return redirect(reverse("books:publisher"))  # 使用reverse("namespace:name") 解析

# 模板文件中的使用:
<td>
    <a href="{% url 'books:publisher_edit' publisher.pk %}" class="btn btn-warning btn-xs">修改</a>
    <a href="{% url 'books:publisher_del' publisher.pk %}" class="btn btn-danger btn-xs">删除</a>
</td>
```

---

## 2. 视图

### 2.1. CBV & FBV

#### 2.1.1. 概念

```
CBV: class base view, 基于类的视图。用类的方式来编写视图函数
FBV: function base view, 基于函数的视图。用函数的方式来编写视图
```

#### 2.1.2. CBV写法

- 模板格式

```python
# CBV 的编写方式
# urls.py
from publisher import views
urlpatterns = [
    url(r'regexp', views.PublisherEdit.as_view()),
]

# views.py
from django.view import View
from django.shortcuts render
class PublisherEdit(View):
    http_method_names = ["get", "post"] # 限定请求的方式，注意小写
    def get(self,request,*args,**kwargs):
        return response
    def post(self,request,*args,**kwargs):
        return response
```

- 调用逻辑

```
1.	1.  加载 urls.py 过程
    (1) 在加载urls.py时，执行 views.PublisherEdit.as_view()
    (2) 由于PublisherEdit没有as_view()方法，所以执行父类中的 as_view()
    (3) as_view() 是个类的闭包方法，其中定义了一个 view 函数，执行 as_view() 返回 view
    (4) 因此 views.PublisherEdit.as_view() 转换为函数 view 的地址，与FBV类似

2.  处理请求
    (1) 执行urls中的 view 函数
        def view(request, *args, **kwargs):
            self = cls(**initkwargs)
            if hasattr(self, 'get') and not hasattr(self, 'head'):
                self.head = self.get
            self.request = request
            self.args = args
            self.kwargs = kwargs
            return self.dispatch(request, *args, **kwargs)
        ---
        # 重点关注：
            self = cls(**initkwargs)  # 实例化了一个对象，而这个 cls 是 PublisherEdit 
            self.request = request    # 后期可在PublisherEdit的实例方法中调用 self.request
            self.args = args
            self.kwargs = kwargs
            如果没有head请求的方法，则使用get方法处理head请求
            
    (2) 执行 dispatch(request, *args, **kwargs)
        def dispatch(self, request, *args, **kwargs):
            if request.method.lower() in self.http_method_names:
                handler = getattr(self, request.method.lower(), self.http_method_not_allowed)
            else:
                handler = self.http_method_not_allowed
            return handler(request, *args, **kwargs)
        ---
        # 重点关注：
            request.method.lower() 就是小写的请求方法名称的字符串，判断请求方式是否允许
            self.http_method_not_allowed  不允许访问的处理方法
            getattr() 此处用了反射，如果反射的方法在实例中存在，则返回该方法的地址，否则不允许访问
            如果请求允许，则执行被反射成功的函数，如 self.get(),self.post() 等
    
    (3) 由get方法情况，禁止head请求
        在前端的负载均衡器，如nginx中设置请求方法限定
        在CBV中改写类属性 http_method_not_allowed ，去掉其中的 head 
```

- 使用 CBV 方式改写 Publisher中的 publisher_edit

```python
# urls.py
urlpatterns = [
    url(r'^edit/', views.PublisherEdit.as_view()),
]

# view.py
class PublisherEdit(View):
    def get(self, request, *args, **kwargs):
        pk = request.GET.get("id")
        obj = models.Publisher.objects.get(pk=pk)
        return render(request, "publisher/edit.html", {"obj": obj})

    def post(self,request, *args, **kwargs):
        pk = request.GET.get("id")
        obj = models.Publisher.objects.get(pk=pk)
        new_name = request.POST.get("publish_name")
        if pk and new_name:
            obj.name = new_name
            obj.save()
            return redirect(reverse("pub_root"))
        return render(request, "publisher/edit.html", {"obj": obj})
```

### 2.2. 装饰器

```python
# 装饰器函数
def timer(func):
    @wraps(func)
    def inner(*args, **kwargs):
        start = time.time()
        ret = func(*args, **kwargs)
        stop = time.time()
        print("%s 执行花了 %s 秒" % (func.__name__, stop-start))
        return ret
    return inner
```

#### 2.2.1. 给FBV加装饰器

```python
# FBV 加装饰器的方式和普通函数一致，直接加在函数上面即可
@timer
def publisher(request, error=''):
    obj_list = models.Publisher.objects.all()
    return render(request, "publisher/index.html", {"objs": obj_list, "error": error})
```

![image.png](img_004.webp)

#### 2.2.2. 给CBV加装饰器

- 加在请求方法的函数上

```python
# 直接使用timer装饰内部的实例方法
class PublisherEdit(View):
    @timer
    def get(self, request, *args, **kwargs):
        pk = request.GET.get("id")
        obj = models.Publisher.objects.get(pk=pk)
        return render(request, "publisher/edit.html", {"obj": obj})
    
```

![image.png](img_005.webp)

```python
# 使用专门的请求方法装饰器
from django.utils.decorators import method_decorator
class PublisherEdit(View):
    @method_decorator(timer)
    def get(self, request, *args, **kwargs):
        pk = request.GET.get("id")
        obj = models.Publisher.objects.get(pk=pk)
        return render(request, "publisher/edit.html", {"obj": obj})
```

![image.png](img_006.webp)

- 在dispatch上加装饰器

```python
# 这种方式相对于上一种方式，能对所有的请求方式生效
class PublisherEdit(View):
    @method_decorator(timer)
    def dispatch(self, request, *args, **kwargs):
        ret = super().dispatch(request, *args, **kwargs)
        return ret
    
    def get(self, request, *args, **kwargs):
        pk = request.GET.get("id")
        obj = models.Publisher.objects.get(pk=pk)
        return render(request, "publisher/edit.html", {"obj": obj})
```

```python
# 这种装饰器虽然加在了类上，但是还是指定装饰了 dispatch 函数
# 与直接加在 dispatch 上效果一致
@method_decorator(timer, name='dispatch')
class PublisherEdit(View):
    def get(self, request, *args, **kwargs):
        pk = request.GET.get("id")
        obj = models.Publisher.objects.get(pk=pk)
        return render(request, "publisher/edit.html", {"obj": obj})
```

![image.png](img_007.webp)

- 加在类上的装饰器

```python
# 需要对多少种方法加装饰器则增加多少层装饰器。不常用
@method_decorator(timer, name='post')
@method_decorator(timer, name='get')
class PublisherEdit(View):
    def get(self, request, *args, **kwargs):
        pk = request.GET.get("id")
        obj = models.Publisher.objects.get(pk=pk)
        return render(request, "publisher/edit.html", {"obj": obj})

    def post(self,request, *args, **kwargs):
        pk = request.GET.get("id")
        obj = models.Publisher.objects.get(pk=pk)
        new_name = request.POST.get("publish_name")
        if pk and new_name:
            obj.name = new_name
            obj.save()
            return redirect(reverse("pub_root"))
        return render(request, "publisher/edit.html", {"obj": obj})
```

### 2.3. 请求和响应

#### 2.3.1. 请求字段解析

```
1.  属性
    request.method          请求方式
    request.GET             url上携带的参数，而不是GET请求提交的参数
    request.POST            post请求提交的参数  表单的编码类型必须为 urlencode
    request.path_info       路径信息 ，不包含IP和端口 也不包含参数
    request.COOKIES         cookie的信息，以键值对存储 
    request.session         session信息
    request.body            请求体，最原始的数据 bytes
    request.FILES           上传的文件   
    request.META            请求头信息，全大写的字段，且请求头中 - 变成了 _ 


2.  方法
    request.get_full_path()     路径信息 ，不包含IP和端口，但是包含参数
    request.is_ajax()           是否是ajax请求
```

```python
class PublisherEdit(View):
    def get(self, request, *args, **kwargs):
        request_info = {
            "request_method": request.method,
            "request_url_args": request.GET,
            "request_url_path": request.path_info,
            "request_url_full_path": request.get_full_path()
        }
        print(request_info)
        pk = request.GET.get("id")
        obj = models.Publisher.objects.get(pk=pk)
        return render(request, "publisher/edit.html", {"obj": obj})
```

![image.png](img_008.webp)

#### 2.3.2. 响应

```
from django.shortcuts import HttpResponse, render, redirect
from django.http.response import JsonResponse

HttResopnse(string)  # 直接返回字符串
JsonResponse(data, safe=False)  # 返回json字符串，做后端是使用。当data为非字典格式时，需要指定safe=False
render(request, "template_file", {key: value})  # 传回渲染后的html模板页
redirect(URL) # 临时重定向
```

---

## 3. 模板

### 3.1. 语法

django 的模板中有两种语法：{{ var }} {% code%}：

- {{ var }} 表示变量，如for循环中的变量，或者从视图函数中传递过来的变量
- {{ code }} 表示逻辑代码块，如 for 循环，url 反向解析，if 条件判断等

#### 3.1.1. 常用标签

```
1.  for循环
    (1) 遍历数组 var 中的内容
        {% for i in var %}
        ......
        {% endfor %}
        
    (2) 遍历数组 var 中的内容，如果var为空，则执行 {% empty %} 中内容
        {% for i in var %}
        ......
        {% empty %}
        ......
        {% endfor %}
    (3) for循环中的特殊变量
        {{ forloop.counter }}               当前取值次数，从1开始顺序计数
        {{ forloop.counter0 }}              当前取值次数，从0开始顺序计数
        {{ forloop.revcounter }}            当前取值次数，记录剩余循环次数，结束值为1
        {{ forloop.revcounter0 }}           当前取值次数，记录剩余循环次数，结束值为0
        {{ forloop.first }}                 当前循环次数为1时返回True
        {{ forloop.last}}                   当前为最后一次循环时返回True
        {{ forloop.parentloop }}            获取父层循环对象
        
2.  if条件判断
    (1) 语法格式，elif 和 else 可选
        {% if condition %}
        ......
        {% elif condition %}
        ......
        {% else %}
        ......
        {% endif %}
    (2) 支持的条件判断符
        ==  !=  >  >=  <  <= 
        is  is not
        in  not in
        or  and

3.  csrf_token 防跨站请求
    一般在表单中写 {% csrf_token %}

4.  with 定义临时变量，作用域为 with 语句块内部
    {% with var=xxxx %}
    
    {% endwith %}

5.  注释
    {# ... #}
    
6.  url反向解析
		{% url 'name' %}
    {% url 'name' args %}
    {% url 'namespace:name' args %}  # 带名称空间的URL反向解析和参数传递
```

#### 3.1.2. 案例

```python
# views.py
def publisher(request):
    publishers = models.Publisher.objects.all()
    return render(request, "books/publisher.html", {"publishers": publishers})
```

```python
# books/publisher.html
{% for publisher in publishers %}
    <tr>
        <td>{{ forloop.counter }}</td>
        <td>{{ publisher.name }}</td>
        <td>{{ publisher.insert_time }}</td>
        <td>{{ publisher.update_time }}</td>
        <td>
            <a href="{% url 'books:publisher_edit' publisher.pk %}" class="btn btn-warning btn-xs">修改</a>
            <a href="{% url 'books:publisher_del' publisher.pk %}" class="btn btn-danger btn-xs">删除</a>
        </td>
    </tr>
{% endfor %}
```

```python
# 此处使用了条件判断，条件成立则增加 selected 属性
<select class="selectpicker show-menu-arrow form-control" multiple name="book_author">
    {% for author in authors %}
        <option value="{{ author.pk }}" {% if author in book.author.all %} selected {% endif %} >
            {{ author.name }}
        </option>
    {% endfor %}
</select>
```

### 3.2. 变量的方法和属性

django的模板中，对变量的属性和方法进行调用时，都是采用 var.name 的方式，即调用方式时，不需要加括号。支持索引、字典、对象的属性、对象的方法四种调用，当发生冲突时，按以下优先级寻找：

- 以字典的方式去寻找值
- 以对象的属性或者方法来获取值
- 以索引的方式来取值
- 以上三种方式均为获取到值，返回None

常见的写法有：

```python
# var = [1,2,3,4,5]
{{ var.0 }} # 获取索引为0的值，即var[0]，但是模板中的 var.index 不支持负数索引

# var = {"k1": "v1"}
{{ var.k1 }} # 获取key为k1的value值

# var = {"k1": "v1"}
{{ var.k1.upper }} # 调用 "v1" 的内置方法 upper()
```

### 3.3. 过滤器

#### 3.3.1. 常见内置过滤器

```
1.  add
    format: {{ var| add:value }}
    man:    python先判断是否为Int类型数据，不是Int则转换成int相加
    example:
        <p>{{ my_str|add:100 }}</p>
        <p>{{ my_str|add:"100" }}</p>

2.  大小写转换
    format: {{ var|capfirst }} ; {{ var|lower }} ; {{ var|upper }} ; {{ var|title }}
    man:    capfirst如果传递的参数第一个字符为小写字符，则转换成大写
            lower 将字符串中的大写转为小写; upper 将小写字符转为大写
            title 将每个单词的首字母转为大写
    
3.  center
    format: {{ var|center:num }}
    man:    center中传递的Num为整个字符串长度，超过var长度的部分会以空格替代

4.  cut
    format: {{ var|cut:str }}
    man:    相当于str.replace()函数，将指定字段替换为 '' 
    
5.  date
    format: {{ var|date:format }}
    man:    将时间元组转为指定格式，与{% now %}的区别是,now只能取得当前时间，
            date可以处理任意datetime.datetime格式的时间。
            一般可以用datetime.datetime.now()获取当前时间，然后通过date过滤器进行处理。
            但是针对当前时间 now 更合适
            date字符串含义: https://docs.djangoproject.com/en/1.11/ref/templates/builtins/#date
            时间格式可用通过 settings.py 文件设置全局格式
    example:
            <p>{{ my_date|date:"Y-m-d H:i:s"}}</p>
            <p>{% now "Y-m-d H:i:s" %}</p>

6.  default
    format: {{ var|defalut:str }}  {{ var|defalut_if_none:str }}
    man:    defalut: 当var为空时，包括任意类型的空，返回指定的str，None是空的子集
            defalut_if_none: 当var为None时，返回指定的str
            
7.  escape
    format: {{ value|escape }} ; {{ value|safe }}
    man:    escape:对value转义，仅在 {% autoescape off %} 场景中用
            safe:对value取消转义，将value转为前端能识别的代码

8.  first;last
    format: {{ value|first }} ; {{ value|last }}
    man:    first取第一个字符，last取最后一个字符
    
9.  random
    format: {{ value|random }}
    man: 从序列中随机取值，可以用于样式，颜色的随机切换
    
10. length
    format: {{ value|length }}
    man:    取字符串长度，针对字典和列表取元素个数

11. filesizeformat
    format: {{ value|filesizeformat }}
    man:    返回人类可读的文件大小数据，如value=123456789时，返回117.7MB
    
12. truncatechars
    format: {{ value|truncatechars:num }}
    man:    超过num长度后，将截断字符串尾部，以... 表示，且 ... 也算在 num 长度内
```

#### 3.3.2. 自定义过滤器

```
1. 在project的settings.py 的INSTALLED_APPS中注册APP
2. 在APP目录下创建自定义过滤器目录 templatetags
3. 在templatetags目录下创建自定义过滤器脚本文件
    a. 文件名: xxx.py
    b. 需要的模块: from django import template
    c. 需要的实例: register = template.Library()
    d. 编写过滤器函数
    e. 注册过滤器函数: 
        J 使用装饰器进行注册: @register.filter
        J 使用函数调用进行注册: register.filter(name,func)
4. 模板页导入自定义过滤器的文件名
    {% load my_filter %}
```

```python
from django import template                     ## 导入模块
from django.utils.safestring import mark_safe   ## 导入mark_safe
register=template.Library()                     ## 创建实例，实例名称必须是register
@register.filter(name="safe_center",is_safe=True,needs_autoescape=True)
def safe_center(value,arg,autoescape=True):
    if autoescape:
        return mark_safe(value.center(int(arg)).replace(' ','&nbsp'))
    else:
        return value.center(int(arg)).replace(' ','&nbsp')
@register.filter
def unsafe_center(value,arg):
    return value.center(int(arg)).replace(' ','&nbsp')
'''
	1. @register.filter 用于注册过滤器，只有注册过的过滤器才能被调用
	2. name 为过滤器名字，默认为函数名，可不写
	3. is_safe 表示过滤器 接收 的参数为安全的字符，只针对接收的字符串！一般会写上
	4. needs_autoescape 表示获取当前模板页代码中是否打开了转义，即{% autoescpe on|off %}的值，必要的时候可写上
	5. safe_center() 为真正的过滤器函数，一般接收一到两个参数。
	6. 针对过滤器使用的格式 {{ value|filter:arg }}，value和arg分别对应safe_center()中的前两个参数
	7. 在开启 need_autoescape=True 时，必须要要传递 autoescape=True 的参数，否则无法获取转义状态
	8. 针对过滤器返回结果避免被转义的情况，有三种做法：
		(a) 在模板页使用{% autoescape off %}
		(b) 在模板页使用 safe 过滤器
		(c) 在自定义顾虑器中判断当前环境是否打开转义，如果打开则使用 mark_safe() 标记返回结果为安全的
	9. unsafe_center() 的return 信息在转义环境下，会被自动转义
'''
```

```html
<html>
    {% load my_filter %}
    <h2>自定义过滤器</h2>
    <p>safe_center:    start:{{ my_str | safe_center:40 |safe }}:end</p>
    <p>safe_center:    start:{{ my_str | safe_center:40 }}:end</p>
    {% autoescape off %}
        <p>safe_center:    start:{{ my_str | safe_center:40  }}:end</p>
    {% endautoescape %}
<HR style="border:3 solid #ff0033" width="100%" SIZE=2 />
<p>unsafe_center:  start:{{ my_str | unsafe_center:40 |safe }}:end</p>
    <p>unsafe_center:  start:{{ my_str | unsafe_center:40 }}:end</p>
    {% autoescape off %}
        <p>unsafe_center:  start:{{ my_str | unsafe_center:40  }}:end</p>
    {% endautoescape %}
</html>
```

![image.png](img_009.webp)

### 3.4. 母版和继承

#### 3.4.1. 母版和继承的方式

在实际的模板编写中，网站的不同页面的框架基本一致，都是调用相同的css，js和布局，不同页面只是针对局部就行修改，如下图中的出版社管理和书籍管理，基本一致。因此可用将相同的部分写入到一个html页面，不同的区域使用不同的模板来渲染即可。

![image.png](img_010.webp)

![image.png](img_011.webp)

母版的实现方式：

- 定义一个通用的html模板，如 page_base.html。将其中需要修改的部分挖空，即填充block块:{% block block_name %}{% endblock %}
- 其它用到这个页面框架的模板继承 page_base.html，即 {% extends "books/page_base.html" %}
- 针对需要修改的部分，就行修改，即 {% block block_name %} diff code {% endblock %}

#### 3.4.2. 母版的继承案例

- base_page.html

```html
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="utf-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <meta name="description" content="">
    <meta name="author" content="">
    <link rel="icon" href="../../favicon.ico">
    <title>Dashboard Template for Bootstrap</title>
    <link href="/static/plugins/bootstrap-3.3.7-dist/css/bootstrap.css" rel="stylesheet">
    <link href="/static/css/dashboard.css" rel="stylesheet">
    <script src="/static/plugins/jquery-3.4.1.min.js"></script>
    {% block css-js %}{% endblock %}
</head>

<body>
    <nav class="navbar navbar-inverse navbar-fixed-top">
        <div class="container-fluid">
            <div class="navbar-header">
              <button type="button" class="navbar-toggle collapsed" data-toggle="collapse" data-target="#navbar" aria-expanded="false" aria-controls="navbar">
                <span class="sr-only">Toggle navigation</span>
                <span class="icon-bar"></span>
                <span class="icon-bar"></span>
                <span class="icon-bar"></span>
              </button>
              <a class="navbar-brand" href="#">Project name</a>
            </div>
            <div id="navbar" class="navbar-collapse collapse">
              <ul class="nav navbar-nav navbar-right">
                <li><a href="#">Dashboard</a></li>
                <li><a href="#">Settings</a></li>
                <li><a href="#">Profile</a></li>
                <li><a href="#">Help</a></li>
              </ul>
              <form class="navbar-form navbar-right">
                <input type="text" class="form-control" placeholder="Search...">
              </form>
            </div>
        </div>
    </nav>
    <div class="container-fluid">
      <div class="row">
        <div class="col-sm-3 col-md-2 sidebar">
          <ul class="nav nav-sidebar">
            <li {% block  book-active %}{% endblock %}><a href="{% url 'books:book' %}">书籍管理</a></li>
            <li {% block  publisher-active %}{% endblock %}><a href="{% url 'books:publisher' %}">出版社管理</a></li>
            <li {% block  author-active %}{% endblock %}><a href="{% url 'books:author' %}">作者管理</a></li>
            <li {% block  website-active %}{% endblock %}><a href="#">网站管理</a></li>
          </ul>
        </div>
        <div class="col-sm-9 col-sm-offset-3 col-md-10 col-md-offset-2 main">
            <h1 class="sub-header">{% block content-title %}{% endblock %}</h1>
            {% block table %}{% endblock %}
        </div>
      </div>
    </div>
</body>
</html>
```

- page_table_base.html

```html
{% extends "books/page_base.html" %}
{% block table %}
    <div class="table-responsive">
        <table class="table table-striped">
            <thead>
                <tr>
                    {% block table-head %} {% endblock %}
                </tr>
            </thead>
            <tbody>
                {% block table-body %} {% endblock %}
            </tbody>
        </table>
    </div>
{% endblock %}
```

- book.html

```html
{% extends "books/page_table_base.html" %}

{% block  book-active %}
    class="active"
{% endblock %}

{% block content-title %}
书籍管理 <a href="{% url 'books:book_add' %}" class="btn btn-primary btn-sm">新增书籍</a>
{% endblock %}

{% block table-head %}
    <th>序号</th>
    <th>书籍编号</th>
    <th>书名</th>
    <th>作者</th>
    <th>出版时间</th>
    <th>价格</th>
    <th>出版社</th>
    <th>登记时间</th>
    <th>更新时间</th>
    <th>操作按钮</th>
{% endblock %}

{% block table-body %}
    {% for book in books %}
        <tr>
            <td>{{ forloop.counter }}</td>
            <td>{{ book.id }}</td>
            <td>{{ book.name }}</td>
            <td>{% for author in book.author.all %}{{ author.name }}&nbsp&nbsp{% endfor %}</td>
            <td>{{ book.published_time }}</td>
            <td>{{ book.price }}</td>
            <td>{{ book.pub.name }}</td>
            <td>{{ book.insert_time }}</td>
            <td>{{ book.update_time }}</td>
            <td>
                <a href="{% url 'books:book_edit' book.pk %}" class="btn btn-warning btn-xs">修改</a>
                <a href="{% url 'books:book_del' book.pk %}" class="btn btn-danger btn-xs">删除</a>
            </td>
        </tr>
    {% endfor %}
{% endblock %}
```

- author.html

```html
{% extends "books/page_table_base.html" %}

{% block  author-active %}
    class="active"
{% endblock %}

{% block content-title %}
作者管理 <a href="{% url 'books:author_add' %}" class="btn btn-primary btn-sm">新增作者</a>
{% endblock %}

{% block table-head %}
    <th>序号</th>
    <th>姓名</th>
    <th>会员等级</th>
    <th>注册时间</th>
    <th>更新时间</th>
    <th>操作按钮</th>
{% endblock %}

{% block table-body %}
    {% for author in authors %}
        <tr>
            <td>{{ forloop.counter }}</td>
            <td>{{ author.name }}</td>
            <td>level.{{ author.level }}</td>
            <td>{{ author.insert_time }}</td>
            <td>{{ author.update_time }}</td>
            <td>
                <a href="{% url 'books:author_edit' author.pk %}" class="btn btn-warning btn-xs">修改</a>
                <a href="{% url 'books:author_del' author.pk %}" class="btn btn-danger btn-xs">删除</a>
            </td>
        </tr>
    {% endfor %}
{% endblock %}
```

![image.png](img_012.webp)

![image.png](img_013.webp)
