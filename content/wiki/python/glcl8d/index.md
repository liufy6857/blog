---
title: "05-4-time/datetime模块"
date: 2021-03-26T05:09:20+00:00
lastmod: 2021-03-26T05:09:20+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "glcl8d"
yuque_url: "https://www.yuque.com/duduniao/python/glcl8d"
weight: 13
---
## 1. time模块

### 1.1. 常用模块

```
1.	time.time()
    format:	time.time() --> float
    man:	返回当前的时间戳时间，即从UTC时间1970-1-1 00:00:00开始到当前所经历的秒数

2.	time.localtime()
    format:	time.localtime([seconds]) --> struct time
    man:	将秒数转为转为本地时区的结构化时间元组，默认转换当前时间戳时间

3.	time.gmtime()
    format:	time.gmtime([seconds]) --> struct time
    man:	将秒数转为转为UTC时区的结构化时间元组，默认转换当前时间戳时间

4.	time.mktime()
	  format:	time.mktime(struct_time) -> float
    man:	将当前时区的结构化时间转为时间戳时间

5.	time.strftime()
	  format:	time.strftime(format[, struct_time]) -> string
    man:	将结构化时间转为指定字符串格式的时间，默认的结构化时间为 time.localtime()

6.	time.strptime()
	  format:	time.strptime(string, format) -> struct_time
    man:	将字符串格式的时间转为当前时区的结构化时间

7.	time.sleep()
	  format:	time.sleep(seconds)
    man:	当前线程休眠指定秒数，在死循环中常见。
```

### 1.2. 时间格式

```
1.  通用格式
    %Y    Year with century as a decimal number.
    %m    Month as a decimal number [01,12].
    %d    Day of the month as a decimal number [01,31].
    %H    Hour (24-hour clock) as a decimal number [00,23].
    %M    Minute as a decimal number [00,59].
    %S    Second as a decimal number [00,61].
    ----
    %z    Time zone offset from UTC.
    %a    Locale's abbreviated weekday name.
    %A    Locale's full weekday name.
    %b    Locale's abbreviated month name.
    %B    Locale's full month name.
    %c    Locale's appropriate date and time representation.
    %I    Hour (12-hour clock) as a decimal number [01,12].
    %p    Locale's equivalent of either AM or PM.
    
2.  非通用格式(取决于所在平台的C库)
    %F    等同于 %Y-%m-%d
    %T    等同于 %H:%M:%T
```

### 1.3. 时间格式的转换

![image.png](img_001.webp)

---

## 2. datetime模块

### 2.1. datetime.datetime模块

```
from datetime import datetime
# 常用方法
1.	datetime.now()
		format:	datetime.now([tz])  --> datetime.datetime
    man:		返回指定时区的datetime数据类型的时间，默认使用当前时区。数据类型为 datetime.datetime

2.	datetime.utcnow()
		format:	datetime.utcnow()  --> datetime.datetime
    man:		返回utc时区的时间。数据类型为 datetime.datetime

3.	datetime()
		format:	datetime(year, month, day[, hour[, minute[, second[, microsecond[,tzinfo]]]]])  --> datetime.datetime
    man:		将时间元组转为datetime.datetime类型

4.	datetime.strftime()
		format:	datetime.strftime(datetime.datetime,format)  --> str
    man:		将 datetime.datetime 格式的时间转为指定字符串格式

5.	datetime.strptime()
		format:	datetime.strptime(str,format)  --> datetime.datetime
    man:		将字符串时间转为 datetime.datetime 时间对象


# datetime.datetime类型的常用属性和方法
ret = datetime.now()
1.	常用的属性
    ret.year			年份,int
    ret.month			月份,int
    ret.day				天,int
    ret.hour			小时,int
    ret.minute			分钟,int
    ret.second			秒数,int
2.	方法
	ret.date()			返回 yyyy-mm-dd 字符串
    ret.time()			返回 HH:MM:SS.xxx 字符串
    ret.timestamp()		返回时间戳
    ret.utcnow()		转换为utc时间

```

### 2.2. datetime.timedelta

```
from datetime import timedelta
# timedelta 用于时间差计算上，两个 datetime.datetime 时间对象相减得到 datetime.timedelta
t1 = datetime.now()
t2 = datetime(2019, 8, 9, 11, 12, 34)
ret = t1 - t2

ret.days							相差的天数
ret.seconds						去除天数之后的秒数
ret.total_seconds()		总秒数
```

---

## 3. 案例

### 3.1. 求时间戳

```python
# 求制定月份1号 00:00:00 的时间戳
def get_first_day_timestamp(month=time.strftime('%m')):
    struct_time = time.strptime(time.strftime('%Y-') + str(month).zfill(2), '%Y-%m')
    return time.mktime(struct_time)
```

### 3.2. 求时间差

```python
# Author: 轻课-何应生
import time


def time_diff(t1, t2):
    """
    求两个时间点的时间差，这个函数以每个月30天来计算的，每年的误差在 5-6 天
    :param t1: yyyy-mm-dd HH:MM:SS 格式的时间字符串
    :param t2: yyyy-mm-dd HH:MM:SS 格式的时间字符串
    :return: 返回两个时间点的时间差字典, key分别为: year, month, day, hour, minute,second
    """
    time_unit = {
        'second': lambda x: divmod(x, 60),
        'minute': lambda x: divmod(x, 60),
        'hour': lambda x: divmod(x, 24),
        'day': lambda x: divmod(x, 30),
        'month': lambda x: divmod(x, 12),
        'year': lambda x: (0, x),
    }
    time_res = {'second': '', 'minute': '', 'hour': '', 'day': '', 'month': '', 'year': ''}

    t1_timestamp = int(time.mktime(time.strptime(t1, '%Y-%m-%d %H:%M:%S')))
    t2_timestamp = int(time.mktime(time.strptime(t2, '%Y-%m-%d %H:%M:%S')))
    diff_timestamp = abs(t1_timestamp - t2_timestamp)
    for i in time_res:
        diff_timestamp, time_res[i] = time_unit[i](diff_timestamp)
    return time_res


def time_diff_tuning(t1, t2):
    """
    求两个时间点的时间差，此函数将时间戳差从 1970 开始计算，月份和年数上的精度更高一些
    :param t1: yyyy-mm-dd HH:MM:SS 格式的时间字符串
    :param t2: yyyy-mm-dd HH:MM:SS 格式的时间字符串
    :return: 返回两个时间点的时间差字典, key分别为: year, month, day, hour, minute,second
    """
    t1_timestamp = int(time.mktime(time.strptime(t1, '%Y-%m-%d %H:%M:%S')))
    t2_timestamp = int(time.mktime(time.strptime(t2, '%Y-%m-%d %H:%M:%S')))
    ret = time.gmtime(abs(t1_timestamp - t2_timestamp))
    return {
                'second': ret.tm_sec,
                'minute': ret.tm_min,
                'hour': ret.tm_hour,
                'day': ret.tm_mday - 1,
                'month': ret.tm_mon - 1,
                'year': ret.tm_year - 1970
            }
```
