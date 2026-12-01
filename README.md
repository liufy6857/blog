# Omom 博客

Omom 的技术博客 —— 记录 **虚拟化 / 网络 / 存储 / 系统 / 容器 / Linux** 方向的技术笔记与部署实践,以 VMware 生态为主线。

- **站点**:https://page.omom.cc/blog/
- **技术栈**:[Hugo](https://gohugo.io) 静态站点 + 自研 `omom` 杂志风主题
- **文章**:300+ 篇

## 目录结构

```
content/posts/<slug>/index.md        每篇文章(front matter + Markdown 正文 + 本地图片)
content/about.md                     关于页
content/archives.md                  归档页
content/categories/ · content/tags/  分类 / 标签索引
static/images/                       图床图片(按 YYYY/MM/DD/)
static/attachments/                  附件(PDF / MP4)
static/icons/                        徽章图标
themes/omom/                         自研主题(布局 / 样式 / 数据)
```

## 本地开发

```bash
hugo serve          # http://localhost:1313/blog/
hugo                # 构建到 public/
```

## 部署

推送到 `main` 分支即自动触发 GitHub Actions,构建并发布到 GitHub Pages。

## 说明

- 文章 slug 为短英文;`aliases` 保留旧地址 301 跳转,兼容历史链接。
- 首页 / 列表封面:优先取文章内第一张本地图片,无图时回退为分类渐变 + 首字占位。
- 如需手动指定封面,在文章 front matter 添加 `cover: <图片地址>`。