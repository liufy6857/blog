---
title: "08-2-1-Django环境搭建"
date: 2019-12-18T11:52:02+00:00
lastmod: 2019-12-18T11:52:02+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "np6bxl"
yuque_url: "https://www.yuque.com/duduniao/python/np6bxl"
weight: 25
---
## 1. Django安装

```html
1.	安装django
    pip3 install django  # 安装最新版本的django
    pip3 install django==1.11.26 -i https://pypi.tuna.tsinghua.edu.cn/simple # 安装指定版本

2.	查看django版本
    PS C:\Users\msi-> pip.exe show django
    Name: Django
    Version: 1.11.26
    Summary: A high-level Python Web framework that encourages rapid development and clean, pragmatic design.
    Home-page: https://www.djangoproject.com/
    Author: Django Software Foundation
    Author-email: foundation@djangoproject.com
    License: BSD
    Location: c:\program files\python3\lib\site-packages
    Requires: pytz
    Required-by:

3.	django卸载
    pip3 uninstall django
```

---

## 2. 命令行指令

```html
django-admin startproject project_name  # 创建项目名称
python manage.py startapp app_name      # 创建新的app

python manage.py makemigrations         # 创建数据库差异文件
python manage.py migrate                # 应用数据库差异文件到数据库中

python manage.py runserver # 运行django项目
python manage.py runserver 80 # 运行django项目，监听在80端口
python manage.py runserver 0.0.0.0 80 # 运行django项目，监听在所有主机上所有地址的80端口
```

---

## 3. 目录结构

```html
bookmanager/                            # 项目目录，该目录名称可以随意修改
├── app01                               # app目录，使用 python manage.py startapp app_name 创建
│   ├── admin.py
│   ├── apps.py
│   ├── __init__.py
│   ├── migrations                      # 数据库差异文件
│   │   └── __init__.py
│   ├── models.py                       # 写数据库相关的代码
│   ├── tests.py
│   └── views.py                        # 写项目的业务代码
├── bookmanager                         # 项目目录，该目录名称不可随意修改
│   ├── __init__.py
│   ├── __pycache__
│   │   ├── __init__.cpython-37.pyc
│   │   └── settings.cpython-37.pyc
│   ├── settings.py                     # 项目的总配置文件
│   ├── urls.py                         # 项目的总路由文件
│   └── wsgi.py
└── manage.py                           # 入口函数文件，用于执行各种命令，如运行django项目
```

---

## 4. 配置项

```python
import os
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  ## 项目路径
SECRET_KEY = '(=lc9+@ilfr91w%$_ct3m281g)vc7-l6p$oi84p40lyxq)9$ng'       ## 安全秘钥，用于加密使用
DEBUG = True                                                            ## Debug 日志，开发时打开，上线时建议关闭
ALLOWED_HOSTS = []                                                      ## 设置访问的白名单
INSTALLED_APPS = (                                                      ## Django 中的APP需要在此注册
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'app.apps.AppConfig',                                               ## 自定义的app注册方式
)
MIDDLEWARE_CLASSES = (                                                  ## 中间件，功能组件
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.auth.middleware.SessionAuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'django.middleware.security.SecurityMiddleware',
)
ROOT_URLCONF = 'bookmanager.urls'                                       ## 根路由文件
TEMPLATES = [                                                           ## 模板相关配置
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [os.path.join(BASE_DIR,'template')],                    ## 模板路径，默认为空列表
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.debug',
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]
WSGI_APPLICATION = 'jsmlr.wsgi.application'                             ## 对项目APP进行收集管理
DATABASES = {                                                           ## 数据库配置
    'default': {
      # 'ENGINE': 'django.db.backends.sqlite3',                         ## 数据库引擎
      # 'NAME': os.path.join(BASE_DIR, 'db.sqlite3'),                   ## 数据库路径
      'ENGINE': 'django.db.backends.mysql',
      'NAME': 'DB_name',
      'USER': 'django',
      'HOST': '172.16.26.20',
      'PORT': 3306,
      'PASSWORD': 'password'
    }
}
LANGUAGE_CODE = 'zh-Hans'                                               ## 语言
TIME_ZONE = 'Asia/Shanghai'                                             ## 时区
USE_I18N = True
USE_L10N = True
USE_TZ = True
STATIC_URL = '/static/'                                                 ## 静态资源URL地址

STATICFILES_DIRS = [os.path.join(BASE_DIR,'static')]                    ## 静态资源文件目录
```

---

## 5. Django框架

### 5.1. MVC & MTV 架构

#### 5.1.1. MVC架构

MVC，全名是Model View Controller，是软件工程中的一种软件架构模式，把软件系统分为三个基本部分：模型(Model)、视图(View)和控制器(Controller)，具有耦合性低、重用性高、生命周期成本低等优点。

- 视图：最终呈现给用户的界面，如程序的操作页面，APP页面或者浏览器页面等
- 控制器：处理用户请求的逻辑代码，可以使用面向过程、函数、面向对象的方式实现
- 模型：操作数据或者信息的代码块，通常指操作数据库的代码块

![](img_001.webp)

#### 5.1.2. MTV架构

MTV是Django根据MVC架构调整而来的，分别是：模型(Model)、模板(Template)和视图(View)，与MVC之间存在一些差异：

- 模板：对应MVC中的视图，是最终呈现给用户的界面，如程序的操作页面，APP页面或者浏览器页面等。
- 视图：对应MVC中的控制器，处理用户请求的逻辑代码，可以使用面向过程、函数、面向对象的方式实现。
- 模型：对应MVC中的模型，操作数据或者信息的代码块，通常指操作数据库的代码块。
