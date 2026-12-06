#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""把 i18n.json 渲染成 10 个语种的隐私政策静态页（GitHub Pages 根目录）。

用法：python build.py
输出：index.html(zh) en.html ja.html ko.html de.html es.html pt.html ru.html hi.html id.html
"""
import io
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
EMAIL = "chrismead1991928@gmail.com"

# 语言顺序 = 语言切换栏的顺序（中文在前，其余按使用面）
ORDER = ["zh", "en", "ja", "ko", "de", "es", "pt", "ru", "hi", "id"]

FONT_STACK = {
    "zh": '-apple-system,"Segoe UI",Roboto,"Helvetica Neue","PingFang SC","Microsoft YaHei",sans-serif',
    "ja": '-apple-system,"Segoe UI",Roboto,"Hiragino Sans","Yu Gothic","Meiryo","Noto Sans JP",sans-serif',
    "ko": '-apple-system,"Segoe UI",Roboto,"Malgun Gothic","Apple SD Gothic Neo","Noto Sans KR",sans-serif',
    "hi": '-apple-system,"Segoe UI",Roboto,"Nirmala UI","Noto Sans Devanagari","Mangal",sans-serif',
    None: '-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif',
}

TPL = """<!DOCTYPE html>
<html lang="{html_lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>
  :root {{ --ink:#22301c; --muted:#5d6b54; --line:#dfe6d7; --bg:#fbfcf8; --accent:#3f6b33; }}
  * {{ box-sizing: border-box; }}
  body {{ margin:0; background:var(--bg); color:var(--ink);
         font:16px/1.75 {font}; }}
  main {{ max-width: 760px; margin: 0 auto; padding: 32px 22px 72px; }}
  .langs {{ display:flex; flex-wrap:wrap; gap:6px 14px; font-size:13.5px; margin:0 0 22px;
            padding-bottom:14px; border-bottom:1px solid var(--line); }}
  .langs a {{ color:var(--accent); text-decoration:none; }}
  .langs a:hover {{ text-decoration:underline; }}
  .langs .cur {{ color:var(--muted); font-weight:600; }}
  h1 {{ font-size: 26px; line-height:1.3; margin: 0 0 6px; }}
  .sub {{ color: var(--muted); font-size: 14px; margin: 0 0 28px; }}
  h2 {{ font-size: 18px; margin: 32px 0 8px; padding-top: 8px; border-top: 1px solid var(--line); }}
  h2:first-of-type {{ border-top: 0; padding-top: 0; }}
  p, li {{ font-size: 16px; }}
  ul {{ padding-left: 20px; }}
  table {{ width: 100%; border-collapse: collapse; margin: 10px 0 4px; font-size: 15px; }}
  th, td {{ text-align: left; padding: 8px 10px; border-bottom: 1px solid var(--line); vertical-align: top; }}
  th {{ color: var(--muted); font-weight: 600; width: 30%; }}
  .note {{ background:#f1f6ec; border-left:3px solid var(--accent); padding:12px 14px; margin:18px 0; font-size:15px; }}
  footer {{ margin-top: 40px; color: var(--muted); font-size: 14px; }}
  a {{ color: var(--accent); }}
  @media (max-width: 480px) {{
    th {{ width: 38%; }}
    main {{ padding: 26px 18px 60px; }}
  }}
</style>
</head>
<body>
<main>
  <nav class="langs">{langs}</nav>
  <h1>{h1}</h1>
  <p class="sub">{sub}</p>

  <div class="note">{note}</div>
{sections}
  <footer>{footer}</footer>
</main>
</body>
</html>
"""


def esc(text):
    """只转义裸 & （文案里已按需写入 &amp;）。"""
    return text.replace("&(?!amp;|lt;|gt;|quot;|#)", "&amp;")


def render_blocks(blocks):
    out = []
    for b in blocks:
        kind = b["t"]
        if kind == "p":
            out.append("  <p>%s</p>" % b["v"])
        elif kind == "ul":
            out.append("  <ul>")
            for it in b["items"]:
                out.append("    <li>%s</li>" % it)
            out.append("  </ul>")
        elif kind == "table":
            out.append("  <table>")
            for th, td in b["rows"]:
                out.append("    <tr><th>%s</th><td>%s</td></tr>" % (th, td))
            out.append("  </table>")
        else:
            raise ValueError("unknown block type: %s" % kind)
    return "\n".join(out)


def render_langs(data, current):
    parts = []
    for code in ORDER:
        page = data[code]
        label = page["label"]
        if code == current:
            parts.append('<span class="cur">%s</span>' % label)
        else:
            parts.append('<a href="./%s" hreflang="%s">%s</a>'
                         % (page["file"], page["html_lang"], label))
    return " ".join(parts)


def main():
    src = os.path.join(HERE, "i18n.json")
    data = json.load(io.open(src, encoding="utf-8"))

    missing = [c for c in ORDER if c not in data]
    if missing:
        sys.exit("i18n.json 缺少语言：%s" % ", ".join(missing))

    written = []
    for code in ORDER:
        page = data[code]
        sections = "\n".join(
            "  <h2>%s</h2>\n%s" % (s["h"], render_blocks(s["blocks"])) for s in page["sections"]
        )
        html = TPL.format(
            html_lang=page["html_lang"],
            title=esc(page["title"]),
            font=FONT_STACK.get(code) or FONT_STACK[None],
            langs=render_langs(data, code),
            h1=esc(page["h1"]),
            sub=esc(page["sub"]),
            note=page["note"],
            sections=sections,
            footer=esc(page["footer"]),
        ).replace("__EMAIL__", EMAIL)

        path = os.path.join(HERE, page["file"])
        io.open(path, "w", encoding="utf-8", newline="\n").write(html)
        written.append((page["file"], len(html.encode("utf-8"))))

    for name, size in written:
        print("%-12s %6d B" % (name, size))
    print("total %d files" % len(written))


if __name__ == "__main__":
    main()
