"""只从指定快照提取已确认公开的文章和图片。"""
from html import escape
import re
from pathlib import Path
from tempfile import TemporaryDirectory
import sys
from PIL import Image

ROOT = Path(__file__).resolve().parent
URL = 'https://wildaxiang.github.io/'
CARDS = ('wild-axiang-card-v7.webp', 'wild-designer-card-v4.webp')


def artwork(source, out):
    brand = source / 'assets/brand/applications'
    for name, file, crop, width in [
        ('walk', '02-x-banner.png', (262, 30, 1250, 477), 988),
        ('avatar', '01-avatar.png', None, 144),
        ('writing', '04-wordless-cover.png', (286, 12, 1286, 800), 600),
    ]:
        with Image.open(brand / file) as original:
            image = original.convert('RGB')
            if crop:
                image = image.crop(crop)
            image.thumbnail((width, width), Image.Resampling.LANCZOS)
            image.save(out / (name + '.webp'), quality=93)
    for file in CARDS:
        image = source / 'assets/readme' / file
        with Image.open(image) as card:
            assert card.size == (1800, 600) and card.format == 'WEBP'
        (out / file).write_bytes(image.read_bytes())
    with Image.open(brand / '02-x-banner.png') as banner:
        image = banner.convert('RGB').crop((262, 30, 1250, 477))
        cover = Image.new('RGB', (1200, 630), 'white')
        cover.paste(image, ((1200-image.width)//2, (630-image.height)//2))
        cover.save(out / 'index.jpg', quality=94, optimize=True)


def metadata(title, description, alt):
    title = escape(title)
    return f'''<meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{title}</title>
  <meta name="description" content="{description}">
  <meta name="author" content="野生阿象">
  <link rel="canonical" href="{URL}">
  <link rel="icon" href="avatar.webp">
  <link rel="stylesheet" href="site.css">
  <meta property="og:site_name" content="野生阿象">
  <meta property="og:locale" content="zh_CN">
  <meta property="og:type" content="website">
  <meta property="og:url" content="{URL}">
  <meta property="og:title" content="{title}">
  <meta property="og:description" content="{description}">
  <meta property="og:image" content="{URL}index.jpg">
  <meta property="og:image:width" content="1200">
  <meta property="og:image:height" content="630">
  <meta property="og:image:alt" content="{alt}">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{title}">
  <meta name="twitter:description" content="{description}">
  <meta name="twitter:image" content="{URL}index.jpg">
  <meta name="twitter:image:alt" content="{alt}">'''


def build(source, out):
    archive = (source / 'output/2026-12-19-first-post-candidates/README.md').read_text(encoding='utf-8')
    title = re.search(r'^# (.+)$', archive, re.MULTILINE)
    if not title or not title[1].strip():
        raise ValueError('请在作品归档中填写标题')
    links = re.findall(r'\[公众号原文\]\((https://mp\.weixin\.qq\.com/s/[A-Za-z0-9_-]+)\)', archive)
    if len(links) != 1:
        raise ValueError('请在首篇作品归档中确认唯一的公众号原文短链接')
    original = links[0]
    wechat = (ROOT / 'wechat.html').read_text(encoding='utf-8')
    qr = source / 'assets/wechat/official-account.jpg'
    (out / qr.name).write_bytes(qr.read_bytes())
    artwork(source, out)
    head = metadata('野生阿象 · Wild Axiang｜文章与开源项目',
                    '我是阿象，一名程序员，也是个自媒体新人。在这里读我的创作随笔，试试自媒体工作台和野生设计师。',
                    'Stay wild. Stay curious. 小象提笔向前走')
    template = (ROOT / 'index.html').read_text(encoding='utf-8')
    html = (template.replace('{{head}}', head).replace('{{wechat}}', wechat.strip())
            .replace('{{original}}', original).replace('{{title}}', escape(title[1].strip())))
    (out / 'index.html').write_text(html, encoding='utf-8')
    # 为已分享的旧地址保留静态跳转，不再输出文章正文。
    redirect = f'''<!doctype html>
<html lang="zh-CN">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="robots" content="noindex">
  <meta http-equiv="refresh" content="0;url={original}">
  <title>前往公众号原文 · 野生阿象</title>
</head>
<body><p>正在前往公众号，若未跳转，请<a href="{original}">阅读原文</a>。</p></body>
</html>
'''
    (out / 'first-post.html').write_text(redirect, encoding='utf-8')
    for file in ['site.css', '404.html']:
        (out / file).write_bytes((ROOT / file).read_bytes())
    (out / '.nojekyll').touch()
    (out / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {URL}sitemap.xml\n')
    entries = f'  <url><loc>{URL}</loc></url>\n'
    (out / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + entries + '</urlset>\n')


if __name__ == '__main__':
    if len(sys.argv) != 2:
        raise SystemExit('用法：python3 -I build.py 工作台路径')
    target = ROOT / 'docs'
    if target.is_symlink():
        raise SystemExit('拒绝写入符号链接目录')
    target.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=ROOT) as tmp:
        stage = Path(tmp)
        build(Path(sys.argv[1]).resolve(), stage)
        unknown = {p.name for p in target.iterdir()} - {p.name for p in stage.iterdir()}
        if unknown:
            raise SystemExit(f'发布目录存在清单外的文件，请先检查：{sorted(unknown)}')
        for file in stage.iterdir():
            file.replace(target / file.name)
