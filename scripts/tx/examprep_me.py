#!/usr/bin/env python3
"""Build the free Texas Master Electrician practice pages (EN/ES/ZH on one URL).
  /exam-prep/texas-master-electrician            practice + timed mock exams (Master items + verified journeyman items)
  /exam-prep/texas-master-electrician-questions  every Master item with answer and explanation (journeyman items live on their own page)
Inputs: tools/exam_tx_me.py, tools/exam_tx_me_es.json, tools/exam_tx_me_zh.json; reuses examprep.py (journeyman) for data, CSS and layout.
Run from the repo root: python3 tools/examprep_me.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import guides as G
import examprep as J          # journeyman build: translations (J.TR), helpers, CSS
import exam_tx_je as BJ
import exam_tx_me as B

SITE = G.SITE; LANGS = G.LANGS; HTML_LANG = G.HTML_LANG
SLUG = "texas-master-electrician"; JSLUG = J.SLUG
URL = f"{SITE}/exam-prep/{SLUG}"; QURL = f"{SITE}/exam-prep/{SLUG}-questions"
CHECKED = J.CHECKED
esc, tbl = J.esc, J.tbl

HERE = os.path.dirname(__file__)
TR = {"es": json.load(open(os.path.join(HERE, "exam_tx_me_es.json"))), "zh": json.load(open(os.path.join(HERE, "exam_tx_me_zh.json")))}
try:
    from exam_tx_me_patch import PATCH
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
    data = {"key": "aft-me-", "areas": AREAS, "outline": B.OUTLINE, "mock": B.MOCK, "q": q}
    return ("/* Texas Master Electrician practice questions (Master items + journeyman items). Original questions by ConstructionExam.org; not actual or recalled PSI exam items. */\n"
            "window.XPDATA=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")

mk = sum(1 for x in B.Q if x["p"] == "k"); mc = sum(1 for x in B.Q if x["p"] == "c")
jk = sum(1 for x in BJ.Q if x["p"] == "k" and x["v"] == "v"); jc = sum(1 for x in BJ.Q if x["p"] == "c" and x["v"] == "v")

TX = {
 "en": {
  "crumb": "Texas", "h1": "Texas Master Electrician Practice Test (2026 NEC)", "h1s": "Texas Master Electrician Practice Test", "sub": "Master-level NEC and calculation questions with step-by-step answers, plus timed mock exams like the real PSI test. English, Spanish and Chinese.", "chips": ["NEC knowledge: 75 questions · 150 min", "Calculations: 33 questions · 170 min", "70% to pass each part", "Open book: 2026 NEC"],
  "lead": f"Free practice for the TDLR master electrician exam given by PSI: <b>{mk} master-level NEC questions</b> and <b>{mc} master-level calculations with step-by-step answers</b> (commercial load calculations, transformers, feeder taps, motor feeders, generators, fire pumps, RV parks, marinas and EV charging). The practice pool and the timed mock exams also use our {jk + jc} journeyman questions, so you get the full PSI topic mix. Written for the <b>2026 NEC</b>. In English, Spanish and Chinese.",
  "facts_h": "The exam at a glance",
  "facts": [("Who gives it", "PSI, for the Texas Department of Licensing and Regulation (TDLR)"),
            ("Parts", "Two parts, each scored on its own: NEC knowledge and calculations"),
            ("NEC knowledge", "75 questions (5 are unscored tryout questions), 150 minutes"),
            ("Calculations", "33 questions (3 unscored), 170 minutes"),
            ("Passing score", "70% on each part"),
            ("Exam fee", "$80 for both parts; $80 to retake (PSI bulletin, updated December 1, 2026)"),
            ("Exam rule", "Do not use code exceptions or optional calculation methods unless the question tells you to. Conductors are copper unless the question says otherwise"),
            ("Code book", "Open book: your own soft-bound 2026 NEC, with only the publisher's permanent tabs; notes and highlights made before exam day"),
            ("Calculator", "Silent, battery-powered, non-programmable, no letter keys"),
            ("Who can test", "TDLR: a Texas journeyman electrician license held for at least 2 years (journeyman industrial does not count) and at least 12,000 hours of on-the-job training under a Texas master electrician")],
  "facts_note": "From the TDLR license pages and the PSI candidate bulletin. Fees and rules can change: check PSI and TDLR before you schedule.",
  "outline_h": "What is on the exam (scored questions per topic)", "th": ["Topic", "NEC knowledge", "Calculations"],
  "outline_note": "PSI's outline lists only the scored questions (70 + 30). Our mock exams draw questions in this same mix, then add questions to reach 75 and 33.",
  "app_h": "Practice now", "app_note": "Practice shows the answer and explanation right away. The mock exam is timed and shows your score by topic at the end. Your wrong answers are saved in this browser only.",
  "tips_h": "How to pass: tips that work",
  "tips": ["<b>Calculations is the hardest part.</b> In TDLR's 2025 numbers, only about 19% of master calculation attempts passed (22% for NEC knowledge). You have about 5 minutes per calculation (170 minutes ÷ 33).",
           "<b>Follow the PSI rule on exceptions.</b> If the question does not say \"optional method\" or \"exception\", use the main rule. Example: a compressor at 175% that lands between sizes goes DOWN to the next standard size, not up.",
           "<b>Know where the 2026 tables moved.</b> All load calculations are now in <b>Article 120</b>: commercial unit loads Table 120.42(A) (office 1.3 VA/sq ft), restaurants Table 120.88, marinas Table 120.120 (was 555.6), RV parks 120.130 (was 551.73), mobile home parks 120.141 (was 550.31). Transformer protection is now <b>Table 450.5(B)</b> (was 450.3(B)). Fire pump rules moved too: OCPD 695.5, wiring 695.7, voltage drop 695.8.",
           "<b>Round the right way.</b> Branch circuits and transformers may round up (240.4(B), Table 450.5(B) Note 1). Motor feeders (430.62) never round up. Feeder taps (240.21(B)) cannot use \"next size up\".",
           "<b>Use the index and tabs.</b> Look up the key word in the NEC index first. Practice with your own 2026 code book open, the same way you will test.",
           "<b>Read the question twice.</b> Circle \"minimum\", \"maximum\", \"not permitted\" and the voltage and phase. Skip a long problem, flag it and come back."],
  "list_h": "All questions with answers", "list_p": "Want to read every master question, answer and explanation on one page?", "list_a": "See all master questions →",
  "jlink": "Journeyman questions with answers →",
  "cta_t": "Master electrician, or close to it?", "cta_b": "Sign up free. We call you when a job fits your trade and license. We never charge workers.", "cta": "Sign up free",
  "guide": "Texas electrician license guide →", "jguide": "Journeyman practice test →",
  "sources": "Sources",
  "disc": J.TX["en"]["disc"],
  "q_h1": "Texas Master Electrician Practice Questions and Answers (2026 NEC)",
  "q_lead": f"All {mk + mc} master-level practice questions with the correct answer and an explanation. Try them first in the <a href=\"/exam-prep/{SLUG}\">practice test and timed mock exam</a>. The journeyman questions are on <a href=\"/exam-prep/{JSLUG}-questions\">their own page</a>.",
  "q_part": J.TX["en"]["q_part"], "show": "Show answer", "answer": "Answer", "ref": "NEC 2026", "back": "← Practice test",
  "total": "Total",
 },
 "es": {
  "crumb": "Texas", "h1": "Examen de práctica para Master Electrician en Texas (NEC 2026)", "h1s": "Examen de práctica: Master Electrician de Texas", "sub": "Preguntas del NEC y cálculos de nivel master con solución paso a paso, y exámenes de prueba con tiempo como el examen real de PSI. En inglés, español y chino.", "chips": ["Conocimiento del NEC: 75 preguntas · 150 min", "Cálculos: 33 preguntas · 170 min", "70% para aprobar cada parte", "Libro abierto: NEC 2026"],
  "lead": f"Práctica gratis para el examen de master electrician de TDLR que da PSI: <b>{mk} preguntas del NEC de nivel master</b> y <b>{mc} cálculos de nivel master con solución paso a paso</b> (cargas comerciales, transformadores, derivaciones de alimentadores, alimentadores de motores, generadores, bombas contra incendio, parques de RV, marinas y carga de vehículos eléctricos). La práctica y los exámenes de prueba con tiempo también usan nuestras {jk + jc} preguntas de journeyman, para cubrir todos los temas de PSI. Hecho para el <b>NEC 2026</b>. En inglés, español y chino.",
  "facts_h": "El examen en breve",
  "facts": [("Quién lo da", "PSI, para el Departamento de Licencias y Regulación de Texas (TDLR)"),
            ("Partes", "Dos partes, cada una se califica por separado: conocimiento del NEC y cálculos"),
            ("Conocimiento del NEC", "75 preguntas (5 son de prueba y no cuentan), 150 minutos"),
            ("Cálculos", "33 preguntas (3 no cuentan), 170 minutos"),
            ("Para aprobar", "70% en cada parte"),
            ("Cuota del examen", "$80 por las dos partes; $80 para repetir (boletín de PSI, actualizado el 1 de diciembre de 2026)"),
            ("Regla del examen", "No use excepciones del código ni métodos de cálculo opcionales a menos que la pregunta lo diga. Los conductores son de cobre a menos que la pregunta diga otra cosa"),
            ("Libro del código", "Libro abierto: su propio NEC 2026 de pasta blanda, solo con las pestañas permanentes de la editorial; notas y subrayado hechos antes del examen"),
            ("Calculadora", "Silenciosa, de baterías, no programable, sin teclas de letras"),
            ("Quién puede presentarlo", "TDLR: licencia de journeyman electrician de Texas por al menos 2 años (journeyman industrial no cuenta) y al menos 12,000 horas de capacitación en el trabajo bajo un master electrician de Texas")],
  "facts_note": "Según las páginas de licencias de TDLR y el boletín de PSI. Las cuotas y reglas pueden cambiar: revise PSI y TDLR antes de programar.",
  "outline_h": "Qué viene en el examen (preguntas que cuentan por tema)", "th": ["Tema", "Conocimiento del NEC", "Cálculos"],
  "outline_note": "El programa de PSI solo cuenta las preguntas calificadas (70 + 30). Nuestros exámenes de prueba usan esta misma mezcla y agregan preguntas hasta llegar a 75 y 33.",
  "app_h": "Practique ahora", "app_note": J.TX["es"]["app_note"],
  "tips_h": "Cómo aprobar: consejos que funcionan",
  "tips": ["<b>Cálculos es la parte más difícil.</b> En los datos de TDLR de 2025, solo cerca del 19% de los intentos de cálculos de master aprobó (22% en conocimiento del NEC). Tiene unos 5 minutos por cálculo (170 minutos ÷ 33).",
           "<b>Siga la regla de PSI sobre excepciones.</b> Si la pregunta no dice \"método opcional\" o \"excepción\", use la regla principal. Ejemplo: un compresor al 175% que cae entre dos tamaños baja al tamaño estándar menor, no sube.",
           "<b>Sepa a dónde se movieron las tablas en 2026.</b> Todos los cálculos de carga están ahora en el <b>Artículo 120</b>: cargas unitarias comerciales Tabla 120.42(A) (oficinas 1.3 VA/pie²), restaurantes Tabla 120.88, marinas Tabla 120.120 (antes 555.6), parques de RV 120.130 (antes 551.73), parques de casas móviles 120.141 (antes 550.31). La protección de transformadores ahora es la <b>Tabla 450.5(B)</b> (antes 450.3(B)). Las bombas contra incendio también cambiaron: protección 695.5, alambrado 695.7, caída de voltaje 695.8.",
           "<b>Redondee en la dirección correcta.</b> Los circuitos ramales y los transformadores pueden subir al siguiente tamaño (240.4(B), Tabla 450.5(B) Nota 1). Los alimentadores de motores (430.62) nunca suben. Las derivaciones de alimentadores (240.21(B)) no pueden usar \"el siguiente tamaño\".",
           "<b>Use el índice y las pestañas.</b> Busque la palabra clave en el índice del NEC primero. Practique con su propio libro 2026 abierto, igual que en el examen.",
           "<b>Lea la pregunta dos veces.</b> Marque \"mínimo\", \"máximo\", \"no se permite\", el voltaje y las fases. Si un problema es largo, márquelo y regrese después."],
  "list_h": "Todas las preguntas con respuestas", "list_p": "¿Quiere leer todas las preguntas de master, respuestas y explicaciones en una página?", "list_a": "Ver todas las preguntas de master →",
  "jlink": "Preguntas de journeyman con respuestas →",
  "cta_t": "¿Es master electrician o ya casi?", "cta_b": J.TX["es"]["cta_b"], "cta": J.TX["es"]["cta"],
  "guide": J.TX["es"]["guide"], "jguide": "Examen de práctica de journeyman →",
  "sources": "Fuentes", "disc": J.TX["es"]["disc"],
  "q_h1": "Preguntas y respuestas de práctica: Master Electrician de Texas (NEC 2026)",
  "q_lead": f"Las {mk + mc} preguntas de práctica de nivel master con la respuesta correcta y una explicación. Pruébelas primero en el <a href=\"/exam-prep/{SLUG}#es\">examen de práctica y de prueba con tiempo</a>. Las preguntas de journeyman están en <a href=\"/exam-prep/{JSLUG}-questions#es\">su propia página</a>.",
  "q_part": J.TX["es"]["q_part"], "show": "Ver respuesta", "answer": "Respuesta", "ref": "NEC 2026", "back": "← Examen de práctica",
  "total": "Total",
 },
 "zh": {
  "crumb": "德州", "h1": "德州电工师傅（Master Electrician）考试练习题（2026 版 NEC）", "h1s": "德州电工师傅考试练习", "sub": "师傅级 NEC 法规题和计算题，附分步解答，还有和 PSI 真考一样的限时模考。英文、西班牙文、中文。", "chips": ["法规：75 题 · 150 分钟", "计算：33 题 · 170 分钟", "每部分 70 分及格", "开卷：2026 版 NEC"],
  "lead": f"TDLR 电工师傅考试（PSI 承办）的免费练习：<b>{mk} 道师傅级 NEC 法规题</b>，<b>{mc} 道师傅级计算题，带分步解答</b>（商业负荷计算、变压器、馈线抽头、电动机馈线、发电机、消防泵、房车营地、码头和电动车充电）。练习和限时模考还会用到我们的 {jk + jc} 道学徒电工题，覆盖 PSI 全部考点。按 <b>2026 版 NEC</b> 出题。有英文、西班牙文和中文。",
  "facts_h": "考试概况",
  "facts": [("谁来考", "PSI，受德州执照管理局（TDLR）委托"),
            ("分几部分", "两部分，各自计分：NEC 法规知识、计算"),
            ("NEC 法规知识", "75 题（其中 5 题是不计分的试测题），150 分钟"),
            ("计算", "33 题（3 题不计分），170 分钟"),
            ("及格线", "每部分 70 分"),
            ("考试费", "两部分共 $80；补考 $80（PSI 考生公告，2026 年 12 月 1 日更新）"),
            ("考试规则", "除非题目要求，不用规范里的例外条款（exception），也不用可选算法（optional method）。题目没说明时，导线一律按铜线"),
            ("规范书", "开卷：自带软皮装订的 2026 版 NEC，只准用出版社原装的永久标签；笔记和划线要考前做好"),
            ("计算器", "无声、电池供电、不可编程、没有字母键"),
            ("报考条件", "TDLR：持有德州学徒电工（journeyman）执照满 2 年（journeyman industrial 不算），并有至少 12,000 小时在德州电工师傅指导下的工作经验")],
  "facts_note": "来源：TDLR 执照页面和 PSI 考生公告。费用和规定可能会变，预约前请到 PSI 和 TDLR 核对。",
  "outline_h": "考什么（各考点计分题数）", "th": ["考点", "NEC 法规", "计算"],
  "outline_note": "PSI 大纲只列计分题（70 + 30）。我们的模拟考试按这个比例抽题，再补足到 75 题和 33 题。",
  "app_h": "开始练习", "app_note": J.TX["zh"]["app_note"],
  "tips_h": "怎么考过：管用的方法",
  "tips": ["<b>计算部分最难。</b>TDLR 2025 年的数据里，电工师傅计算部分只有约 19% 的人次通过（法规部分 22%）。每道计算题大约只有 5 分钟（170 分钟 ÷ 33 题）。",
           "<b>按 PSI 规则处理例外条款。</b>题目没写“可选算法”或“例外”，就用主条文。例如：压缩机按 175% 算出来落在两个规格之间，要往下取标准规格，不能往上。",
           "<b>记住 2026 版表格搬到了哪里。</b>所有负荷计算现在都在<b>第 120 条</b>：商业单位负荷表 120.42(A)（办公楼每平方英尺 1.3 VA），餐厅表 120.88，码头表 120.120（原 555.6），房车营地 120.130（原 551.73），活动房屋园区 120.141（原 550.31）。变压器过流保护现在是<b>表 450.5(B)</b>（原 450.3(B)）。消防泵也改号了：过流保护 695.5，布线 695.7，压降 695.8。",
           "<b>取整方向要对。</b>分支回路和变压器可以往上取下一个规格（240.4(B)、表 450.5(B) 注 1）。电动机馈线（430.62）永远不能往上取。馈线抽头（240.21(B)）不能用“往上取一档”。",
           "<b>会查索引、贴好标签。</b>先在 NEC 索引里查关键词。练习时就打开自己的 2026 版规范书，和考试时一样。",
           "<b>题目读两遍。</b>圈出“最小”“最大”“不允许”和电压、相数。长题先跳过、做标记，最后回来做。"],
  "list_h": "全部题目和答案", "list_p": "想在一页里看全部电工师傅题目、答案和解析？", "list_a": "看全部师傅题 →",
  "jlink": "学徒电工题目和答案 →",
  "cta_t": "已经是电工师傅，或快考到了？", "cta_b": J.TX["zh"]["cta_b"], "cta": J.TX["zh"]["cta"],
  "guide": J.TX["zh"]["guide"], "jguide": "学徒电工练习和模考 →",
  "sources": "资料来源", "disc": J.TX["zh"]["disc"],
  "q_h1": "德州电工师傅练习题和答案（2026 版 NEC）",
  "q_lead": f"全部 {mk + mc} 道电工师傅练习题，附正确答案和解析。建议先在<a href=\"/exam-prep/{SLUG}#zh\">练习和模拟考试</a>里做一遍。学徒电工题在<a href=\"/exam-prep/{JSLUG}-questions#zh\">另一页</a>。",
  "q_part": J.TX["zh"]["q_part"], "show": "看答案", "answer": "答案", "ref": "NEC 2026", "back": "← 练习和模考",
  "total": "合计",
 },
}
TITLES = {"en": "Texas Master Electrician Practice Test, 2026 NEC (Free)", "es": "Examen de práctica Master Electrician Texas, NEC 2026 (gratis)", "zh": "德州电工师傅考试练习题和模考（2026 版 NEC，免费）"}
QTITLES = {"en": "Texas Master Electrician Practice Questions (2026 NEC)", "es": "Preguntas y respuestas: Master Electrician Texas (NEC 2026)", "zh": "德州电工师傅练习题和答案（2026 版 NEC）"}
DESC = "Free Texas master electrician practice test for the 2026 NEC: commercial loads, transformers, taps, motors and more, with timed mock exams. EN, ES, ZH."
QDESC = "Texas master electrician practice questions with answers for the 2026 NEC: commercial loads, transformers, taps, motors, fire pumps, EV. EN, ES, ZH."
SOURCES = [("TDLR: Electrician examination information", "https://www.tdlr.texas.gov/electricians/elecexam.htm"),
           ("PSI: Texas electrician candidate information bulletin", "https://test-takers.psiexams.com/api/content/bulletin/1682"),
           ("TDLR: Electrician exam statistics, fiscal year 2025", "https://www.tdlr.texas.gov/electricians/elecExamStats2025.htm"),
           ("TDLR: Apply for a master electrician license", "https://www.tdlr.texas.gov/electricians/apply/individuals/master-electrician.htm"),
           ("TDLR rule adoption: 2026 NEC as the Texas electrical code (16 TAC §73.100), effective Sept. 1, 2026", "https://www.tdlr.texas.gov/news/rulemaking/2026/09/01/commission-adopts-rules-12/")]

def hub():
    J.make_hub(TX, B.OUTLINE, SLUG, URL, TITLES, DESC, SOURCES, "tx-me-bank.js", ("70 (+5)", "30 (+3)"), "exam-prep-master", "Texas Master Electrician exam",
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
  <div class="cta"><div><b>{t["cta_t"]}</b><p>{t["cta_b"]}</p></div><a href="/join?src=exam-prep-master#{l}">{t["cta"]}</a></div>
  <p class="disc">{t["disc"]}</p>
</article>''')
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": QTITLES["en"], "description": QDESC, "url": QURL, "inLanguage": ["en", "es", "zh"], "dateModified": "2026-12-14"},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Texas Master Electrician practice test", "item": URL},
            {"@type": "ListItem", "position": 3, "name": "Questions and answers", "item": QURL}]}]
    __import__("langsplit").emit(f"exam-prep/{SLUG}-questions.html", J.page(QTITLES["en"], QDESC, QURL, "\n".join(arts), ld, QTITLES))

if __name__ == "__main__":
    open("assets/tx-me-bank.js", "w").write(bank_js())
    hub(); qpage()
    print("exam-prep/" + SLUG, "exam-prep/" + SLUG + "-questions", "assets/tx-me-bank.js")
