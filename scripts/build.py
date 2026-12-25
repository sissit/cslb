#!/usr/bin/env python3
"""Build the static site from src/.

Edit pages in src/ (they contain all three languages), then run:
    python3 scripts/build.py
It writes, for each language, pages that contain only that language:
    English  ->  /ca/*.html       Chinese -> /zh/ca/*.html       Spanish -> /es/ca/*.html
plus the site home (all exams) at /, /zh/ and /es/ from src/hub.html.
plus one page per study-notes chapter (notes-<chapter>.html), sitemap.xml, robots.txt and llms.txt.
Every page gets one JSON-LD block (@graph) built by graph() below.
Generated files carry a "generated" comment; do not edit them by hand.
"""
import html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://constructionexam.org'
LANGS = ['en', 'zh', 'es']
HTML_LANG = {'en': 'en', 'zh': 'zh-CN', 'es': 'es'}
HREFLANG = {'en': 'en', 'zh': 'zh-Hans', 'es': 'es'}
OG_LOCALE = {'en': 'en_US', 'zh': 'zh_CN', 'es': 'es_US'}
PREFIX = {'en': '/ca/', 'zh': '/zh/ca/', 'es': '/es/ca/'}  # California (CSLB) section
HUBP = {'en': '/', 'zh': '/zh/', 'es': '/es/'}  # site home (all exams)
SITE_NAME = 'ConstructionExam.org'
CA_NAME = {'en': 'California (CSLB)', 'zh': '加州 CSLB', 'es': 'California (CSLB)'}
HUB_CRUMB = {'en': 'All exams', 'zh': '全部考试', 'es': 'Todos los exámenes'}
PAGES = ['index', 'practice', 'exam', 'notes', 'guide']
TODAY = '2026-11-23'

TITLE = {
    'index': {'en': 'Free CSLB Practice Test in English, Chinese & Spanish | CSLB Prep',
              'zh': 'CSLB 加州承包商执照考试免费中文题库 · 中英对照 | CSLB 备考',
              'es': 'Examen CSLB en español: preguntas de práctica gratis | CSLB Prep'},
    'practice': {'en': 'Free CSLB Law & Business and B Practice Questions | CSLB Prep',
                 'zh': 'CSLB 法律与商务、B 类练习题（中英对照）· CSLB 备考',
                 'es': 'Preguntas de práctica CSLB gratis: Leyes y Negocios y B | CSLB Prep'},
    'exam': {'en': 'Free Timed CSLB Mock Exam, No Signup | CSLB Prep',
             'zh': 'CSLB 免费限时模拟考试（中英对照）· CSLB 备考',
             'es': 'Examen de prueba CSLB gratis y cronometrado | CSLB Prep'},
    'notes': {'en': 'CSLB exam study notes · CSLB Prep',
              'zh': 'CSLB 考试知识点讲义 · CSLB 备考',
              'es': 'Apuntes para el examen CSLB · CSLB Prep'},
    'guide': {'en': 'California B contractor license guide · CSLB Prep',
              'zh': '加州 B 类总包执照申请指南 · CSLB 备考',
              'es': 'Guía de la licencia B de California · CSLB Prep'},
}
DESC = {
    'index': {'en': 'Free CSLB exam prep in English, Chinese and Spanish: Law & Business and General Building (B) practice questions, mock exams, study notes and a license guide.',
              'zh': '免费的加州 CSLB 承包商执照备考网站：法律与商务、B 类总包中英西三语题库，模拟考试，知识点讲义和执照申请指南。',
              'es': 'Preparación gratuita para el examen CSLB en español, inglés y chino: preguntas de Leyes y Negocios y B, exámenes de prueba, apuntes y guía.'},
    'practice': {'en': 'Practice CSLB Law & Business and General Building (B) questions by section, with instant explanations, sources and a wrong-answer list.',
                 'zh': '按 CSLB 考试大纲分章节练习法律与商务、B 类总包题目，中英对照，当场看解析和出处，错题自动收进错题本。',
                 'es': 'Practique preguntas CSLB de Leyes y Negocios y Construcción General (B) por sección, con explicación inmediata, fuente y lista de errores.'},
    'exam': {'en': 'Timed CSLB mock exams for Law & Business and General Building (B), scored by section against a 72% reference line.',
             'zh': 'CSLB 法律与商务、B 类总包限时模拟考试，中英对照，交卷后按章节出分，对照 72% 参考线。',
             'es': 'Exámenes de prueba CSLB cronometrados de Leyes y Negocios y Construcción General (B), con puntaje por sección.'},
    'notes': {'en': 'Key numbers, deadlines and code rules for the CSLB Law & Business and General Building (B) exams, organized by the CSLB outline.',
              'zh': 'CSLB 法律与商务和 B 类总包考试的关键数字、期限和规范要点，按考试大纲整理，附中英术语对照。',
              'es': 'Números, plazos y reglas clave para los exámenes CSLB de Leyes y Negocios y Construcción General (B), según el temario de CSLB.'},
    'guide': {'en': 'How to apply for a California CSLB Class B contractor license: steps, documents, official fees, qualifier rules, exam waivers and exams.',
              'zh': '加州 CSLB B 类总包执照怎么申请：步骤、所需材料、官方费用、qualifier 要求、免考条件和考试。',
              'es': 'Cómo solicitar la licencia B de contratista de California: pasos, documentos, cuotas oficiales, calificador, exención y exámenes.'},
}
CH = {  # notes chapter pages
    'en': {'title': '{h} · CSLB exam notes', 'desc': 'CSLB {x} exam study notes on {h}: the numbers, deadlines and rules most often tested.',
           'back': 'All study notes', 'prev': 'Previous', 'next': 'Next', 'cta': 'Practice these questions',
           'law': 'Law & Business', 'b': 'General Building (B)', 'own': 'Chapter page'},
    'zh': {'title': '{h} · CSLB 考试讲义', 'desc': 'CSLB {x}考试「{h}」知识点：最常考的数字、期限和规定，中英术语对照。',
           'back': '全部讲义', 'prev': '上一章', 'next': '下一章', 'cta': '练习本章题目',
           'law': '法律与商务', 'b': 'B 类总包', 'own': '本章页面'},
    'es': {'title': '{h} · Apuntes del examen CSLB', 'desc': 'Apuntes del examen CSLB de {x}: {h}. Los números, plazos y reglas que más se preguntan.',
           'back': 'Todos los apuntes', 'prev': 'Anterior', 'next': 'Siguiente', 'cta': 'Practicar estas preguntas',
           'law': 'Leyes y Negocios', 'b': 'Construcción General (B)', 'own': 'Página del capítulo'},
}
NAV = {  # visible nav labels (assets/app.js), used for breadcrumbs
    'en': {'index': 'Home', 'practice': 'Practice', 'exam': 'Mock exam', 'notes': 'Study notes', 'guide': 'License guide'},
    'zh': {'index': '首页', 'practice': '章节练习', 'exam': '模拟考试', 'notes': '知识点讲义', 'guide': '申请指南'},
    'es': {'index': 'Inicio', 'practice': 'Práctica', 'exam': 'Examen de prueba', 'notes': 'Apuntes', 'guide': 'Guía de licencia'},
}
APP = {  # visible <h1> of the interactive pages
    'practice': {'en': 'Practice by section', 'zh': '章节练习', 'es': 'Práctica por sección'},
    'exam': {'en': 'Mock exam', 'zh': '模拟考试', 'es': 'Examen de prueba'},
}
BRAND = {'en': 'CSLB Prep', 'zh': 'CSLB 备考', 'es': 'CSLB Prep'}
# first sentence of the footer disclaimer in assets/app.js (keep in sync)
NOT_CSLB = {'en': 'An independent study site, not affiliated with the California Contractors State License Board (CSLB).',
            'zh': '本站为独立的备考学习网站，与加州承包商执照委员会（CSLB）无任何关联。',
            'es': 'Sitio de estudio independiente, sin relación con la Junta Estatal de Licencias de Contratistas de California (CSLB).'}
HUB_NOT = {'en': 'An independent study site, not affiliated with any state contractor licensing board.',
           'zh': '本站为独立的备考学习网站，与任何州的执照管理机构无关。',
           'es': 'Sitio de estudio independiente, sin relación con ninguna junta estatal de licencias.'}
ORG_ID = SITE + '/#organization'
GEN = '<!-- generated by scripts/build.py from src/; edit src/ instead -->\n'


def url(lang, page):
    return SITE + PREFIX[lang] + ('' if page == 'index' else page + '.html')


def strip_langs(s, keep):
    """Remove every element whose class includes l-xx for a language other than keep."""
    pat = re.compile(r'<(\w+)\b[^>]*\bclass="[^"]*\bl-(zh|en|es)\b[^"]*"[^>]*>')
    pos = 0
    while True:
        m = pat.search(s, pos)
        if not m:
            return s
        tag, lg = m.group(1), m.group(2)
        if lg == keep:
            pos = m.end()
            continue
        depth, i = 1, m.end()
        tok = re.compile(r'<(/?)%s\b[^>]*>' % tag)
        while depth:
            t = tok.search(s, i)
            depth += -1 if t.group(1) else 1
            i = t.end()
        # drop the element and trailing whitespace on its line
        j = i
        while j < len(s) and s[j] in ' \t':
            j += 1
        if j < len(s) and s[j] == '\n':
            j += 1
        s = s[:m.start()] + s[j:]
        pos = m.start()


def head(lang, page, title, desc, alts, graph, site_name='CSLB Prep'):
    """alts: {lang: absolute url} for this page in every language; graph: JSON-LD nodes."""
    tags = [f'<title>{html.escape(title)}</title>',
            f'<meta name="description" content="{html.escape(desc)}">',
            f'<link rel="canonical" href="{alts[lang]}">']
    tags += [f'<link rel="alternate" hreflang="{HREFLANG[l]}" href="{alts[l]}">' for l in LANGS]
    tags.append(f'<link rel="alternate" hreflang="x-default" href="{alts["en"]}">')
    tags += ['<meta property="og:type" content="website">',
             f'<meta property="og:site_name" content="{site_name}">',
             f'<meta property="og:title" content="{html.escape(title)}">',
             f'<meta property="og:description" content="{html.escape(desc)}">',
             f'<meta property="og:url" content="{alts[lang]}">',
             f'<meta property="og:image" content="{SITE}/assets/og-{lang}.png">',
             '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">',
             f'<meta property="og:locale" content="{OG_LOCALE[lang]}">',
             '<meta name="twitter:card" content="summary_large_image">']
    ld = {'@context': 'https://schema.org', '@graph': graph}
    tags.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False).replace('</', '<\\/') + '</script>')
    # send visitors who chose another language before to their version (only when arriving from outside the site)
    tags.append("<script>try{var l=JSON.parse(localStorage.getItem('cslb-lang')||'null');"
                f"if(l&&l!=='{lang}'&&['en','zh','es'].indexOf(l)>=0&&!/^https?:\\/\\/(constructionexam\\.org|localhost|127\\.)/.test(document.referrer))"
                "location.replace((l==='en'?'/':'/'+l+'/')+location.pathname.replace(/^\\/(zh|es)\\//,'/').replace(/^\\//,'')+location.search+location.hash)}catch(e){}</script>")
    return '\n'.join(tags)


def graph(lang, page, title, desc, url_, crumbs, main=None, extra=()):
    """JSON-LD @graph for one page. Only facts shown on the site; never implies CSLB affiliation.
    crumbs: [(name, url)]; main: node that becomes the page's mainEntity; extra: more nodes."""
    site = SITE + PREFIX[lang]
    org = {'@type': 'Organization', '@id': ORG_ID, 'name': SITE_NAME, 'alternateName': ['CSLB Prep', 'CSLB 备考'],
           'url': SITE + '/', 'description': HUB_NOT['en']}
    if crumbs and crumbs[0][1] == site:  # California home becomes the 2nd crumb under the site home
        crumbs = [(HUB_CRUMB[lang], SITE + HUBP[lang]), (CA_NAME[lang], site)] + list(crumbs[1:])
    web = {'@type': 'WebSite', '@id': site + '#website', 'url': site, 'name': BRAND[lang],
           'alternateName': 'CSLB 备考' if lang != 'zh' else 'CSLB Prep',
           'description': DESC['index'][lang] + ('' if lang == 'zh' else ' ') + NOT_CSLB[lang], 'inLanguage': HTML_LANG[lang],
           'publisher': {'@id': ORG_ID}}
    if lang != 'en':
        web['translationOfWork'] = {'@id': SITE + PREFIX['en'] + '#website'}
    wp = {'@type': 'CollectionPage' if page == 'notes' else 'WebPage', '@id': url_ + '#webpage', 'url': url_,
          'name': title, 'description': desc, 'inLanguage': HTML_LANG[lang],
          'isPartOf': {'@id': site + '#website'}, 'breadcrumb': {'@id': url_ + '#breadcrumb'}}
    nodes = [org, web, wp]
    if main:
        wp['mainEntity'] = {'@id': main['@id']}
        nodes.append(main)
    nodes += list(extra)
    nodes.append({'@type': 'BreadcrumbList', '@id': url_ + '#breadcrumb', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': u} for i, (n, u) in enumerate(crumbs)]})
    return nodes


def app_node(lang, page, url_, desc):
    """practice.html / exam.html: interactive quiz pages that run in the browser."""
    return {'@type': 'WebApplication', '@id': url_ + '#app', 'name': APP[page][lang], 'url': url_,
            'description': desc, 'applicationCategory': 'EducationalApplication', 'operatingSystem': 'Any',
            'browserRequirements': 'Requires JavaScript', 'inLanguage': HTML_LANG[lang],
            'about': [{'@type': 'Thing', 'name': CH[lang]['law']}, {'@type': 'Thing', 'name': CH[lang]['b']}],
            'publisher': {'@id': ORG_ID}}


def clean_head(s):
    s = re.sub(r'<script>try\{var l=JSON\.parse\(localStorage[^<]*</script>\n?', '', s)
    s = re.sub(r'<title>[^<]*</title>\n?', '', s)
    s = re.sub(r'<meta name="(title-\w+|description|twitter:card)"[^>]*>\n?', '', s)
    s = re.sub(r'<meta property="og:[^"]*"[^>]*>\n?', '', s)
    s = re.sub(r'<link rel="(canonical|alternate)"[^>]*>\n?', '', s)
    s = re.sub(r'<script type="application/ld\+json">.*?</script>\n?', '', s, flags=re.S)
    s = re.sub(r'(href|src)="(assets|content)/', r'\1="/\2/', s)
    return s


def put_head(s, lang, block):
    s = re.sub(r'<html lang="[^"]*">', f'<html lang="{HTML_LANG[lang]}">', s, count=1)
    s = s.replace('<meta name="viewport" content="width=device-width,initial-scale=1">',
                  '<meta name="viewport" content="width=device-width,initial-scale=1">\n' + block, 1)
    import datetime
    s = s.replace('<meta name="viewport"', f'<meta name="updated" content="{datetime.date.today().isoformat()}">\n<meta name="viewport"', 1)
    return s.replace('<!DOCTYPE html>\n', '<!DOCTYPE html>\n' + GEN, 1)


def write(path, s):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w').write(s)


def chapters(notes_lang_html, lang):
    """Split one language's notes page into [(slug, heading, section_html)]."""
    m = re.search(r'<div class="l-%s">\n(.*)</div>\s*</main>' % lang, notes_lang_html, re.S)
    body = m.group(1)
    parts = re.split(r'(?=<h2 id=")', body)
    out = []
    for p in parts[1:]:
        h = re.match(r'<h2 id="([a-z]+)(?:-%s)?">(.*?)</h2>' % lang, p, re.S)
        slug, heading = h.group(1), h.group(2)
        out.append((slug, heading, p[h.end():].rstrip()))
    return out


def llms(chs):
    """llms.txt (llmstxt.org format): English URLs, facts as shown on the site."""
    plain = lambda h: re.sub(r'<[^>]+>', '', html.unescape(h)).strip()
    law, b = CH['en']['law'], CH['en']['b']
    out = ['# ConstructionExam.org', '',
           '> Free study site for U.S. contractor and trade license exams in English, Chinese and Spanish. '
           'Its first section covers the California contractor license (CSLB) exams, Law & Business and General Building (B): '
           'practice questions by section, timed mock exams, study notes and a license '
           'application guide. ' + NOT_CSLB['en'], '',
           'Questions are original practice items written from public law, not actual CSLB exam questions; figures are '
           'as of 2026. For official applications and exams, rely on https://www.cslb.ca.gov. Nothing here is legal advice.', '',
           f'The California section is at {SITE}/ca/; every page there also exists in Chinese under /zh/ca/ and in Spanish '
           f'under /es/ca/ with the same file name. Site home: {SITE}/ (Chinese {SITE}/zh/, Spanish {SITE}/es/). '
           'The links below are the English versions.', '',
           '## Study notes', '',
           f'- [Study notes]({url("en", "notes")}): The deadlines, dollar amounts and code dimensions the exams test, '
           'organized by section of the CSLB outline, all chapters on one page']
    out += [f'- [{plain(h)}]({SITE}{PREFIX["en"]}notes-{slug}.html): {b if slug == "b" else law} exam chapter'
            for slug, h, _ in chs]
    out += ['', '## Practice and mock exam', '',
            f'- [Practice by section]({url("en", "practice")}): Pick an exam and a section; each answer is checked right '
            'away with an explanation, and missed questions are saved to a review list on the device',
            f'- [Mock exam]({url("en", "exam")}): A full timed test for {law}, {b} or both combined; '
            'flag and skip questions, then see your score by section',
            '', '## License guide', '',
            f'- [California B license application guide]({url("en", "guide")}): Application steps, documents, '
            'official fees, qualifier rules, exam waivers and exams',
            '', '## Texas trade licenses and EPA 608', '',
            f'- [Texas practice tests]({SITE}/tx/): TDLR electrician (journeyman, master, residential wireman), TSBPE plumber '
            '(journeyman IPC and UPC, tradesman) and TDLR HVAC (ACR) exams, each with practice questions, a page of all questions '
            'with answers and timed mock exams',
            f'- [EPA 608 certification practice]({SITE}/us/epa-608-certification.html): Core, Type I, II and III',
            '', '## Multi-state and state business and law exams', '',
            f'- [NASCLA Commercial General Building practice]({SITE}/us/nascla-commercial.html): all 12 exam areas, 115-question timed mock, accepted in AZ, FL, GA, NV, NC and other states',
            f'- [Nevada Business and Law (CMS) practice]({SITE}/nv/business-law.html): all 10 areas, 60-question timed mock, Nevada statutes checked',
            f'- [Arizona Statutes and Rules Exam (SRE) practice]({SITE}/az/statutes-rules.html): 112 questions on Arizona contractor law with sources, 50-question timed mock (our format)',
            f'- [Georgia Business and Law practice]({SITE}/ga/business-law.html): all 9 areas, 50-question timed mock, Georgia statutes and Board rules checked',
            f'- [North Carolina Business and Law practice]({SITE}/nc/business-law.html): all 5 areas, 40-question timed mock, NC statutes and Board rules checked',
            f'- [Florida Business and Finance practice]({SITE}/fl/business-finance.html): all 6 outline areas, 120-question timed mock, Florida statutes, IRS and OSHA rules checked',
            f'- [Florida Contract Administration practice]({SITE}/fl/contract-administration.html): general, building and residential contractor exams, 3 timed mocks, Florida lien law, Chapter 558, licensing and permit statutes checked',
            f'- [Florida Project Management practice]({SITE}/fl/project-management.html): general, building and residential contractor exams, 3 timed mocks, OSHA 1926, 2023 Florida Building Code and ADA checked',
            '', '## About', '',
            f'- [Site home]({SITE}/): All exam sections on this site',
            f'- [Privacy policy]({SITE}/privacy.html): What the site collects and which services handle it',
            f'- [California home]({url("en", "index")}): What the {law} and {b} exams cover, with section weights from the '
            'official CSLB study guides',
            '- [Source on GitHub](https://github.com/sissit/cslb): Code MIT; questions and notes CC BY-NC-SA 4.0',
            '- [CSLB official website](https://www.cslb.ca.gov): The official source for applications and exams', '']
    return '\n'.join(out)


QLINK = {'org': 'questions-licensing.html', 'fin': 'questions-business-finance.html', 'emp': 'questions-employment.html',
         'lien': 'questions-insurance-liens.html', 'con': 'questions-contracts.html', 'pub': 'questions-public-works.html',
         'safe': 'questions-safety.html'}


def lastmod(paths):
    """Date the content of these source files last changed: today if they have uncommitted edits, else the last commit date."""
    import subprocess, datetime
    paths = [os.path.join(ROOT, p) for p in paths]
    if subprocess.run(['git', '-C', ROOT, 'diff', '--quiet', 'HEAD', '--'] + paths).returncode:
        return datetime.date.today().isoformat()
    out = subprocess.run(['git', '-C', ROOT, 'log', '-1', '--format=%cs', '--'] + paths, capture_output=True, text=True).stdout.strip()
    return out or datetime.date.today().isoformat()


DEPS = {'index': ['src/index.html', 'content/questions.js'], 'practice': ['src/practice.html', 'content/questions.js', 'content/questions.es.js'],
        'exam': ['src/exam.html', 'content/questions.js', 'content/questions.es.js'], 'notes': ['src/notes.html'], 'guide': ['src/guide.html']}


HUB_TITLE = {'en': 'Free Contractor & Trade License Exam Practice Tests',
             'zh': '美国承包商和工种执照考试免费题库（中英西三语）',
             'es': 'Práctica gratis: exámenes de licencia de contratista y oficios'}
HUB_DESC = {'en': 'Free practice tests for U.S. license exams: California CSLB contractor, Texas electrician, plumber and HVAC, and EPA 608. English, Chinese and Spanish.',
            'zh': '免费的美国承包商和工种执照考试备考网站：加州 CSLB 总包，德州电工、水管工、暖通执照，EPA 608 冷媒证。中英西三语题库和限时模考，不用注册。',
            'es': 'Exámenes de práctica gratis: contratista CSLB de California, electricista, plomero y HVAC de Texas, y EPA 608. En español, inglés y chino.'}


PRIV_DATE = '2026-12-25'  # effective date shown on the privacy page; change it whenever the policy text changes
PRIV_TITLE = {'en': 'Privacy Policy | ConstructionExam.org', 'zh': '隐私政策 | ConstructionExam.org', 'es': 'Política de privacidad | ConstructionExam.org'}
PRIV_DESC = {'en': 'What ConstructionExam.org collects when you visit or send feedback, which services handle it, and how to have your feedback corrected or deleted.',
             'zh': 'ConstructionExam.org 在你访问或提意见时收集哪些信息、由哪些服务商处理，以及怎么更正或删除你提交的意见。',
             'es': 'Qué información recopila ConstructionExam.org cuando visita el sitio o envía comentarios, qué servicios la procesan y cómo pedir que se corrija o borre.'}


def build_privacy(sitemap):
    """Privacy policy at /privacy.html, /zh/privacy.html, /es/privacy.html from src/privacy.html."""
    y, m, d = map(int, PRIV_DATE.split('-'))
    en = 'January February March April May June July August September October November December'.split()
    es = 'enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre'.split()
    src = clean_head(open(os.path.join(ROOT, 'src', 'privacy.html')).read())
    for k, v in {'EN': f'{en[m-1]} {d}, {y}', 'ZH': f'{y} 年 {m} 月 {d} 日', 'ES': f'{d} de {es[m-1]} de {y}'}.items():
        src = src.replace(f'@@PRIVDATE_{k}@@', v)
    alts = {l: SITE + HUBP[l] + 'privacy.html' for l in LANGS}
    for lang in LANGS:
        home, u = SITE + HUBP[lang], alts[lang]
        nodes = [{'@type': 'Organization', '@id': ORG_ID, 'name': SITE_NAME, 'url': SITE + '/', 'description': HUB_NOT['en']},
                 {'@type': 'WebPage', '@id': u + '#webpage', 'url': u, 'name': PRIV_TITLE[lang], 'description': PRIV_DESC[lang],
                  'inLanguage': HTML_LANG[lang], 'isPartOf': {'@id': home + '#website'}, 'publisher': {'@id': ORG_ID}}]
        s = put_head(strip_langs(src, lang), lang, head(lang, 'privacy', PRIV_TITLE[lang], PRIV_DESC[lang], alts, nodes, site_name=SITE_NAME))
        write(HUBP[lang].lstrip('/') + 'privacy.html', s)
    sitemap.append((alts, lastmod(['src/privacy.html'])))


def build_hub(sitemap, n_questions):
    """Site home at /, /zh/, /es/ from src/hub.html: lists every exam section."""
    src = clean_head(open(os.path.join(ROOT, 'src', 'hub.html')).read()).replace('@@NQ@@', str(n_questions))
    alts = {l: SITE + HUBP[l] for l in LANGS}
    for lang in LANGS:
        s = strip_langs(src, lang)
        home = alts[lang]
        org = {'@type': 'Organization', '@id': ORG_ID, 'name': SITE_NAME, 'alternateName': ['CSLB Prep', 'CSLB 备考'],
               'url': SITE + '/', 'description': HUB_NOT['en']}
        web = {'@type': 'WebSite', '@id': home + '#website', 'url': home, 'name': SITE_NAME,
               'description': HUB_DESC[lang], 'inLanguage': HTML_LANG[lang], 'publisher': {'@id': ORG_ID}}
        if lang != 'en':
            web['translationOfWork'] = {'@id': SITE + '/#website'}
        wp = {'@type': 'WebPage', '@id': home + '#webpage', 'url': home, 'name': HUB_TITLE[lang],
              'description': HUB_DESC[lang], 'inLanguage': HTML_LANG[lang], 'isPartOf': {'@id': home + '#website'},
              'hasPart': {'@id': SITE + PREFIX[lang] + '#website'}}
        s = put_head(s, lang, head(lang, 'hub', HUB_TITLE[lang], HUB_DESC[lang], alts,
                                   [org, web, wp], site_name=SITE_NAME))
        write(HUBP[lang].lstrip('/') + 'index.html', s)
    sitemap.insert(0, (alts, lastmod(['src/hub.html'])))


def main():
    sitemap = []
    notes_src = open(os.path.join(ROOT, 'src', 'notes.html')).read()
    per = {l: chapters(strip_langs(notes_src, l), l) for l in LANGS}
    slugs = [c[0] for c in per['en']]
    for page in PAGES:
        src = clean_head(open(os.path.join(ROOT, 'src', page + '.html')).read())
        alts = {l: url(l, page) for l in LANGS}
        for lang in LANGS:
            s = strip_langs(src, lang)
            if page == 'practice':
                more = {'zh': '按章节看全部题目和答案 →', 'en': 'Browse every question and answer by chapter →',
                        'es': 'Ver todas las preguntas y respuestas por capítulo →'}[lang]
                s = s.replace('</main>', f'<p class="small"><a href="questions.html">{more}</a></p>\n</main>', 1)
            if lang != 'es':  # only the Spanish pages need the Spanish question text
                s = s.replace('<script src="/content/questions.es.js"></script>\n', '')
            if page == 'notes':
                # add a link from each chapter heading to its own page
                s = re.sub(r'<h2 id="([a-z]+)((?:-\w+)?)">(.*?)</h2>',
                           lambda m: f'<h2 id="{m.group(1)}{m.group(2)}">{m.group(3)} <a class="h2link" href="{'glossary.html' if m.group(1) == 'terms' else 'notes-' + m.group(1) + '.html'}">{CH[lang]["own"] if m.group(1) != 'terms' else {'zh': '完整术语表', 'en': 'Full glossary', 'es': 'Glosario completo'}[lang]} →</a></h2>', s)
            home = SITE + PREFIX[lang]
            crumbs = [(NAV[lang]['index'], home)] + ([] if page == 'index' else [(NAV[lang][page], alts[lang])])
            main_node = app_node(lang, page, alts[lang], DESC[page][lang]) if page in APP else None
            if page == 'notes':
                main_node = {'@type': 'ItemList', '@id': alts[lang] + '#chapters', 'name': NAV[lang]['notes'],
                             'itemListElement': [{'@type': 'ListItem', 'position': i + 1,
                                                  'url': home + f'notes-{c[0]}.html',
                                                  'name': re.sub(r'<[^>]+>', '', html.unescape(c[1])).strip()}
                                                 for i, c in enumerate(c for c in per[lang] if c[0] in slugs)]}
            g = graph(lang, page, TITLE[page][lang], DESC[page][lang], alts[lang], crumbs, main_node)
            s = put_head(s, lang, head(lang, page, TITLE[page][lang], DESC[page][lang], alts, g))
            write(PREFIX[lang].lstrip('/') + page + '.html', s)
        sitemap.append((alts, lastmod(DEPS[page])))

    # chapter pages
    shell = clean_head(notes_src)
    shell = shell[:shell.index('<main')] + '@@MAIN@@' + shell[shell.index('</main>') + len('</main>'):]
    for lang in LANGS:
        chs = [c for c in per[lang] if c[0] in slugs]
        t = CH[lang]
        for k, (slug, heading, body) in enumerate(chs):
            plain = re.sub(r'<[^>]+>', '', html.unescape(heading)).strip()
            exam = 'b' if slug == 'b' else 'law'
            topic = re.sub(r'^.*?·\s*', '', plain)
            alts = {l: SITE + PREFIX[l] + f'notes-{slug}.html' for l in LANGS}
            nav = []
            if k > 0:
                nav.append(f'<a class="btn" href="notes-{chs[k-1][0]}.html">← {t["prev"]}</a>')
            nav.append(f'<a class="btn" href="notes.html">{t["back"]}</a>')
            if k < len(chs) - 1:
                nav.append(f'<a class="btn" href="notes-{chs[k+1][0]}.html">{t["next"]} →</a>')
            main_html = (f'<main id="main" class="wrap narrow band">\n<div class="l-{lang}">\n'
                         f'  <p class="small"><a href="notes.html">{t["back"]}</a> · {t[exam]}</p>\n'
                         f'  <h1>{heading}</h1>\n{body}\n'
                         f'  <p><a class="btn pri" href="{QLINK.get(slug, "questions.html#b")}">{t["cta"]}</a></p>\n'
                         f'  <div class="qnav">{"".join(nav)}</div>\n</div>\n</main>')
            s = shell.replace('@@MAIN@@', main_html)
            title = t['title'].format(h=topic)  # chapter name without the exam prefix keeps titles short
            desc = t['desc'].format(h=topic, x=t[exam])
            url_, home = alts[lang], SITE + PREFIX[lang]
            lr = {'@type': 'LearningResource', '@id': url_ + '#notes', 'name': plain, 'url': url_,
                  'description': desc, 'teaches': topic, 'learningResourceType': NAV[lang]['notes'],
                  'about': {'@type': 'Thing', 'name': t[exam]}, 'inLanguage': HTML_LANG[lang],
                  'isPartOf': {'@id': home + 'notes.html#webpage'}, 'publisher': {'@id': ORG_ID}}
            crumbs = [(NAV[lang]['index'], home), (NAV[lang]['notes'], home + 'notes.html'), (plain, url_)]
            g = graph(lang, 'chapter', title, desc, url_, crumbs, lr)
            s = put_head(s, lang, head(lang, 'chapter', title, desc, alts, g))
            write(PREFIX[lang].lstrip('/') + f'notes-{slug}.html', s)
        if lang == 'en':
            sitemap += [({l: SITE + PREFIX[l] + f'notes-{c[0]}.html' for l in LANGS}, lastmod(DEPS['notes'])) for c in chs]

    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import pages_extra
    pages_extra.build_extra(sys.modules[__name__], shell, sitemap)
    build_hub(sitemap, len(pages_extra.load_bank(ROOT)['Q']))
    build_privacy(sitemap)
    # Texas trade and EPA 608 practice tests (moved from americafirsttrades.com): scripts/tx/
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'tx'))
    import build_tx
    tx_day = lastmod(['scripts/tx'])
    sitemap += [({'en': a['en'], 'zh': a['zh'], 'es': a['es']}, tx_day) for a, _ in build_tx.build()]
    # home-page question card data, sampled from every bank built above
    import hubcard
    hubcard.main()

    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">']
    for alts, day in sitemap:
        for lang in LANGS:
            sm.append(f'  <url><loc>{alts[lang]}</loc><lastmod>{day}</lastmod>')
            sm += [f'    <xhtml:link rel="alternate" hreflang="{HREFLANG[l]}" href="{alts[l]}"/>' for l in LANGS]
            sm.append(f'    <xhtml:link rel="alternate" hreflang="x-default" href="{alts["en"]}"/>')
            sm.append('  </url>')
    sm.append('</urlset>\n')
    write('sitemap.xml', '\n'.join(sm))
    write('robots.txt', f'User-agent: *\nDisallow: /admin/\nDisallow: /api/\nDisallow: /src/\n\nSitemap: {SITE}/sitemap.xml\n')
    write('llms.txt', llms(per['en']))
    print('pages:', len(sitemap) * 3)


if __name__ == '__main__':
    main()
