#!/usr/bin/env python3
"""Turn one trilingual exam page into three single-language pages with their own URLs on constructionexam.org.

Moved from the America First Trades site on 2026-12-22. The exam builders still call
emit("exam-prep/<name>.html", html); this module maps those names to the new addresses:

  exam-prep/index                      -> /tx/                       (Texas practice tests)
  exam-prep/texas-<exam>[-questions]   -> /tx/<exam>[-questions].html
  exam-prep/epa-608-certification[...] -> /us/epa-608-certification[...].html  (federal)

English at the path above, Chinese under /zh/, Spanish under /es/ (same as the California section).
Each page keeps only its own <article data-lang>, gets its own title, description, canonical,
og tags and hreflang links. Links to other exam pages go to the same language; links to the
worker guides, sign-up and referral pages go to americafirsttrades.com.
Every page written is recorded in MANIFEST so scripts/build.py can add it to the sitemap."""
import html as H, json, os, re
STATE_PREFIX = {"nevada-": "nv", "florida-": "fl", "arizona-": "az", "north-carolina-": "nc", "georgia-": "ga"}

SITE = "https://constructionexam.org"
AFT = "https://americafirsttrades.com"
LANGS = ["en", "es", "zh"]
CODE = {"en": "en", "es": "es", "zh": "zh-CN"}
HREFLANG = {"en": "en", "es": "es", "zh": "zh-Hans"}
OGLOC = {"en": "en_US", "es": "es_US", "zh": "zh_CN"}
MANIFEST = []   # [(alts {lang: url}, en_path)]

CTA = {
 "en": ("Looking for trade work in Texas?",
        "America First Trades, a Houston recruiter, finds construction and data center jobs for electricians, plumbers, HVAC techs and other trades. Sign up free; workers never pay a fee.",
        "Sign up at America First Trades"),
 "es": ("¿Busca trabajo de oficios en Texas?",
        "America First Trades, una agencia de reclutamiento de Houston, busca empleos en construcción y centros de datos para electricistas, plomeros, técnicos de HVAC y otros oficios. Regístrese gratis; los trabajadores nunca pagan.",
        "Regístrese en America First Trades"),
 "zh": ("在德州找技工工作？",
        "America First Trades 是休斯顿的技工招聘公司，为电工、水管工、暖通技工和其他工种介绍建筑工地和数据中心的工作。免费报名，不向工人收费。",
        "去 America First Trades 报名"),
}


def new_path(path):
    """exam-prep/<name>.html -> path on constructionexam.org without language prefix."""
    m = re.fullmatch(r"exam-prep/(.+?)(?:\.html)?", path.strip("/"))
    name = m.group(1) if m else path
    if name in ("", "index"):
        return "tx/"
    if name.startswith("epa-608-certification"):
        return f"us/{name}.html"
    if name.startswith("nascla-commercial"):
        return f"us/{name}.html"
    for pre, folder in STATE_PREFIX.items():          # state business & law exams: /nv/business-law.html etc.
        if name.startswith(pre):
            return f"{folder}/{name[len(pre):]}.html"
    if name.startswith("texas-"):
        return f"tx/{name[6:]}.html"
    raise ValueError("unmapped exam page: " + path)


def url_for(path, l):
    return SITE + ("" if l == "en" else "/" + l) + "/" + new_path(path)


def _href(l, p):
    return ("" if l == "en" else "/" + l) + "/" + p


def _text(s):
    s = re.sub(r"<span class=\"sub\">.*?</span>", "", s, flags=re.S)
    s = H.unescape(re.sub(r"<[^>]+>", " ", s))
    s = re.sub(r"\s+", " ", s).strip()
    return re.sub(r"(?<=[\u3000-\u9fff\uff00-\uffef]) (?=[\u3000-\u9fff\uff00-\uffef])", "", s)


def _cut(s, n=155):
    if len(s) <= n: return s
    cut = s[:n]
    for stop in ("。", ". ", "；", "，", ", ", " "):
        i = cut.rfind(stop)
        if i > n * 0.6: return cut[:i + (1 if stop in ("。", "；") else 0)].rstrip(" ,，") + ("" if stop in ("。", ". ") else "…")
    return cut.rstrip() + "…"


def _desc(article):
    for m in re.finditer(r"<p( class=\"([^\"]*)\")?>(.*?)</p>", article, re.S):
        cls = m.group(2) or ""
        if cls in ("date", "eyebrow", "note", "disc"): continue
        t = _text(m.group(3))
        if len(t) >= 20: return _cut(t)
    m = re.search(r"<h1[^>]*>(.*?)</h1>", article, re.S)
    return _text(m.group(1)) if m else ""


def _links(out, l):
    """Rewrite the builders' site-relative links for language l."""
    out = re.sub(r'href="(?:/(?:es|zh))?/exam-prep(/[^"#?]*)?(?:#(?:en|es|zh))?"',
                 lambda m: f'href="{_href(l, new_path("exam-prep/" + ((m.group(1) or "").strip("/") or "index")))}"', out)
    out = re.sub(r'href="(?:/(?:es|zh))?/guides([^"#]*)(?:#(?:en|es|zh))?"',
                 lambda m: f'href="{AFT}{"" if l == "en" else "/" + l}/guides{m.group(1)}"', out)
    out = re.sub(r'href="/join(?:\?[^"#]*)?(?:#(?:en|es|zh))?"',
                 lambda m: f'href="{AFT}/join?src=constructionexam{"" if l == "en" else "#" + l}"', out)
    out = re.sub(r'href="/refer(?:#(?:en|es|zh))?"', lambda m: f'href="{AFT}/refer{"" if l == "en" else "#" + l}"', out)
    out = re.sub(r'href="/(?:#(?:en|es|zh))?"', f'href="{_href(l, "")}"', out)
    return out


def split(html, path, l, descs=None):
    arts = re.findall(r'<article lang="[^"]*" data-lang="(en|es|zh)"[^>]*>.*?</article>', html, re.S)
    if not arts: raise ValueError("no language articles in " + path)
    def keep(m):
        if m.group(1) != l: return ""
        return m.group(0).replace(" hidden>", ">", 1).replace(' hidden class=', ' class=', 1)
    out = re.sub(r'<article lang="[^"]*" data-lang="(en|es|zh)"[^>]*>.*?</article>\n?', keep, html, flags=re.S)
    mine = "".join(re.findall(r'<article lang="[^"]*" data-lang="' + l + r'"[^>]*>.*?</article>', out, re.S))
    tm = re.search(r"var TITLES=(\{.*?\});", out)
    titles = json.loads(tm.group(1)) if tm else {}
    title = titles.get(l) or re.search(r"<title>(.*?)</title>", out, re.S).group(1)
    old_desc = H.unescape(re.search(r'<meta name="description" content="([^"]*)"', out).group(1))
    desc = (descs or {}).get(l) or (old_desc if l == "en" else _desc(mine) or old_desc)
    desc = _cut(_text(desc))
    title = H.unescape(title)
    me = url_for(path, l)
    out = out.replace('<html lang="en">', f'<html lang="{CODE[l]}" data-fixed="{l}">', 1)
    out = re.sub(r"<title>.*?</title>", lambda m: f"<title>{H.escape(title, quote=False)}</title>", out, count=1, flags=re.S)
    out = re.sub(r'<meta name="description" content="[^"]*">', lambda m: f'<meta name="description" content="{H.escape(desc)}">', out, count=1)
    out = re.sub(r'<meta property="og:title" content="[^"]*">', lambda m: f'<meta property="og:title" content="{H.escape(title)}">', out, count=1)
    out = re.sub(r'<meta property="og:description" content="[^"]*">', lambda m: f'<meta property="og:description" content="{H.escape(desc)}">', out, count=1)
    out = re.sub(r'<meta property="og:url" content="[^"]*">', f'<meta property="og:url" content="{me}">', out, count=1)
    out = out.replace(f'{SITE}/assets/og-en.png', f'{SITE}/assets/og-{l}.png', 1)
    out = re.sub(r'<meta property="og:locale"[^>]*>\n?(<meta property="og:locale:alternate"[^>]*>\n?)*',
                 f'<meta property="og:locale" content="{OGLOC[l]}">\n' + "".join(f'<meta property="og:locale:alternate" content="{OGLOC[o]}">\n' for o in LANGS if o != l), out, count=1)
    alts = "".join(f'<link rel="alternate" hreflang="{HREFLANG[o]}" href="{url_for(path, o)}">\n' for o in LANGS) + f'<link rel="alternate" hreflang="x-default" href="{url_for(path, "en")}">\n'
    out = re.sub(r'<link rel="canonical" href="[^"]*">\n?', lambda m: f'<link rel="canonical" href="{me}">\n' + alts, out, count=1)

    def ld(m):
        s = m.group(1)
        s = s.replace('"inLanguage": ["en", "es", "zh"]', f'"inLanguage": "{CODE[l]}"')
        s = re.sub(re.escape(SITE) + r'/exam-prep(/[a-z0-9-]*)?', lambda u: url_for("exam-prep" + (u.group(1) or "/index"), l), s)
        s = s.replace(f'"{SITE}/"', f'"{SITE}{"" if l == "en" else "/" + l}/"')
        s = s.replace('"name": "Exam practice"', '"name": "' + {"en": "Texas", "es": "Texas", "zh": "德州"}[l] + '"')
        return f'<script type="application/ld+json">{s}</script>'
    nascla = path.startswith("exam-prep/nascla") or any(path.startswith("exam-prep/" + p) for p in STATE_PREFIX)
    if nascla:
        # multi-state exam: no "Texas" breadcrumb level, no trade-worker sign-up box
        out = re.sub(r'(<nav class="crumbs"[^>]*>.*?)<a href="(?:/(?:es|zh))?/exam-prep(?:#(?:en|es|zh))?">[^<]*</a><span>/</span>', r'\1', out, flags=re.S)
        out = re.sub(r'\s*<div class="cta"><div><b>.*?</b><p>.*?</p></div><a href="[^"]*">.*?</a></div>', "", out, flags=re.S)
        def drop_crumb(m):
            d = json.loads(m.group(1))
            for o in (d if isinstance(d, list) else [d]):
                if o.get("@type") == "BreadcrumbList":
                    o["itemListElement"] = [i for i in o["itemListElement"] if i.get("name") != "Exam practice"]
                    for n, i in enumerate(o["itemListElement"], 1): i["position"] = n
            return f'<script type="application/ld+json">{json.dumps(d, ensure_ascii=False)}</script>'
        out = re.sub(r'<script type="application/ld\+json">(.*?)</script>', drop_crumb, out, flags=re.S)
    out = re.sub(r'<script type="application/ld\+json">(.*?)</script>', ld, out, flags=re.S)

    # partner sign-up box: same wording on every exam page
    ct, cb, ca = CTA[l]
    out = re.sub(r'<div class="cta"><div><b>.*?</b><p>.*?</p></div><a href="[^"]*">.*?</a></div>',
                 lambda m: f'<div class="cta"><div><b>{ct}</b><p>{cb}</p></div><a href="/join?src=constructionexam" rel="noopener">{ca}</a></div>', out, flags=re.S)
    out = _links(out, l)
    if "exam-prep" in re.sub(r"<script[^>]*>.*?</script>", "", out, flags=re.S).replace('data-key="', ''):
        left = re.findall(r'.{40}exam-prep.{40}', out)
        raise ValueError(f"exam-prep link left in {path} ({l}): {left[:2]}")
    return out


def emit(path, html, descs=None):
    """Write the English page and the Spanish/Chinese pages under es/ and zh/ (paths mapped by new_path)."""
    root = os.environ.get("TX_OUT", ".")
    for l in LANGS:
        p = new_path(path)
        if p.endswith("/"): p += "index.html"
        p = p if l == "en" else f"{l}/{p}"
        full = os.path.join(root, p)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "w") as fh: fh.write(split(html, path, l, descs))
    MANIFEST.append(({l: url_for(path, l) for l in LANGS}, path))
