---
title: "05-8-logging 模块"
date: 2021-06-13T03:28:51+00:00
lastmod: 2021-06-13T03:28:51+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "bioyhq"
yuque_url: "https://www.yuque.com/duduniao/python/bioyhq"
weight: 17
---
## 1. 日志模块组件

### 1.1. 日志级别

| **Attributes** | **Values** | **Functions** |
| --- | --- | --- |
| logging.NOTSET | 0 |  |
| logging.DEBUG | 10 | logging.debug('debug log') |
| logging.INFO | 20 | logging.info('info log') |
| logging.WARNING | 30 | logging.warning('warning log') |
| logging.ERROR | 40 | logging.error('error log') |
| logging.CRITICAL | 50 | logging.critical('critical log') |

### 1.2. 日志工作组件

```
logging.Logger()	    Logger Main Class，是我们进行日志记录时创建的对象，我们可以调用它的方法传入日志模板和信息，来生成一条条日志记录，称作 Log Record
logging.LogRecord()	    日志记录器，将日志传到相应的日志处理器处理
logging.Formatter()	    日志格式器，将日志信息格式化
logging.Handler()	    日志处理器，将日志记录发送给接收方，接收方可以说标准输出、文件、HTTP服务器等
logging.Filter()	    日志过滤器，对输出的日志进行二次过滤(在日志级别之外做过滤)
```

### 1.3. 日志记录流程

```
1.	判断日志的级别和Logger对象设置的日志级别是否匹配，如果匹配则创建LogRecode对象
2.	Logger中的Filter对日志进行过滤，如果符合要求就将日志交由Handler处理
3.	判断日志的级别和Handler对象设置的日志级别是否匹配，如果匹配则继续
4.	Handler中的Filter对日志进行过滤，如果符合要求就继续输出道Hander指定的设备
5.	判断当前Logger对象是否还有父类Logger对象，如果没有(代表当前的Logger对象为root Logger)，流程结束。
		否则交由父类Logger对象按照上述步骤处理，直到是root Logger为止
```

![未命名图片.png](img_001.webp)

### 1.4. 日志格式

```
asctime					%(asctime)s	            返回 LogRecord 创建时间，格式: 2019-09-03 20:47:33,903 , 受datefmt指定
created	      	%(created)f	            返回 time.time() 格式的 LogRecord 创建时间
filename	    	%(filename)s	        	包含路径的文件名
funcName	    	%(funcName)s	        	调用日志记录的函数名
levelname	    	%(levelname)s	        	日志级别
levelno	      	%(levelno)s	            日志级别编号
lineno	      	%(lineno)d	            日志记录代码所在的行号
message	      	%(message)s	            具体的日志信息
module	      	%(module)s	            模块名
msecs	        	%(msecs)d	            	返回 LogRecord 创建时间的毫秒部分
name	        	%(name)s	            	日志对象名称
pathname	    	%(pathname)s	        	调用日志记录的源文件完整路径
process	      	%(process)d	            进程ID
processName 		%(processName)s	        进程名称
relativeCreated %(relativeCreated)d	    创建LogRecord的时间（以毫秒为单位），相对于加载日志记录模块的时间
thread	        %(thread)d	            线程ID
threadName	    %(threadName)s	        线程名
```

---

## 2. 日志记录

### 2.1. logging.basicConfig

在简单的程序中，不需要将日志分门别类的放入不同文件中时，可以使用basicConfig来设置日志记录器，比如在运维的脚本中就可以如此操作：

#### 2.1.1. 方法

```
1.  logging.basicConfig()
    Format: logging.basicConfig(**kwargs)
    man:    为root Logger 创建的一个日志记录器，可指定的参数如下：
    	filename	指定日志记录文件名，如果不指定则使用StreamHandler将日志输出到当前终端中
			filemode	当指定了filename后，默认模式为追加模式 a ，指定为 w 每次都清空日志文件内容
			format	    指定hander的日志格式
			datefmt	    指定 %(asctime)s 的时间格式，和 time.strftime() 中格式一致
			style	    指定 format 格式中的定界符，一般不修改，默认是 % 
			level	    指定 root Logger 的日志级别，默认是 WARNING
			stream	    指定 StreamHander 的设置，在追加到文件时无效
			handlers	指定 hander 处理器，此项与 filename 和 stream 冲突
```

#### 2.1.2. 案例

```python
# 由于设置了日志级别为warning,所有仅warning及以上级别可以被记录
# 未设置字符集，在windows下被中文出现乱码，basicConfig没有encoding选项
import logging
import time

log_format = '%(asctime)s|%(levelname)s|%(processName)s|%(threadName)s|%(message)s'
logging.basicConfig(filename='run.log', format=log_format, datefmt='%Y-%m-%d %H:%M:%S', level=logging.WARNING)

while True:
    logging.info('info 级别日志')
    logging.warning('warning 级别日志')
    logging.error('error 级别日志')
    logging.critical('critical 级别日志')
    time.sleep(0.2)
```

```python
# 此出设置了两个写到文件的 handler 和一个写到标准输出的 handler
import logging
import time

log_format = '%(asctime)s|%(levelname)s|%(processName)s|%(threadName)s|%(message)s'
fh1 = logging.FileHandler('sys.log', encoding='utf-8')
fh2 = logging.FileHandler('thread.log', encoding='utf-8')
sh1 = logging.StreamHandler()
logging.basicConfig(format=log_format, datefmt='%Y-%m-%d %H:%M:%S', level=logging.WARNING, handlers=[fh1, fh2, sh1])

while True:
    logging.info('info 级别日志')
    logging.warning('warning 级别日志')
    logging.error('error 级别日志')
    time.sleep(0.2)
```

### 2.2. 复杂日志记录器

在较大的项目中，会有很多日志，主要分为程序运行日志和业务日志，其中业务日志可能会有很多，比如接口日志、运行日志、错误日志等等。因此要将日志分别记录到不同的 filehandler 中，且不同的 filehandler 可能会有不同的格式和日志级别。

#### 2.2.1. logging 常用方法

```
1.  logging.getLogger()
    Format: logging.getLogger(name=None)  --> logger obj
    Man:    返回logger对象，如果未指定 name，默认为 root

2.  logger.setLevel()
    Format: logger.setLevel(level)
    Man:    为 logger  对象设置日志级别，仅接收数字作为参数，默认的 Logger 对象的日志记录级别为 logging.WARNING
 
3.  logging.addHandler(hdl)
    Format: logger.addHandler(hdl)
    Man:    为logger添加一个handler对象
 
4.  logging.FileHandler()
    Format: logging.FileHandler(filename, mode='a', encoding=None, delay=False)
    Man:    配置日志文件的Handler对象，将日志输出到日志文件中。
            如: run_log_handler = logging.FileHandler(filename='run.log', encoding='utf-8')
    
5.  logging.StreamHandler()
	  Format: logging.StreamHandler(stream=None)
    Man:    将日志输出到屏幕，常用的是 sys.stdout 或 sys.stderr
            如 stdout_log_handler=logging.StreamHandler(stream=sys.stdout)
            
6.  logging.Formatter()
	  Format: logging.Formatter(fmt=None, datefmt=None, style='%')
    Man:    配置日志输出格式，fmt 为格式，datefmt 为时间格式。
    
7.  run_log_handler.setFormatter()
    Format: run_log_handler.setFormatter(fmt)
    Man:    将配置好的 logging.Formatter 日志格式，装载到 logging.FileHandler 或 logging.StreamHandle 对象中
            此次的run_log_handler 可以替换成任意的 FileHandler 或 StreamHandle 对象， fmt 为 Formatter 对象
            
8.  run_log_handler.setLevel()
	  Format: run_log_handler.setLevel(level)
    Man:    为 FileHandler 或 StreamHandle 对象设置日志级别，仅接收数字作为参数，默认级别为 logging.NOTSET

9.  logging.disable()
    Format: logging.disable(level)
    Man:    日志开关，禁用的日志级别，默认是50，代表50或50以下全部打开
    
10. logging.error()
    Format: logging.debug(msg), logging.info(msg),logging.warning(msg),logging.error(msg),logging.critical(msg)
    Man:    记录日志信息，当需要对异常中的 trackback 进行捕获时，可用 logging.error(msg,exe_info=True) 或者 logger.exception(msg)\
    
11. logger.disabled
	Format: logger.disabled = True|False
    Man:    对自定义的 logger 对象设置是否禁用，默认为False代表启用。可以作为日志开关
```

#### 2.2.2. 一般日志配置过程

```
一般项目中会有多个日志，且不同的日志记录内容和级别也不一样，所以需要设计对个logger对象和handler对象：
1.	根据需求配置多个 filehandler 对象
2.	设置每个 filehandler 对象的日志格式
3.	将日志格式添加到每个　filehandler 对象中
4.	如果有必要的化，可以设置 filehandler 对象的日志级别
5.	配置不同的 logger 对象
6.	如果有必要的话，配置 logger 对象的日志级别
7.	将 filehandler 添加到不同的 logger 中
---
除此之外，一般以下几个参数可以从配置文件读取：
1.	logger 的开关，logger.disabled
2.	filehandler 的日志文件路径
3.	filehandler 的日志级别 或者 logger 的日志级别
```

#### 2.2.3. 单日志案例

```python
import logging
import time

interface_log = r'interface.log'

interface_logger = logging.getLogger(__name__)
interface_logger.setLevel(logging.INFO)
interface_log_format = logging.Formatter(fmt='%(asctime)s|%(msecs)d|%(levelname)s|%(module)s|%(threadName)s|%(message)s'
                                         , datefmt='%F %T')
interface_log_handler = logging.FileHandler(filename=interface_log)
interface_log_handler.setFormatter(interface_log_format)
interface_logger.addHandler(interface_log_handler)


def get(a, b):
    if type(a) == int and type(b) == int:
        try:
            ret = a / b
        except ZeroDivisionError:
            ret = None
            interface_logger.error('get|failed|ZeroDivisionError|%s,%s|%s' % (a, b, ret))
        else:
            interface_logger.info('get|success||%s,%s|%s' % (a, b, ret))
    else:
        ret = None
        interface_logger.warning('get|failed|ValueError|%s,%s|%s' % (a, b, ret))
    time.sleep(0.5)
    return ret


get(10, 100)
get(10, 1)
get(10, 0)
get('ass', 10)

time.sleep(1)
with open(interface_log, 'r') as fp:
    print(fp.read(), end='')
```

python.exe E:/App_data/pycharm/learn/day08/01-logging/01-logging.py

```
2019-10-19 11:30:46|42|INFO|01-logging|MainThread|get|success||10,100|0.1
2019-10-19 11:30:46|555|INFO|01-logging|MainThread|get|success||10,1|10.0
2019-10-19 11:30:47|56|ERROR|01-logging|MainThread|get|failed|ZeroDivisionError|10,0|None
2019-10-19 11:30:47|570|WARNING|01-logging|MainThread|get|failed|ValueError|ass,10|None
```

#### 2.2.4. 多日志案例

```python
import logging
import time

interface_log = r'interface.log'
error_log = r'error.log'

#  interface.log Handler
interface_log_format = logging.Formatter(
    fmt='%(asctime)s|%(msecs)d|%(levelname)s|%(module)s|%(threadName)s|%(message)s', datefmt='%F %T')
interface_log_handler = logging.FileHandler(filename=interface_log)
interface_log_handler.setFormatter(interface_log_format)
#  error.log Handler
error_log_format = logging.Formatter(
    fmt='%(asctime)s|%(msecs)d|%(module)s|%(lineno)s|%(threadName)s|%(message)s', datefmt='%F %T')
error_log_handler = logging.FileHandler(filename=error_log)
error_log_handler.setFormatter(error_log_format)
error_log_handler.setLevel(logging.ERROR)
#  Logger Config
interface_logger = logging.getLogger('interface')
interface_logger.setLevel(logging.INFO)
interface_logger.addHandler(interface_log_handler)

error_logger = logging.getLogger('error')
error_logger.setLevel(logging.INFO)
error_logger.addHandler(error_log_handler)


def get(a, b):
    if type(a) == int and type(b) == int:
        try:
            ret = a / b
        except ZeroDivisionError:
            ret = None
            interface_logger.error('get|failed|ZeroDivisionError|%s,%s|%s' % (a, b, ret))
            error_logger.error('get|failed|ZeroDivisionError|%s,%s|%s' % (a, b, ret), exc_info=True)
        else:
            interface_logger.info('get|success||%s,%s|%s' % (a, b, ret))
    else:
        ret = None
        interface_logger.warning('get|failed|ValueError|%s,%s|%s' % (a, b, ret))
    time.sleep(0.5)
    return ret


get(10, 100)
get(10, 0)
get(-3, 0)
get('ass', 10)

for file in (interface_log, error_log):
    with open(file, 'r') as fp:
        print('########## %s ########' % file)
        print(fp.read(), end='')
```

python.exe E:/App_data/pycharm/learn/day08/01-logging/01-logging.py

```
########## interface.log ########
2019-10-19 11:42:49|259|INFO|01-logging|MainThread|get|success||10,100|0.1
2019-10-19 11:42:49|773|ERROR|01-logging|MainThread|get|failed|ZeroDivisionError|10,0|None
2019-10-19 11:42:50|288|ERROR|01-logging|MainThread|get|failed|ZeroDivisionError|-3,0|None
2019-10-19 11:42:50|797|WARNING|01-logging|MainThread|get|failed|ValueError|ass,10|None
########## error.log ########
2019-10-19 11:42:49|773|01-logging|48|MainThread|get|failed|ZeroDivisionError|10,0|None
Traceback (most recent call last):
  File "E:/App_data/pycharm/learn/day08/01-logging/01-logging.py", line 44, in get
    ret = a / b
ZeroDivisionError: division by zero
2019-10-19 11:42:50|288|01-logging|48|MainThread|get|failed|ZeroDivisionError|-3,0|None
Traceback (most recent call last):
  File "E:/App_data/pycharm/learn/day08/01-logging/01-logging.py", line 44, in get
    ret = a / b
ZeroDivisionError: division by zero
```
