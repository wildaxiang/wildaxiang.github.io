# 野生阿象的个人主页

[访问主页](https://wildaxiang.github.io/) · [自媒体工作台](https://github.com/wildaxiang/wildaxiang) · [野生设计师](https://github.com/wildaxiang/wild-designer)

官网展示精选作品，点击文章卡片直接阅读原平台的正式版本。文章正文和排版留在工作台，本站只发布摘要和入口。

首页交流区使用 `wechat.html`。公众号二维码从工作台 `assets/wechat/official-account.jpg` 原样复制，线下物料不参与构建。更换二维码后请在手机和桌面预览，实扫核对账号。

## 本地预览

只看现有网站，直接运行下面最后一行即可。重新构建需要 Python 和工作台副本，示例路径为 `../../wildaxiang`。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -I build.py ../../wildaxiang
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

打开 http://127.0.0.1:8000/ ，检查首页、文章卡片的外链和 `/404.html`。本地静态服务器不自动接管未知路径，线上部署后另测任意失效链接。

## 更新与发布

模板或选定内容变动时手动重建，检查 `docs/` 差异再发布。构建会同时生成分享图片、`robots.txt` 和 `sitemap.xml`；遇到发布目录内的额外文件会停止，先核对再处理。不要把整个工作台复制进本站。公开展示不代表授权转载文章或使用品牌资产。

- **内容来源**：目前只接入[首篇作品归档](https://github.com/wildaxiang/wildaxiang/tree/main/output/2026-12-19-first-post-candidates)。`wechat/article.md` 提供标题和双引号包裹的 `summary` 摘要，作品目录的 `README.md` 提供唯一的 `[公众号原文](https://mp.weixin.qq.com/s/短码)`。不要在模板里另填链接。新增作品需显式接入，不会自动收录。
- **主页文案**：从工作台根目录 `README.md` 选取介绍、两张指定卡片下的简介和交流邀请，从 `context/brand.md` 取首页标题与页尾文案。仅提取指定单行纯文本，改动段落结构后请核对 `build.py` 的匹配规则与生成差异。CSS 版本随内容变化，无需手动改版本号。
- **发布来源**：GitHub Pages 使用本站仓库 `main` 分支的 `/docs`。工作台虽也使用 `main`，但更新工作台不会自动部署本站。获授权推送后，先确认 Pages 部署成功，再检查首页、原文去向、旧地址 `first-post.html` 的自动跳转和手动链接，以及失效路径。切换分支时同步核对 Pages 设置和巡检所用默认分支。
- **巡检边界**：[站点巡检](https://github.com/wildaxiang/wildaxiang.github.io/actions/workflows/health.yml)每周一运行，也可手动触发。它检查首页与旧地址是否指向同一篇公众号原文，比对站内资源，检查自定义 404 与风格册，不验证第三方平台正文。微信等平台可能要求验证，需在对应客户端复核。
