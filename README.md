# Omom 博客(静态版)

这是 omom.cc 博客的静态站点版本,由 WordPress 迁移而来,使用 [Hugo](https://gohugo.io) + [PaperMod](https://github.com/adityatelange/hugo-PaperMod) 主题,托管在 GitHub Pages。

- **文章**:304 篇(源自 wp-githuber-md 插件的 Markdown 原文)
- **图片**:图床图片 + WordPress 附件 + 本地文章图,共 1600+ 张,已全部本地化
- **访问地址**:https://page.omom.cc/blog/

## 目录结构

```
content/posts/<slug>/index.md   每篇文章(含 front matter + Markdown 正文 + 文章本地图片)
content/archives.md              归档页(PaperMod 专用布局)
content/search.md                搜索页(PaperMod 专用布局)
static/images/                  图床图片(按 YYYY/MM/DD/ 迁移)
static/attachments/             WordPress 附件(PDF / MP4 视频)
static/icons/                   徽章/图标(本地化的 9 张 SVG)
themes/PaperMod/                主题(vendor 进来的,无子模块)
scripts/                        迁移/清理脚本(一次性,保留备查)
```

## 本地开发

```bash
hugo serve          # http://localhost:1313/blog/
hugo                # 构建到 public/
```

## 部署

推送到 `main` 分支即自动触发 GitHub Actions,构建并发布到 GitHub Pages,无需手动操作。

## 迁移说明

- 每篇文章的 front matter 含 `original_url`(WordPress 原文链接,形如 `?p=<ID>`)。
- 文章 slug 已规范化为短英文;`aliases` 保留旧中文 slug 链接(301 跳转),兼容已收录/已分享的旧 URL。
- 文章内的图床图片、附件、内部链接、视频(`[video]` 短代码)、外链徽章图标已全部本地化重写。
- 少量第三方外链图(vmware 官方博客、GitHub、Stack Overflow 等)保留远程引用。
- 迁移/清理脚本见 `scripts/` 目录(`convert_joplin_to_hugo.py`、`localize_tuchuang_images.py`、`fix_*`、`slug_map.py`、`apply_cleanup.py` 等),仅供记录,不影响站点运行。