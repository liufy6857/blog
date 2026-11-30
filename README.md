# Omom 博客(静态版)

这是 omom.cc 博客的静态站点版本,由 WordPress 迁移而来,使用 [Hugo](https://gohugo.io) + [PaperMod](https://github.com/adityatelange/hugo-PaperMod) 主题,托管在 GitHub Pages。

- **文章**:304 篇(源自 wp-githuber-md 插件的 Markdown 原文)
- **图片**:图床图片 + WordPress 上传附件,共 800+ 张,已全部本地化(`static/tu/`、`static/wp-uploads/`、各文章 `_assets`)
- **访问地址**:https://liufy6857.github.io/blog/

## 目录结构

```
content/posts/<slug>/index.md   每篇文章(含 front matter + Markdown 正文 + 本地图片)
static/tu/                      图床图片(按 /images/YYYY/MM/DD/ 迁移)
static/wp-uploads/              WordPress 附件(PDF / 视频等)
themes/PaperMod/                主题(vendor 进来的,无子模块)
scripts/                        迁移脚本(一次性,保留备查)
```

## 本地开发

```bash
hugo serve          # http://localhost:1313/blog/
hugo                # 构建到 public/
```

## 部署

推送到 `main` 分支即自动触发 GitHub Actions,构建并发布到 GitHub Pages,无需手动操作。

## 迁移说明

- 每篇文章的 front matter 含 `original_url`(原文链接)和 `aliases`(旧 `/<post_id>.html` 链接的 301 跳转,用于兼容旧外链)。
- 文章内的图床图片、附件、内部链接、视频(`[video]` 短代码)已全部本地化重写。
- 少量第三方外链图(vmware 官方博客、GitHub、Stack Overflow 等)保留远程引用。
- 迁移脚本见 `scripts/` 目录,仅供记录,不影响站点运行。