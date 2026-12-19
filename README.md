# 野生阿象的个人主页

[访问主页](https://wildaxiang.github.io/) · [自媒体工作台](https://github.com/wildaxiang/wildaxiang) · [野生设计师](https://github.com/wildaxiang/wild-designer)

首页、文章模板与样式在根目录。`build.py` 只读取已选定的公开文章和品牌图片，不读取草稿目录，不执行来源仓库的代码。文章渲染仅支持当前稿件的标题、加粗小标题和纯文本段落。

## 本地预览

在本站仓库执行（示例假设工作台在 `../../wildaxiang`，请使用已在首篇作品归档中补齐 `[公众号原文](https://mp.weixin.qq.com/s/…)` 的工作台版本，首页优先直达原文，保留站内阅读作为备用）：

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -I build.py ../../wildaxiang
.venv/bin/python -m http.server 8000 --bind 127.0.0.1 --directory docs
```

打开 http://127.0.0.1:8000/ ，检查首页、文章和 `/404.html`。本地静态服务器不自动接管未知路径，线上部署后另测任意失效链接。

## 更新与发布

模板或选定内容变动时手动重建，检查 `docs/` 差异再发布。构建会同时生成分享图片、`robots.txt` 和 `sitemap.xml`；遇到发布目录内的额外文件会停止，先核对再处理。不要把整个工作台复制进本站。公开展示不代表授权转载文章或使用品牌资产。

GitHub Pages 仅发布 `main` 分支的 `docs/`。推送该目录的变更会触发部署。Actions 中的「站点巡检」每周一运行，也可手动触发，检查站内资源和独立风格册。
