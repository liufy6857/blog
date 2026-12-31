---
title: "09-2-CSS基础"
date: 2019-12-07T12:52:02+00:00
lastmod: 2019-12-07T12:52:02+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "as3kb8"
yuque_url: "https://www.yuque.com/duduniao/python/as3kb8"
weight: 29
---
## 1. CSS 介绍

Cascading Style Sheet，层叠样式表。CSS的作用就是给HTML页面标签添加各种样式，定义网页的显示效果。简单一句话：CSS将网页内容和显示样式进行分离，提高了显示功能。

- HTML的不足：

- 不能够适应多种设备
- 要求浏览器必须智能化足够庞大
- 数据和显示没有分开
- 功能不够强大

- CSS的优势

- 使数据和显示分开
- 降低网络流量
- 使整个网站视觉效果一致
- 耦合性降低，使开发效率提高了（可以实现一个人负责写html，一个人负责写css）

---

## 2. CSS 使用方式

### 2.1. CSS 引入方式

#### 2.1.1. CSS 引入方式介绍

```
1.  行内引入
    在html标签中使用 style 属性直接指定当前标签的CSS样式。
    该方法会使得CSS样式代码的复用率极低，非常不推荐使用
    
2.  在style标签中直接指定
    在head标签中使用 style 标签指定属性.
    该方法会将大量CSS代码嵌入HTML文件中，耦合度过高，不推荐使用
    
3.  导入独立CSS文件
    (1) 在style标签中导入css文件
        该方法在 style 中使用 @import url('xxx.css'); 导入独立CSS文件，在实际使用中用的少
    (2) 使用link标签导入CSS文件
        在link标签中使用url方式导入CSS文件。
        这种方式可以实现多个页面共用相同的css文件，同时将 html 文件和 css 文件存放不同目录下，实现更好管理
    
4.  优先级问题
    行内引入方式优先级最高，其它方式优先级相同，写在后面的会覆盖前面的样式
```

#### 2.1.2. CSS样式引入方式案例

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>CSS 样式引入方式</title>
    <style type="text/css">
        @import url("02-css_reference.css");
        .t2 {
            color: lightgreen;
        }
    </style>
    <link rel="stylesheet" href="01-css_reference.css">
</head>
<body>
    <p class="t1" style="color:lightcoral">第一种引入方式：行内引入</p>
    <p class="t2">第二种引入方式：从style标签引入</p>
    <p class="t3">第三种引入方式：从link标签引入</p>
    <p class="t4">第四种引入方式：使用import导入</p>
</body>
</html>
```

- 01-css_reference.css

```css
.t3 {
    color: lime;
}
```

- 02-css_reference.css

```css
.t4 {
    color: burlywood
}
```

![image.png](img_001.webp)

#### 2.1.3. CSS样式引入方式的优先级

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>CSS 样式引入方式</title>
		<!-- <link rel="stylesheet" href="01-css_reference.css"> &lt;!&ndash; .t1 { background-color: yellow;} &ndash;&gt;-->
    <style type="text/css">
        .t1 {
            background-color: lightgreen;
        }
    </style>
    <link rel="stylesheet" href="01-css_reference.css"> <!-- .t1 { background-color: yellow;} -->
</head>
<body>
    <p class="t1" style="background-color: tomato;">first p tag</p>
    <p class="t1">second p tag</p>
</body>
</html>
```

![image.png](img_002.webp)

- 如果将 line 6 取消注释，将line 12 注释掉，效果如下：

![image.png](img_003.webp)

### 2.2. CSS 基本选择器

#### 2.2.1. 三种基本选择器说明

```
1.  标签选择器
    标签选择器是对某个标签的全局样式进行样式设计，而不能针对某个特定位置的特定标签微调样式
    可以同时对多个标签设置相同的样式，使用 tag1[,tag2,tag3,...] { style } 方式实现
    
2.  类选择器
    为标签设置class类名，一个标签可以有多个类，一个类可以被多个标签引用，格式: <tag class="c1 [c2 c3 ...]">
    可以同时对多个类设置相同的样式，使用 .c1[,.c2,.c3,...] { style } 方式实现

3.  id选择器
    为标签设置id名称，标签和id只能一对一，即一个标签只能有一个id，一个id只能被一个标签使用，id区分大小写。
    标签设置id的格式：<tag id="d1">，使用id设置样式的方式: #d1[,#d2,#d3,...] { style }
    
4.	优先级问题
		行内样式(1000) > id选择器(100) > 类选择器(10) > 标签选择器(1) > 继承(0)
    对于某个标签使用什么样式,是需要对该标签不同样式的权重相加取最大值来判定的
```

#### 2.2.2. 标签选择器

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>标签选择器</title>
    <style type="text/css">
        div {
            background-color: lightgreen;
        }
        span,p {
            background-color: tomato;
        }
    </style>
</head>
<body>
    <div><span>div / span</span></div>
    <span>span</span>
    <div><p>div / p</p></div>
</body>
</html>
```

![image.png](img_004.webp)

#### 2.2.3. 类选择器

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>标签选择器</title>
    <style type="text/css">
        .l1,.l2 {
            color: tomato;
        }
        .l3 {
            width: 200px;
            background-color: tomato;
            color: white;
        }
    </style>
</head>
<body>
    <div>
        <ul>
            <li class="l1">第一项</li>
            <li class="l2">第二项</li>
            <li class="l3">第三项</li>
        </ul>
    </div>
</body>
</html>
```

![image.png](img_005.webp)

#### 2.2.4. id选择器

```html
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>标签选择器</title>
    <style type="text/css">
        #d2,#d4 { background-color: tomato ; height: 20px ; width: 400px }
        div { background-color: lightgreen ; height: 30px ; width: 400px }
    </style>
</head>
<body>
    <div id="d1"></div>
    <div id="d2"></div>
    <div id="d3"></div>
    <div id="d4"></div>
    <div id="d5"></div>
</body>
</html>
```

![image.png](img_006.webp)

### 2.3. 高级选择器

#### 2.3.1. 高级选择器说明

```
1.  后代选择器
    格式: selector1 selector2 [selector3 ...] { style } 
    selector1,selector2,selector3 只要满足selector2是selector1的后代，
    selector3是selector2 后代就能被选中，中间是否存在其它标签并不重要
    
2.  子代选择器
    格式: tag1>tag2>[tag3 ...] { style }
    tag1,tag2,tag3 必须满足tag2是tag1的子代，tag3是tag2 子代才能被选中，中间不能存在其它标签

3.  毗邻选择
    格式: selector1+selector2 { style }
    只要满足 selector1 后面有若干个 selector2，那么第一个 selector2 就会被选中。
    这个selector不一定是标签，可以是类名称

4.  弟弟选择器
    格式: selector1+selector2 { style }
    只要满足 selector1 后面有若干个 selector2，那么所有的 selector2 就会被选中。
    这个selector不一定是标签，可以是类名称

5.  并集选择器
    格式: selector1,selector2[,selector3,...] { style }
    只要被 selector1,selector2,selector3 中任意一个选择器选中即可，* 表示所有标签

6.  交集选择器
    格式: tag.class_name { type }
    需要同时被 tag 标签选择器选中，同时需要被 name 的class选择器选中，* 表示所有标签

7.  属性选择器
    格式：tag[attribute="xxx"] { style }
    被tag标签选中，* 表示所有标签，同时tag标签具备特定属性，属性支持以下几种：
    attribute: 只有属性，没有value。只有要求具备 attribute 属性
    attribute="xxx": 要求属性的值必须是 xxx
    attribute^="xxx": 要求属性以 xxx 开头
    attribute$="xxx": 要求属性以 xxx 结尾
    attribute*="xxx": 要求 xxx 为属性值中的一部分
    attribute~="xxx": 要求属性值为列表(以空格分割)， xxx 为列表中的一个元素

8.  伪类选择器
    伪类选择器一般用在以下几种情况：
    a 标签中：
        a:link      a标签没有被访问的时候、
        a:visited   a标签被访问后
        a:active    鼠标按下a的时候，且尚未松开鼠标时
    input 标签中：
        input:focus input标签获得焦点时，光标在输入框
    其它标签中:
        :hover      鼠标悬浮时

9.  伪元素选择器
    常用的伪元素选择器有三个：
    (1) before: 在选中的元素前添加 content，style 是针对 content 设置的
        selector:before {
            content: "xxx"
            style
        }
    (2) after：在选中的元素后添加 content，style 是针对 content 设置的，常用于清除浮动功能
        selector:after {
            content: "xxx"
            style
        }
    (3) first-letter：对选中元素的首字母设置样式
        selector:first-letter {
            style
        }
```

#### 2.3.2. 后代选择器

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>selector</title>
    <style type="text/css">
        div p {
            background-color: tomato;
            color: white;
        }
        ol li span {
            background-color: lightgreen;
            color: darkgoldenrod;
        }
    </style>
</head>
<body>
    <div><p>这是 body/div 下的 p 标签</p></div>
    <div>
        <ol>
            <li><p>这是 div/ol/li 下的 p 标签</p></li>
            <li><span>这是 div/ol/li 下的 span 标签</span></li>
        </ol>
    </div>
    <p>这是 body 下的 p 标签</p>
</body>
</html>
```

![image.png](img_007.webp)

#### 2.3.3. 子代选择器

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>selector</title>
    <style type="text/css">
        div>p {
            background-color: tomato;
            color: white;
        }
        ol>li>span {
            background-color: lightgreen;
            color: darkgoldenrod;
        }
    </style>
</head>
<body>
    <div><p>这是 body/div 下的 p 标签</p></div>
    <div>
        <ol>
            <li><p>这是 div/ol/li 下的 p 标签</p></li>
            <li><span>这是 div/ol/li 下的 span 标签</span></li>
        </ol>
    </div>
    <p>这是 body 下的 p 标签</p>
</body>
</html>
```

![image.png](img_008.webp)

#### 2.3.4. 毗邻选择器&弟弟选择器

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>selector</title>
    <style type="text/css">
        div+p {
            background-color: tomato;
            width: 200px;
        }
        div~div {
            background-color: red;
            color: white;
        }
    </style>
</head>
<body>
    <div></div>
    <p>这是 body 下的 p 标签</p>
    <p>这是 body 下的 p 标签</p>
    <div>
        <div><span>这是 body/div/div/span 标签</span></div>
        <div><span>这是 body/div/div/span 标签</span></div>
        <div><span>这是 body/div/div/span 标签</span></div>
    </div>
</body>
</html>
```

![image.png](img_009.webp)

#### 2.3.5. 交集和并集选择器

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>selector</title>
    <style type="text/css">
        p,span {
            color: tomato;
        }
        div.d3 {
            background-color: lightgreen;
        }
    </style>
</head>
<body>
    <div class="d1"></div>
    <p class="p1">这是 body 下的 p 标签</p>
    <p>这是 body 下的 p 标签</p>
    <div class="d1">
        <div class="d2"><span>这是 body/div/div/span 1 标签</span></div>
        <div class="d2"><span>这是 body/div/div/span 2 标签</span></div>
        <div class="d2"><span>这是 body/div/div/span 3 标签</span></div>
    </div>
    <div class="d2"><span>这是 body/div/span 1 标签</span></div>
    <div class="d3"><span>这是 body/div/span 2 标签</span></div>
    <div class="d2"><span>这是 body/div/span 3 标签</span></div>
</body>
</html>
```

![image.png](img_010.webp)

#### 2.3.6. 属性选择器

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>selector</title>
    <style type="text/css">
        input[type="password"] { background-color: lightgreen }
        input[value] { background-color: tomato }
        textarea[name$="02"] { background-color: blue }
    </style>
</head>
<body>
    <div>
        <input type="text" value="xxx"><br>
        <input type="password" name="password">
        <textarea name="text-01" cols="30" rows="5"></textarea>
        <textarea name="text-02" cols="30" rows="10"></textarea>
        <textarea name="text-03" cols="30" rows="15"></textarea>
    </div>
</body>
</html>
```

![image.png](img_011.webp)

#### 2.3.7. 伪类选择器

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>selector</title>
    <style type="text/css">
        a.bilibili {font-size: large}
        a.bilibili:link {color: tomato}
        a.bilibili:visited {color: lightgreen}
        a.bilibili:active {color: blue}
        input[type="text"]:focus {background-color: tomato}
        div { width: 200px; height: 50px}
        div:hover {background-color: yellow}
    </style>
</head>
<body>
    <div>
        <div></div>
        <a class="bilibili" href="http://www.bilibili.com" target="_blank">哔哩哔哩动画</a><br>
        <input type="text" value="xxx"><br>
    </div>
</body>
</html>
```

![image.png](img_012.webp)

```
# 实际测试情况描述:
1.	a标签:
		从来没有被访问时: tomato --> link
    按下鼠标左键,尚未松开时: blue --> active
    访问后: lightgreen --> visited
2. 	div标签:
		鼠标未放到div区域时(鼠标未悬浮在div上): 无色
    鼠标放到div区域时(鼠标悬浮在div上): yellow --> hover
3.  input:
		光标未停留在输入框时: 无色
    光标停留在输入框时: tomato --> focus
```

#### 2.3.8. 伪元素选择器

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>selector</title>
    <style type="text/css">
        .p1:first-letter {
            font-size: larger;
            color: red;
        }
        .p2:before {
            content: "****";
            color: tomato;
        }
        .p3:after {
            content: "****";
            color: blue;
        }
    </style>
</head>
<body>
    <p class="p1">hello world</p>
    <p class="p2">hello world</p>
    <p class="p3">hello world</p>
</body>
</html>
```

![image.png](img_013.webp)

### 2.4. 盒子模型

#### 2.4.1. 盒子模型基础属性

![](img_014.gif)

```html
1.  盒子模型
    在html页面框架中，页面中各个元素是由一个一个方块堆叠起来的，
    每个方块有自己颜色、边框、边距和内容组成，方块之间嵌套和堆叠组成了页面，这就是盒子模型

2.  盒子模型的基础属性
    (1) content, 内容区域
        width：  内容的宽度，单位 px
        height： 内容的高度，单位 px
    (2) padding, 内边距
        盒子边框到内容区域的距离
    (3) border, 盒子边框
        指盒子本身的宽高
    (4) margin, 外边距
        盒子的边框与周围盒子边框之间的距离  
    (5) 盒子大小计算
        如果一个盒子设置了padding，border，width，height
        盒子的真实宽度=width+2*padding+2*border
        盒子的真实高度=height+2*padding+2*border
    
3.  padding属性
    padding有上下左右四个属性，表示方式有以下几种：
    (1) 使用四种属性指定
        padding-top: 30px;
        padding-bottom: 30px;
        padding-left: 30px;
        padding-right: 30px;
    (2) 使用padding简写
        padding: 20px 30px 40px 50px ;  /*上 右 下 左*/
        padding: 20px 30px 40px;        /*上 左右  下*/
        padding: 20px 30px;             /*上下 左右*/
        padding: 20px;                  /*上下左右*/
    
4.  border属性
    border有三种属性，分别是 边框粗细、边框线条类型、边框颜色，另外边框也分为上下左右四条边，可以自由定义：
    (1) 边框粗细:
        border-with: 2px 4px 6px 8px;   /*上 右 下 左*/
        border-with: 2px 4px 6px;       /*上 左右  下*/
        border-with: 2px 4px;           /*上下 左右*/
        border-with: 2px;               /*上下左右*/
    (2) 边框线条类型
        border-type: solid dashed dotted double;
        具体分类如下：
        border-style:solid;  /*实线边框*/
        border-style:dashed; /*虚线*/
        border-style:dotted; /*点线*/
        border-style:double; /*双线边框*/
        border-style:hidden; /*隐藏边框*/
        border-style:none;   /*不显示边框*/
        border-style:outset;  /*根据border-color的值画3D凸边*/
        border-style:ridge;  /*根据border-color的值画菱形边框*/
        border-style:groove; /*根据border-color的值画3D凹槽*/
        border-style:inherit; /*根据border-color的值画菱形边框*/
        border-style:inset;  /*根据border-color的值画3D凹边*/
    (3) 画多边形
        调整边框的粗细和颜色，可以化出简单的多边形
        
5.  margin属性
    (1) 基本属性
        margin: 20px;           /*表示四个方向的外边距离为20px*/    
        margin-top: 30px;       /*表示盒子向下移动了30px*/    
        margin-left: 50px;      /*表示盒子向右移动了50px*/    
        margin-right: 100px;    /*表示盒子距离右面的盒子100px*/    
        margin-bottom: 100px;   /*表示盒子距离下面的盒子100px*/
    (2) margin 塌陷问题
        两个相邻平级盒子中，间距取决于最大的那个盒子的 margin 边距
        一个盒子内部嵌套子盒子时，子盒子与父盒子边距用父盒子的 padding 设置，避免使用子盒子的 margin

    (3) 盒子居中问题
        左右居中： margin-left: auto; /* 尽可能远离左侧 */； margin-right: auto; /* 尽可能远离右侧 */
        上下居中： 调整padding来实现

6.  border-radius
    这是边角的曲率，即边角的曲率。当border-radius值等于 二分之一边框时即半圆。
```

#### 2.4.2. padding 属性

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>盒子模型</title>
    <style type="text/css">
        .c1 {
            background-color: lightgreen;
            width: 300px; /* 虽然写的是300px，但实际上被内部 c2 撑到了 360 */
            padding: 10px 20px 20px 40px;
        }
        .c2 {
            width: 300px;
            height: 100px;
            background-color: tomato;
        }
    </style>
</head>
<body>
    <div class="c1">
        <div class="c2"></div>
    </div>
</body>
</html>
```

![image.png](img_015.webp)

#### 2.4.3. border属性

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>盒子模型</title>
    <style type="text/css">
        .c1 {
            background-color: lightgreen;
            width: 300px;
            padding: 10px 20px 20px 40px;
        }
        .c2 {
            border-width: 2px 4px 6px 8px; /* 盒子的实际宽高编程了 312 x 108 */
            border-style: solid dotted dashed double;
            border-color: darkgray darkblue darkorange darkkhaki;
            width: 300px;
            height: 100px;
            background-color: tomato;
        }
    </style>
</head>
<body>
    <div class="c1">
        <div class="c2"></div>
    </div>
</body>
</html>
```

![image.png](img_016.webp)

#### 2.4.4. margin属性

- 同级别相邻盒子外边距以较大边距盒子的margin为准

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>margin</title>
    <style type="text/css">
        div {
            width: 400px;
            height: 150px;
        }
        .c1 {
            margin: 50px;
            background-color: tomato;
        }
        .c2 {
            margin: 20px;
            background-color: lightgreen;
        }
    </style>
</head>
<body>
    <div class="c1"></div>
    <div class="c2"></div>
</body>
</html>
```

![image.png](img_017.webp)

- 嵌套盒子的margin塌陷问题

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>margin</title>
    <style type="text/css">
        .c1 {
            width: 400px;
            height: 150px;
            background-color: tomato;
            /*border-color: red;*/
            /*border-style: solid;*/
        }
        .c2 {
            width: 200px;
            height: 100px;
            background-color: lightgreen;
            /* 内部盒子的margin-top会会出现塌陷问题，margin-top 不生效 */
            margin-top: 50px;
            /* 以下两行代码为了实现居中效果 */
            margin-left: auto;
            margin-right: auto;
        }
    </style>
</head>
<body>
    <div class="c1">
        <div class="c2"></div>
    </div>
</body>
</html>
```

![image.png](img_018.webp)

- 解决margin塌陷问题: 外盒子添加边框(不推荐)

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>margin</title>
    <style type="text/css">
        .c1 {
            width: 400px;
            height: 150px;
            background-color: tomato;
            border-color: black;
            border-style: solid;
        }
        .c2 {
            width: 200px;
            height: 100px;
            background-color: lightgreen;
            /* 内部盒子的margin-top会会出现塌陷问题，margin-top 不生效 */
            margin-top: 50px;
            /* 以下两行代码为了实现居中效果 */
            margin-left: auto;
            margin-right: auto;
        }
    </style>
</head>
<body>
    <div class="c1">
        <div class="c2"></div>
    </div>
</body>
</html>
```

![image.png](img_019.webp)

- 解决margin塌陷问题: 外盒子使用padding属性

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>margin</title>
    <style type="text/css">
        .c1 {
            width: 400px;
            height: 100px;
            background-color: tomato;
            /* padding-top 增加50px后，相应的height需要减少50px */
            padding-top: 50px;
        }
        .c2 {
            width: 200px;
            height: 100px;
            background-color: lightgreen;
            /* 内部盒子的margin-top会会出现塌陷问题，margin-top 不生效 */
            /*margin-top: 50px;*/
            /* 以下两行代码为了实现居中效果 */
            margin-left: auto;
            margin-right: auto;
        }
    </style>
</head>
<body>
    <div class="c1">
        <div class="c2"></div>
    </div>
</body>
</html>
```

![image.png](img_020.webp)

#### 2.4.5. 盒子居中问题

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>margin</title>
    <style type="text/css">
        .c1 {
            width: 400px;
            height: 125px;
            background-color: tomato;
            padding-top: 25px;
        }
        .c2 {
            width: 200px;
            height: 100px;
            background-color: lightgreen;
            /* margin-left:auto 尽可能向右靠，margin-right:auto 尽可能向左靠 */
            margin: 0 auto;
        }
    </style>
</head>
<body>
    <div class="c1">
        <div class="c2"></div>
    </div>
</body>
</html>
```

![image.png](img_021.webp)

#### 2.4.6. 清除默认边距

在默认样式下, <body> <li> 等都有默认边距,影响美观,因此一般会先清除这些默认边距再排版:

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>margin</title>
		<!-- <link rel="stylesheet" href="11-clear_default_style.css"> -->
    <style type="text/css">
        .c1 {
            width: 400px;
            height: 125px;
            background-color: tomato;
            padding-top: 25px;
        }
        .c2 {
            width: 200px;
            height: 100px;
            background-color: lightgreen;
            margin: 0 auto;
        }
        li {
            background-color: lightsalmon;
            width: 100px;
        }
    </style>
</head>
<body>
    <div class="c1">
        <div class="c2"></div>
    </div>
    <ul>
        <li>first</li>
        <li>first</li>
    </ul>
</body>
</html>
```

![image.png](img_022.webp)

取消 line 6 的注释后:

![image.png](img_023.webp)

```css
/* reference: https://meyerweb.com/eric/tools/css/reset/ */
html, body, div, span, applet, object, iframe,h1, h2, h3, h4, h5, h6, p, blockquote, pre,a, abbr, acronym, address,
big, cite, code, del, dfn, em, img, ins, kbd, q, s, samp, small, strike, strong, sub, sup, tt, var, b, u, i, center,
dl, dt, dd, ol, ul, li, fieldset, form, label, legend, table, caption, tbody, tfoot, thead, tr, th, td, article, aside,
canvas, details, embed, figure, figcaption, footer, header, hgroup, menu, nav, output, ruby, section, summary, time,
mark, audio, video {
	margin: 0;
	padding: 0;
	border: 0;
	font-size: 100%;
	font: inherit;
	vertical-align: baseline;
}
/* HTML5 display-role reset for older browsers */
article, aside, details, figcaption, figure,
footer, header, hgroup, menu, nav, section {
	display: block;
}
body {
	line-height: 1;
}
ol, ul {
	list-style: none;
}
blockquote, q {
	quotes: none;
}
blockquote:before, blockquote:after,
q:before, q:after {
	content: '';
	content: none;
}
table {
	border-collapse: collapse;
	border-spacing: 0;
}
```

#### 2.4.7. 圆角矩形和园

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
    <style type="text/css">
        .d1 {
            width: 400px;
            height: 200px;
            background-color: tomato;
            border: black 2px solid;
            border-radius: 50px;
        }
        .d2 {
            margin-top: 20px;
            width: 200px;
            height: 200px;
            background-color: lightgreen;
            border: black 2px solid;
            border-radius: 100px;
        }
    </style>
</head>
<body>
    <div class="d1"></div>
    <div class="d2"></div>
</body>
</html>
```

![image.png](img_024.webp)

---

## 3. 标准文档流

### 3.1. 标准文档流特点

文档流指的是元素排版布局过程中，元素会默认自动从左往右，从上往下的流式排列方式。并最终窗体自上而下分成一行行，并在每行中从左至右的顺序排放元素。标准文档流具备以下三个特点:

- 空白符折叠问题
- 高矮不齐,但是底边对其
- 根据显示窗口自动换行

标准文档流将元素分成两类:

- 行内元素:

与其他元素并排，不能设置宽高，不能设置宽、高。默认的宽度就是文字的宽度

- 块级元素

霸占一行，不能与其他任何元素并列，能接受宽、高

HTML和CSS对标签的分类 (原文: [https://www.jianshu.com/p/4921ba9e101d](https://www.jianshu.com/p/4921ba9e101d))：

![](img_025.webp)

### 3.2. 行内与块级元素转换

```
1. 	display属性
		dispaly: block;          /* 转为块元素 */
		dispaly: inline;         /* 转为行内元素 */
		display: inline-block;   /* 转为行内块元素 */
```

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
    <style type="text/css">
        ol,ul,body { padding: 0 }
        ol>li {
            display: inline
        }
        ul>li {
            display: inline-block;
            width: 50px;
            height: 50px;
            background-color: lightgreen;
        }
        div>span {
            display: block;
            background-color: tomato;
            width: 100px;
        }
    </style>
</head>
<body>
    <ol>
        <li>line 1</li>
        <li>line 2</li>
        <li>line 3</li>
        <li>line 4</li>
    </ol>
    <ul>
        <li>line 1</li>
        <li>line 2</li>
        <li>line 3</li>
        <li>line 4</li>
    </ul>
    <div>
        <span>span 1</span>
        <span>span 2</span>
        <span>span 3</span>
        <span>span 4</span>
    </div>
</body>
</html>
```

![image.png](img_026.webp)

### 3.3. 浮动

#### 3.3.1. 浮动的特点

```
1.  设置浮动
    在标准文档流中，一个块级元素会独占一行，如果需要一行显示多个块级元素，
    要么通过行内块来实现，要么脱离标准文档流(脱标)，脱标方法又分为浮动和定位。
    当div宽度不足以容纳全部内部元素浮动到一行时，会出现浮动换行情况。
    float: none; /* 默认值，不浮动 */
    float: left; /* 向左浮动 */
    float: right;  /* 向右浮动 */
    
2.  浮动的特点
    (1) 浮动的元素会脱离标准文档流
    (2) 浮动的元素互相贴靠
    (3) 浮动的元素有"字围"效果
    (4) 收缩的效果
    
3.  避免浮动导致的父盒子塌陷问题
    (1) 设置父盒子的宽高(不推荐)
        
    (2) 添加新的子盒子div，并设置该子盒子清除浮动 (不推荐)
        <div>
            <div> <div>
            <div class="clear"> </div>
        </div>
        ---
        .clear { clear:both }
    (3) 使用伪类选择器 (推荐)
        <div class="clearfix">
            <div></div>
            <div></div>
        </div>
        ---
        .clearfix:after {
            content: '';
            clear: both;
            display: block;
        }
```

#### 3.3.2. 浮动后的效果

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
    <style type="text/css">
        .c1 {
            border: solid blue;
        }
        .c2 {
            float: left;
            height: 100px;
            width: 200px;
            background-color: tomato;
        }
        span {
            background-color: lightgreen;
            float: left;
            width: 200px;
            border: solid black;
        }
        p {
            float: right;
            margin: 0;
            border: solid black;
        }
    </style>
</head>
<body>
    <div class="c1">
        <!-- c2，span和p浮动后，c1的高度又变回了0 -->
        <!-- 向左和向右浮动后的位置是相对于浏览器边框而言的，随着宽度而发生变化 -->
        <div class="c2"></div>
        <!-- span浮动后，变成成了一个块 -->
        <span>Hello world</span>
        <span>Hello world</span>
        <span>Hello world</span>
        <p>这只是一个段落</p>
    </div>
</body>
</html>
```

![image.png](img_027.webp)

#### 3.3.3. 清除浮动

- 清除浮动前，c1 的子元素浮动导致 c1 宽高变为0

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>浮动</title>
    <style type="text/css">
        div div {
            width: 200px;
            height: 200px;
        }
        .c1 { background-color: blue }
        .c2 { background-color: tomato;float: left }
        .c3 { background-color: lightgreen;float: left }
        .c4 { background-color: lightsalmon;float: left }
    </style>
</head>
<body>
    <div class="c1">
        <div class="c2"></div>
        <div class="c3"></div>
        <div class="c4"></div>
    </div>

</body>
</html>
```

![image.png](img_028.webp)

- 新增空 div ，并设置其高度，用于填充父div

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>浮动</title>
    <style type="text/css">
        div div { width: 200px;height: 200px; float: left }
        .c1 { background-color: blue }
        .c2 { background-color: tomato }
        .c3 { background-color: lightgreen }
        .c4 { background-color: lightsalmon }
        .clear { float: none; clear: both }
    </style>
</head>
<body>
    <div class="c1">
        <div class="c2"></div>
        <div class="c3"></div>
        <div class="c4"></div>
        <div class="clear"></div>
    </div>
</body>
</html>
```

![image.png](img_029.webp)

- 使用伪类选择器

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>浮动</title>
    <style type="text/css">
        div div { width: 200px;height: 200px; float: left  }
        .c1 { background-color: blue; width: 800px; border-style: solid }
        .c2 { background-color: tomato }
        .c3 { background-color: lightgreen }
        .c4 { background-color: lightsalmon }
        .c5 { background-color: red; width: 800px; border-style: solid }
        .clearfix:after {
            content: '';
            clear: both;
            display: block;
        }
    </style>
</head>
<body>
    <div class="c1 clearfix">
        <div class="c2"></div>
        <div class="c3"></div>
    </div>
    <div class="c5 clearfix">
        <div class="c4"></div>
    </div>
</body>
</html>
```

![image.png](img_030.webp)

#### 3.3.4. 多行浮动

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
    <style type="text/css">
        .clearfix:after {
            content: '';
            clear: both;
            display: block;
        }
        .d1 {
            width: 400px;
            background-color: tomato;
            border: black 2px solid;
        }
        ul,li {
            margin: 0;
            padding: 0;
        }
        li {
            float: left;
            width: 98px;
            border: black solid 1px;
            background-color: lightgreen;
            text-align: center;
            line-height: 30px;
            color: white;
        }
    </style>
</head>
<body>
    <div class="d1 clearfix">
        <ul type="none">
            <li>list1</li>
            <li>list2</li>
            <li>list3</li>
            <li>list4</li>
            <li>list5</li>
        </ul>
    </div>
</body>
</html>
```

![image.png](img_031.webp)

### 3.4. 定位

#### 3.4.1. 定位含义

```html
1.  相对定位
    格式: position: relative; [top: 100px; left: 200px; right: 10px; bottom: 10px]
    相对于原来的位置发生移动,但是仍然占用原来的位置:
    top:100px: 相对于原来位置下移100px
    left: 200px: 相对于原来位置右移200px

2.  绝对定位
    格式: position: absolute; [top: 100px; left: 200px; right: 10px; bottom: 10px]
    相对于最近使用position属性的父类元素(不是父级,可以相隔很多层级)发生移动,但是不是占用原有位置
    如果父类元素没有使用 position 的,则相对于整个页面顶部发生移动
    
3.  固定定位
    格式: position: fixed; [top: 100px; left: 200px; right: 10px; bottom: 10px]
    相对于浏览器边框位置固定,不会随着滚动条发生变化
```

#### 3.4.2. 相对定位

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
    <style type="text/css">
        .c1 { height: 100px; width: 100px; background-color: lightgreen }
        .c5 { height: 100px; width: 100px; background-color: tomato; position: relative; top: 100px; left: 200px }
        .c6 { height: 100px; width: 100px; background-color: lightpink }
    </style>
</head>
<body>
    <div class="c1">
        <div class="c2"></div>
        <div class="c3"></div>
        <div class="c4"></div>
    </div>
    <div class="c5"></div>
    <div class="c6"></div>
</body>
</html>
```

![image.png](img_032.webp)

#### 3.4.3. 绝对定位

- 相对于页面顶部发生移动

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
    <style type="text/css">
        .c1 { height: 100px; width: 100px; background-color: lightgreen }
        .c5 { height: 100px; width: 100px; background-color: tomato; position: absolute; top: 100px; left: 100px }
        .c6 { height: 100px; width: 100px; background-color: lightpink }
    </style>
</head>
<body>
    <div class="c1">
        <div class="c2"></div>
        <div class="c3"></div>
        <div class="c4"></div>
    </div>
    <div class="c5"></div>
    <div class="c6"></div>
</body>
</html>
```

![image.png](img_033.webp)

- 相对于父类元素发生移动

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
    <style type="text/css">
        .c1 { height: 100px; width: 100px; background-color: lightgreen; position: relative; top: 200px; left: 200px}
        .c2 { height: 100px; width: 100px; background-color: tomato; position: absolute; top: 100px; left: 100px }
        .c6 { height: 100px; width: 100px; background-color: lightpink }
    </style>
</head>
<body>
    <div class="c1">
        <div class="c2"></div>
        <div class="c3"></div>
        <div class="c4"></div>
    </div>
    <div class="c5"></div>
    <div class="c6"></div>
</body>
</html>
```

![image.png](img_034.webp)

#### 3.4.4. 固定定位

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
    <style type="text/css">
        .c1 { height: 100px; width: 100px; background-color: lightgreen }
        .c2 { height: 100px; width: 100px; background-color: tomato }
        .c4 { height: 50px; width: 200px; background-color: blue; position: fixed; top: 150px; left: 80px}
        .c6 { height: 1000px; width: 100px; background-color: lightpink }
    </style>
</head>
<body>
    <div class="c1">
        <div class="c2"></div>
        <div class="c3"></div>
        <div class="c4"></div>
    </div>
    <div class="c5"></div>
    <div class="c6"></div>
</body>
</html>
```

![image.png](img_035.webp)

### 3.5. 层叠

```html
1.  Z-index 属性
    格式: z-index: N; (N 为正整数)
    说明:       
    (1) z-index 值表示谁压着谁，数值大的压盖住数值小的;z-index值一样，那么谁写在HTML后面谁在层级更高
    (2) 只有定位了的元素，才能有z-index,也就是说，不管相对定位，绝对定位，固定定位
    (3) 浮动元素不具备 z-index 属性
    (4) 从父现象：父亲怂了，儿子再牛逼也没用
```

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
    <style type="text/css">
        div { height: 100px; width: 200px }
        .c1 { width: 500px; background-color: lightgreen; position: relative; z-index: 0 }
        .c2 { background-color: tomato; position: absolute; top: 0; left:20px; z-index: 500 }
        .c5 { background-color: lightsalmon; position: absolute; top: 8px; left:60px ; z-index: 100}
        .c6 { background-color: lightpink ; position: absolute; top: 8px; left:100px ; z-index: 200}
        .c7 { background-color: lightslategrey; position: absolute; top: 8px; left:150px }
    </style>
</head>
<body>
    <div class="c1">
        <span>C1</span>
        <div class="c2">C2</div>
        <div class="c3"></div>
    </div>
    <div class="c5">C5</div>
    <div class="c6">C6</div>
    <div class="c7">C7</div>
</body>
</html>
```

![image.png](img_036.webp)
