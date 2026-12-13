"""Generate static blog pages from dated Markdown files."""
from datetime import date
from html import escape
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parent
SITE = "https://claude.myfinancing.asia"
md = MarkdownIt("commonmark", {"html": False})


def page(path, title, summary, body, published=None):
    url = SITE + path
    kind = "article" if published else "website"
    meta = {"@context": "https://schema.org", "@type": "BlogPosting" if published else "Blog",
            "url": url, "headline": title, "description": summary,
            "author": {"@type": "Organization", "name": "ClaudePool"}}
    if published:
        meta["datePublished"] = published
    schema = json.dumps(meta, ensure_ascii=False).replace("<", r"\u003c")
    title, summary = escape(title), escape(summary)
    dest = ROOT / path.strip("/")
    dest.mkdir(exist_ok=True, parents=True)
    (dest / "index.html").write_text(f"""<!doctype html>
<html lang="zh-CN"><head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title} · ClaudePool</title>
<meta name="description" content="{summary}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.svg">
<meta property="og:type" content="{kind}">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{title} · ClaudePool">
<meta property="og:description" content="{summary}">
<script type="application/ld+json">{schema}</script>
<link rel="stylesheet" href="/blog/blog.css">
<script defer src="/blog/blog.js"></script>
</head><body>
<header><nav><a class="brand" href="/"><img src="/favicon.svg" width="28" height="28" alt="">ClaudePool</a>
<a href="/blog/">技术博客</a><a href="/guides/claude-hosting-guide.html">接入指南</a></nav></header>
<main>{body}</main>
<footer>© ClaudePool<a href="/">返回首页</a><a href="/privacy.html">隐私政策</a></footer>
</body></html>
""", encoding="utf-8")


def render_post(source):
    if not re.fullmatch("[a-z0-9]+(-[a-z0-9]+)*", source.stem):
        raise ValueError(source.name)
    raw_date, heading, content = source.read_text(encoding="utf-8").split("\n", 2)
    published = date.fromisoformat(raw_date).isoformat()
    if not heading.startswith("# "):
        raise ValueError(heading)
    title = heading[2:]
    summary = content.strip().split("\n\n")[0]
    tokens = md.parse(content)
    toc = []
    for i, token in enumerate(tokens):
        if token.type == "heading_open" and token.tag == "h2":
            anchor = f"section-{len(toc)+1}"
            token.attrSet("id", anchor)
            toc.append(f'<li><a href="#{anchor}">{escape(tokens[i+1].content)}</a></li>')
    article = md.renderer.render(tokens, md.options, {})
    path = f"/blog/{source.stem}/"
    page(path, title, summary, f"""
<a href="/blog/">← 全部文章</a>
<h1>{escape(title)}</h1><time>{published}</time> · ClaudePool 编辑组
<div class="layout"><aside><strong>文章目录</strong><ol>{''.join(toc)}</ol></aside>
<article>{article}<a href="/blog/">← 返回技术博客</a></article></div>""", published)
    card = f"""<a class="card" href="{path}"><time>{published}</time>
<h2>{escape(title)}</h2><p>{escape(summary)}</p><strong>阅读全文 →</strong></a>"""
    return published, path, card


def build():
    posts = sorted((render_post(p) for p in (ROOT / "posts").glob("*.md")), reverse=True)
    summary = "从一个能运行的例子开始，学习 Claude Code、API 接入与日常开发技巧。"
    page("/blog/", "技术博客", summary, f"""
<h1>技术博客</h1><p>{summary}</p>
<input type="search" aria-label="搜索文章" placeholder="搜索标题或摘要…">
<section>{''.join(card for _, _, card in posts)}</section>
<p id="empty" hidden>没有匹配的文章，请换个关键词。</p>""")
    sitemap = ROOT / "sitemap.xml"
    ns = "http://www.sitemaps.org/schemas/sitemap/0.9"
    ET.register_namespace("", ns)
    tree = ET.parse(sitemap)
    root = tree.getroot()
    for entry in list(root):
        if entry.findtext(f"{{{ns}}}loc", "").startswith(SITE + "/blog/"):
            root.remove(entry)
    for path in ["/blog/"] + [path for _, path, _ in posts]:
        entry = ET.SubElement(root, f"{{{ns}}}url")
        ET.SubElement(entry, f"{{{ns}}}loc").text = SITE + path
    ET.indent(tree)
    tree.write(sitemap, encoding="utf-8", xml_declaration=True)
    with sitemap.open("a", encoding="utf-8") as output:
        output.write("\n")


if __name__ == "__main__":
    build()
