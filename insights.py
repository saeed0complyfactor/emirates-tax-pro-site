"""Guides (articles) for emiratestaxpro.ae.

Articles live in content/guides/<lang>/<slug>.md with a small front matter block:

    ---
    title: SEO title (<= 60 chars)
    h1: On-page headline, may contain <em>accent</em>
    description: Meta description (<= 155 chars)
    date: 2026-10-11
    updated: 2026-10-11
    hero: emirates-towers                      # image key in static/img
    service: @/vat-services/filing/
    service_label: VAT return filing
    tags: VAT
    ---

The body is a deliberately small Markdown subset: ## and ### headings, paragraphs,
"- " and "1. " lists, pipe tables, "> " callouts, **bold**, *italic*, [links](url).
"""
import html
import re
from pathlib import Path

ROOT = Path(__file__).parent
SRC = ROOT / "content" / "guides"

UI = {
    "en": {"index_title": "UAE Tax and Accounting Guides | Emirates Tax Pro",
           "index_desc": "Guides to UAE corporate tax, VAT and e-invoicing deadlines, penalties and reliefs, each one checked against the law.",
           "index_h1": "UAE tax rules, <em>explained</em>",
           "index_lede": "Deadlines, penalties and reliefs in plain language, each one checked against the published law.",
           "label": "Guides", "read": "Read the guide", "min": "min read", "published": "Published", "updated": "Updated",
           "need": "Need help with this?", "by": "Emirates Tax Pro", "on_page": "On this page"},
    "ar": {"index_title": "أدلة الضرائب والمحاسبة في الإمارات | Emirates Tax Pro",
           "index_desc": "أدلة حول مواعيد ضريبة الشركات وضريبة القيمة المضافة والفوترة الإلكترونية في الإمارات، وغراماتها وتسهيلاتها، مراجعة على نصوص القانون.",
           "index_h1": "قواعد الضرائب في الإمارات <em>بوضوح</em>",
           "index_lede": "المواعيد والغرامات والتسهيلات بلغة واضحة، وكل دليل مراجَع على نص القانون المنشور.",
           "label": "الأدلة", "read": "اقرأ الدليل", "min": "دقائق قراءة", "published": "نُشر", "updated": "حُدّث",
           "need": "هل تحتاجون إلى مساعدة؟", "by": "Emirates Tax Pro", "on_page": "في هذه الصفحة"},
    "ru": {"index_title": "Налоги и бухгалтерия в ОАЭ: руководства | Emirates Tax Pro",
           "index_desc": "Руководства по корпоративному налогу, НДС и электронным счетам в ОАЭ: сроки, штрафы и льготы, проверенные по тексту закона.",
           "index_h1": "Налоги ОАЭ <em>понятным языком</em>",
           "index_lede": "Сроки, штрафы и льготы простыми словами. Каждое руководство проверено по опубликованному закону.",
           "label": "Руководства", "read": "Читать", "min": "мин чтения", "published": "Опубликовано", "updated": "Обновлено",
           "need": "Нужна помощь?", "by": "Emirates Tax Pro", "on_page": "На этой странице"},
}


def minutes(n, lang):
    """Read-time label; Arabic counted nouns take the plural only for 3 to 10."""
    if lang == "ar":
        return f"{n} {'دقائق' if 3 <= n <= 10 else 'دقيقة'} قراءة"
    return f"{n} {UI[lang]['min']}"


def parse(path):
    raw = path.read_text(encoding="utf-8")
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.S)
    if not m:
        raise ValueError(f"{path}: missing front matter")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    meta["slug"] = path.stem
    meta["body"] = m.group(2)
    words = len(re.findall(r"\w+", strip(meta["body"])))
    meta["minutes"] = max(3, round(words / 220))
    return meta


def strip(s):
    return re.sub(r"<[^>]+>", "", s)


def inline(s, lang):
    s = html.escape(s, quote=False)
    s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", lambda m: link(m.group(1), m.group(2), lang), s)
    s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
    s = re.sub(r"(?<![*\w])\*(?!\s)(.+?)(?<!\s)\*(?![*\w])", r"<em>\1</em>", s)
    return s


def link(text, url, lang):
    url = html.unescape(url)
    if url.startswith("@/"):
        url = ("/" if lang == "en" else f"/{lang}/") + url[2:]
    ext = url.startswith("http")
    attrs = ' rel="noopener" target="_blank"' if ext else ""
    return f'<a href="{html.escape(url, quote=True)}"{attrs}>{text}</a>'


def slugify(s):
    s = re.sub(r"<[^>]+>", "", s).lower()
    s = re.sub(r"[^\w\s-]", "", s, flags=re.U)
    return re.sub(r"\s+", "-", s.strip())[:60] or "s"


def render(md, lang):
    """Return (html, toc[(id, text)])."""
    out, toc = [], []
    lines = md.strip().splitlines()
    i = 0
    used = set()
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            i += 1
            continue
        if ln.startswith("## ") or ln.startswith("### "):
            lvl = 2 if ln.startswith("## ") else 3
            text = ln[lvl + 1:].strip()
            hid = slugify(text) if lang == "en" else f"s{len(toc) + 1}"
            while hid in used:
                hid += "-2"
            used.add(hid)
            if lvl == 2:
                toc.append((hid, strip(inline(text, lang))))
            out.append(f'<h{lvl} id="{hid}">{inline(text, lang)}</h{lvl}>')
            i += 1
            continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            head, body = rows[0], rows[1:]
            th = "".join(f'<th scope="col">{inline(c, lang)}</th>' for c in head)
            tb = "".join("<tr>" + "".join((f'<th scope="row">{inline(c, lang)}</th>' if j == 0 else f"<td>{inline(c, lang)}</td>") for j, c in enumerate(r)) + "</tr>" for r in body)
            out.append(f'<div class="tbl"><table><thead><tr>{th}</tr></thead><tbody>{tb}</tbody></table></div>')
            continue
        if ln.startswith("> "):
            buf = []
            while i < len(lines) and lines[i].startswith(">"):
                buf.append(lines[i][1:].strip())
                i += 1
            paras = " ".join(buf).split("  ")
            title = ""
            first = paras[0]
            mt = re.match(r"\*\*(.+?)\*\*\s*(.*)", first)
            if mt:
                title, first = mt.group(1), mt.group(2)
                paras[0] = first
            t = f'<p class="callout-t">{inline(title, lang)}</p>' if title else ""
            out.append(f'<aside class="callout">{t}' + "".join(f"<p>{inline(p, lang)}</p>" for p in paras if p) + "</aside>")
            continue
        if re.match(r"^(- |\d+\. )", ln):
            ordered = bool(re.match(r"^\d+\. ", ln))
            items = []
            while i < len(lines) and re.match(r"^(- |\d+\. )", lines[i]):
                items.append(re.sub(r"^(- |\d+\. )", "", lines[i]).strip())
                i += 1
                while i < len(lines) and lines[i].startswith("   ") and lines[i].strip():
                    items[-1] += " " + lines[i].strip()
                    i += 1
            tag, cls = ("ol", "num") if ordered else ("ul", "sq")
            out.append(f'<{tag} class="{cls}">' + "".join(f"<li>{inline(x, lang)}</li>" for x in items) + f"</{tag}>")
            continue
        buf = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#{2,3} |\||> |- |\d+\. )", lines[i]):
            buf.append(lines[i].strip())
            i += 1
        out.append(f"<p>{inline(' '.join(buf), lang)}</p>")
    return "\n".join(out), toc


def load(lang):
    d = SRC / lang
    if not d.exists():
        return []
    arts = [a for a in (parse(p) for p in sorted(d.glob("*.md"))) if a.get("draft", "").lower() != "true"]
    return sorted(arts, key=lambda a: a.get("date", ""), reverse=True)
