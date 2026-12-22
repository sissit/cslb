#!/usr/bin/env python3
"""Build /exam-prep (exam practice section index), EN/ES/ZH on one URL.
Lists every practice test by trade. Add new exams to CATALOG. Run from repo root: python3 tools/examprep_index.py"""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import guides as G
import examprep as J
import exam_tx_je, exam_tx_me, exam_tx_rw

SITE = G.SITE; LANGS = G.LANGS; HTML_LANG = G.HTML_LANG
URL = f"{SITE}/exam-prep"
esc = J.esc

def cnt(mod, p=None, verified=False):
    return sum(1 for x in mod.Q if (p is None or x["p"] == p) and (not verified or x["v"] == "v"))

# group -> list of exams; each exam: slug, names, blurb, chips (per language)
CATALOG = [
 {"h": {"en": "Texas electrician licenses (TDLR · PSI)", "es": "Licencias de electricista de Texas (TDLR · PSI)", "zh": "德州电工执照（TDLR · PSI）"},
  "exams": [
   {"slug": "texas-journeyman-electrician",
    "name": {"en": "Journeyman Electrician", "es": "Journeyman Electrician", "zh": "学徒电工（Journeyman）"},
    "blurb": {"en": "NEC knowledge and calculations for the journeyman exam.", "es": "Conocimiento del NEC y cálculos para el examen de journeyman.", "zh": "学徒电工考试的 NEC 法规题和计算题。"},
    "chips": {"en": [f"{cnt(exam_tx_je)} questions", "Mocks: 59 Q · 130 min, 26 Q · 110 min"], "es": [f"{cnt(exam_tx_je)} preguntas", "Pruebas: 59 · 130 min, 26 · 110 min"], "zh": [f"{cnt(exam_tx_je)} 道题", "模考：59 题 130 分钟、26 题 110 分钟"]}},
   {"slug": "texas-master-electrician",
    "name": {"en": "Master Electrician", "es": "Master Electrician", "zh": "电工师傅（Master）"},
    "blurb": {"en": "Commercial load calculations, transformers, taps, motors, fire pumps and EV charging.", "es": "Cargas comerciales, transformadores, derivaciones, motores, bombas contra incendio y carga de vehículos eléctricos.", "zh": "商业负荷、变压器、抽头、电动机、消防泵和电动车充电。"},
    "chips": {"en": [f"{cnt(exam_tx_me)} master questions + journeyman pool", "Mocks: 75 Q · 150 min, 33 Q · 170 min"], "es": [f"{cnt(exam_tx_me)} preguntas de master + journeyman", "Pruebas: 75 · 150 min, 33 · 170 min"], "zh": [f"{cnt(exam_tx_me)} 道师傅题 + 学徒题库", "模考：75 题 150 分钟、33 题 170 分钟"]}},
   {"slug": "texas-residential-wireman",
    "name": {"en": "Residential Wireman", "es": "Residential Wireman", "zh": "住宅布线电工（Residential Wireman）"},
    "blurb": {"en": "House wiring: receptacle and lighting outlets, AFCI, services, NM cable and dwelling load calculations.", "es": "Alambrado de viviendas: tomacorrientes, alumbrado, AFCI, acometidas, cable NM y cálculos de vivienda.", "zh": "住宅布线：插座和照明出线口、AFCI、进户线、NM 电缆、住宅负荷计算。"},
    "chips": {"en": [f"{cnt(exam_tx_rw)} residential questions + journeyman pool", "Mock: 85 Q · 240 min"], "es": [f"{cnt(exam_tx_rw)} preguntas residenciales + journeyman", "Prueba: 85 · 240 min"], "zh": [f"{cnt(exam_tx_rw)} 道住宅题 + 学徒题库", "模考：85 题 240 分钟"]}},
  ]},
]
EXTRA = []   # other modules append groups here (see bottom)

TX = {
 "en": {"crumb": "Texas", "h1": "Free Exam Practice for Tradespeople", "sub": "Practice questions with answers and timed mock exams for Texas electrician licenses (2026 NEC), EPA 608 refrigerant certification, the Texas HVAC (ACR) license and the Texas tradesman and journeyman plumber written exams (IPC and UPC paths). English, Spanish and Chinese.",
        "practice": "Practice and mock exams →", "qa": "All questions with answers", "guide_t": "Need the license steps first?", "guide_b": "Hours, fees, applications and renewals are in the America First Trades worker guides.", "guide_a": "Read the license guides →",
        "how_h": "How these tests work", "how": ["Each test has a practice mode (answer and explanation right away) and timed mock exams in the same topic mix as the official exam outline.", "Questions are our own, written from the code books, federal rules and the official exam bulletins. They are not real or recalled exam questions.", "Wrong answers are saved in your browser so you can practice them again."],
        "cta_t": "Licensed, or about to be?", "cta_b": J.TX["en"]["cta_b"], "cta": J.TX["en"]["cta"]},
 "es": {"crumb": "Texas", "h1": "Práctica de exámenes gratis para oficios", "sub": "Preguntas de práctica con respuestas y exámenes de prueba con tiempo para licencias de electricista de Texas (NEC 2026), la certificación EPA 608 de refrigerantes, la licencia de HVAC (ACR) de Texas y los exámenes escritos de plomero tradesman y journeyman de Texas. En inglés, español y chino.",
        "practice": "Práctica y exámenes de prueba →", "qa": "Todas las preguntas con respuestas", "guide_t": "¿Primero necesita los pasos de la licencia?", "guide_b": "Horas, cuotas, solicitudes y renovaciones están en las guías para trabajadores de America First Trades.", "guide_a": "Leer las guías de licencias →",
        "how_h": "Cómo funcionan estos exámenes", "how": ["Cada examen tiene modo de práctica (respuesta y explicación al instante) y exámenes de prueba con tiempo con la misma mezcla de temas que el programa oficial del examen.", "Las preguntas son nuestras, escritas a partir de los códigos, las reglas federales y los boletines oficiales. No son preguntas reales ni recordadas del examen.", "Sus respuestas incorrectas se guardan en su navegador para practicarlas otra vez."],
        "cta_t": "¿Tiene licencia o está por sacarla?", "cta_b": J.TX["es"]["cta_b"], "cta": J.TX["es"]["cta"]},
 "zh": {"crumb": "德州", "h1": "免费技工执照考试练习", "sub": "德州电工执照（按 2026 版 NEC）、EPA 608 冷媒证、德州暖通（ACR）执照和德州 Tradesman 和熟练水管工笔试的练习题（附答案和解析）和限时模考。英文、西班牙文、中文。",
        "practice": "练习和模考 →", "qa": "全部题目和答案", "guide_t": "想先了解执照怎么办？", "guide_b": "工作小时、费用、申请和续期，都在 America First Trades 的工人指南里。", "guide_a": "看执照指南 →",
        "how_h": "这些练习怎么用", "how": ["每个考试都有练习模式（答完马上看答案和解析）和限时模考，抽题比例和官方考试大纲一样。", "题目是我们按规范书、联邦法规和官方考生公告自己出的，不是真题，也不是考生回忆的题。", "做错的题保存在你的浏览器里，可以反复练。"],
        "cta_t": "已经有执照，或快考到了？", "cta_b": J.TX["zh"]["cta_b"], "cta": J.TX["zh"]["cta"]},
}
TITLES = {"en": "Free Texas Trade License Practice Tests and Mock Exams", "es": "Exámenes de práctica gratis para licencias de oficios en Texas", "zh": "免费技工考试练习和模考（德州电工、暖通、水管执照，EPA 608）"}
DESC = "Free practice tests for Texas electrician (2026 NEC), plumber (IPC, UPC, IRC), HVAC (ACR) and EPA 608 exams, with answers and timed mock exams."

CSS = """<style>
.xcat{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:12px;margin:10px 0 22px}
.xcard{border:1px solid var(--line);border-top:4px solid var(--red);border-radius:12px;background:var(--surface);padding:16px;display:flex;flex-direction:column;gap:8px}
.xcard h3{margin:0;font-size:1.15rem}.xcard p{margin:0;color:var(--muted);font-size:.95rem}
.xcard ul{list-style:none;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:6px}
.xcard li{border:1px solid var(--line);border-radius:999px;padding:.15rem .6rem;font-size:.8rem;font-weight:600;background:var(--bg)}
.xcard .go{margin-top:auto;font-weight:700;color:var(--red);text-decoration:none}
.xcard .qa{font-size:.9rem}
</style>"""

IDISC = {"en": "ConstructionExam.org is an independent study site. These practice tests are not affiliated with or endorsed by TDLR, TSBPE, PSI, Pearson VUE, NFPA, ICC, IAPMO or EPA. All questions are original practice questions written from public information, not actual or recalled exam questions. National Electrical Code® and NEC® are registered trademarks of the National Fire Protection Association.",
 "es": "ConstructionExam.org es un sitio de estudio independiente. Estos exámenes de práctica no están afiliados ni respaldados por TDLR, TSBPE, PSI, Pearson VUE, NFPA, ICC, IAPMO ni la EPA. Todas las preguntas son originales, escritas con información pública; no son preguntas reales ni recordadas del examen. National Electrical Code® y NEC® son marcas registradas de la National Fire Protection Association.",
 "zh": "ConstructionExam.org 是独立的备考学习网站。本站练习题与 TDLR、TSBPE、PSI、Pearson VUE、NFPA、ICC、IAPMO、EPA 没有任何关联，也未经其认可。全部题目都是根据公开资料原创编写的练习题，不是考试真题或回忆题。National Electrical Code® 和 NEC® 是美国消防协会（NFPA）的注册商标。"}

def build():
    arts = []
    groups = CATALOG + EXTRA
    for l in LANGS:
        t = TX[l]; hl = "" if l == "en" else "#" + l; hid = "" if l == "en" else " hidden"
        secs = []
        for g in groups:
            cards = "".join(f'''<div class="xcard"><h3>{esc(e["name"][l])}</h3><p>{esc(e["blurb"][l])}</p><ul>{"".join(f"<li>{esc(c)}</li>" for c in e["chips"][l])}</ul>
<a class="go" href="/exam-prep/{e["slug"]}{hl}">{t["practice"]}</a><a class="qa" href="/exam-prep/{e["slug"]}-questions{hl}">{t["qa"]}</a></div>''' for e in g["exams"])
            secs.append(f'<h2>{esc(g["h"][l])}</h2><div class="xcat">{cards}</div>')
        how = "".join(f"<li>{x}</li>" for x in t["how"])
        arts.append(f'''<article lang="{HTML_LANG[l]}" data-lang="{l}"{hid}>
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/#{l}">{G.T[l]["home"].replace("← ","")}</a><span>/</span><span>{t["crumb"]}</span></nav>
  <p class="eyebrow">TDLR · TSBPE · NEC · IPC · UPC · IRC · IMC · EPA 608</p>
  <h1 class="xh1">{t["h1"]}</h1>
  <p class="xsub">{t["sub"]}</p>
  {"".join(secs)}
  <h2>{t["how_h"]}</h2>
  <ul class="steps">{how}</ul>
  <a class="card" style="margin:18px 0" href="/guides{hl}"><b>{t["guide_t"]}</b><span>{t["guide_b"]}</span><i>{t["guide_a"]}</i></a>
  <div class="cta"><div><b>{t["cta_t"]}</b><p>{t["cta_b"]}</p></div><a href="/join?src=exam-prep-index#{l}">{t["cta"]}</a></div>
  <p class="disc">{IDISC[l]}</p>
</article>''')
    items = [{"@type": "ListItem", "position": i + 1, "url": f"{SITE}/exam-prep/{e['slug']}", "name": e["name"]["en"] + " practice test"}
             for i, e in enumerate([e for g in groups for e in g["exams"]])]
    ld = [{"@context": "https://schema.org", "@type": "CollectionPage", "name": TITLES["en"], "description": DESC, "url": URL, "inLanguage": ["en", "es", "zh"],
           "mainEntity": {"@type": "ItemList", "itemListElement": items},
           "publisher": {"@type": "Organization", "@id": SITE + "/#org", "name": "ConstructionExam.org"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Exam practice", "item": URL}]}]
    out = J.page(TITLES["en"], DESC, URL, "\n".join(arts), ld, TITLES, CSS)
    os.makedirs("exam-prep", exist_ok=True)
    __import__("langsplit").emit("exam-prep/index.html", out)

# optional extra exam families (added later) register themselves here
for _m in ("exam_cat_more",):
    try:
        __import__(_m).register(EXTRA, cnt)
    except ImportError:
        pass

if __name__ == "__main__":
    build(); print("exam-prep/index.html")
