---
title: "09-4-JS-ECMAScript"
date: 2019-12-07T13:25:26+00:00
lastmod: 2019-12-07T13:25:26+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "vdk42z"
yuque_url: "https://www.yuque.com/duduniao/python/vdk42z"
weight: 31
---
## 1. JavaScript

### 1.1. JavaScript 特点

- 简单易用：可以使用任何文本编辑工具编写，只需要浏览器就可以执行程序
- 解释语言：事先不编译、逐行执行、无需进行严格的变量声明
- 基于对象：内置大量现成对象，编写少量程序可以完成目标

### 1.2. JavaScript 组成

- ECMAScript：JavaScript的语法标准。包括变量、表达式、运算符、函数、if语句、for语句等
- DOM：操作网页上的元素的API。比如让盒子移动、变色、轮播图等
- BOM：操作浏览器部分功能的API。比如让浏览器自动滚动

---

## 2. 基础语法

### 2.1. html 引入 js

```html
1.  引入外部 js 文件，此方式也是最常见最推荐的方式
		<script src="01-js.js"></script>

2.	在html代码中直接嵌入 js 代码
		<script>
        console.log('html 引入js成功');
    </script>
```

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
    <script src="01-js.js"></script>
    <script>
        console.log('html 引入js成功')
    </script>
</head>
<body>

</body>
</html>
```

![image.png](img_001.webp)

### 2.2. 注释

```javascript
1.  单行注释 //
		// console.log('引入 01-js.js 成功')
    // console.log('引入 01-js.js 成功')
    // console.log('引入 01-js.js 成功')
    // console.log('引入 01-js.js 成功')
    // console.log('引入 01-js.js 成功')

2.  多行注释 /* */
    /*console.log('引入 01-js.js 成功')
    console.log('引入 01-js.js 成功')
    console.log('引入 01-js.js 成功')
    console.log('引入 01-js.js 成功')
    console.log('引入 01-js.js 成功')*/
```

### 2.3. 变量和赋值

```html
1.  变量定义方式
		变量名有命名规范：只能由英语字母、数字、下划线、美元符号$构成，且不能以数字开头，一般不使用 $ 做变量名
    name=value: 定义的是全局变量，一般不会定义全局变量
    var name=value: 定义局部变量，主要是全局作用于和函数的作用于中会区分
    let name=value: 定义局部变量，比var的范围更更窄，只作用于当前代码块范围，一般用let比var多

2.  javascript中保留字
    abstract、boolean、byte、char、class、const、debugger、double、enum、export、extends、
    final、float、goto、implements、import、int、interface、long、native、package、private、
    protected、public、short、static、super、synchronized、throws、transient、volatile
```

---

## 3. 数据类型

### 3.1. 基础数据类型

```
1.  number
    js 中整数、小数都为 number 数据类型： var num=100;var num=1.02034
    常用方法： 
    num.toFixed(2)  // 保留两位小数
    
2.  string
    字符串数据类型: var a="abcd";var a='字符串'
    常用方法:
    .length                     #不加括号的是属性    返回长度
    .trim()                     #得到一个新值        移除空白
    .trimLeft()                 #移除左边的空白
    .trimRight()                #移除右边的空白
    .concat(value, ...)         #拼接
    .charAt(n)                  #n类似索引，从0开始，超过返回 ''
    .indexOf(substring, start)  #这个start是从索引几开始找，没有返回-1，有则返回子序列位置
    .slice(start, end)          #切片
    .toLowerCase()              #全部变小写
    .toUpperCase()              #全部变大写
    .split(delimiter, limit)    #切割字符串，切割后为数组
    
3.  boolean
    true: [], {}
    false: 0, undefined, '', null, NaN
    
4.  null
    空元素
    
5.  undefined
    未定义的对象，只定义了变量名，却没有定义值
```

### 3.2. 内置对象类型

```
1.  array
    (1) 数组定义
        var arr1=['red', 'yellow', 'blue']  // 直接定义，用的多
        var arr2=new Array()                // 构造函数，用的少
    (2) 数组的赋值
        如果索引值存在，则直接赋值替换原有的值
        如果索引值不存在，则创建该索引位置的元素，中间缺少的元素为 empty
    (3) 数组的常用方法
        .length	        数组的大小
        .push(ele)	    尾部追加元素
        .pop()	        获取尾部的元素
        .unshift(ele)	头部插入元素
        .shift()	    头部移除元素
        .slice(start, end)	切片
        .reverse()          在原数组上改的	反转
        .join(sep)          a1.join('+')，sep是连接符，将数组元素连接成字符串
        .concat(val, ...)   连个数组合并,得到一个新数组，原数组不变，连接数组
        .sort()  	          排序
        .forEach()          将数组的每个元素传递给回调函数
        .splice()           参数：1.从哪删(索引), 2.删几个  3.删除位置替换的新元素(可多个元素)删除元素，并向数组添加新元素。
        .map()              返回一个数组元素调用函数处理后的值的新数组

2.  JSON
    var str1 = '{"name": "chao", "age": 18}';
    var obj1 = {"name": "chao", "age": 18};
    var obj = JSON.parse(str1);         // JSON字符串转换成对象
    var str = JSON.stringify(obj1);     // 对象转换成JSON字符串

3.  Date
    (1) 定义date对象
        var dt=new Date()
    (2) 常用方法
        .getDate()      返回日期中天数，%d
        .getMonth()     返回日期中月份，%m
        .getFullYear()  返回日期中年份，%Y
        .getDay()       返回日期中星期，%w(0-6)
        .getHours()     返回时间中小数，%H
        .getMinutes()   返回时间中分钟，%M
        .getSeconds()   返回时间中秒数，%S
        
4.  RegExp
    (1) 创建正则表达式对象
        var reg1 = new RegExp("^[a-zA-Z][a-zA-Z0-9_]{5,11}$");
        var reg2 = /^[a-zA-Z][a-zA-Z0-9_]{5,11}$/;              // 常用
        两个参数:
        g：表示全局匹配，与 sed 中 g 一致
        i：忽略大小写，与 sed 中 i 一致
    (2) 正则表达式与string配合使用方法
        var str="xxxxxxxxxx"
        reg.test(str)               # 测试匹配是否成功
        str.match(reg)              # 测试匹配是否成功
        str.search(reg)             # 返回第一个匹配到的索引
        str.split(reg)              # 使用正则表达式切割
        str.replace(reg,new_str)    # 将匹配到reg部分替换成 new_str
        ------
        这里有个坑，执行 reg.test() 时，被检测对象为 'undefined'
        
5.  Math
    Math.floor(num)     # 进一法
    Math.cell(num)      # 去尾法
    Math.max(a,b)       # 取最大值
    Math.min(a,b)       # 取最小值
    Math.random()       # 取0-1之间随机数, 取[n-m] 之间随机数方法: n+(m-n)*Math.random()
```

![image.png](img_002.webp)

### 3.3. 数据类型转换

```
1.  string --> number
    parseInt(str)       # 取str中开头部分的数字取整(不会四舍五入)
    parseFloat(str)     # 取str中开头部分的浮点数
    
2.  --> string
    String(obj)         # 将指定的对象转为字符串
    var a=[1,2,3];String(a)     -->     "1,2,3"
    var a=1.293234;String(a)    -->     "1.293234"
    
3.  --> Boolean
    Boolean(obj)        # 将指定的对象转为布尔值
    var a=0;Boolean(a)      --> false
    var a=null;Boolean(a)   --> false
    var a ;Boolean(a)       --> false
    var a=[];Boolean(a)     --> true
    var a=12435;Boolean(a)  --> true
    var a='12345';Boolean(a)--> true
```

---

## 4. 运算符

```
1.  赋值运算符
    =           x=y     
    +=          x+=y    # x=x+y
    -=          x-=y    # x=x-y
    *=          x*=y    # x=x*y
    /=          x/=y    # x=x/y
    %=          x%=y    # x=x%y
    
2.  比较运算符
    >           大于
    <           小于
    >=          大于等于
    <=          小于等于
    ==          等于
    !=          不等于
    ===         等同于(类型和数值都相等)
    !==         不等同于
    -------------------------------------
    var x=1;var y='1';
    x==y; x===y;        --> true,false
    x!=y; x!==y;        --> false,true
    
3.  数学运算符
    +           加
    -           减
    *           乘
    /           除
    %           取余
    ++          自增
    --          自减
    ---------------------------------------
    var x=5;
    var y=x++       -->  y=5;x=6
    var y=++x       -->  y=6;x=6
    var y=x--       -->  y=5;x=4
    var y=--x       -->  y=4;x=4

4.  逻辑运算符
    &&          与
    ||          或
    !           非
```

---

## 5. 流程控制

```
1.  if条件分支
    (1) 单分支
        if (conditon) {
            coding
        }
    (2) else分支
        if (conditon) {
            coding
        } else {
            coding
        }
    (3) 多条件分支
        if (conditon) {
            coding
        } else if (conditon){
            coding
        ) else {
            coding
        }
    (4) 三元运算符
        a>b ? a:b  // a>b 为真返回a，否则返回b

2.  while
    var i = 1;          //初始化循环变量
    while(i<=9){        //判断循环条件
        console.log(i);
        i = i+1;        //更新循环条件
    }
    
3.  do...while        
    var i = 3;          //初始化循环变量
    do{

        console.log(i)  //不管有没有满足while中的条件do里面的代码都会走一次
        i++;            //更新循环条件

    }while (i<10)       //判断循环条件

4.  for
    for(var i = 1;i<=10;i++){
        console.log(i)
    }
 
    var arr = [1,2,3,4,5]
    for (n in arr){
            console.log(n)
    }
```

---

## 6. 函数

```
1.  函数的定义
    function fun_name() {
        coding
    }
    
2.  函数的调用
    fun_name()
    
3.  函数的参数和返回值
    (1) 返回值
        js函数的返回值只能有一个
        如果有多个返回值需要返回则拼凑成数组后返回
    (2) 函数可接受参数和形参数量并不匹配
    
4.  作用域
    全局变量: 在函数外声明的变量，作用在全局
    局部变量: 使用var声明的变量，仅作用域当前作用域范围
```

```javascript
function fn(a,b,c) {
    console.log("接收到的参数", arguments);
    console.log("形参数量",fn.length);
    console.log("实参数量",arguments.length);
    console.log("a:",a,"; b:",b,"; c:",c)
}
fn(1);
fn(1,2,3);
fn(1,2,3,4,5,6,7);
```

![image.png](img_003.webp)
