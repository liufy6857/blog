---
title: "05-9-configparser模块"
date: 2019-10-19T07:21:08+00:00
lastmod: 2019-10-19T07:21:08+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "pxirpx"
yuque_url: "https://www.yuque.com/duduniao/python/pxirpx"
weight: 18
---
## 1. .ini 格式的配置文件

.ini 格式的配置文件在很多语言中都有使用，比如 MySQL 的配置文件 my.cnf 就是这种格式。Python自带的configparser 模块是用于生成和解析 .ini 格式的配置文件。在实际场景中很少使用 .ini 格式的配置文件，但是在部分脚本中，可以考虑这种格式的配置文件，一般只做了解即可。

```
[DEFAULT]
hostname = centos-10-13
ip_addr = 192.168.10.13

[mysql]
username = webapp
host = webapp.mysql.single
port = 3306
password = MySQL.webapp!@#

[logger]
run_log = log/run.log
run_log_level = INFO
error_log = log/error.log
error_log_level = ERROR
```

在上述文件中，[xxx] 表示节 (section)，每个块中可以有多个配置，配置格式为 key = value，这些配置成为选项 option。其中 [DEFAULT] 这个块是全局默认配置，在所有地方都可以使用。这并不意味的配置文件必须要有 [DEFAULT]。

---

## 2. 常用场景

### 2.1. 生成配置文件

```python
"""
	.ini 文件可以使用 Python 程序生成，也可以手动创建并添加
    配置文件的后缀名不一定必须要 .ini 结尾
"""
import configparser
config = configparser.ConfigParser()  # 创建 configparser.ConfigParser 对象
config['DEFAULT'] = {                 # config[xxx] 用于定义 xxx 块
    'hostname': 'centos-10-13',
    'ip_addr': '192.168.10.13'
}
config['mysql'] = {
    'username': 'webapp',
    'host': 'webapp.mysql.single',
    'port': '3306',
    'password': 'MySQL.webapp!@#'
}
config['logger'] = {
    'run_log': 'log/run.log',
    'run_log_level': 'INFO',
    'error_log': 'log/error.log',
    'error_log_level': 'ERROR'
}

with open('conf/base.ini', 'w', encoding='utf-8') as fp:
    config.write(fp)
```

```
[DEFAULT]
hostname = centos-10-13
ip_addr = 192.168.10.13

[mysql]
username = webapp
host = webapp.mysql.single
port = 3306
password = MySQL.webapp!@#

[logger]
run_log = log/run.log
run_log_level = INFO
error_log = log/error.log
error_log_level = ERROR
```

### 2.2. 载入配置文件

```python
import configparser

config = configparser.ConfigParser()
config.read('conf/base.ini', encoding='utf-8')

hostname = config['DEFAULT']['hostname']  # 读取配置
ip_addr = config['DEFAULT']['ip_addr']
print(hostname, ip_addr)

# config.items('mysql') 会把 'DEFAULT' 的配置一起加载进来
username, host, port, password = [x[-1] for x in config.items('mysql')[2:]]
print(username, host, port, password)
```

python.exe E:/App_data/pycharm/learn/day08/02-configparser/config.py

```
centos-10-13 192.168.10.13
webapp webapp.mysql.single 3306 MySQL.webapp!@#
```
