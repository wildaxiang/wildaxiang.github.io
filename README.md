# 野生阿象的个人主页

[访问主页](https://wildaxiang.github.io/) · [自媒体工作台](https://github.com/wildaxiang/wildaxiang) · [野生设计师](https://github.com/wildaxiang/wild-designer)

首页、文章模板与样式在根目录。`build.py` 只读取已选定的公开文章和品牌图片，不读取草稿目录，不执行来源仓库的代码。文章渲染仅支持当前稿件的标题、加粗小标题和纯文本段落。

首页与文章末尾共用 `wechat.html`。公众号二维码从工作台 `assets/wechat/official-account.jpg` 原样复制，线下物料不参与构建。更换二维码后请在手机和桌面预览，实扫核对账号。

## 本地预览

只看现有网站，直接运行下面最后一行即可。重新构建需要 Python 和工作台副本，示例路径为 `../../wildaxiang`。

```sh
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -I build.py ../../wildaxiang
python3 -m http.server 8000 --bind 127.0.0.1 --directory docs
```

打开 http://127.0.0.1:8000/ ，检查首页、文章和 `/404.html`。本地静态服务器不自动接管未知路径，线上部署后另测任意失效链接。

## 更新与发布

模板或选定内容变动时手动重建，检查 `docs/` 差异再发布。构建会同时生成分享图片、`robots.txt` 和 `sitemap.xml`；遇到发布目录内的额外文件会停止，先核对再处理。不要把整个工作台复制进本站。公开展示不代表授权转载文章或使用品牌资产。

- **内容来源**：目前只接入[首篇作品归档](https://github.com/wildaxiang/wildaxiang/tree/main/output/2026-12-19-first-post-candidates)。`wechat/article.md` 提供标题和站内正文，作品目录的 `README.md` 须有唯一的 `[公众号原文](https://mp.weixin.qq.com/s/短码)`。不要在模板里另填链接。新增作品需显式接入，不会自动收录。
- **发布来源**：GitHub Pages 使用本站仓库 `main` 分支的 `/docs`。工作台虽也使用 `main`，但更新工作台不会自动部署本站。获授权推送后，先确认 Pages 部署成功，再检查首页、原文去向、站内阅读及失效路径。切换分支时同步核对 Pages 设置和巡检所用默认分支。
- **巡检边界**：[站点巡检](https://github.com/wildaxiang/wildaxiang.github.io/actions/workflows/health.yml)每周一运行，也可手动触发。它比对站内资源，检查自定义 404 与风格册，不验证第三方平台正文。微信等平台可能要求验证，需在对应客户端复核。
