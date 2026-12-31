---
title: "09-3-CSS常用样式"
date: 2019-12-07T12:55:00+00:00
lastmod: 2019-12-07T12:55:00+00:00
layout: "wiki-doc"
book: "python"
yuque_slug: "qgb969"
yuque_url: "https://www.yuque.com/duduniao/python/qgb969"
weight: 30
---
## 1. 基础样式

### 1.1. 字体

```html
1.  字体类型：   
    Serif           "Times New Roman","Georgia"         带衬线字体，即带尖锐边角的字体
    Sans-serif      "Arial","Verdana"                   无衬线字体，即不带尖锐边角的字体
    Monospace       "Courier New","Lucida","Console"    等宽字体，所有的等宽字符具有相同的宽度

1.  font-family
    指定字体类型，一般指定多个字体，从左到右选择系统中已安装的第一个字体作为文本显示
    如: font-family: "Times New Roman", Times, serif;

2.  font-size
    指定字体大小，默认字体大小为 16px (16px=1em)

3.  font-weight
    指定字体的粗细，有六种表示方式：
    lighter: 细体
    normal: 默认字体
    bold: 粗体
    bolder: 更粗的字体
    inherit: 继承父类中的字体
    num: 属性从 100-900，其中400相当于 normal，700相当于 bold

4.  font-style
    定义文本是否是斜体，有三个属性：
    normal: 正常字体
    italic: 斜体，一种简单的字体风格，对每个字母的结构有一些小改动，来反映变化的外观
    oblique: 斜体，正常竖直文本的一个倾斜版本。
    通常情况下，italic 和 oblique 文本在 web 浏览器中看上去完全一样
```

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>基础样式</title>
    <style type="text/css">
        .h1 { font-family: "Microsoft Yahei","微软雅黑", "Arial", sans-serif;font-size: 20px; font-weight: lighter}
        .h2 { font-family: "宋体","微软雅黑", "Arial", sans-serif;font-size: 20px; font-weight: lighter}
        .h3 { font-family: "Consolas", "宋体", sans-serif;font-size: 1.5em; font-weight: bolder; font-style: italic}
    </style>
</head>
<body>
    <h4 class="h1">初入江湖的运维，笔记正在迁移中：onenote --> 语雀</h4>
    <h4 class="h2">初入江湖的运维，笔记正在迁移中：onenote --> 语雀</h4>
    <h4 class="h3">初入江湖的运维，笔记正在迁移中：onenote --> 语雀</h4>
    <h4 class="h4">初入江湖的运维，笔记正在迁移中：onenote --> 语雀</h4>
</body>
</html>
```

![image.png](img_001.webp)

### 1.2. 文本

```html
1.  text-align
    指定水平文本的对齐方式，有以下几个属性：
    center: 居中
    left: 左对齐
    right: 右对齐
    justify: 左右对其

2.  color
    指定字体颜色，有rgb、十六进制表示法、颜色单词表示法
    
3.  text-indent
    指定文本缩进情况，一般使用 em 作为单位，1em等于一个字符，如为负数则为悬挂缩进    

4.  text-decoration
    指定文本装饰效果，常用于去掉 <a> 标签中的下划线    
    none: 不装饰
    underline: 下划线
    overline: 上划线
    line-through: 中划线
    blink: 文本闪烁
    
5.  text-overflow
    指定文字溢出后显示方式，支持以下两个属性：
    clip：裁剪文本内容
    ellipsis: 使用 ... 表示

6.  white-space
    用于指定空白符如何显示，支持：
    值              空白符   换行符    自动换行
    pre-line        合并      保留      允许
    normal          合并      忽略      允许
    nowrap          合并      忽略      不允许
    pre             保留      保留      不允许
    pre-wrap        保留      保留      允许
    
7.  text-transform
    对文本进行大小写转换
    none: 默认值
    uppercase: 转大写
    lowercase: 转小写
    capitalize: 单词首字母大写

8.  line-height
    行高，当行高等于块级标签的height时，文本垂直居中，配合 text-align 实现文本在块元素居中
```

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>基础样式</title>
    <style type="text/css">
        .h1 { color: red; text-align: center; text-decoration: lightgreen line-through }
        .h2 { color: red; text-align: right; text-decoration: lightgreen underline }
        .h3 { color: red; text-align: left; text-decoration: lightgreen line-through; text-transform: uppercase }
    </style>
</head>
<body>
    <h4 class="h1">初入江湖的运维，笔记正在迁移中：onenote --> 语雀</h4>
    <h4 class="h2">初入江湖的运维，笔记正在迁移中：onenote --> 语雀</h4>
    <h4 class="h3">初入江湖的运维，笔记正在迁移中：onenote --> 语雀</h4>
    <h4 class="h4">初入江湖的运维，笔记正在迁移中：onenote --> 语雀</h4>
</body>
</html>
```

![image.png](img_002.webp)

### 1.3. 背景

```html
1.  backgroud-color
    设置背景颜色，支持 rbg,rgba,16进制数字,颜色单词
    
2.  backgroud-image
    设置背景图片，格式: backgroud-image: url('image_url');
    
3.  background-repeat
    设置背景图像的平铺方式，支持以下属性：
    repeat     默认。背景图像将在垂直方向和水平方向重复
    repeat-x   背景图像将在水平方向重复
    repeat-y   背景图像将在垂直方向重复
    no-repeate 背景图像将仅显示一次
    inherit    规定应该从父元素继承 background-repeat 属性的设置

4.  background-position
    设置背景图像的起始位置；属性有：
    可以从两个纬度上设定关键词：上中下 左中右
    垂直位置：top center bottom
    水平位置：left center right
    如仅规定了一个关键词，那么第二个值将是"center"

5.  background-size
    设置图片缩放比例，执行通过像素指定大小，也可以使用特殊值：
    contain: 缩放图片使得图片能填充容器大小，可以实现大图缩放成小图片
    cover: 缩放图片使得铺满容器
```

- 背景颜色

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>基础样式</title>
    <style type="text/css">
        .c1 { background-color: lightgreen; width: 300px; height: 100px; border: red solid }
        .c2 { background-color: rgb(144, 238, 144); width: 300px; height: 100px; border: red solid }
        .c3 { background-color: #90ee90; width: 300px; height: 100px; border: red solid }
        .c4 { background-color: rgba(144, 238, 144, 0.5); width: 300px; height: 100px; border: red solid }
    </style>
</head>
<body>
    <div class="c1"></div>
    <div class="c2"></div>
    <div class="c3"></div>
    <div class="c4"></div>
</body>
</html>
```

![image.png](img_003.webp)

- 背景图片

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>基础样式</title>
    <style type="text/css">
        .c1 { background-image: url("images/background_02.jpg");background-size: contain; width: 400px; height: 200px; border: red solid }
        .c2 { background-image: url("images/background_02.jpg");background-size: cover; width: 400px; height: 200px; border: red solid }
        .c3 {
            background-image: url("images/2019-11-30_09-25-46.jpg");
            background-size: 200px;
            background-repeat: no-repeat;
            background-position: right top;
            width: 400px;
            height: 200px;
            border: red solid
        }
    </style>
</head>
<body>
    <div class="c1"></div>
    <div class="c2"></div>
    <div class="c3">
        <p>背景图像将在水平方向重复</p>
        <p>背景图像将在垂直方向重复</p>
        <p>背景图像将仅显示一次</p>
    </div>
</body>
</html>
```

![image.png](img_004.webp)

### 1.4. 超链接

```html
1.  超链接的四种状态
    a:link      正常，未访问过的链接
    a:visited   用户已访问过的链接
    a:hover     当用户鼠标放在链接上时
    a:active    链接被点击的那一刻
    
2.  常见的a标签属性设置
    (1) 行内元素转行内块元素
        display: inline-block;
        width: npx;
        height: mpx;
        background-color: xxx;
                
    (2) 文本设置
        text-align: center      # 文本居中
        text-decoration: none;  # 去掉下划线
        color: xxx              # 设置统一的字体颜色
```

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>超链接属性</title>
    <style type="text/css">
        a {
            display: inline-block;
            width: 200px;
            height: 50px;
            background: lightslategrey;
            font-size: 1.5em;
            text-align: center;
            text-decoration: none;
            color: white;
        }
        a:hover { background-color: black }
    </style>
</head>
<body>
    <div>
        <a href="http://www.baidu.com" class="a1">百度一下</a>
        <a href="http://www.jd.com" class="a2">京东商城</a>
        <a href="http://www.google.com" class="a3">谷歌首页</a>
        <a href="http://www.bilibili.com" class="a4">哔哩哔哩</a>
    </div>
</body>
</html>
```

![image.png](img_005.webp)

### 1.5. 列表

```html
1.  list-style-type
    指定标记类型：
    none                    无标记。
    disc                    默认。标记是实心圆。
    circle                  标记是空心圆。
    square                  标记是实心方块。
    decimal                 标记是数字。
    decimal-leading-zero    0开头的数字标记。(01, 02, 03, 等。)
    lower-roman             小写罗马数字(i, ii, iii, iv, v, 等。)
    upper-roman             大写罗马数字(I, II, III, IV, V, 等。)
    lower-alpha             小写英文字母The marker is lower-alpha (a, b, c, d, e, 等。)
    upper-alpha             大写英文字母The marker is upper-alpha (A, B, C, D, E, 等。)
    lower-greek             小写希腊字母(alpha, beta, gamma, 等。)
    lower-latin             小写拉丁字母(a, b, c, d, e, 等。)
    upper-latin             大写拉丁字母(A, B, C, D, E, 等。)

2.  list-style-image
    指定图片作为标记，常用 gif 小图标
    list-style-image: url('sqpurple.gif');
    
3.  list-style-position
    指定序号和文本的关系:
    inside: 列表项目标记放置在文本以内，且环绕文本根据标记对齐
    outsize默认值。保持标记位于文本的左侧。列表项目标记放置在文本以外，且环绕文本不根据标记对齐。
```

```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>List</title>
    <style type="text/css">
        ul, ol { padding: 0; list-style-position: inside}
        .o1 { list-style-image: url("images/1.1.png"); }
        .o2 { list-style-image: url("images/1.2.png"); }
        .o3 { list-style-image: url("images/1.3.png"); }
    </style>
</head>
<body>
    <ul>
        <li class="u1">ul-list1</li>
        <li class="u2">ul-list2</li>
        <li class="u3">ul-list3</li>
    </ul>
    <ol>
        <li class="o1">ul-list1</li>
        <li class="o2">ul-list2</li>
        <li class="o3">ul-list3</li>
    </ol>
</body>
</html>
```

![image.png](img_006.webp)

### 1.6. 表格

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Table</title>
    <style type="text/css">
        table,th,td { border: black solid 1px ; border-collapse: collapse}
        th { width: 100px; height: 30px; font-weight: normal; background-color: tomato; color: white }
    </style>
</head>
<body>
    <table>
        <thead>
            <th>员工ID</th>
            <th>姓名</th>
            <th>性别</th>
            <th>部门</th>
        </thead>
        <tbody>
            <tr>
                <td>10001</td>
                <td>张三</td>
                <td>男</td>
                <td>开发部</td>
            </tr>
            <tr>
                <td>10002</td>
                <td>李四</td>
                <td>男</td>
                <td>运维部</td>
            </tr>
            <tr>
                <td>10003</td>
                <td>王五</td>
                <td>男</td>
                <td>开发部</td>
            </tr>
            <tr>
                <td>10004</td>
                <td>赵六</td>
                <td>男</td>
                <td>市场部</td>
            </tr>
        </tbody>
    </table>
</body>
</html>
```

![image.png](img_007.webp)

---

## 2. 简单布局(待完善)

### 2.1. 格式一

```html
<!DOCTYPE html>
<html lang="zh-cn">
<head>
    <meta charset="UTF-8">
    <title>Title</title>
    <style type="text/css">
        html, body, div, span, h1, h2, h3, h4, h5, h6, p, img,ol, ul, li, form, table, tbody, thead, tr, th, td {
            margin: 0;
            padding: 0;
            border: 0;
            vertical-align: baseline;
        }
        .clearfix:after {
            contain: '';
            clear: both;
            display: block;
        }
        .head {
            background-color: black;
            text-align: center;
            color: white;
        }
        .navigation {
            margin: 0 auto;
            height: 30px;
            width: 1000px;
            background-color: lightslategrey;
        }
        .head_link { width:1000px; margin: 0 auto ;}
        .a {
            display: inline-block;
            height: 30px;
            width: 100px;
            color: white;
            text-decoration: none;
        }
        .content {
            margin: 5px auto;
            width: 1000px;
            height: 600px;
        }
        .left_content {
            float: left;
            width: 250px;
            height: 600px;
            margin-right: 5px;
            background-color: lightgray;
        }
        .center_content {
            height: 600px;
            width: 480px;
            float: left;
            margin-right: 5px;
            margin-left: 5px;
            background-color: lightgreen;
        }
        .right_content {
            float: right;
            width: 250px;
            height: 600px;
            margin-left: 5px;
            background-color: lightgray;
        }
        .button {
            background-color: black;
            text-align: center;
            color: white;
        }
    </style>
</head>
<body>
    <div class="head"> <h1 class="head">头部区域</h1> </div>
    <div class="navigation">
        <div class="head_link">
            <a href="http://www.baidu.com" class="a a1">百度一下</a>
            <a href="http://www.jd.com" class="a a2">京东商城</a>
            <a href="http://www.google.com" class="a a3">谷歌首页</a>
            <a href="http://www.bilibili.com" class="a a4">哔哩哔哩</a>
        </div>
    </div>
    <div class="content_outside">
        <div class="content clearfix">
            <div class="left_content"></div>
            <div class="center_content"></div>
            <div class="right_content"></div>
        </div>
    </div>
    <div class="button"> <h1 class="button">底部区域</h1> </div>
</body>
</html>
```

![image.png](img_008.webp)
