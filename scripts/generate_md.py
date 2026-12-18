#!/usr/bin/env python3
"""Generate .md files for each published blog post from the built Jekyll site.

Usage:
  python3 scripts/generate_md.py --site _site --base-url https://boomkamponline.nl

For each post page under /blog/ in the built site, creates a sibling .md file:
- URL ending with /      -> index.md in that directory
- URL ending with .html  -> same basename with .md

The .md contains YAML-like front matter (title, description, date, lang, canonical)
and the rendered article content converted to Markdown (no menu/footer/scripts).
"""
from __future__ import annotations

import argparse
import datetime as dt
import html
import os
import re
from html.parser import HTMLParser
from pathlib import Path


class Node:
    def __init__(self, tag, attrs):
        self.tag = tag
        self.attrs = dict(attrs)
        self.children = []
        self.text = ""
        self.parent = None

    def append(self, child):
        if isinstance(child, Node):
            child.parent = self
        self.children.append(child)

    def get(self, name, default=None):
        return self.attrs.get(name, default)

    def iter(self):
        yield self
        for c in self.children:
            if isinstance(c, Node):
                yield from c.iter()

    def find_first(self, predicate):
        for n in self.iter():
            if predicate(n):
                return n
        return None

    def find_all(self, predicate):
        return [n for n in self.iter() if predicate(n)]

    def text_content(self):
        parts = []
        def walk(n):
            if isinstance(n, str):
                parts.append(n)
                return
            if n.tag in ("script", "style"):
                return
            for c in n.children:
                walk(c)
        walk(self)
        return "".join(parts)


class TreeBuilder(HTMLParser):
    SELF_CLOSING = {"br", "hr", "img", "meta", "link", "input", "area", "base", "col", "embed", "source", "track", "wbr"}

    def __init__(self):
        super().__init__(convert_charrefs=False)
        self.root = Node("root", [])
        self.stack = [self.root]

    def handle_starttag(self, tag, attrs):
        node = Node(tag, attrs)
        self.stack[-1].append(node)
        if tag.lower() not in self.SELF_CLOSING:
            self.stack.append(node)

    def handle_endtag(self, tag):
        tag = tag.lower()
        for i in range(len(self.stack) - 1, 0, -1):
            if self.stack[i].tag.lower() == tag:
                del self.stack[i:]
                return

    def handle_startendtag(self, tag, attrs):
        node = Node(tag, attrs)
        self.stack[-1].append(node)

    def handle_data(self, data):
        self.stack[-1].append(data)

    def handle_entityref(self, name):
        self.stack[-1].append(f"&{name};")

    def handle_charref(self, name):
        self.stack[-1].append(f"&#{name};")


def parse_html(text):
    p = TreeBuilder()
    p.feed(text)
    p.close()
    return p.root


def clean_text(s):
    s = html.unescape(s)
    s = s.replace("\xa0", " ")
    s = re.sub(r"[ \t]+", " ", s)
    return s


def normalize_ws(s):
    s = clean_text(s)
    s = re.sub(r"\s+", " ", s).strip()
    return s


def render_inline(node):
    if isinstance(node, str):
        return clean_text(node)
    tag = node.tag.lower()
    if tag in ("script", "style"):
        return ""
    if tag == "br":
        return "  \n"
    if tag in ("strong", "b"):
        inner = "".join(render_inline(c) for c in node.children).strip()
        return f"**{inner}**" if inner else ""
    if tag in ("em", "i"):
        inner = "".join(render_inline(c) for c in node.children).strip()
        return f"*{inner}*" if inner else ""
    if tag == "code":
        # inline code; keep as-is (no translation, no mangling)
        inner = html.unescape("".join(c if isinstance(c, str) else c.text_content() for c in node.children))
        inner = inner.replace("`", "\\`")
        return f"`{inner}`"
    if tag == "a":
        inner = "".join(render_inline(c) for c in node.children).strip()
        href = node.get("href", "").strip()
        if not href or inner == "":
            return inner
        if href.startswith("#"):
            return inner
        return f"[{inner}]({href})"
    if tag == "img":
        alt = node.get("alt", "").strip()
        src = node.get("src", "").strip()
        if not src:
            return ""
        title = node.get("title", "").strip()
        if title:
            return f'![{alt}]({src} "{title}")'
        return f"![{alt}]({src})"
    # default: render children
    return "".join(render_inline(c) for c in node.children)


def render_inline_strip(node_list):
    s = "".join(render_inline(c) for c in node_list)
    # collapse whitespace but preserve intentional line breaks
    s = re.sub(r"[ \t]+\n", "\n", s)
    s = re.sub(r"\n[ \t]+", "\n", s)
    s = re.sub(r"[ \t]{2,}", " ", s)
    s = re.sub(r"\n{3,}", "\n\n", s)
    return s.strip()


def render_table(node):
    rows = []
    for tr in node.find_all(lambda n: n.tag.lower() == "tr"):
        cells = []
        is_header = False
        for cell in tr.children:
            if isinstance(cell, str):
                continue
            if cell.tag.lower() in ("th", "td"):
                if cell.tag.lower() == "th":
                    is_header = True
                txt = render_inline_strip(cell.children)
                txt = re.sub(r"\s+", " ", txt).strip()
                cells.append(txt.replace("|", "\\|"))
        if cells:
            rows.append((is_header, cells))
    if not rows:
        return ""
    # determine header
    header = None
    body = []
    for is_h, cells in rows:
        if header is None:
            header = cells
            continue
        body.append(cells)
    if header is None:
        return ""
    cols = len(header)
    def pad(cells):
        return cells + [""] * (cols - len(cells)) if len(cells) < cols else cells[:cols]
    lines = []
    lines.append("| " + " | ".join(pad(header)) + " |")
    lines.append("| " + " | ".join(["---"] * cols) + " |")
    for r in body:
        lines.append("| " + " | ".join(pad(r)) + " |")
    return "\n".join(lines)


def render_block(node, list_depth=0):
    if isinstance(node, str):
        text = clean_text(node)
        if text.strip() == "":
            return ""
        return normalize_ws(text)
    tag = node.tag.lower()
    if tag in ("script", "style", "nav", "footer", "header", "noscript"):
        return ""
    if tag in ("h1", "h2", "h3", "h4", "h5", "h6"):
        level = int(tag[1])
        text = render_inline_strip(node.children)
        text = re.sub(r"\s+", " ", text).strip()
        if not text:
            return ""
        return f"{'#' * level} {text}"
    if tag == "p":
        # may contain images
        imgs = [c for c in node.children if isinstance(c, Node) and c.tag.lower() == "img"]
        text = render_inline_strip(node.children)
        if text:
            return text
        # image-only paragraph
        if imgs:
            return "\n\n".join(render_inline_strip([img]) for img in imgs if render_inline_strip([img]))
        return ""
    if tag == "br":
        return ""
    if tag in ("ul", "ol"):
        items = []
        idx = 1
        for c in node.children:
            if isinstance(c, Node) and c.tag.lower() == "li":
                # collect inline/text and nested lists
                inline_parts = []
                nested = []
                for child in c.children:
                    if isinstance(child, Node) and child.tag.lower() in ("ul", "ol"):
                        nested.append(child)
                    else:
                        inline_parts.append(child)
                prefix = "- " if tag == "ul" else f"{idx}. "
                indent = "  " * list_depth
                text = render_inline_strip(inline_parts)
                text = re.sub(r"\s+", " ", text).strip()
                line = f"{indent}{prefix}{text}" if text else f"{indent}{prefix}".rstrip()
                items.append(line)
                for n in nested:
                    sub = render_block(n, list_depth + 1)
                    if sub:
                        items.append(sub)
                idx += 1
        return "\n".join(items)
    if tag == "blockquote":
        inner = render_blocks(node.children, list_depth)
        if not inner:
            return ""
        lines = []
        for line in inner.split("\n"):
            lines.append("> " + line if line.strip() else ">")
        return "\n".join(lines)
    if tag == "pre":
        # find code
        code_node = node.find_first(lambda n: n.tag.lower() == "code")
        target = code_node if code_node else node
        code_text = html.unescape("".join(c if isinstance(c, str) else c.text_content() for c in target.children))
        code_text = code_text.replace("\r\n", "\n").replace("\r", "\n")
        # trim one leading/trailing newline
        if code_text.startswith("\n"):
            code_text = code_text[1:]
        code_text = code_text.rstrip("\n")
        lang = ""
        if code_node:
            cls = code_node.get("class", "")
            m = re.search(r"language-([a-zA-Z0-9_+-]+)", cls)
            if m:
                lang = m.group(1)
        return f"```{lang}\n{code_text}\n```"
    if tag == "table":
        return render_table(node)
    if tag == "img":
        alt = node.get("alt", "").strip()
        src = node.get("src", "").strip()
        if not src:
            return ""
        return f"![{alt}]({src})"
    if tag == "hr":
        return "---"
    if tag in ("div", "section", "article", "main", "figure", "figcaption", "aside"):
        return render_blocks(node.children, list_depth)
    # fallback: try block children then inline
    block_tags = {"p","h1","h2","h3","h4","h5","h6","ul","ol","table","pre","blockquote","div","section","article","hr","figure"}
    has_block = any(isinstance(c, Node) and c.tag.lower() in block_tags for c in node.children)
    if has_block:
        return render_blocks(node.children, list_depth)
    text = render_inline_strip(node.children)
    return text


def render_blocks(children, list_depth=0):
    out = []
    for c in children:
        if isinstance(c, str):
            if c.strip():
                t = normalize_ws(c)
                if t:
                    out.append(t)
            continue
        b = render_block(c, list_depth=list_depth)
        if b and b.strip():
            out.append(b.strip())
    # join with blank line, but avoid duplicates
    cleaned = []
    for b in out:
        if not cleaned or cleaned[-1] != b:
            cleaned.append(b)
    return "\n\n".join(cleaned)


def extract_meta(root):
    def meta_content(attr, value):
        n = root.find_first(lambda x: x.tag.lower() == "meta" and x.get(attr) == value)
        return n.get("content", "").strip() if n else ""

    title = ""
    t = root.find_first(lambda x: x.tag.lower() == "title")
    if t:
        title = normalize_ws(t.text_content())
        # strip site suffix
        title = re.sub(r"\s+[—-]\s+BoomkampOnline\.NL\s*$", "", title).strip()
    description = meta_content("name", "description")
    canonical = ""
    link_canon = root.find_first(lambda x: x.tag.lower() == "link" and x.get("rel") == "canonical")
    if link_canon:
        canonical = link_canon.get("href", "").strip()
    lang = ""
    html_node = root.find_first(lambda x: x.tag.lower() == "html")
    if html_node:
        lang = html_node.get("lang", "").strip() or html_node.get("data-current-lang", "").strip()

    # date from article:published_time or .article-date text
    date = meta_content("property", "article:published_time")
    if not date:
        # try to find <span class="article-date">D Month YYYY</span>
        date_node = root.find_first(lambda x: x.tag.lower() in ("span", "time") and "article-date" in x.get("class", ""))
        if date_node:
            date = normalize_ws(date_node.text_content())
    # normalise date to YYYY-MM-DD when possible
    date_norm = date
    m = re.match(r"(\d{4}-\d{2}-\d{2})", date)
    if m:
        date_norm = m.group(1)
    else:
        # try common formats like "21 October 2026" / "21 oktober 2026" / German months
        months = {
            'january':1,'february':2,'march':3,'april':4,'may':5,'june':6,'july':7,'august':8,'september':9,'october':10,'november':11,'december':12,
            'januari':1,'februari':2,'maart':3,'mei':5,'juni':6,'juli':7,'augustus':8,'oktober':10,
            'januar':1,'februar':2,'marz':3,'märz':3,'mai':5,'juni':6,'juli':7,'oktober':10,'dezember':12,
        }
        m2 = re.match(r"(\d{1,2})\s+([A-Za-zäÄöÖüÜ]+)\s+(\d{4})", date.strip())
        if m2:
            day = int(m2.group(1)); mon = months.get(m2.group(2).lower()); year = int(m2.group(3))
            if mon:
                date_norm = f"{year:04d}-{mon:02d}-{day:02d}"
    return {
        "title": title,
        "description": description,
        "date": date_norm,
        "lang": lang,
        "canonical": canonical,
    }


def yaml_escape(s):
    if s is None:
        return '""'
    s = str(s)
    if s == "" or any(c in s for c in ":#{}[]&*!|>'\"%@`\n") or s.strip() != s:
        return '"' + s.replace('\\', '\\\\').replace('"', '\\"') + '"'
    return s


def build_markdown(meta, content_md):
    lines = ["---"]
    for key in ("title", "description", "date", "lang", "canonical"):
        val = meta.get(key, "")
        lines.append(f"{key}: {yaml_escape(val)}")
    lines.append("---")
    lines.append("")
    body = content_md.strip()
    lines.append(body)
    lines.append("")
    return "\n".join(lines)


def find_post_html_files(site_dir: Path):
    # posts live under /blog/YYYY/MM/slug/index.html and /blog/<lang>/YYYY/MM/slug/index.html
    results = []
    blog = site_dir / "blog"
    if not blog.exists():
        return results
    for path in blog.rglob("index.html"):
        rel = path.relative_to(site_dir).as_posix()
        # skip blog index pages themselves
        if rel in ("blog/index.html", "blog/en/index.html", "blog/de/index.html"):
            continue
        # must look like a post: contains /YYYY/MM/
        parts = rel.split("/")
        # blog/YYYY/MM/slug/index.html => len 5
        # blog/en/YYYY/MM/slug/index.html => len 6
        if len(parts) >= 5 and re.fullmatch(r"\d{4}", parts[-4]) and re.fullmatch(r"\d{2}", parts[-3]):
            results.append(path)
    return sorted(results)


def url_for_path(site_dir: Path, html_path: Path, base_url: str):
    rel = html_path.relative_to(site_dir).as_posix()
    if rel.endswith("index.html"):
        url_path = "/" + rel[: -len("index.html")]
    else:
        url_path = "/" + rel
    return base_url.rstrip("/") + url_path


def md_output_path(html_path: Path):
    name = html_path.name
    if name == "index.html":
        return html_path.with_name("index.md")
    if name.endswith(".html"):
        return html_path.with_suffix(".md")
    return html_path.with_name(name + ".md")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--site", default="_site", help="Built Jekyll site directory")
    ap.add_argument("--base-url", default="https://boomkamponline.nl", help="Canonical base URL")
    args = ap.parse_args()

    site_dir = Path(args.site).resolve()
    if not site_dir.exists():
        raise SystemExit(f"Site directory not found: {site_dir}")

    post_files = find_post_html_files(site_dir)
    if not post_files:
        raise SystemExit(f"No blog post HTML files found under {site_dir}/blog")

    generated = []
    for html_path in post_files:
        text = html_path.read_text(encoding="utf-8", errors="replace")
        root = parse_html(text)

        # find main article content
        content_node = root.find_first(lambda n: n.tag.lower() == "div" and "article-content" in n.get("class", "").split())
        if content_node is None:
            # fallback: <article> or <main>
            content_node = root.find_first(lambda n: n.tag.lower() == "article")
        if content_node is None:
            # Likely a redirect stub (jekyll-redirect-from) — skip quietly.
            if 'http-equiv="refresh"' in text.lower() or 'Redirecting' in text[:500]:
                continue
            print(f"WARN: no article content found, skipping: {html_path}")
            continue

        content_md = render_blocks(content_node.children)
        meta = extract_meta(root)
        # ensure canonical absolute
        if not meta.get("canonical"):
            meta["canonical"] = url_for_path(site_dir, html_path, args.base_url)
        else:
            # make absolute if relative
            if meta["canonical"].startswith("/"):
                meta["canonical"] = args.base_url.rstrip("/") + meta["canonical"]

        # sanity: ensure lang
        if not meta.get("lang"):
            # infer from path
            rel = html_path.relative_to(site_dir).as_posix()
            m = re.match(r"blog/(en|de)/", rel)
            meta["lang"] = m.group(1) if m else "nl"

        md = build_markdown(meta, content_md)
        out_path = md_output_path(html_path)
        out_path.write_text(md, encoding="utf-8")
        generated.append((html_path, out_path, meta))

    print(f"Generated {len(generated)} markdown files")
    # summary per lang
    counts = {}
    for _, _, meta in generated:
        counts[meta.get("lang", "?")] = counts.get(meta.get("lang", "?"), 0) + 1
    for k in sorted(counts):
        print(f"  {k}: {counts[k]}")

    # verify each has required fields
    missing = []
    for _, out_path, meta in generated:
        for key in ("title", "description", "date", "lang", "canonical"):
            if not str(meta.get(key, "")).strip():
                missing.append((str(out_path), key))
    if missing:
        print("MISSING META:")
        for p, k in missing:
            print(f"  {p}: {k}")
        raise SystemExit(2)

    print("OK")


if __name__ == "__main__":
    main()
