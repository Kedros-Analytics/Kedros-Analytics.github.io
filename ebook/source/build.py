"""Builds the book: python build.py  ->  ../<name>.pdf and ../<name>.epub

Chapters are the Markdown files in chapters/, figures come from figures.py.
"""
import glob
import html
import os
import re
import shutil
import subprocess
import sys
import tempfile
import uuid
import zipfile
from pathlib import Path

import markdown
from lxml import etree
from lxml import html as LH

HERE = Path(__file__).resolve().parent
OUT = HERE.parent
NAME = "From-Gut-Feel-to-Good-Decisions"
TITLE = "From Gut Feel to Good Decisions"
SUB = "How small and mid-sized companies turn data, analytics and AI into business value"
AUTHOR = "Matt Protopapas"
DATE = "2026-12-26"
CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"

PARTS = {
    1: ("One", "What better decisions are worth",
        "Before any method or tool: where the money hides, which decisions analytics improves, and what usually gets in the way."),
    5: ("Two", "The process",
        "From a business goal to a confirmed gain, and around again. This is the part that turns a clever analysis into a capability."),
    9: ("Three", "Value, one decision at a time",
        "Customers, products, prices, stock, deliveries, capacity, cash and investments. What to ask, what the numbers can show, and what to do on Monday."),
    18: ("Four", "Systems that keep paying",
         "When to leave the spreadsheet, what a data warehouse is really for, where AI fits in, and how to pay for it sensibly."),
    23: ("Five", "People, rhythm and a plan",
         "Value appears when people act. How to build the habit, and what to do in the first hundred days."),
}


# ------------------------------------------------------------------ content
def load():
    """Returns the ordered list of pieces: dicts with id, kind, label, title, body (HTML)."""
    pieces = []
    for f in sorted((HERE / "chapters").glob("*.md"), key=order):
        stem = f.stem
        text = f.read_text(encoding="utf8")
        title, text = re.match(r"# (.+?)\n(.*)", text, re.S).groups()
        label, pid, num = "", "front-" + stem[:2], None
        if re.match(r"\d\d", stem) and stem[:2] != "00":
            num = int(stem[:2])
            label, pid = f"Chapter {num}", f"ch{num}"
            if num in PARTS:
                word, ptitle, intro = PARTS[num]
                pieces.append(dict(id=f"part{num}", kind="part", label=f"Part {word}", title=ptitle,
                                   body=f"<p>{intro}</p>", num=None))
        elif re.match(r"Appendix (\w)\. (.*)", title):
            letter, title = re.match(r"Appendix (\w)\. (.*)", title).groups()
            label, pid = f"Appendix {letter}", f"app{letter}"
        elif stem.startswith("Z"):
            pid = "author"
        pieces.append(dict(id=pid, kind="chapter", label=label, title=smart(title), body=render(text, pid, num, label), num=num))
    return pieces


def order(f):
    if f.stem.startswith("Z"):  # About the author: right after "Before you start", before Part One
        return "000z"
    return ("0" if f.stem[0].isdigit() else "1") + f.stem


def smart(t):
    """Typographic quotes for text without markup."""
    t = re.sub(r"(^|[\s(\[/—–>])\"", r"\1“", t)
    t = t.replace('"', "”")
    t = re.sub(r"(^|[\s(\[“])'", r"\1‘", t)
    return t.replace("'", "’")


def render(text, pid, num, label):
    count = [0]

    def fig(m):
        count[0] += 1
        n = f"Figure {num}.{count[0]}. " if num else ""
        cap, fid = m.group(1), m.group(2)
        assert (HERE / "figures" / f"{fid}.svg").exists(), fid
        return (f'<figure><img src="figure:{fid}" alt="{html.escape(cap, quote=True)}"/>'
                f"<figcaption><b>{n}</b>{cap}</figcaption></figure>")

    text = re.sub(r"^!\[(.+?)\]\(fig:(\w+)\)$", fig, text, flags=re.M)
    assert "fig:" not in text, "unresolved figure"
    md = markdown.Markdown(extensions=["admonition", "tables", "footnotes", "attr_list", "md_in_html", "sane_lists"],
                           extension_configs={"footnotes": {"UNIQUE_IDS": False, "BACKLINK_TEXT": "back"}},
                           output_format="xhtml")
    out = md.convert(text).replace("<br>", "<br/>")
    tree = LH.fragment_fromstring(out, create_parent="div")
    n = 0
    for h in tree.iter("h2"):
        n += 1
        h.set("id", f"{pid}-s{n}")
    for el in tree.iter():
        for attr in ("id", "href"):
            v = el.get(attr, "")
            if re.match(r"#?fn", v):
                el.set(attr, v.replace("fn", pid + "-fn", 1).replace(":", "-"))
        skip = el.tag in ("code", "pre")
        if el.text and not skip:
            el.text = smart_flow(el, el.text, True)
        if el.tail:
            el.tail = smart_flow(el, el.tail, False)
    for t in tree.iter("table"):
        rows = t.findall(".//tr")
        if len(rows) <= 9:
            t.set("class", "short")
        if pid == "appA" and rows[0][1].text_content().strip() == "Your decision":
            t.set("class", "short canvas-table")
    for el in tree.iter("p", "li"):
        words = el.text_content().strip()
        cls = (["k3"] if len(words) < 200 else []) + (["lead"] if words.endswith(":") and el.tag == "p" else [])
        if cls and not el.get("class"):
            el.set("class", " ".join(cls))
    crosslink(tree, pid)
    s = etree.tostring(tree, encoding="unicode", method="xml")
    return re.sub(r"^<div>|</div>\s*$", "", s)


def smart_flow(el, t, is_text):
    """Quotes next to markup: an opening quote starts the element or follows a space."""
    if not is_text and t[:1] in "\"'" :
        t = ("”" if t[0] == '"' else "’") + t[1:]
    return smart(t)


def crosslink(tree, pid):
    """Turns 'Chapter 12' and 'Appendix A' into links."""
    pat = re.compile(r"(Chapters? (\d{1,2})|Appendix ([A-E])|(?<=and )(\d{1,2})\b)")

    def split(text):
        out, pos, seen_plural = [], 0, False
        for m in pat.finditer(text):
            if m.group(4) and not re.search(r"Chapters \d+ and $", text[:m.start()]):
                continue
            target = f"app{m.group(3)}" if m.group(3) else f"ch{m.group(2) or m.group(4)}"
            if target == pid:
                continue
            out.append((text[pos:m.start()], m.group(0), target))
            pos = m.end()
        return out, text[pos:]

    for el in list(tree.iter()):
        if not isinstance(el.tag, str) or el.tag in ("a", "h2", "h3", "figcaption", "th"):
            text_ok = False
        else:
            text_ok = True
        if el.tail and el.getparent() is not None and el.getparent().tag not in ("a", "h2", "h3", "figcaption", "th"):
            parts, rest = split(el.tail)
            if parts:
                el.tail = parts[0][0]
                parent, prev = el.getparent(), el
                for i, (_, word, target) in enumerate(parts):
                    a = etree.Element("a", {"href": f"#{target}", "class": "x"})
                    a.text = word
                    a.tail = parts[i + 1][0] if i + 1 < len(parts) else rest
                    parent.insert(parent.index(prev) + 1, a)
                    tail_fix(prev, a)
                    prev = a
        if text_ok and el.text:
            parts, rest = split(el.text)
            if parts:
                el.text = parts[0][0]
                for i, (_, word, target) in enumerate(parts):
                    a = etree.Element("a", {"href": f"#{target}", "class": "x"})
                    a.text = word
                    a.tail = parts[i + 1][0] if i + 1 < len(parts) else rest
                    el.insert(i, a)


def tail_fix(prev, a):
    """lxml keeps tails with their element, so inserting after prev needs no change."""


IMPRINT = f"""<div class="push"></div>
<p><b>{TITLE}</b><br/>{SUB}</p>
<p>First edition, December 2026<br/>© 2026 {AUTHOR}. All rights reserved.<br/>Kedros Analytics · <a href="https://kedrosanalytics.com/">kedrosanalytics.com</a></p>
<p>The worked examples in this book use synthetic data. The companies, customers and products in them are invented, and any
resemblance to real ones is coincidental. Real projects are described without naming the client.</p>
<p>This book is for general information. It is not financial, investment, legal, tax or accounting advice. Check any method and any
result against your own situation, and ask a qualified professional before you make a decision with significant consequences.
The software demonstrations it refers to are provided for learning, under the terms stated in each repository.</p>
<p>Product and company names are the property of their owners.</p>"""


# ------------------------------------------------------------------ PDF
def print_html(pieces, pages):
    esc = lambda s: s.replace("\\", "\\\\").replace('"', '\\"')
    css = [(HERE / "style-common.css").read_text(encoding="utf8"), (HERE / "style-print.css").read_text(encoding="utf8")]
    body = [f'<section class="cover"><div class="fill"><h1>From Gut Feel<br/>to Good Decisions</h1><p class="sub">{SUB}</p>'
            f'<img src="{(HERE / "assets/cedar.png").as_uri()}" alt=""/>'
            f'<p class="by">{AUTHOR}, PhD<span>Kedros Analytics</span></p></div></section>',
            f'<section class="imprint">{IMPRINT}</section>', toc_html(pieces, pages)]
    for p in pieces:
        if p["kind"] == "part":
            body.append(f'<section class="part" id="{p["id"]}"><div class="fill"><p class="label">{p["label"]}</p><h1>{p["title"]}</h1>{p["body"]}</div></section>')
            continue
        head = f'{p["label"]}  ·  {p["title"]}' if p["label"] else p["title"]
        css.append(f'@page {p["id"]} {{ @top-left {{ content: "{esc(head)}"; }} @bottom-right {{ content: counter(page); }} }}\n'
                   f'#{p["id"]} {{ page: {p["id"]}; }}')
        label = f'<p class="label">{p["label"]}</p>' if p["label"] else '<p class="label"> </p>'
        body.append(f'<section id="{p["id"]}">{label}<h1>{p["title"]}</h1>{p["body"]}</section>')
    doc = "\n".join(body)
    doc = re.sub(r'src="figure:(\w+)"', lambda m: f'src="{(HERE / "figures" / (m.group(1) + ".svg")).as_uri()}"', doc)
    doc = re.sub(r'src="asset:([\w.]+)"', lambda m: f'src="{(HERE / "assets" / m.group(1)).as_uri()}"', doc)
    return (f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"/><title>{TITLE}</title>'
            f'<meta name="author" content="{AUTHOR}"/><style>{chr(10).join(css)}</style></head><body>{doc}</body></html>')


def toc_html(pieces, pages):
    rows = []
    for p in pieces:
        pg = pages.get(p["id"], "000")
        if p["kind"] == "part":
            rows.append(f'<div class="row partrow{" split" if p["id"] == "part18" else ""}"><a href="#{p["id"]}">{p["label"]}. {p["title"]}</a><span class="pg">{pg}</span></div>')
        else:
            if p["id"] == "appA":
                rows.append('<div class="row partrow"><a href="#appA">Appendices</a></div>')
            n = str(p["num"]) if p["num"] else (p["label"][-1] if p["label"] else "")
            rows.append(f'<div class="row"><span class="n">{n}</span><a href="#{p["id"]}">{p["title"]}</a><span class="pg">{pg}</span></div>')
    return f'<section class="contents" id="contents"><h1>Contents</h1>{"".join(rows)}</section>'


def run_chrome(html_path, pdf_path):
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as prof:
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={prof}",
                        "--allow-file-access-from-files", "--no-pdf-header-footer", "--generate-pdf-document-outline",
                        "--virtual-time-budget=10000", f"--print-to-pdf={pdf_path}", Path(html_path).as_uri()],
                       check=True, capture_output=True, timeout=180)


def page_texts(pdf):
    t = subprocess.run(["pdftotext", "-enc", "UTF-8", str(pdf), "-"], check=True, capture_output=True).stdout.decode("utf8")
    return t.split("\f")[:-1]


def letters(s):
    return re.sub(r"[^a-z0-9]", "", html.unescape(re.sub("<.*?>", "", s)).lower())


def find_pages(pieces, pdf):
    texts = [letters(t) for t in page_texts(pdf)]
    pages, start = {}, 2
    while "contents" == texts[start][:8] or not texts[start].count("beforeyoustart") or "thecaseformore" in texts[start] or "appendices" in texts[start]:
        start += 1
    for p in pieces:
        key = letters(p["label"]) + letters(p["title"])
        # an opener holds label+title twice (running header and heading) for chapters, once for parts
        need = 1 if p["kind"] == "part" else 2
        for i in range(start, len(texts)):
            if texts[i].count(key) >= need:
                pages[p["id"]] = i + 1
                start = i
                break
        else:
            raise SystemExit(f"start page not found: {p['id']} {key}")
    return pages, len(texts)


def build_pdf(pieces, work):
    pages, pdf = {}, work / "book.pdf"
    for attempt in range(4):
        (work / "book.html").write_text(print_html(pieces, pages), encoding="utf8")
        run_chrome(work / "book.html", pdf)
        new, total = find_pages(pieces, pdf)
        if new == pages:
            break
        pages = new
    else:
        raise SystemExit("page numbers did not settle")
    shutil.copy(pdf, OUT / f"{NAME}.pdf")
    print(f"PDF: {total} pages, {attempt + 1} passes")


# ------------------------------------------------------------------ EPUB
XHTML = ('<?xml version="1.0" encoding="utf-8"?>\n<!DOCTYPE html>\n<html xmlns="http://www.w3.org/1999/xhtml" '
         'xmlns:epub="http://www.idpf.org/2007/ops" lang="en" xml:lang="en"><head><title>{t}</title>'
         '<link rel="stylesheet" type="text/css" href="style.css"/></head><body{a}>{b}</body></html>')


def build_epub(pieces, work):
    from PIL import Image
    subprocess.run(["pdftoppm", "-f", "1", "-l", "1", "-singlefile", "-scale-to-x", "1600", "-scale-to-y", "2400", "-png",
                    str(work / "book.pdf"), str(work / "cover")], check=True)
    Image.open(work / "cover.png").convert("RGB").save(work / "cover.jpg", quality=90)

    files = {"cover.jpg": (work / "cover.jpg").read_bytes(),
             "style.css": ((HERE / "style-common.css").read_text(encoding="utf8") + (HERE / "style-epub.css").read_text(encoding="utf8")).encode()}
    docs = [("cover.xhtml", "Cover", '<div class="cover"><img src="cover.jpg" alt="Cover: ' + TITLE + ", by " + AUTHOR + '"/></div>', ' epub:type="cover"'),
            ("imprint.xhtml", "About this edition", re.sub(r'<div class="push"></div>\s*', "", IMPRINT), ' epub:type="copyright-page"')]
    where = {p["id"]: p["id"] + ".xhtml" for p in pieces}
    images = set()
    for p in pieces:
        body = (f'<p class="label">{p["label"]}</p>' if p["label"] else "") + f'<h1>{p["title"]}</h1>' + p["body"]
        body = re.sub(r'href="#(ch\d+|app[A-E])"', lambda m: f'href="{where[m.group(1)]}"', body)
        for m in re.finditer(r'src="(figure|asset):([\w.]+)"', body):
            images.add((m.group(1), m.group(2)))
        body = re.sub(r'src="figure:(\w+)"', r'src="images/\1.png"', body)
        body = re.sub(r'src="asset:([\w.]+)"', r'src="images/\1"', body)
        wrapper = "part" if p["kind"] == "part" else "chapter"
        docs.append((where[p["id"]], p["title"], f'<section class="{wrapper}" epub:type="{wrapper}">{body}</section>', ""))
    for kind, n in sorted(images):
        src = HERE / ("figures" if kind == "figure" else "assets") / (n + ".png" if kind == "figure" else n)
        files["images/" + src.name] = src.read_bytes()
    for name, t, b, a in docs:
        files[name] = XHTML.format(t=t, b=b, a=a).encode("utf8")

    text = lambda p: f'{p["label"]}. {p["title"]}' if p["label"] else p["title"]
    nav, ncx, open_part, k = ["<li><a href=\"imprint.xhtml\">About this edition</a></li>"], [], False, 0

    def point(p, inner=""):
        nonlocal k
        k += 1
        return f'<navPoint id="n{k}" playOrder="{k}"><navLabel><text>{text(p)}</text></navLabel><content src="{where[p["id"]]}"/>{inner}</navPoint>'

    i = 0
    while i < len(pieces):
        p = pieces[i]
        i += 1
        if p["kind"] == "part":
            k += 1
            me, kids_nav, kids_ncx = k, [], []
            while i < len(pieces) and pieces[i]["num"]:
                q = pieces[i]
                kids_nav.append(f'<li><a href="{where[q["id"]]}">{text(q)}</a></li>')
                kids_ncx.append(point(q))
                i += 1
            nav.append(f'<li><a href="{where[p["id"]]}">{text(p)}</a><ol>{"".join(kids_nav)}</ol></li>')
            ncx.append(f'<navPoint id="n{me}" playOrder="{me}"><navLabel><text>{text(p)}</text></navLabel><content src="{where[p["id"]]}"/>{"".join(kids_ncx)}</navPoint>')
        else:
            nav.append(f'<li><a href="{where[p["id"]]}">{text(p)}</a></li>')
            ncx.append(point(p))
    uid = "urn:uuid:" + str(uuid.uuid5(uuid.NAMESPACE_URL, "https://kedrosanalytics.com/" + NAME))
    files["nav.xhtml"] = XHTML.format(t="Contents", a="", b=(
        f'<nav epub:type="toc" id="toc"><h1>Contents</h1><ol>{"".join(nav)}</ol></nav>'
        '<nav epub:type="landmarks" hidden="hidden"><ol><li><a epub:type="cover" href="cover.xhtml">Cover</a></li>'
        '<li><a epub:type="toc" href="nav.xhtml">Contents</a></li><li><a epub:type="bodymatter" href="front-00.xhtml">Start</a></li></ol></nav>')).encode("utf8")
    files["toc.ncx"] = (f'<?xml version="1.0" encoding="utf-8"?><ncx xmlns="http://www.daisy.org/z3986/2005/ncx/" version="2005-1"><head>'
                        f'<meta name="dtb:uid" content="{uid}"/><meta name="dtb:depth" content="2"/><meta name="dtb:totalPageCount" content="0"/>'
                        f'<meta name="dtb:maxPageNumber" content="0"/></head><docTitle><text>{TITLE}</text></docTitle><navMap>{"".join(ncx)}</navMap></ncx>').encode("utf8")
    types = {".xhtml": "application/xhtml+xml", ".css": "text/css", ".jpg": "image/jpeg", ".png": "image/png", ".ncx": "application/x-dtbncx+xml"}
    items = []
    for n in files:
        extra = {"cover.jpg": ' properties="cover-image"', "nav.xhtml": ' properties="nav"'}.get(n, "")
        items.append(f'<item id="{re.sub("[^A-Za-z0-9]", "-", n)}" href="{n}" media-type="{types[os.path.splitext(n)[1]]}"{extra}/>')
    spine = ["cover.xhtml", "imprint.xhtml", "nav.xhtml"] + [where[p["id"]] for p in pieces]
    refs = "".join(f'<itemref idref="{re.sub("[^A-Za-z0-9]", "-", n)}"/>' for n in spine)
    files["content.opf"] = (
        '<?xml version="1.0" encoding="utf-8"?><package xmlns="http://www.idpf.org/2007/opf" version="3.0" unique-identifier="uid" xml:lang="en">'
        f'<metadata xmlns:dc="http://purl.org/dc/elements/1.1/"><dc:identifier id="uid">{uid}</dc:identifier><dc:title>{TITLE}: {SUB}</dc:title>'
        f'<dc:creator>{AUTHOR}</dc:creator><dc:language>en</dc:language><dc:publisher>Kedros Analytics</dc:publisher><dc:date>{DATE}</dc:date>'
        '<dc:subject>Business analytics</dc:subject><dc:subject>Decision making</dc:subject><dc:subject>Small business</dc:subject>'
        f'<dc:rights>© 2026 {AUTHOR}</dc:rights><dc:description>A practical guide to better decisions with data, analytics and AI for small and mid-sized companies.</dc:description>'
        f'<meta property="dcterms:modified">{DATE}T00:00:00Z</meta><meta name="cover" content="cover-jpg"/>'
        '<meta property="schema:accessMode">textual</meta><meta property="schema:accessMode">visual</meta>'
        '<meta property="schema:accessibilityFeature">tableOfContents</meta><meta property="schema:accessibilityFeature">alternativeText</meta>'
        '<meta property="schema:accessibilityHazard">none</meta></metadata>'
        f'<manifest>{"".join(items)}</manifest><spine toc="toc-ncx">{refs}</spine></package>').encode("utf8")

    target = OUT / f"{NAME}.epub"
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr(zipfile.ZipInfo("mimetype"), "application/epub+zip", zipfile.ZIP_STORED)
        z.writestr("META-INF/container.xml", '<?xml version="1.0"?><container version="1.0" xmlns="urn:oasis:names:tc:opendocument:xmlns:container">'
                   '<rootfiles><rootfile full-path="OEBPS/content.opf" media-type="application/oebps-package+xml"/></rootfiles></container>')
        for n, data in files.items():
            z.writestr("OEBPS/" + n, data)
    print(f"EPUB: {len(docs)} documents, {len(images)} images, {target.stat().st_size / 1e6:.1f} MB")


if __name__ == "__main__":
    work = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(tempfile.mkdtemp())
    work.mkdir(exist_ok=True)
    pieces = load()
    build_pdf(pieces, work)
    build_epub(pieces, work)
