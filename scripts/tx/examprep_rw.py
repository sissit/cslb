#!/usr/bin/env python3
"""Build the free Texas Residential Wireman practice pages (EN/ES/ZH on one URL).
  /exam-prep/texas-residential-wireman            practice + timed mock exams (Residential Wireman items + verified journeyman items)
  /exam-prep/texas-residential-wireman-questions  every Residential Wireman item with answer and explanation (journeyman items live on their own page)
Inputs: tools/exam_tx_rw.py, tools/exam_tx_rw_es.json, tools/exam_tx_rw_zh.json; reuses examprep.py (journeyman) for data, CSS and layout.
Run from the repo root: python3 tools/examprep_rw.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import guides as G
import examprep as J          # journeyman build: translations (J.TR), helpers, CSS
import exam_tx_je as BJ
import exam_tx_rw as B

SITE = G.SITE; LANGS = G.LANGS; HTML_LANG = G.HTML_LANG
SLUG = "texas-residential-wireman"; JSLUG = J.SLUG
URL = f"{SITE}/exam-prep/{SLUG}"; QURL = f"{SITE}/exam-prep/{SLUG}-questions"
CHECKED = J.CHECKED
esc, tbl = J.esc, J.tbl

HERE = os.path.dirname(__file__)
TR = {"es": json.load(open(os.path.join(HERE, "exam_tx_rw_es.json"))), "zh": json.load(open(os.path.join(HERE, "exam_tx_rw_zh.json")))}
try:
    from exam_tx_rw_patch import PATCH
except ImportError:
    PATCH = {}
for _l, _items in PATCH.items():
    for _id, _f in _items.items():
        TR[_l]["q"][_id].update(_f)
import json as _j3, os as _o3
_FX3 = _j3.load(open(_o3.path.join(_o3.path.dirname(_o3.path.abspath(__file__)), "exam_tx_fix3.json"), encoding="utf-8"))
for _l in ("es", "zh"):
    for _id, _f in _FX3.get(_l, {}).items():
        if _id in TR[_l]["q"]: TR[_l]["q"][_id].update(_f)
    for _id in _FX3.get("drop", []): TR[_l]["q"].pop(_id, None)
for _l in TR:
    assert set(TR[_l]["q"]) == {x["id"] for x in B.Q}, _l
    for _x in B.Q:
        assert len(TR[_l]["q"][_x["id"]]["o"]) == 4, (_l, _x["id"])
AREAS = J.AREAS

def bank_js():
    q = []
    for x in B.Q:
        o = {"id": x["id"], "p": x["p"], "t": x["t"], "r": x["r"], "v": x["v"], "en": {"q": x["q"], "o": x["o"], "e": x["e"]}}
        for l in ("es", "zh"):
            y = TR[l]["q"][x["id"]]; o[l] = {"q": y["q"], "o": y["o"], "e": y["e"]}
        q.append(o)
    # verified journeyman items join the practice pool and the mock exams (same 10 PSI content areas)
    for x in BJ.Q:
        if x["v"] != "v": continue
        o = {"id": x["id"], "p": x["p"], "t": x["t"], "r": x["r"], "v": x["v"], "en": {"q": x["q"], "o": x["o"], "e": x["e"]}}
        for l in ("es", "zh"):
            y = J.TR[l]["q"][x["id"]]; o[l] = {"q": y["q"], "o": y["o"], "e": y["e"]}
        q.append(o)
    data = {"key": "aft-rw-", "areas": AREAS, "outline": B.OUTLINE, "mock": B.MOCK, "q": q}
    return ("/* Texas Residential Wireman practice questions (residential items + journeyman items). Original questions by ConstructionExam.org; not actual or recalled PSI exam items. */\n"
            "window.XPDATA=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")

mk = sum(1 for x in B.Q if x["p"] == "k"); mc = sum(1 for x in B.Q if x["p"] == "c")
jk = sum(1 for x in BJ.Q if x["p"] == "k" and x["v"] == "v"); jc = sum(1 for x in BJ.Q if x["p"] == "c" and x["v"] == "v")

TX = {
 "en": {
  "crumb": "Texas", "h1": "Texas Residential Wireman Practice Test (2026 NEC)", "h1s": "Texas Residential Wireman Practice Test", "sub": "Free house-wiring NEC questions and dwelling calculations with answers, plus a timed mock exam like the real PSI test. English, Spanish and Chinese.", "chips": ["One exam: 80 scored questions + 5 tryout", "240 minutes", "70% to pass", "Open book: 2026 NEC"],
  "lead": f"Free practice for the TDLR residential wireman exam given by PSI: <b>{mk} residential NEC questions</b> (receptacle and lighting outlets, AFCI, services, NM cable, tamper-resistant receptacles) and <b>{mc} dwelling calculations with step-by-step answers</b> (2026 dwelling load calculations, service conductor sizing, ranges, dryers, box fill). The practice pool and the timed mock exam also use our {jk + jc} journeyman questions. Written for the <b>2026 NEC</b>. In English, Spanish and Chinese.",
  "facts_h": "The exam at a glance",
  "facts": [("Who gives it", "PSI, for the Texas Department of Licensing and Regulation (TDLR)"),
            ("What the license covers", "Electrical work in one-family and multifamily dwellings not over four stories (TDLR)"),
            ("Format", "One exam: 85 questions (80 scored, 5 unscored tryout questions), 240 minutes"),
            ("Passing score", "70%"),
            ("Exam fee", "$60 (PSI bulletin, updated December 1, 2026)"),
            ("Exam rule", "Do not use code exceptions or optional calculation methods unless the question tells you to. Conductors are copper unless the question says otherwise"),
            ("Code book", "Open book: your own soft-bound 2026 NEC, with only the publisher's permanent tabs; notes and highlights made before exam day"),
            ("Calculator", "Silent, battery-powered, non-programmable, no letter keys"),
            ("Who can test", "TDLR: 4,000 hours of on-the-job training under a Texas master electrician or residential wireman, or an approved career and technology education program; $20 application by mail")],
  "facts_note": "From the TDLR license pages and the PSI candidate bulletin. Fees and rules can change: check PSI and TDLR before you schedule.",
  "outline_h": "What is on the exam (scored questions per topic)", "th": ["Topic", "Questions"],
  "outline_note": "PSI's outline lists only the 80 scored questions. Our mock exam draws questions in this same mix, then adds questions to reach 85.",
  "app_h": "Practice now", "app_note": J.TX["en"]["app_note"],
  "tips_h": "How to pass: tips that work",
  "tips": ["<b>Pace yourself.</b> 240 minutes for 85 questions is under 3 minutes each. In TDLR's 2025 numbers about 30% of residential wireman attempts passed.",
           "<b>Know the 2026 dwelling numbers.</b> Feeder and service lighting load is now <b>2 VA per sq ft</b> (120.41), but branch-circuit counts still use 3 VA per sq ft (120.13). The optional method (120.82) now takes the first <b>8,000 VA</b> at 100%. Load calculations moved from Article 220 to <b>Article 120</b>.",
           "<b>Learn the receptacle rules by room.</b> 6 ft along walls, 24 in. along countertops, within 3 ft of a bathroom sink, front and back outdoors, one per garage vehicle bay, hallways 10 ft or longer (210.52).",
           "<b>Use Table 310.12(A) only when it applies.</b> It is for single-phase dwelling services and feeders with no correction or adjustment factors (200 A = 2/0 copper or 4/0 aluminum).",
           "<b>Follow the PSI rule on exceptions.</b> If the question does not say \"exception\" or \"optional method\", use the main rule.",
           "<b>Read the question twice.</b> Circle \"minimum\", \"maximum\", \"not permitted\" and the voltage. Skip a long problem, flag it and come back."],
  "list_h": "All questions with answers", "list_p": "Want to read every residential question, answer and explanation on one page?", "list_a": "See all residential wireman questions →",
  "jlink": "Journeyman questions with answers →",
  "cta_t": "Licensed residential wireman, or close to it?", "cta_b": J.TX["en"]["cta_b"], "cta": J.TX["en"]["cta"],
  "guide": J.TX["en"]["guide"], "jguide": "Journeyman practice test →",
  "sources": "Sources", "disc": J.TX["en"]["disc"],
  "q_h1": "Texas Residential Wireman Practice Questions and Answers (2026 NEC)",
  "q_lead": f"All {mk + mc} residential practice questions with the correct answer and an explanation. Try them first in the <a href=\"/exam-prep/{SLUG}\">practice test and timed mock exam</a>. The journeyman questions are on <a href=\"/exam-prep/{JSLUG}-questions\">their own page</a>.",
  "q_part": J.TX["en"]["q_part"], "show": "Show answer", "answer": "Answer", "ref": "NEC 2026", "back": "← Practice test",
  "total": "Total",
 },
 "es": {
  "crumb": "Texas", "h1": "Examen de práctica para Residential Wireman en Texas (NEC 2026)", "h1s": "Examen de práctica: Residential Wireman de Texas", "sub": "Preguntas del NEC sobre alambrado de viviendas y cálculos residenciales gratis con respuestas, y un examen de prueba con tiempo como el examen real de PSI. En inglés, español y chino.", "chips": ["Un examen: 80 preguntas que cuentan + 5 de prueba", "240 minutos", "70% para aprobar", "Libro abierto: NEC 2026"],
  "lead": f"Práctica gratis para el examen de residential wireman de TDLR que da PSI: <b>{mk} preguntas residenciales del NEC</b> (salidas de tomacorrientes y alumbrado, AFCI, acometidas, cable NM, tomacorrientes resistentes a la manipulación) y <b>{mc} cálculos de vivienda con solución paso a paso</b> (cálculo de carga de vivienda 2026, conductores de acometida, estufas, secadoras, llenado de cajas). La práctica y el examen de prueba también usan nuestras {jk + jc} preguntas de journeyman. Hecho para el <b>NEC 2026</b>. En inglés, español y chino.",
  "facts_h": "El examen en breve",
  "facts": [("Quién lo da", "PSI, para el Departamento de Licencias y Regulación de Texas (TDLR)"),
            ("Qué cubre la licencia", "Trabajo eléctrico en viviendas unifamiliares y multifamiliares de no más de cuatro pisos (TDLR)"),
            ("Formato", "Un examen: 85 preguntas (80 cuentan, 5 son de prueba), 240 minutos"),
            ("Para aprobar", "70%"),
            ("Cuota del examen", "$60 (boletín de PSI, actualizado el 1 de diciembre de 2026)"),
            ("Regla del examen", "No use excepciones del código ni métodos de cálculo opcionales a menos que la pregunta lo diga. Los conductores son de cobre a menos que la pregunta diga otra cosa"),
            ("Libro del código", "Libro abierto: su propio NEC 2026 de pasta blanda, solo con las pestañas permanentes de la editorial; notas y subrayado hechos antes del examen"),
            ("Calculadora", "Silenciosa, de baterías, no programable, sin teclas de letras"),
            ("Quién puede presentarlo", "TDLR: 4,000 horas de capacitación en el trabajo bajo un master electrician o residential wireman de Texas, o un programa aprobado de educación técnica; solicitud de $20 por correo")],
  "facts_note": "Según las páginas de licencias de TDLR y el boletín de PSI. Las cuotas y reglas pueden cambiar: revise PSI y TDLR antes de programar.",
  "outline_h": "Qué viene en el examen (preguntas que cuentan por tema)", "th": ["Tema", "Preguntas"],
  "outline_note": "El programa de PSI solo cuenta las 80 preguntas calificadas. Nuestro examen de prueba usa esta misma mezcla y agrega preguntas hasta llegar a 85.",
  "app_h": "Practique ahora", "app_note": J.TX["es"]["app_note"],
  "tips_h": "Cómo aprobar: consejos que funcionan",
  "tips": ["<b>Controle su tiempo.</b> 240 minutos para 85 preguntas es menos de 3 minutos cada una. En los datos de TDLR de 2025 aprobó cerca del 30% de los intentos de residential wireman.",
           "<b>Sepa los números de vivienda del 2026.</b> La carga de alumbrado para alimentadores y acometidas ahora es <b>2 VA por pie²</b> (120.41), pero para contar circuitos ramales se sigue usando 3 VA por pie² (120.13). El método opcional (120.82) ahora toma los primeros <b>8,000 VA</b> al 100%. Los cálculos de carga pasaron del Artículo 220 al <b>Artículo 120</b>.",
           "<b>Aprenda las reglas de tomacorrientes por cuarto.</b> 6 pies a lo largo de las paredes, 24 pulgadas en encimeras, a menos de 3 pies del lavabo del baño, adelante y atrás afuera, uno por cada espacio de vehículo en el garaje, pasillos de 10 pies o más (210.52).",
           "<b>Use la Tabla 310.12(A) solo cuando aplica.</b> Es para acometidas y alimentadores monofásicos de vivienda sin factores de corrección ni de ajuste (200 A = 2/0 de cobre o 4/0 de aluminio).",
           "<b>Siga la regla de PSI sobre excepciones.</b> Si la pregunta no dice \"excepción\" o \"método opcional\", use la regla principal.",
           "<b>Lea la pregunta dos veces.</b> Marque \"mínimo\", \"máximo\", \"no se permite\" y el voltaje. Si un problema es largo, márquelo y regrese después."],
  "list_h": "Todas las preguntas con respuestas", "list_p": "¿Quiere leer todas las preguntas residenciales, respuestas y explicaciones en una página?", "list_a": "Ver todas las preguntas de residential wireman →",
  "jlink": "Preguntas de journeyman con respuestas →",
  "cta_t": "¿Tiene licencia de residential wireman o ya casi?", "cta_b": J.TX["es"]["cta_b"], "cta": J.TX["es"]["cta"],
  "guide": J.TX["es"]["guide"], "jguide": "Examen de práctica de journeyman →",
  "sources": "Fuentes", "disc": J.TX["es"]["disc"],
  "q_h1": "Preguntas y respuestas de práctica: Residential Wireman de Texas (NEC 2026)",
  "q_lead": f"Las {mk + mc} preguntas residenciales de práctica con la respuesta correcta y una explicación. Pruébelas primero en el <a href=\"/exam-prep/{SLUG}#es\">examen de práctica y de prueba con tiempo</a>. Las preguntas de journeyman están en <a href=\"/exam-prep/{JSLUG}-questions#es\">su propia página</a>.",
  "q_part": J.TX["es"]["q_part"], "show": "Ver respuesta", "answer": "Respuesta", "ref": "NEC 2026", "back": "← Examen de práctica",
  "total": "Total",
 },
 "zh": {
  "crumb": "德州", "h1": "德州住宅布线电工（Residential Wireman）考试练习题（2026 版 NEC）", "h1s": "德州住宅布线电工考试练习", "sub": "免费住宅布线 NEC 法规题和住宅计算题，附答案和解析，还有和 PSI 真考一样的限时模考。英文、西班牙文、中文。", "chips": ["一场考试：80 道计分题 + 5 道试测题", "240 分钟", "70 分及格", "开卷：2026 版 NEC"],
  "lead": f"TDLR 住宅布线电工考试（PSI 承办）的免费练习：<b>{mk} 道住宅 NEC 法规题</b>（插座和照明出线口、AFCI、进户线、NM 电缆、防插入插座），<b>{mc} 道住宅计算题，带分步解答</b>（2026 版住宅负荷计算、进户导线选型、电炉、干衣机、接线盒容量）。练习和限时模考还会用到我们的 {jk + jc} 道学徒电工题。按 <b>2026 版 NEC</b> 出题。有英文、西班牙文和中文。",
  "facts_h": "考试概况",
  "facts": [("谁来考", "PSI，受德州执照管理局（TDLR）委托"),
            ("执照范围", "不超过四层的独户和多户住宅里的电气工作（TDLR）"),
            ("考试形式", "一场考试：85 题（80 题计分，5 题是不计分的试测题），240 分钟"),
            ("及格线", "70 分"),
            ("考试费", "$60（PSI 考生公告，2026 年 12 月 1 日更新）"),
            ("考试规则", "除非题目要求，不用规范里的例外条款（exception），也不用可选算法（optional method）。题目没说明时，导线一律按铜线"),
            ("规范书", "开卷：自带软皮装订的 2026 版 NEC，只准用出版社原装的永久标签；笔记和划线要考前做好"),
            ("计算器", "无声、电池供电、不可编程、没有字母键"),
            ("报考条件", "TDLR：在德州电工师傅或住宅布线电工指导下工作满 4,000 小时，或完成经批准的职业技术教育课程；邮寄申请，申请费 $20")],
  "facts_note": "来源：TDLR 执照页面和 PSI 考生公告。费用和规定可能会变，预约前请到 PSI 和 TDLR 核对。",
  "outline_h": "考什么（各考点计分题数）", "th": ["考点", "题数"],
  "outline_note": "PSI 大纲只列 80 道计分题。我们的模拟考试按这个比例抽题，再补足到 85 题。",
  "app_h": "开始练习", "app_note": J.TX["zh"]["app_note"],
  "tips_h": "怎么考过：管用的方法",
  "tips": ["<b>控制时间。</b>240 分钟 85 题，每题不到 3 分钟。TDLR 2025 年的数据里，住宅布线电工约 30% 的人次通过。",
           "<b>记住 2026 版住宅的新数字。</b>馈线和进户的照明负荷现在按<b>每平方英尺 2 VA</b>（120.41），但算分支回路数量仍按每平方英尺 3 VA（120.13）。可选算法（120.82）现在是前 <b>8,000 VA</b> 按 100%。负荷计算从第 220 条搬到了<b>第 120 条</b>。",
           "<b>按房间记插座规定。</b>沿墙 6 英尺，台面 24 英寸，浴室洗手盆 3 英尺以内，室外前后各一个，车库每个车位一个，10 英尺以上的走廊（210.52）。",
           "<b>表 310.12(A) 只在适用时用。</b>它只用于单相住宅进户线和馈线，而且没有温度校正或数量折减（200 A = 2/0 铜线或 4/0 铝线）。",
           "<b>按 PSI 规则处理例外条款。</b>题目没写“例外”或“可选算法”，就用主条文。",
           "<b>题目读两遍。</b>圈出“最小”“最大”“不允许”和电压。长题先跳过、做标记，最后回来做。"],
  "list_h": "全部题目和答案", "list_p": "想在一页里看全部住宅布线电工题目、答案和解析？", "list_a": "看全部住宅布线电工题 →",
  "jlink": "学徒电工题目和答案 →",
  "cta_t": "已有住宅布线电工执照，或快考到了？", "cta_b": J.TX["zh"]["cta_b"], "cta": J.TX["zh"]["cta"],
  "guide": J.TX["zh"]["guide"], "jguide": "学徒电工练习和模考 →",
  "sources": "资料来源", "disc": J.TX["zh"]["disc"],
  "q_h1": "德州住宅布线电工练习题和答案（2026 版 NEC）",
  "q_lead": f"全部 {mk + mc} 道住宅布线电工练习题，附正确答案和解析。建议先在<a href=\"/exam-prep/{SLUG}#zh\">练习和模拟考试</a>里做一遍。学徒电工题在<a href=\"/exam-prep/{JSLUG}-questions#zh\">另一页</a>。",
  "q_part": J.TX["zh"]["q_part"], "show": "看答案", "answer": "答案", "ref": "NEC 2026", "back": "← 练习和模考",
  "total": "合计",
 },
}
TITLES = {"en": "Texas Residential Wireman Practice Test, 2026 NEC (Free)", "es": "Examen de práctica Residential Wireman Texas, NEC 2026 (gratis)", "zh": "德州住宅布线电工考试练习题和模考（2026 版 NEC，免费）"}
QTITLES = {"en": "Texas Residential Wireman Practice Questions (2026 NEC)", "es": "Preguntas y respuestas: Residential Wireman Texas (NEC 2026)", "zh": "德州住宅布线电工练习题和答案（2026 版 NEC）"}
DESC = "Free Texas residential wireman practice test for the 2026 NEC: house-wiring code questions, dwelling load calculations and a timed mock exam. EN, ES, ZH."
QDESC = "Texas residential wireman practice questions with answers for the 2026 NEC: outlets, AFCI, services, NM cable, load calcs, box fill. EN, ES, ZH."
SOURCES = [("TDLR: Electrician examination information", "https://www.tdlr.texas.gov/electricians/elecexam.htm"),
           ("PSI: Texas electrician candidate information bulletin", "https://test-takers.psiexams.com/api/content/bulletin/1682"),
           ("TDLR: Electrician exam statistics, fiscal year 2025", "https://www.tdlr.texas.gov/electricians/elecExamStats2025.htm"),
           ("TDLR: Apply for a residential wireman license", "https://www.tdlr.texas.gov/electricians/apply/individuals/wireman.htm"),
           ("TDLR rule adoption: 2026 NEC as the Texas electrical code (16 TAC §73.100), effective Sept. 1, 2026", "https://www.tdlr.texas.gov/news/rulemaking/2026/09/01/commission-adopts-rules-12/")]

def hub():
    J.make_hub(TX, B.OUTLINE, SLUG, URL, TITLES, DESC, SOURCES, "tx-rw-bank.js", ("80 (+5)", ""), "exam-prep-residential", "Texas Residential Wireman exam",
               '<a href="/exam-prep/texas-journeyman-electrician-questions{hl}">{jlink}</a>')

def qpage():
    arts = []
    for l in LANGS:
        t = TX[l]; secs = []
        for p in ("k", "c"):
            items = []
            for a in range(1, 11):
                xs = [x for x in B.Q if x["p"] == p and x["t"] == a]
                if not xs: continue
                items.append(f"<h3>{esc(AREAS[l][str(a)])}</h3>")
                for x in xs:
                    rot = (int(x["id"][2:]) * 7) % 4
                    order = [(i + rot) % 4 for i in range(4)]; pos = order.index(0)
                    if l == "en": main, subt = x, None
                    elif l == "es": main, subt = TR["es"]["q"][x["id"]], x
                    else: main, subt = x, TR["zh"]["q"][x["id"]]
                    def two(f, i=None):
                        m = main[f] if i is None else main[f][i]
                        s = "" if subt is None else (subt[f] if i is None else subt[f][i])
                        return esc(m) + (f'<span class="sub">{esc(s)}</span>' if s else "")
                    opts = "".join(f"<li>{two('o', i)}</li>" for i in order)
                    items.append(f'<div class="qa" id="{x["id"]}"><p><b>{x["id"]}.</b> {two("q")}</p><ol type="A">{opts}</ol>'
                                 f'<details><summary>{t["show"]}</summary><p><b>{t["answer"]}: {"ABCD"[pos]}</b>. {two("e")}</p><p class="note">{t["ref"]}: {esc(x["r"])}</p></details></div>')
            secs.append(f'<h2>{t["q_part"][p]}</h2>' + "".join(items))
        hl = "" if l == "en" else "#" + l
        arts.append(f'''<article lang="{HTML_LANG[l]}" data-lang="{l}"{"" if l=="en" else " hidden"}>
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/#{l}">{G.T[l]["home"].replace("← ","")}</a><span>/</span><a href="/exam-prep{hl}">{t["crumb"]}</a><span>/</span><a href="/exam-prep/{SLUG}{hl}">{J.exname(SLUG, l)}</a></nav>
  <h1>{t["q_h1"]}</h1>
  <p class="date">{G.T[l]["checked"]} {CHECKED[l]}</p>
  <p>{t["q_lead"]}</p>
  {"".join(secs)}
  <p><a href="/exam-prep/{SLUG}{hl}"><b>{t["back"]}</b></a></p>
  <div class="cta"><div><b>{t["cta_t"]}</b><p>{t["cta_b"]}</p></div><a href="/join?src=exam-prep-residential#{l}">{t["cta"]}</a></div>
  <p class="disc">{t["disc"]}</p>
</article>''')
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": QTITLES["en"], "description": QDESC, "url": QURL, "inLanguage": ["en", "es", "zh"], "dateModified": "2026-12-14"},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Texas Residential Wireman practice test", "item": URL},
            {"@type": "ListItem", "position": 3, "name": "Questions and answers", "item": QURL}]}]
    __import__("langsplit").emit(f"exam-prep/{SLUG}-questions.html", J.page(QTITLES["en"], QDESC, QURL, "\n".join(arts), ld, QTITLES))

if __name__ == "__main__":
    open("assets/tx-rw-bank.js", "w").write(bank_js())
    hub(); qpage()
    print("exam-prep/" + SLUG, "exam-prep/" + SLUG + "-questions", "assets/tx-rw-bank.js")
