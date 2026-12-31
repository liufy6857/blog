---
title: "07-1-多进程"
date: 2020-11-26T01:12:56+00:00
lastmod: 2020-11-26T01:12:56+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "ak1mrz"
yuque_url: "https://www.yuque.com/duduniao/python/ak1mrz"
weight: 22
---
## 1.概念

### 1.1. 线程和进程的区别

(1) 进程是最小的资源分配单位，线程是最小的调度单位

(2) 进程与进程之间是相互隔离的，需要IPC才能完成进程间通信

(3) 线程之间共享进程中的公共资源，线程可以有自己的局部变量

(4) 创建进程需要消耗非常大的资源，而线程创建的资源消耗很低

(5) 进程之间的上下文切换耗时比线程之间的上下文切换多

### 1.2. Python的多线程

Python的多线程又被称为伪线程，因为对于单个Python进程而言，同一时间只允许一个线程访问CPU资源，其它线程只能处于等待状态，因此Python的多线程并能充分利用多核心的CPU资源。

但是Python的多线程能实现多路I/O的复用，即将多个线程中等待CPU资源的过程归并到一起，降低任务完成的时间，如下图中，红色箭头表示CPU运算时间，蓝色表示阻塞时间(等待I/O或者sleep)，此时多线程就大幅度降低了任务完成的时间，将多个阻塞时间规并到一起：

![image.png](img_001.webp)

### 1.3. Python的多进程

Python的多线程无法实现对多核心CPU的利用，但是多进程可以实现。在需要使用利用多核心性能的运算中，可以开启与CPU核心数相同的进程，使得CPU利用率达到最高。如图

![image.png](img_002.webp)

### 1.4. Python的协程

Python使用多线程的方式减少I/O操作的等待时间，使得程序的运行时间极大的缩短。单线程的上下文切换也会耗费时间，单线程熟练较多时，这个时间也不容忽视。

Python的多进程或者多线程都是由操作系统进行调度的，在受到阻塞时直接挂起等待资源。而协程是由程序内部的机制控制的，需要判定任务切换的条件。

---

## 2. 多进程编程

由于Python解释器的GIL机制，单个进程内一次只能有一个线程能访问CPU资源，多进程可以充分利用多核心 CPU 资源，一般Python的多进程数量等于CPU核心数即可，如果可以实现CPU绑定就能进一步降低任务切换代理的性能损耗。

### 2.1. 使用Process创建多进程

除了使用Process类直接实例化一个进程，也可以通过继承Process类，然后改写run()方法来实现，但是操作复杂，不如直接使用Process类来创进程。

#### 2.1.1 Process 的方法和属性

```
from multiprocessing import Process

1.  Process()
    format: woker = Process(target=None,name=None,args=(),kwagrs={},daemon=None) --> obj
    man:    实例化一个worker进程，以下方法都基于 worker 对象
            target  进程工作的任务函数，使用函数名，不能用func()
            name    进程的名字
            args    工作进程以元组的形式接收不定长参数
            kwargs  工作进程以字典的形式接收不定长参数
            daemon  设置是否为后台进程

2.  start()
    format: worker.start() --> None
    man:    启动子进程

3.  join()
    fromat: worker.join(timeout=None) --> None
    man:    等待子进程完成任务，此处会处于阻塞，timeout为超时时间

4.  kill()
    fromat: worker.kill()
    man:    发送 SIGKILL(kill -9) 杀死子进程
    
5.  terminate()
    fromat: worker.terminate()
    man:    发送 SIGTERM(kill -15) 杀死子进程
 
6.  pid
    format: worker.pid --> int
    man:    获取进程的PID

7.  name
    format: worker.name --> str
    man:    获取进程的名称 
```

#### 2.1.2. current_process属性

```
from multiprocessing import current_process

1.  current_process().pid
    format: current_process().pid  --> int
    man:    返回当前进程的pid

2.  current_process().name
    format: current_process().name  --> str
    man:    返回当前进程的名称
    
3.  current_process().daemon
    format: current_process().daemon  --> True/False
    man:    判断是否是后台线程
```

#### **2.1.3. 多进程的优势**

```python
# Author: 轻课-何应生
# CPU密集型操作
import time
from multiprocessing import Process


def func01(n):
    """
    求兔子数列的结果
    """
    if n <= 2:
        return 1
    else:
        return func01(n-1) + func01(n-2)


# 在windows下，如果不将多进程代码放入 if __name__ == '__main__' 中会报错
if __name__ == '__main__':
    process_list = []
    start = time.time()
    for i in range(4):
        p = Process(target=func01, args=(40,))
        process_list.append(p)
        p.start()

    for p in process_list:
        p.join()
    end = time.time()
    print('耗时：', end-start)
```

观察运行脚本时的CPU使用率：

```
03:30:42 PM  CPU    %usr   %nice    %sys %iowait    %irq   %soft  %steal  %guest  %gnice   %idle
03:30:43 PM  all   50.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00   50.00
03:30:43 PM    0  100.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00
03:30:43 PM    1    0.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00  100.00
03:30:43 PM    2  100.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00
03:30:43 PM    3    0.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00  100.00
03:30:43 PM    4    0.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00  100.00
03:30:43 PM    5  100.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00
03:30:43 PM    6    0.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00  100.00
03:30:43 PM    7  100.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00    0.00
```

根据上图中的CPU使用结果来看，多进程并行执行时分别占用不同的CPU核心，符合多进程并行的预期。

#### 2.1.4. 多进程的不足

通过多进程实现高并发主要问题在于：

- 系统创建一个新的进程消耗的时间比较多，远高于创建一个新的线程
- 多进程之间的上下文切换效率低下

建议：

- 并发编程中，最好保持进程数相对固定，降低频繁开启和关闭进程
- 进程和CPU核心最好能绑定，减少在不同CPU之间切换
- 适合CPU密集型的代码，而不适合IO密集型代码

### 2.2. 进程池

当进程的数量比较少，或者进程的数量是确定的，用Process创建进程比较方便，但是当进程数不确定的情况下，使用进程池更合适

#### 2.2.1. 进程池常用方法

```
from multiprocessing import Pool
以下方法中，分为阻塞和非阻塞：
1. 阻塞的方法在调用的时候直接返回结果；非阻塞方法调用时返回的是内存地址，需要调用get()方法才能执行
2. 当一个阻塞的方法被调用时，即使进程池未满，也不能执行新的任务

1.  Pool()
    format: p_pool = Pool(processes=None)  --> obj
    man:    创建一个进程池，processes 为进程的数量
    
2.  apply()
    format: p_pool.apply(func, args=(), kwds={})
    man:    提交func函数到进程池中，args为位置传参，该方法会串行，即阻塞
            该方法需要一个一个的添加新的进程，返回函数的执行结果
    
3.  apply_async()
    format: p_pool.apply_async(func, args=(), kwds={}, callback=None, error_callback=None)
    man:    apply的非阻塞实现，其中callback为函数正常运行的回调函数，error_callback为函数执行失败的回调
            该方法需要一个一个的添加新的进程，返回值为函数内存地址，需要使用 get() 方法才会执行该进程
    
4.  map()
    format: p_pool.map(func, iterable, chunksize=1)
    man:    与内置函数map()类似，只不过 map 是将函数放到子进程中处理，最后返回所有结果的列表
            不同map方法中函数执行是串行的，当一个map()中需要执行的进程数超过进程池限制后会阻塞
    
5.  map_async()
    format: p_pool.map_async(func, iterable, chunksize=None, callback=None, error_callback=None)
    man:    map()的非阻塞实现
    
6.  imap()
    format: p_pool.imap(func, iterable, chunksize=1)
    man:    map()方法的延迟版本
    
7.  imap_unordered()
    format: p_pool.imap_unordered(func, iterable, chunksize=1)
    man:    与 imap 方法类似，但是结果不能保证按 iterable 中的顺序排序

8.  starmap()
    format: p_pool.starmap(func, iterable, chunksize=None)
    man:    与map的差别在于，iterable中的每个元素也需要可迭代，每个元素会解包成多个参数传递给func
    
9.  starmap_async()
    format: p_pool.starmap_async(func, iterable, chunksize=None, callback=None, error_callback=None)
    man:    starmap的异步实现

10. close()
    format: p_pool.close()
    man:    关闭进程池，不再接收新的进程请求，等进程中的进程完成自己的任务后会自动退出

11. join()
    format: p_pool.join()
    man:    等待所有进程执行完毕

12. terminate()
    format: p_pool.terminate()
    man:    立刻终止进程池
```

#### 2.2.2. apply/apply_async

- apply

```python
# Author: 轻课-何应生
import os
import time
from multiprocessing import Pool


def func(n=100):
    ret = 0
    time.sleep(1)
    for x in range(n):
        ret += x
    return '%s|%s|%s|%s' % (n, time.strftime('%T'), os.getpid(), ret)


if __name__ == '__main__':
    res_list = []
    task_pool = Pool(4)
    for i in range(5):
        res = task_pool.apply(func, (2**i,))
        res_list.append(res)
    task_pool.close()
    print(res_list)
```

```
# 从执行结果的时间来看，多个进程是串行执行的，有着严格先后顺序
# 代码中需要逐个添加进程，而不能批量添加
"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day10/练习/多进程/03-进程池.py
['1|22:38:29|17152|0', '2|22:38:30|6416|1', '4|22:38:31|11188|6', '8|22:38:32|10328|28', '16|22:38:33|17152|120']
```

- apply_async

```python
import os
import time
from multiprocessing import Pool


def func(n=100):
    ret = 0
    time.sleep(1)
    for x in range(n):
        ret += x
    return '%s|%s|%s|%s' % (n, time.strftime('%T'), os.getpid(), ret)


if __name__ == '__main__':
    task_list = []
    task_pool = Pool(4)
    for i in range(5):
        task_list.append(task_pool.apply_async(func, (2**i,)))
    print(task_list)

    for task in task_list:
        print(task.get())
    task_pool.close()
```

```
# 从结果来看，apply_async() 只是添加任务，而不是执行任务，如果在添加任务的时候(line 18)加了.get()会造成串行
# 使用get()调用函数后，才真正执行任务，执行的时候是并发执行。
"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day10/练习/多进程/03-进程池.py
[<multiprocessing.pool.ApplyResult object at 0x000001EA87EE1808>, <multiprocessing.pool.ApplyResult object at 0x000001EA87EE18C8>, <multiprocessing.pool.ApplyResult object at 0x000001EA87EE1988>, <multiprocessing.pool.ApplyResult object at 0x000001EA87EE1AC8>, <multiprocessing.pool.ApplyResult object at 0x000001EA87EE1C08>]
1|22:52:19|15832|0
2|22:52:19|8392|1
4|22:52:19|12184|6
8|22:52:19|4816|28
16|22:52:20|12184|120
```

#### 2.2.3. map/map_async

- map

```python
import os
import time
from multiprocessing import Pool


def func(arg):
    time.sleep(1)
    a, b = arg
    return '%s|%s|%s|%s' % (arg, os.getpid(), time.strftime('%T'), a ** b)


if __name__ == '__main__':
    task_pool = Pool(3)
    ret1 = task_pool.map(func, ((2, 2),))
    ret2 = task_pool.map(func, [(2, 2), (2, 4)])
    ret3 = task_pool.map(func, [(2, 2), (2, 4), (2, 8), (2, 16), (2, 32)])
    print(ret1)
    print(ret2)
    print(ret3)
```

```
# line14-16 是分批进行的，即使执行lin14时进程池没满，也不会执行lin15，即map是阻塞的
# map是直接返回执行结果
"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day10/练习/多进程/05-map.py
['(2, 2)|16960|08:20:23|4']
['(2, 2)|3572|08:20:24|4', '(2, 4)|11924|08:20:24|16']
['(2, 2)|16960|08:20:25|4', '(2, 4)|11924|08:20:25|16', '(2, 8)|3572|08:20:25|256', '(2, 16)|3572|08:20:26|65536', '(2, 32)|11924|08:20:26|4294967296']
```

- map_async

```python
import os
import time
from multiprocessing import Pool


def func(arg):
    time.sleep(1)
    a, b = arg
    return '%s|%s|%s|%s' % (arg, os.getpid(), time.strftime('%T'), a ** b)


if __name__ == '__main__':
    task_pool = Pool(3)
    ret1 = task_pool.map_async(func, ((2, 2),))
    ret2 = task_pool.map_async(func, [(2, 2), (2, 4)])
    ret3 = task_pool.map_async(func, [(2, 2), (2, 4), (2, 8), (2, 16), (2, 32)])
    print(ret1)
    print(ret2)
    print(ret3)
    print(ret1.get(), '\n', ret2.get(), '\n', ret3.get(), sep='')
```

```
# line14-16 是添加任务，而line20才是真正执行任务
# line14和line15代码实现了并发
"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day10/练习/多进程/05-map.py
<multiprocessing.pool.MapResult object at 0x000001A231D5F988>
<multiprocessing.pool.MapResult object at 0x000001A231D5FA48>
<multiprocessing.pool.MapResult object at 0x000001A231D5FB48>
['(2, 2)|16360|08:32:44|4']
['(2, 2)|2316|08:32:44|4', '(2, 4)|16700|08:32:44|16']
['(2, 2)|16360|08:32:45|4', '(2, 4)|16700|08:32:45|16', '(2, 8)|2316|08:32:45|256', '(2, 16)|16360|08:32:46|65536', '(2, 32)|16700|08:32:46|4294967296']
```

#### 2.2.4. 使用with打开进程池

上述几个案例中，没有使用 task_pool.close() 关闭进程池，这在很多编码中是不规范的，类似于使用 open() 打开文件后却不关闭。除了手动关闭进程池外，也可以使用with代码块来关闭，此处与 with open() 一致。

```python
# Author: 轻课-何应生
import os
import time
from multiprocessing import Pool


def func(a, b):
    time.sleep(1)
    return '%s|%s|%s|%s' % ((a, b), os.getpid(), time.strftime('%T'), a ** b)


def main():
    with Pool(3) as task_pool:
        ret1 = task_pool.starmap_async(func, ((2, 2),))
        ret2 = task_pool.starmap_async(func, [(2, 2), (2, 4)])
        ret3 = task_pool.starmap_async(func, [(2, 2), (2, 4), (2, 8), (2, 16), (2, 32)])
        print(ret1.get())
        print(ret2.get())
        print(ret3.get())
    try:
        ret4 = task_pool.starmap_async(func, [(2, 2), (2, 4), (2, 8), (2, 16), (2, 32)])
    except Exception as e:
        print(e)


if __name__ == '__main__':
    main()
```

```
# 使用了with之后，在执行完毕 line 19后，自动关闭了进程池，才导致line21报错
"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day10/练习/多进程/07-with.py
['(2, 2)|6924|09:24:36|4']
['(2, 2)|428|09:24:36|4', '(2, 4)|752|09:24:36|16']
['(2, 2)|6924|09:24:37|4', '(2, 4)|752|09:24:37|16', '(2, 8)|428|09:24:37|256', '(2, 16)|6924|09:24:38|65536', '(2, 32)|752|09:24:39|4294967296']
Pool not running
```

---

## 3. 进程间通信

进程之间是隔离的，多个进程之间要实现通信则需要通过网络、消息队列、管道等方式。

### 3.1. Queue

#### 3.1.1. Queue方法

```
from multiprocessing import Queue, Manager
# Queue只能用于 Process() 创建的进程中，如果是进程池需要使用 Manager().Queue() 创建进程池

1.  Queue()
    format: task_q = Queue(maxsize=0)  --> obj
            task_q = Manager().Queue(maxsize=0)  --> obj
    man:    创建先进先出的消息队列，maxsize为消息队列的上限，超过时队列会加锁，导致无法加入新数据
            只有当队列中的数据消费到低于maxsize时才能加入数据。0表示无限制

2.  put()
    format: task_q.put(obj, block=True, timeout=None)
    man:    放入一个数据obj到队列中，如果队列满了，且 block=True ，会阻塞 timeout 时间
            timeout 表示阻塞的时间，None 表示一直阻塞。当 block=False，队列满了会报错
    
3.  put_nowait()
    format: task_q.put_nowait(obj)
    man:    非阻塞方式放入内容到消息队列，相当于 put() 方法中 block=True
    
4.  get()
    format: task_q.get(block=True, timeout=None)
    man:    从队列中取数据， block=True 表示当队列为空时阻塞。
            若 block=Flase 且队列为空就会报错
    
5.  get_nowait()
    format: task_q.get_nowait()
    man:    非阻塞方式取数据
    
6.  qsize()
    format: task_q.qsize() --> int
    man:    返回队列长度
    
7.  empty()
    format: task_q.empty() --> True/False
    man:    判断队列是否为空，为空返回 True
    
8.  close()
    format: task_q.close()
    man:    关闭队列
```

#### 3.1.2. 生产者、消费者模型

- 单个生产者+单个消费者模型

```python
import time
from multiprocessing import Process, Queue, current_process


def producer(q):
    pid, pname = current_process().pid, current_process().name
    for i in range(5):
        print('Producer|%s|%s|%s|%s' % (time.strftime('%T'), pname, pid, i))
        q.put(i)
        time.sleep(0.01)


def consumer(q):
    pid, pname = current_process().pid, current_process().name
    while True:
        ret = q.get()
        print('Consumer|%s|%s|%s|%s' % (time.strftime('%T'), pname, pid, ret))
        time.sleep(0.01)


if __name__ == '__main__':
    task_queue = Queue()
    p_put = Process(target=producer, args=(task_queue, ), name='producer')
    p_get = Process(target=consumer, args=(task_queue, ), name='consumer')
    p_put.start()
    p_get.start()
    p_put.join()
    p_get.join()
```

```
# 上述案例中producer作为生产者，将数据不断的推送到队列中，消费者consumer不断去消费队列中的数据
# 在实际项目中，队列通常用第三方软件实现，在不同的机器之间通过消息队列进行数据处理
# 当前的这种方式适合在同一个主机的不同进程间通信使用，如一个进程读文件，一个进程处理文件内容，实现异步
"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day10/练习/多进程/08-queue.py
Producer|10:38:32|producer|9724|0
Consumer|10:38:32|consumer|3548|0
Producer|10:38:32|producer|9724|1
Consumer|10:38:32|consumer|3548|1
Producer|10:38:32|producer|9724|2
Consumer|10:38:32|consumer|3548|2
Producer|10:38:32|producer|9724|3
Consumer|10:38:32|consumer|3548|3
Producer|10:38:32|producer|9724|4
Consumer|10:38:32|consumer|3548|4
```

- 多消费者情况

```python
import time
from multiprocessing import Pool, current_process, Manager


def producer(q):
    pid, pname = current_process().pid, current_process().name
    for i in range(100):
        print('Producer|%s|%s|%s|%s' % (time.strftime('%T'), pname, pid, i))
        q.put(i)
        time.sleep(0.5)


def consumer(q):
    pid, pname = current_process().pid, current_process().name
    while True:
        ret = q.get()
        print('Consumer|%s|%s|%s|%s' % (time.strftime('%T'), pname, pid, ret))
        time.sleep(0.1)


if __name__ == '__main__':
    task_queue = Manager().Queue()
    producer_pool = Pool(1)
    consumer_pool = Pool(2)
    producer_task = producer_pool.map_async(producer, (task_queue, task_queue))
    consumer_task = consumer_pool.map_async(consumer, (task_queue, task_queue))
    producer_pool.close()
    consumer_pool.close()
    producer_pool.join()
    consumer_pool.join()
```

### 3.2. Pipe

#### 3.2.1. Pipe方法

```
from multiprocessing import Pipe  导入管道模块

1.  Pipe()
    format: pipe_left, pipe_right = Pipe()
    man:    实例化两个管道对象

2.  send()
    format: pipe_left.send(obj)
    man:    发送 pickle 序列化之后的对象obj到管道另一端
    
3.  recv()
    format: pipe_right.recv()
    man:    从管道的另一端接收 pickle 对象
    
4.  send_bytes()
    format: pipe_left.send_bytes(buf, offset=0, size=None) 
    man:    发送字节数据到管道的另一端，可指定offset和发送的是数据大小，默认发送整个buf
    
5.  recv_bytes()
    format: pipe_right.recv_bytes(maxlength=None)
    man:    接收字节数据，maxlength 为接收的数据大小
    
6.  poll()
    format: pipe_left.poll(timeout=0.0)
    man:    返回 Pipe 中是否有数据可读取
    
7.  close()
    format: pipe_left.close()
    man:    关闭连接
    
8.  closed
    format: pipe_left.closed  --> True/False
    man:    判断连接是否关闭
    
9.  readable
    format: pipe_left.readable --> True/False
    man：   判断是否可读
    
10. writable
    format: pipe_left.writable --> True/False
    man：   判断是否可写  
```

#### 3.2.2. 案例

- 简单案例

```python
# Author: 轻课-何应生
import pickle
from multiprocessing import Process, Pipe, current_process


def func01(pipe):
    process_name = current_process().name
    for i in range(10, 15):
        pipe.send(pickle.dumps('%s|%s' % (process_name, i**2)))


def func02(pipe):
    # 判断是否还有数据，不加条件会阻塞
    while pipe.poll():
        ret = pickle.loads(pipe.recv())
        print(ret)


if __name__ == '__main__':
    pipe_left, pipe_right = Pipe()
    p1 = Process(target=func01, args=(pipe_left, ), name='Process 1')
    p2 = Process(target=func02, args=(pipe_right, ), name='Process 2')
    p1.start()
    p2.start()
    p1.join()
    p2.join()
    pipe_left.close()
    pipe_right.close()
```

```
# func01 发数据，func02消费数据，也构成了生产者/消费者模型
"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day10/练习/多进程/10-pipe.py
Process 1|100
Process 1|121
Process 1|144
Process 1|169
Process 1|196
```

- 多生产者/多消费者

```python
# Author: 轻课-何应生
import pickle
import time
from multiprocessing import Process, Pipe, current_process


def func01(pipe, a, b):
    process_name = current_process().name
    for i in range(a, b):
        pipe.send(pickle.dumps('生产者:%s|数据:%s' % (process_name, i**2)))
        time.sleep(0.1)


def func02(pipe):
    process_name = current_process().name
    wait_time = 0
    while wait_time < 150:
        while pipe.poll():
            ret = '消费者:%s|' % process_name + pickle.loads(pipe.recv())
            print(ret)
        time.sleep(0.1)
        wait_time += 1
    print('消费者:%s|超过%s秒未收到数据' % (process_name, wait_time//10))


if __name__ == '__main__':
    pipe_left, pipe_right = Pipe()
    p_list = []
    p_list.append(Process(target=func01, args=(pipe_left, 1, 50), name='p1'))
    p_list.append(Process(target=func01, args=(pipe_left, 51, 100), name='p2'))
    p_list.append(Process(target=func02, args=(pipe_right,), name='c1'))
    p_list.append(Process(target=func02, args=(pipe_right,), name='c2'))
    p_list.append(Process(target=func02, args=(pipe_right,), name='c3'))
    p_list.append(Process(target=func02, args=(pipe_right,), name='c4'))
    for p in p_list: p.start()
    for p in p_list: p.join()
```

```
# 在消费者代码中加入了等待时间，超过指定时间未取到数据就退出
# 在执行过程中，不同消费者取到的数据可能不同
"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day10/练习/多进程/11.pipe.py
消费者:c1|生产者:p1|数据:1
消费者:c1|生产者:p2|数据:2601
......
消费者:c1|生产者:p1|数据:2401
消费者:c4|超过15秒未收到数据
消费者:c3|超过15秒未收到数据
消费者:c1|超过15秒未收到数据
消费者:c2|超过15秒未收到数据
```
