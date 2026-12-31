---
title: "07-2-多线程"
date: 2020-11-22T13:59:32+00:00
lastmod: 2020-11-22T13:59:32+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "yq3mo4"
yuque_url: "https://www.yuque.com/duduniao/python/yq3mo4"
weight: 23
---
## 1. Thread类

### 1.1. 常用方法和属性

```
1.  threading.Thread
    Format: thread_obj=threading.Thread(group=None, target=None, name=None, args=(), kwargs=None, *, daemon=None)
    Man:    通过类构造器创建多线程对象。
            group       必须为 None，该功能未启用
            target      线程体中执行的功能函数
            name        线程名，默认为 Thread-N
            args        以元组的方式为 target() 传参
            kwargs      以字典的方式为 target() 传参
            daemon      是否以后台线程方式运行。后台线程生成的子线程为后台线程，前台线程生成的为前台线程。后台线程不能单独存在。

2.  thread_obj.start()
    Format: thread_obj.start()
    Man:    将指定线程从新建状态设置为就绪状态
    

3.  threading.currentThread() / threading.current_thread()
    Format: threading.currentThread() / threading.current_thread()
    Man: 返回当前线程的对象 thread_obj
    
4.  thread_obj.setName()
    Format: thread_obj.setName()
    Man:    设置当前线程的线程名

5.  thread_obj.getName()
    Format: thread_obj.getName() 
    Man:    获取当前线程的线程名
    
6.  thread_obj.is_alived()
    Format: thread_obj.is_alived() --> True|False
    Man:    判断线程是否存活，当线程状态为 New 或 Dead 时返回 False

7.  thread_obj.isDaemon()
    Format: thread_obj.isDaemon()  --> True|False
    Man:    判断线程是否是后台线程

8.  thread_obj.join()
    Format: thread_obj.join(timeout=None)
    Man:    在 A 线程中调用 B.join() 会导致 A 线程进入阻塞，等待 B 线程执行完毕后再执行。
            常见的场景是主线程将任务分发给多个子线程完成，并进入阻塞状态等待子线程完成任务
            
9.  thread_obj.daemon
    Format: thread_obj.daemon=True|False
    Man:    通过 True 或 False 指定的线程是否为后台线程。也可以在创建线程的时候通过 daemon 参数指定
```

### 1.2. 线程的状态

![image.png](img_001.webp)

```
1.  New 状态
    一个被创建出来，但是未被运行( thread_obj.start() )的对象的状态为 New 状态
2.  Ready 状态
    当使用 thread_obj.start() 调用对象中的 run() 方法是，系统会使用异步的方式执行 New 状态的线程对象。
    只有当该线程获得了 CPU 时间片后才能运行，否则一致处于挂起状态，这种状态被称为 Ready
3.  Running 状态
    当线程获得了 CPU 资源，就会运行 run() 函数内容。
4.  Blocked 状态
    当线程在等待锁、执行 sleep() 函数、等待 I/O 返回时处于阻塞状态。
    解除阻塞后，线程并不是直接运行，而是进入 Ready 状态。
5.  Dead 状态
    当线程执行完毕，或者发生没有被捕获的异常时会退出。已经死亡的线程无法通过 .start() 函数再进行调用。
```

### 1.3. 多线程案例

#### 1.3.1. 创建多线程

```python
import time
from threading import Thread, current_thread


def func(num):
    start = time.time()
    for i in range(num):
        time.sleep(0.005)
    end = time.time()
    print(current_thread().name, end-start)


if __name__ == '__main__':
    start = time.time()
    thread_list = []
    for n in range(0, 100, 10):
        ret = Thread(target=func, args=(n, ), name='define_thread-%s' % (n/10))
        thread_list.append(ret)
    for t in thread_list:
        t.start()
    for t in thread_list:
        t.join()
    end = time.time()
    print('总共耗时: %s' % (end - start))
```

```
# 从将上述代码和方法对比多进程的场景，可以发现多线程和多进程的创建方式和主要方法、属性几乎一致
"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day10/练习/多线程/01-多线程方法.py
define_thread-0.0 0.0
define_thread-1.0 0.15164732933044434
define_thread-2.0 0.3068830966949463
define_thread-3.0 0.4617621898651123
define_thread-4.0 0.6173274517059326
define_thread-5.0 0.7731316089630127
define_thread-6.0 0.9300932884216309
define_thread-7.0 1.085209608078003
define_thread-8.0 1.240847110748291
define_thread-9.0 1.3935394287109375
总共耗时: 1.396531105041504
```

#### 1.3.2. 多进程对比多线程

```python
# Author: 轻课-何应生
import time
from multiprocessing import Process
from threading import Thread


def func01(num):
    """
    模拟 I/O 密集型函数，此处使用sleep函数
    """
    for i in range(num):
        time.sleep(0.005)


def func02(n):
    """
    模拟 CPU 密集型函数，此次使用兔子数列为例
    """
    if n <= 2:
        return 1
    else:
        return func02(n-1) + func02(n-2)


def main(func, arg):
    process_list, thread_list = [], []
    p_start = time.time()
    for n in range(10): process_list.append(Process(target=func, args=(arg, )))
    for p in process_list: p.start()
    for p in process_list: p.join()
    p_end = time.time()
    print('多进程|%s|%ss' % (func.__name__, p_end - p_start))

    t_start = time.time()
    for n in range(10): thread_list.append(Thread(target=func, args=(arg, )))
    for t in thread_list: t.start()
    for t in thread_list: t.join()
    t_end = time.time()
    print('多线程|%s|%ss' % (func.__name__, t_end - t_start))


if __name__ == '__main__':
    main(func01, 50)
    main(func02, 35)
```

```
# 在大量的时间用于等待状态时(I/O,sleep)，多线程的性能好于多进程，原因是进程的创建比较耗费时间
# 在大量的时间用于CPU运算时，多进程的性能远高于多线程
"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day10/练习/多线程/02-多进程vs多线程.py
多进程|func01|1.0666699409484863s
多线程|func01|0.7874343395233154s
多进程|func02|4.509140729904175s
多线程|func02|18.99277639389038s
```

---

## 2. 线程锁

多线程的一个优势是共享全局变量，但这也引来了一个问题，当多个线程同时去修改/读取一个全局变量时，会出现修改变得混乱，也可能出现脏读的现象。解决方案就是对修改的变量进行加锁，实现同时只能由一个线程占用这个全局变量，让其它需要调用该变量的线程阻塞住。

### 2.1. 线程锁方法

```
from threading import Lock   # 普通锁
from threading import RLock  # 可重入锁，一般使用RLock比较多

1.  Lock
    Format: lock = Lock()  --> Lock obj
    Man:    创建一个普通锁对象，一个资源只能加锁一次
    
2.  RLock
    Format: rlock = RLock()  --> RLock obj
    Man:    创建一个可重入锁对象，一个资源可以被多次加锁，加锁几次就得解锁几次
    
3.  acquire()
    Format: lock.acquire(blocking=True, timeout=-1)
    Man:    当blocking参数为True时，施加锁。timeout表示加锁的时间
    
4.  release()
    Format: lock.release()
    Man:    释放锁
    
5.  locked()
    Format: lock.locked() --> True/False
    Man:    返回锁状态
```

### 2.2. 线程锁案例

#### 2.2.1. 对全局变量修改

- 问题

```python
import time
from threading import Thread, current_thread, Lock


def func(n):
    global res
    res = 0
    for i in range(n):
        time.sleep(0.01)
        res += i
    print(res)


if __name__ == '__main__':
    t1 = Thread(target=func, args=(101, ))
    t2 = Thread(target=func, args=(101, ))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    func(101)
```

```
# 在这个案例中，由于res是个全局变量，多个线程同时修改全局变量带来了数据异常
"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day10/练习/多线程/03-lock.py
10000
10100
5050
```

- 解决方式

```python
import time
from threading import Thread, current_thread, RLock


def func(n):
    global res
    r_lock.acquire()
    try:
        res = 0
        for i in range(n):
            time.sleep(0.01)
            res += i
        print(res)
    finally:
        r_lock.release()


if __name__ == '__main__':
    r_lock = RLock()
    t1 = Thread(target=func, args=(101, ))
    t2 = Thread(target=func, args=(101, ))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    func(101)
```

```
# 以上代码只是为了说明锁的用途
"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day10/练习/多线程/03-lock.py
5050
5050
5050
```

#### 2.2.2. 对实例的操作

```python
import time
from threading import Thread, current_thread, RLock


class Money:
    def __init__(self, user_id, balance):
        self.__user_id = user_id
        self.__balance = balance

    def get_balance(self):
        return self.__user_id, self.__balance

    def modify(self, count, operation):
        if operation == 'enter':
            self.__balance += count
            return True
        elif operation == 'outer' and count < self.__balance:
            time.sleep(0.005)
            self.__balance -= count
            return True
        else:
            print('转账失败')
            return False


def func(a, b, count):
    # a --> b , count
    if a.modify(count, 'outer'):
        b.modify(count, 'enter')


if __name__ == '__main__':
    zhangsan = Money('z201911112230', 10000)
    lisi = Money('l201911112230', 10000)
    t1 = Thread(target=func, args=(zhangsan, lisi, 8000))
    t2 = Thread(target=func, args=(zhangsan, lisi, 3000))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    print(zhangsan.get_balance())
    print(lisi.get_balance())
```

```
# 上述程序是个简单的相互转账代码，但是执行结果明显存在问题
# 虽然 line 17 对余额进行了判断，但是由于t1在减少账号余额之前t2被执行了，此时t2中的余额还是10000，导致出错
"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day10/练习/多线程/04-lock.py
('z201911112230', -1000)
('l201911112230', 21000)
```

- 修改方法

上述错误是可以预料的，属于代码的bug

```python
import time
from threading import Thread, current_thread, RLock


class Money:
    def __init__(self, user_id, balance):
        self.__user_id = user_id
        self.__balance = balance
        self.__lock = RLock()

    def get_balance(self):
        return self.__user_id, self.__balance

    def modify(self, count, operation):
        self.__lock.acquire()
        try:
            if operation == 'enter':
                self.__balance += count
            elif operation == 'outer' and count < self.__balance:
                time.sleep(0.005)
                self.__balance -= count
            else:
                return False
        finally:
            self.__lock.release()
        return True


def func(a, b, count):
    # a --> b , count
    if a.modify(count, 'outer'):
        b.modify(count, 'enter')


if __name__ == '__main__':
    zhangsan = Money('z201911112230', 10000)
    lisi = Money('l201911112230', 10000)
    t1 = Thread(target=func, args=(zhangsan, lisi, 8000))
    t2 = Thread(target=func, args=(zhangsan, lisi, 3000))
    t1.start()
    t2.start()
    t1.join()
    t2.join()
    print(zhangsan.get_balance())
    print(lisi.get_balance())
```

### 2.3. 死锁

当两个线程分别访问两个带锁的资源时，可能会出现死锁。比如：thread-1访问func01和fun02，thread-2访问func02和func01，当thread-1访问fun02时，fun02被thread-2锁住，此时thread-2需要访问func01，但是fun01却被thread-1锁住了。此时线程就阻塞了，不会出现报错。这种问题在多个锁的情况下很容易出现。

```python
# # Author: 轻课-何应生
from multiprocessing import Process,Lock,current_process
import time


def worker_a(lock1,lock2):
    with lock1:
        print("%s,PID:%d Get lock1" %(current_process().name,current_process().pid))
        time.sleep(1)
        with lock2:
            print("%s,PID:%d Get lock2" %(current_process().name,current_process().pid))


def worker_b(lock1,lock2):
    with lock2:
        print("%s,PID:%d Get lock2" %(current_process().name,current_process().pid))
        time.sleep(1)
        with lock1:
            print("%s,PID:%d Get lock1" %(current_process().name,current_process().pid))


def main():
    lock1,lock2=Lock(),Lock()
    process_a=Process(target=worker_a,args=(lock1,lock2),name="Worker a")
    process_b=Process(target=worker_b,args=(lock1,lock2),name="Worker b")
    process_a.start()
    process_b.start()
    process_a.join()
    process_b.join()


if __name__ == '__main__':
    main()
```

### 2.4. 总结

```
1.  锁的必要性
    当多线程对同一个对象就行修改时，会造成数据紊乱。如同时对同一个文件进行写入操作、修改全局变量等
    
2.  锁的问题
    锁是为了保证数据安全性才引入的，但是锁会降低多线程的执行效率
    如果没有特殊的必要性，不要轻易加锁
    锁的添加和释放是成对出现，采用 加锁; try:... finally: 释放锁，或者采用with语句来管理
    
3.  死锁
    避免线程使用多把锁
    避免不同线程采用不同的锁顺序
    在容易出现死锁的场景中设置锁的超时时间
```

---

## 3. 线程池

与多进程类似，多线程也有对应的线程池，线程池的出现是为了解决频繁开启多线程带来的资源消耗，尤其是在进程数量多，但是周期短的场景中。线程池的另一个好处是避免一次性线程开的数量过多造成服务器异常。

### 3.1. 线程池方法和属性

```
from concurrent.futures import ThreadPoolExecutor   # 导入线程池类
from concurrent.futures import ProcessPoolExecutor  # 导入进程池类

1.  ThreadPoolExecutor()
    Format: ThreadPoolExecutor(max_workers=None, thread_name_prefix='') --> obj
    Man:    创建线程池对象，如
            t_pool = ThreadPoolExecutor(max_workers=20)
            
2.  map()
    Format: t_pool.map(fn, *iterables, timeout=None, chunksize=1)
    Man:    提交多个线程到线程池，iterables 为可迭代的对象，其中的元素分别作为 fn 的参数
    
3.  submit()
    Format: t_pool.submit(fn, *args, **kwargs)  --> Future obj
    Man:    将fn提交到线程池中运行, t1 = t_pool.submit(fn)
    
4.  shutdown()
    Format: t_pool.shutdown()
    Man:    关闭线程池
    
5.  Future对象的方法
    (1) cancel()
        Format: t1.cancel() --> True/False
        Man:    如果任务真正执行，不可取消返回False；否则取消任务，并返回True
    (2) cancelled()
        Format: t1.cancelled() --> True/False
        Man:    如果任务是否被成功取消，是则返回True，否则返回False
    (3) running()
        Format: t1.running() --> True/False
        Man:    如果任务正在运行，则返回True
    (4) done()
        Format: t1.done() --> True/False
        Man:    如果任务执行完毕或者被取消则返回True
    (5) result()
        Format: t1.result(timeout=None)
        Man:    获取指定线程的返回结果，该方法会阻塞当前代码块直到取得结果， timeout为阻塞超时时间
    (6) add_done_callback()
        Format: t1.add_done_callback(fn)
        Man:    为t1添加一个回调函数，避免线程线程出现阻塞
    (7) exception()
        Format: t1.exception(timeout=None)
        Man:    获取t1引发的异常，无异常则返回None
```

### 3.2. 创建线程池

```python
import time
from concurrent.futures import ThreadPoolExecutor
from threading import current_thread, Thread


def func(num):
    ret = 0
    for n in range(num):
        ret += n
        time.sleep(0.01)
    return '%s:%s' % (current_thread().name, ret)


thread_list = []
thread_pool = ThreadPoolExecutor(10, thread_name_prefix='test_thread-')
for i in range(50):
    t = thread_pool.submit(func, i)
    thread_list.append(t)
for t in thread_list:
    print(t.result())
```

### 3.3. 使用回调函数

```python
from concurrent.futures import ThreadPoolExecutor


def func(n):
    if n <= 2:
        return 1
    else:
        return func(n-1) + func(n-2)


def get_result(thread):
    print(thread.result())


with ThreadPoolExecutor(4) as thread_pool:
    t1 = thread_pool.submit(func, 35)
    t2 = thread_pool.submit(func, 25)
    t3 = thread_pool.submit(func, 30)
    t1.add_done_callback(get_result)
    t2.add_done_callback(get_result)
    t3.add_done_callback(get_result)
    print('------')
```

```
# 从结果可以看出，使用 add_done_callback() 不会阻塞当前主线程
# Feature 对象会自动作为回调函数的参数
"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day10/练习/多线程/08-回调函数.py
75025
------
832040
9227465
```

---

## 4. 线程间通信

### 4.1. Queue常用方法

线程的Queue和进程类似，常用的方法几乎一致。

```
from queue import Queue             # 先进先出队列
from queue import LifoQueue         # 后进先出队列
from queue import PriorityQueue     # 优先级最小的元素先出


1.  Queue()
    format: task_q = Queue(maxsize=0)  --> obj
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

8.  full()
    format: task_q.full() --> True/False
    man:    队列满了返回True
  
9.  close()
    format: task_q.close()
    man:    关闭队列
```

### 4.2. 消费者、生产者模型

#### 4.2.1. 普通线程

```python
# Author: 轻课-何应生
import time
import random
from queue import Queue
from threading import Thread, current_thread, RLock
lock = RLock()


def producer(task_queue):
    thread_name = current_thread().name
    while True:
        num = random.randint(1, 100)
        task_queue.put('%s-%s' % (thread_name, num))
        time.sleep(0.5)


def consumer(task_queue):
    thread_name = current_thread().name
    while True:
        ret = task_queue.get()
        with lock:
            print('%s从队列中取出数据: %s' % (thread_name, ret))
        time.sleep(2)


def main():
    queue = Queue(maxsize=20)
    Thread(target=producer, args=(queue, ), name='Producer-1').start()
    Thread(target=producer, args=(queue, ), name='Producer-2').start()
    Thread(target=consumer, args=(queue, ), name='Consumer-1').start()
    Thread(target=consumer, args=(queue, ), name='Consumer-2').start()
    Thread(target=consumer, args=(queue, ), name='Consumer-3').start()
    Thread(target=consumer, args=(queue, ), name='Consumer-4').start()
    Thread(target=consumer, args=(queue, ), name='Consumer-5').start()
    Thread(target=consumer, args=(queue, ), name='Consumer-6').start()


if __name__ == '__main__':
    main()
```

```
# 需要注意的是为了保证输出的正常(多线程操作同一个文件句柄)，在外侧加了一个锁
"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day10/练习/多线程/09-queue.py
Consumer-1从队列中取出数据: Producer-1-37
Consumer-2从队列中取出数据: Producer-2-14
Consumer-3从队列中取出数据: Producer-1-32
Consumer-4从队列中取出数据: Producer-2-97
Consumer-5从队列中取出数据: Producer-2-87
Consumer-6从队列中取出数据: Producer-1-44
Consumer-1从队列中取出数据: Producer-1-19
Consumer-2从队列中取出数据: Producer-2-42
```

#### 4.2.2. 线程池

```python
import random
import time
from queue import Queue
from concurrent.futures import ThreadPoolExecutor
from threading import RLock, current_thread
lock = RLock()


def producer(task_queue):
    thread_name = current_thread().name
    while True:
        num = random.randint(1, 100)
        task_queue.put('%s-%s' % (thread_name, num))
        time.sleep(random.uniform(0.001, 0.01))


def consumer(task_queue):
    thread_name = current_thread().name
    while True:
        ret = task_queue.get()
        with lock:
            print('%s从队列中取出数据: %s' % (thread_name, ret))
        time.sleep(random.uniform(0.005, 0.05))


def main():
    queue = Queue(100)
    producer_pool = ThreadPoolExecutor(10, thread_name_prefix='producer')
    consumer_pool = ThreadPoolExecutor(40, thread_name_prefix='consumer')
    for i in range(10):
        producer_pool.submit(producer, queue)
    for i in range(40):
        consumer_pool.submit(consumer, queue)


if __name__ == '__main__':
    main()
```

```
"C:\Program Files\Python3\python.exe" E:/App_data/pycharm/learn/day10/练习/多线程/10-queue.py
consumer_0从队列中取出数据: producer_0-46
consumer_1从队列中取出数据: producer_1-44
consumer_2从队列中取出数据: producer_2-78
consumer_3从队列中取出数据: producer_3-29
consumer_4从队列中取出数据: producer_4-39
consumer_5从队列中取出数据: producer_5-70
```
