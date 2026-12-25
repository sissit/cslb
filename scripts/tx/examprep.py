#!/usr/bin/env python3
"""Build the free Texas Journeyman Electrician practice pages (EN/ES/ZH on one URL, like the guides).
  /exam-prep/texas-journeyman-electrician            practice + timed mock exams (app)
  /exam-prep/texas-journeyman-electrician-questions  every question with answer and explanation (static, for reading and search)
Inputs: tools/exam_tx_je.py (English master), tools/exam_tx_je_es.json, tools/exam_tx_je_zh.json (translations).
Run from the repo root: python3 tools/examprep.py"""
import json, os, sys, html as H
sys.path.insert(0, os.path.dirname(__file__))
import guides as G
import exam_tx_je as B

SITE = G.SITE; LANGS = G.LANGS; HTML_LANG = G.HTML_LANG
SLUG = "texas-journeyman-electrician"
URL = f"{SITE}/exam-prep/{SLUG}"
QURL = f"{SITE}/exam-prep/{SLUG}-questions"
CHECKED = {"en": "December 14, 2026", "es": "14 de diciembre de 2026", "zh": "2026 年 12 月 14 日"}
MODIFIED = "2026-12-14"   # an exam config can override both (see examprep_gen.build)

ES = json.load(open(os.path.join(os.path.dirname(__file__), "exam_tx_je_es.json")))
ZH = json.load(open(os.path.join(os.path.dirname(__file__), "exam_tx_je_zh.json")))
TR = {"es": ES, "zh": ZH}
from exam_tx_je_patch import PATCH
from exam_tx_je_rev2 import REV2
for _p in (PATCH, REV2):
    for _l, _items in _p.items():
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
AREAS = {"en": {str(k): v for k, v in B.AREAS.items()}, "es": ES["areas"], "zh": ZH["areas"]}

def bank_js():
    q = []
    for x in B.Q:
        o = {"id": x["id"], "p": x["p"], "t": x["t"], "r": x["r"], "v": x["v"], "en": {"q": x["q"], "o": x["o"], "e": x["e"]}}
        for l in ("es", "zh"):
            y = TR[l]["q"][x["id"]]
            o[l] = {"q": y["q"], "o": y["o"], "e": y["e"]}
        q.append(o)
    data = {"areas": AREAS, "outline": B.OUTLINE, "mock": B.MOCK, "q": q}
    return ("/* Texas Journeyman Electrician practice questions. Original questions by ConstructionExam.org; not actual or recalled PSI exam items. */\n"
            "window.TXJE=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")

nk = sum(1 for x in B.Q if x["p"] == "k"); nc = sum(1 for x in B.Q if x["p"] == "c")

TX = {
 "en": {
  "crumb": "Texas", "h1": "Texas Journeyman Electrician Practice Test (2026 NEC)", "h1s": "Texas Journeyman Electrician Practice Test", "sub": "Free NEC and calculation questions with answers, plus timed mock exams like the real PSI test. English, Spanish and Chinese.", "chips": ["NEC knowledge: 59 questions · 130 min", "Calculations: 26 questions · 110 min", "70% to pass each part", "Open book: 2026 NEC"],
  "lead": f"Free practice for the TDLR journeyman electrician exam given by PSI: <b>{nk} NEC knowledge questions</b> and <b>{nc} calculation questions with step-by-step answers</b>, plus timed mock exams set up like the two real parts. Written for the <b>2026 NEC</b>, which Texas exams use from September 1, 2026. In English, Spanish and Chinese.",
  "facts_h": "The exam at a glance",
  "facts": [("Who gives it", "PSI, for the Texas Department of Licensing and Regulation (TDLR)"),
            ("Parts", "Two parts, each scored on its own: NEC knowledge and calculations (since March 11, 2025)"),
            ("NEC knowledge", "59 questions (3 are unscored tryout questions), 130 minutes"),
            ("Calculations", "26 questions (2 unscored), 110 minutes"),
            ("Passing score", "70% on each part"),
            ("Exam fee", "$80 for both parts; $80 to retake (PSI bulletin, updated December 1, 2026)"),
            ("Exam rule", "Do not use code exceptions or optional calculation methods unless the question tells you to. Conductors are copper unless the question says otherwise"),
            ("Code book", "Open book: your own soft-bound 2026 NEC. No loose-leaf, spiral or ring binding, no NEC Handbook. Only the publisher's permanent index tabs; highlight and write notes before exam day, not during the test"),
            ("Calculator", "Silent, battery-powered, non-programmable, no letter keys"),
            ("Language", "English or Spanish at no extra cost (choose when you schedule). Other languages, including Chinese, cost extra through PSI"),
            ("Who can test", "TDLR lists at least 7,000 hours of on-the-job training under a Texas master electrician to take the exam")],
  "facts_note": "From the TDLR exam page and the PSI candidate bulletin. Fees and rules can change: check PSI and TDLR before you schedule.",
  "outline_h": "What is on the exam (scored questions per topic)", "th": ["Topic", "NEC knowledge", "Calculations"],
  "outline_note": "PSI's outline lists only the scored questions (56 + 24). Our mock exams draw questions in this same mix, then add questions to reach 59 and 26.",
  "app_h": "Practice now", "app_note": "Practice shows the answer and explanation right away. The mock exam is timed and shows your score by topic at the end. Your wrong answers are saved in this browser only.",
  "tips_h": "How to pass: tips that work",
  "tips": ["<b>Calculations is the hardest part.</b> In TDLR's 2025 numbers, only about 1 in 5 calculation attempts passed. Practice every calculation type here until you can do it in under 4 minutes (110 minutes ÷ 26 questions).",
           "<b>Know the 2026 changes.</b> Load calculations moved from Article 220 to <b>Article 120</b>. A dwelling's general lighting for the service and feeder is now <b>2 VA per sq ft</b> (120.41), but you still use 3 VA per sq ft to count branch circuits (120.13). The optional method now takes the first <b>8 kVA</b> at 100% (120.82).",
           "<b>Many section numbers moved in 2026.</b> Older study guides use the old numbers. Feeder sizing is now 215.4 (was 215.2), bored holes 300.6 (was 300.4), burial depth Table 300.7(A) (was 300.5), free conductor length 300.16 (was 300.14), temporary-power GFCI 590.7 (was 590.6). The dryer demand table changed too: five dryers are now 80%, not 85% (Table 120.54).",
           "<b>Use the index.</b> Look up the key word in the NEC index first, then go to the article. Practice every question with your own 2026 code book open, the same way you will test.",
           "<b>Tab and highlight before exam day.</b> Only the publisher's permanent tabs are allowed. Homemade or sticky tabs are not.",
           "<b>Read the question twice.</b> Circle words like \"minimum\", \"maximum\" and \"not permitted\". Skip a long problem, flag it and come back."],
  "list_h": "All questions with answers", "list_p": "Want to read every question, answer and explanation on one page?", "list_a": "See all questions →",
  "cta_t": "Licensed, or close to it?", "cta_b": "Sign up free. We call you when a job fits your trade and license. We never charge workers.", "cta": "Sign up free",
  "guide": "Texas electrician license guide →", "mlink": "Master electrician practice test →",
  "sources": "Sources",
  "disc": "ConstructionExam.org is an independent study site. This practice test is not affiliated with or endorsed by TDLR, PSI or NFPA. All questions are original practice questions written from public information, not actual or recalled exam questions. Answers cite NEC section numbers only; check every requirement in your own 2026 NEC. National Electrical Code® and NEC® are registered trademarks of the National Fire Protection Association.",
  "q_h1": "Texas Journeyman Electrician Practice Questions and Answers (2026 NEC)",
  "q_lead": f"All {nk + nc} practice questions with the correct answer and an explanation. Try them first in the <a href=\"/exam-prep/{SLUG}\">practice test and timed mock exam</a>.",
  "q_part": {"k": "Part 1: NEC knowledge", "c": "Part 2: Calculations"}, "show": "Show answer", "answer": "Answer", "ref": "NEC 2026",
  "back": "← Practice test",
  "title": "Texas Journeyman Electrician Practice Test, 2026 NEC (Free)", "qtitle": "Texas Journeyman Electrician Practice Questions (2026 NEC)",
 },
 "es": {
  "crumb": "Texas", "h1": "Examen de práctica para Journeyman Electrician en Texas (NEC 2026)", "h1s": "Examen de práctica: Journeyman Electrician de Texas", "sub": "Preguntas del NEC y de cálculo gratis con respuestas, y exámenes de prueba con tiempo como el examen real de PSI. En inglés, español y chino.", "chips": ["Conocimiento del NEC: 59 preguntas · 130 min", "Cálculos: 26 preguntas · 110 min", "70% para aprobar cada parte", "Libro abierto: NEC 2026"],
  "lead": f"Práctica gratis para el examen de journeyman electrician de TDLR que da PSI: <b>{nk} preguntas de conocimiento del NEC</b> y <b>{nc} preguntas de cálculo con solución paso a paso</b>, más exámenes de prueba con tiempo, igual que las dos partes reales. Hecho para el <b>NEC 2026</b>, que los exámenes de Texas usan desde el 1 de septiembre de 2026. En inglés, español y chino.",
  "facts_h": "El examen en breve",
  "facts": [("Quién lo da", "PSI, para el Departamento de Licencias y Regulación de Texas (TDLR)"),
            ("Partes", "Dos partes, cada una se califica por separado: conocimiento del NEC y cálculos (desde el 11 de marzo de 2025)"),
            ("Conocimiento del NEC", "59 preguntas (3 son de prueba y no cuentan), 130 minutos"),
            ("Cálculos", "26 preguntas (2 no cuentan), 110 minutos"),
            ("Para aprobar", "70% en cada parte"),
            ("Cuota del examen", "$80 por las dos partes; $80 para repetir (boletín de PSI, actualizado el 1 de diciembre de 2026)"),
            ("Regla del examen", "No use excepciones del código ni métodos de cálculo opcionales a menos que la pregunta lo diga. Los conductores son de cobre a menos que la pregunta diga otra cosa"),
            ("Libro del código", "Libro abierto: su propio NEC 2026 de pasta blanda. No se permiten hojas sueltas, espiral, argollas ni el NEC Handbook. Solo las pestañas permanentes de la editorial; subraye y escriba notas antes del examen, no durante"),
            ("Calculadora", "Silenciosa, de baterías, no programable, sin teclas de letras"),
            ("Idioma", "Inglés o español sin costo extra (escoja al programar). Otros idiomas, incluido el chino, cuestan extra con PSI"),
            ("Quién puede presentarlo", "TDLR indica al menos 7,000 horas de capacitación en el trabajo bajo un master electrician de Texas para presentar el examen")],
  "facts_note": "Según la página de exámenes de TDLR y el boletín de PSI. Las cuotas y reglas pueden cambiar: revise PSI y TDLR antes de programar.",
  "outline_h": "Qué viene en el examen (preguntas que cuentan por tema)", "th": ["Tema", "Conocimiento del NEC", "Cálculos"],
  "outline_note": "El programa de PSI solo cuenta las preguntas calificadas (56 + 24). Nuestros exámenes de prueba usan esta misma mezcla y agregan preguntas hasta llegar a 59 y 26.",
  "app_h": "Practique ahora", "app_note": "La práctica muestra la respuesta y la explicación de inmediato. El examen de prueba tiene tiempo y al final muestra su resultado por tema. Sus errores se guardan solo en este navegador.",
  "tips_h": "Cómo aprobar: consejos que funcionan",
  "tips": ["<b>Cálculos es la parte más difícil.</b> En los datos de TDLR de 2025, solo 1 de cada 5 intentos de cálculos aprobó. Practique cada tipo de cálculo hasta hacerlo en menos de 4 minutos (110 minutos ÷ 26 preguntas).",
           "<b>Conozca los cambios de 2026.</b> Los cálculos de carga pasaron del Artículo 220 al <b>Artículo 120</b>. La carga de alumbrado general de una vivienda para la acometida y el alimentador ahora es <b>2 VA por pie cuadrado</b> (120.41), pero todavía se usan 3 VA por pie cuadrado para contar circuitos ramales (120.13). El método opcional ahora toma los primeros <b>8 kVA</b> al 100% (120.82).",
           "<b>Muchos números de sección cambiaron en 2026.</b> Las guías viejas usan los números antiguos. El tamaño de alimentadores ahora es 215.4 (antes 215.2), agujeros taladrados 300.6 (antes 300.4), profundidad de enterramiento Tabla 300.7(A) (antes 300.5), longitud libre de conductores 300.16 (antes 300.14), GFCI en energía temporal 590.7 (antes 590.6). También cambió la tabla de secadoras: cinco secadoras ahora son 80%, no 85% (Tabla 120.54).",
           "<b>Use el índice.</b> Busque la palabra clave en el índice del NEC y luego vaya al artículo. Practique con su propio libro 2026 abierto, igual que en el examen.",
           "<b>Ponga pestañas y subraye antes del examen.</b> Solo se permiten las pestañas permanentes de la editorial. No se permiten pestañas hechas en casa ni adhesivas.",
           "<b>Lea la pregunta dos veces.</b> Marque palabras como \"mínimo\", \"máximo\" y \"no se permite\". Si un problema es largo, márquelo y regrese después."],
  "list_h": "Todas las preguntas con respuestas", "list_p": "¿Quiere leer todas las preguntas, respuestas y explicaciones en una página?", "list_a": "Ver todas las preguntas →",
  "cta_t": "¿Tiene licencia o ya casi?", "cta_b": "Regístrese gratis. Le llamamos cuando haya un trabajo para su oficio y licencia. Nunca cobramos a los trabajadores.", "cta": "Regístrese gratis",
  "guide": "Guía de la licencia de electricista en Texas →", "mlink": "Examen de práctica de master electrician →",
  "sources": "Fuentes",
  "disc": "ConstructionExam.org es un sitio de estudio independiente. Este examen de práctica no está afiliado ni respaldado por TDLR, PSI ni NFPA. Todas las preguntas son originales, escritas con información pública; no son preguntas reales ni recordadas del examen. Las respuestas citan solo números de sección del NEC; verifique cada requisito en su propio NEC 2026. National Electrical Code® y NEC® son marcas registradas de la National Fire Protection Association.",
  "q_h1": "Preguntas y respuestas de práctica: Journeyman Electrician de Texas (NEC 2026)",
  "q_lead": f"Las {nk + nc} preguntas de práctica con la respuesta correcta y una explicación. Pruébelas primero en el <a href=\"/exam-prep/{SLUG}#es\">examen de práctica y de prueba con tiempo</a>.",
  "q_part": {"k": "Parte 1: Conocimiento del NEC", "c": "Parte 2: Cálculos"}, "show": "Ver respuesta", "answer": "Respuesta", "ref": "NEC 2026",
  "back": "← Examen de práctica",
 },
 "zh": {
  "crumb": "德州", "h1": "德州学徒电工（Journeyman Electrician）考试练习题（2026 版 NEC）", "h1s": "德州学徒电工考试练习", "sub": "免费 NEC 法规题和计算题，附答案和解析，还有和 PSI 真考一样的限时模考。英文、西班牙文、中文。", "chips": ["法规：59 题 · 130 分钟", "计算：26 题 · 110 分钟", "每部分 70 分及格", "开卷：2026 版 NEC"],
  "lead": f"TDLR 学徒电工考试（PSI 承办）的免费练习：<b>{nk} 道 NEC 法规题</b>，<b>{nc} 道带分步解答的计算题</b>，还有按真考两部分设置的限时模拟考试。按 <b>2026 版 NEC</b> 出题（德州考试自 2026 年 9 月 1 日起用这一版）。有英文、西班牙文和中文。",
  "facts_h": "考试概况",
  "facts": [("谁来考", "PSI，受德州执照管理局（TDLR）委托"),
            ("分几部分", "两部分，各自计分：NEC 法规知识、计算（2025 年 3 月 11 日起）"),
            ("NEC 法规知识", "59 题（其中 3 题是不计分的试测题），130 分钟"),
            ("计算", "26 题（2 题不计分），110 分钟"),
            ("及格线", "每部分 70 分"),
            ("考试费", "两部分共 $80；补考 $80（PSI 考生公告，2026 年 12 月 1 日更新）"),
            ("考试规则", "除非题目要求，不用规范里的例外条款（exception），也不用可选算法（optional method）。题目没说明时，导线一律按铜线"),
            ("规范书", "开卷：自带软皮装订的 2026 版 NEC。不准活页、螺旋装订、环扣装订，不准带 NEC Handbook。只准用出版社原装的永久索引标签；划线和笔记要考前做好，考试中不能写"),
            ("计算器", "无声、电池供电、不可编程、没有字母键"),
            ("语言", "英文或西班牙文免费（预约时选）。其他语言（包括中文）要另付翻译费给 PSI"),
            ("报考条件", "TDLR 写明：至少 7,000 小时在德州持照电工师傅（master electrician）指导下的工作经验才能报考")],
  "facts_note": "来源：TDLR 考试页和 PSI 考生公告。费用和规定可能会变，预约前请到 PSI 和 TDLR 核对。",
  "outline_h": "考什么（各考点计分题数）", "th": ["考点", "NEC 法规", "计算"],
  "outline_note": "PSI 大纲只列计分题（56 + 24）。我们的模拟考试按这个比例抽题，再补足到 59 题和 26 题。",
  "app_h": "开始练习", "app_note": "练习模式答完马上显示答案和解析。模拟考试限时，交卷后按考点显示得分。错题只保存在你这台设备的浏览器里。",
  "tips_h": "怎么考过：管用的方法",
  "tips": ["<b>计算部分最难。</b>TDLR 2025 年的数据里，计算部分大约 5 次只有 1 次通过。每类计算题都要练到 4 分钟以内做完（110 分钟 ÷ 26 题）。",
           "<b>记住 2026 版的改动。</b>负荷计算从第 220 条挪到了<b>第 120 条</b>。住宅进户线和馈线的一般照明负荷现在按<b>每平方英尺 2 VA</b>（120.41），但算分支回路数量还是按每平方英尺 3 VA（120.13）。可选算法改为前 <b>8 kVA</b> 按 100%（120.82）。",
           "<b>2026 版很多条款号变了。</b>旧的复习资料用的是旧条款号。馈线选型现在是 215.4（原 215.2），钻孔穿线 300.6（原 300.4），埋深表 300.7(A)（原 300.5），导线预留长度 300.16（原 300.14），临时用电 GFCI 590.7（原 590.6）。干衣机需用系数表也改了：五台现在是 80%，不是 85%（表 120.54）。",
           "<b>会查索引。</b>先在 NEC 索引里查关键词，再翻到条款。练习时就打开自己的 2026 版规范书，和考试时一样。",
           "<b>考前贴好标签、划好线。</b>只准用出版社原装的永久标签，自制或便利贴标签不准带。",
           "<b>题目读两遍。</b>圈出“最小”“最大”“不允许”这类词。长题先跳过、做标记，最后回来做。"],
  "list_h": "全部题目和答案", "list_p": "想在一页里看全部题目、答案和解析？", "list_a": "看全部题目 →",
  "cta_t": "已经有执照，或快考到了？", "cta_b": "免费报名。有适合你工种和执照的活，我们打电话给你。我们从不向工人收费。", "cta": "免费报名",
  "guide": "德州电工执照指南 →", "mlink": "电工师傅练习和模考 →",
  "sources": "资料来源",
  "disc": "ConstructionExam.org 是独立的备考学习网站。本练习题与 TDLR、PSI、NFPA 没有任何关联，也未经其认可。全部题目都是根据公开资料原创编写的练习题，不是考试真题或回忆题。答案只引用 NEC 条款号，每条要求请用你自己的 2026 版 NEC 核对。National Electrical Code® 和 NEC® 是美国消防协会（NFPA）的注册商标。",
  "q_h1": "德州学徒电工练习题和答案（2026 版 NEC）",
  "q_lead": f"全部 {nk + nc} 道练习题，附正确答案和解析。建议先在<a href=\"/exam-prep/{SLUG}#zh\">练习和模拟考试</a>里做一遍。",
  "q_part": {"k": "第一部分：NEC 法规知识", "c": "第二部分：计算"}, "show": "看答案", "answer": "答案", "ref": "NEC 2026",
  "back": "← 练习和模考",
 },
}
TITLES = {"en": TX["en"]["title"], "es": "Examen de práctica Journeyman Electrician Texas, NEC 2026 (gratis)", "zh": "德州学徒电工考试练习题和模考（2026 版 NEC，免费）"}
QTITLES = {"en": TX["en"]["qtitle"], "es": "Preguntas y respuestas: Journeyman Electrician Texas (NEC 2026)", "zh": "德州学徒电工练习题和答案（2026 版 NEC）"}
DESC = "Free Texas journeyman electrician practice test for the 2026 NEC: code and calculation questions with step-by-step answers and timed mock exams. EN, ES, ZH."
QDESC = "Texas journeyman electrician practice questions with answers and explanations for the 2026 NEC, including step-by-step calculations. EN, ES, ZH."
SOURCES = [("TDLR: Electrician examination information", "https://www.tdlr.texas.gov/electricians/elecexam.htm"),
           ("PSI: Texas electrician candidate information bulletin", "https://test-takers.psiexams.com/api/content/bulletin/1682"),
           ("TDLR: Electrician exam statistics, fiscal year 2025", "https://www.tdlr.texas.gov/electricians/elecExamStats2025.htm"),
           ("TDLR: Apply for a journeyman electrician license", "https://www.tdlr.texas.gov/ELECTRICIANS/apply/individuals/journeyman-electrician.htm"),
           ("TDLR rule adoption: 2026 NEC as the Texas electrical code (16 TAC §73.100), effective Sept. 1, 2026", "https://www.tdlr.texas.gov/news/rulemaking/2026/09/01/commission-adopts-rules-12/"),
           ("EC&M: Changes to dwelling unit calculations in the 2026 NEC", "https://www.ecmweb.com/national-electrical-code/article/55371139/changes-to-dwelling-unit-calculations-in-the-2026-nec")]

EXTRA_CSS = r"""
.xsw{display:inline-flex;flex-wrap:wrap;max-width:100%;box-sizing:border-box;border:1px solid var(--line);border-radius:20px;padding:3px;background:var(--surface);margin:2px 0 14px}
.xsw a{font-weight:700;font-size:.92rem;text-decoration:none;color:var(--muted);padding:.4rem .95rem;border-radius:999px}
.xsw a[aria-current]{background:var(--navy);color:#fff}
.eyebrow{font-size:.78rem;letter-spacing:.12em;text-transform:uppercase;color:var(--red);font-weight:700;margin:0 0 4px}
h1.xh1{font-size:clamp(1.9rem,6vw,2.8rem);margin-bottom:8px}
.xsub{margin:0 0 12px;color:var(--ink);font-size:1.02rem}
.xchips{list-style:none;padding:0;margin:0 0 18px;display:flex;flex-wrap:wrap;gap:6px}
.xchips li{background:var(--surface);border:1px solid var(--line);border-radius:999px;padding:.25rem .7rem;font-size:.86rem;font-weight:600}
.xp-head{display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:10px}
.xp-h{margin:0!important;font-size:1.15rem}
.xp-grid{display:grid;grid-template-columns:1fr 1fr;gap:10px}
@media (max-width:600px){.xp-grid{grid-template-columns:1fr}}
.xp-card-btn{font:inherit;text-align:left;display:flex;flex-direction:column;gap:4px;border:1px solid var(--line);background:var(--bg);color:var(--ink);border-radius:12px;padding:14px 16px;cursor:pointer;min-height:96px}
.xp-card-btn:hover{border-color:var(--navy)}
.xp-card-btn b{font-size:1.05rem}.xp-card-btn span{font-size:.9rem;color:var(--muted)}.xp-card-btn i{font-style:normal;font-weight:700;font-size:.85rem;color:var(--red);margin-top:auto}
.xp-card-btn.pri{border-color:var(--navy);box-shadow:inset 0 0 0 1px var(--navy)}
.xp-note{margin:10px 0 0}
.xp-run .xp-tog{margin:8px 0}
.xp-topbar{position:sticky;top:58px;z-index:4;display:grid;grid-template-columns:auto 1fr auto;align-items:center;gap:10px;background:var(--surface);border:1px solid var(--line);border-radius:10px;padding:8px 10px;margin:-4px 0 6px}
.xp-x{font:inherit;font-weight:700;font-size:.9rem;border:1px solid var(--line);background:var(--bg);color:var(--ink);border-radius:8px;padding:.35rem .7rem;cursor:pointer}
.xp-title{font-size:.95rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
body.xp-focus main > article,body.xp-focus main > .foot{display:none!important}
body.xp-focus .xp{border:0;background:none;padding:0;margin-top:0}
.xp-info{margin-top:18px}
details.acc{border:1px solid var(--line);border-radius:12px;background:var(--surface);margin:0 0 10px;padding:0 14px}
details.acc>summary{cursor:pointer;font-weight:700;font-size:1.05rem;padding:13px 0;list-style:none;display:flex;justify-content:space-between;gap:10px}
details.acc>summary::-webkit-details-marker{display:none}
details.acc>summary::after{content:"+";color:var(--red);font-weight:700}
details.acc[open]>summary::after{content:"−"}
details.acc>:last-child{margin-bottom:14px}
dl.facts{margin:0;display:grid;grid-template-columns:minmax(110px,32%) 1fr;gap:0}
dl.facts dt,dl.facts dd{margin:0;padding:8px 0;border-top:1px solid var(--line)}
dl.facts dt{font-weight:700;padding-right:12px}
dl.facts dd{font-weight:400}
@media (max-width:520px){dl.facts{grid-template-columns:1fr}dl.facts dd{border-top:0;padding-top:0}}
.ogrid{font-size:.93rem}
.orow{display:grid;grid-template-columns:1fr 4.2rem 4.2rem;gap:8px;padding:7px 0;border-top:1px solid var(--line);align-items:center}
.orow.o1{grid-template-columns:1fr 5rem}.orow b{text-align:center}.orow.oh{font-weight:700;color:var(--muted);font-size:.8rem;border-top:0}.orow.oh b{font-weight:700}.orow.ot{font-weight:700}
.xlinks{display:flex;flex-direction:column;gap:8px;margin:16px 0}
.xp{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:16px;margin:10px 0 8px}
.xp-tabs{display:flex;gap:6px;flex-wrap:wrap;margin-bottom:10px}
.xp-tabs button,.xp-chip{font:inherit;font-weight:600;font-size:.95rem;border:1px solid var(--line);background:var(--bg);color:var(--ink);border-radius:8px;padding:.5rem .8rem;cursor:pointer}
.xp-tabs button[aria-selected="true"],.xp-chip[aria-pressed="true"]{background:var(--navy);border-color:var(--navy);color:#fff}
@media (prefers-color-scheme: dark){.xp-tabs button[aria-selected="true"],.xp-chip[aria-pressed="true"]{background:#1b3c8f;border-color:#1b3c8f}}
.xp-chips{display:flex;gap:8px;flex-wrap:wrap}.xp-chip small{opacity:.7;margin-left:4px}
.xp-tog{display:inline-flex;gap:6px;align-items:center;font-size:.92rem;color:var(--muted);margin-bottom:8px}
.xp-lbl{font-weight:700;margin:12px 0 6px}
.xp-sel{font:inherit;width:100%;max-width:520px;padding:.55rem;border:1px solid var(--line);border-radius:8px;background:var(--bg);color:var(--ink)}
.xp-btn{font:inherit;font-weight:700;border:1px solid var(--line);background:var(--bg);color:var(--ink);border-radius:8px;padding:.6rem 1.1rem;cursor:pointer}
.xp-btn.pri{background:var(--red);border-color:var(--red);color:#fff}.xp-btn:disabled{opacity:.45;cursor:default}
.xp-link{font:inherit;background:none;border:0;color:var(--navy);text-decoration:underline;cursor:pointer;padding:0}
.xp-meta{display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;font-size:.85rem;color:var(--muted);margin-bottom:6px}
.xp-tag{font-weight:600}
.xp-q{font-size:1.08rem;font-weight:600;margin:4px 0 10px}
.xp-sub{display:block;font-weight:400;color:var(--muted);font-size:.93em;margin-top:2px}
.no-sub .xp-sub{display:none}
.xp-opts{list-style:none;padding:0;margin:0 0 10px;max-width:none}
.xp-opts li{margin-bottom:8px}
.xp-opt{font:inherit;text-align:left;width:100%;display:flex;gap:10px;align-items:flex-start;border:1px solid var(--line);background:var(--bg);color:var(--ink);border-radius:10px;padding:.65rem .8rem;cursor:pointer}
.xp-opt:hover:not(:disabled){border-color:var(--navy)}
.xp-opt.pick{border-color:var(--navy);box-shadow:inset 0 0 0 1px var(--navy)}
.xp-opt.right{border-color:var(--ok);background:var(--ok-soft)}.xp-opt.bad{border-color:var(--red);background:var(--red-soft)}
.xp-opt:disabled{cursor:default;color:var(--ink)}
.xp-bub{flex:none;width:1.6rem;height:1.6rem;border-radius:50%;border:1px solid var(--line);display:grid;place-items:center;font-weight:700;font-size:.85rem;background:var(--surface)}
.xp-verdict{font-weight:700;margin:6px 0}.xp-verdict.ok{color:var(--ok)}.xp-verdict.no{color:var(--red)}
.xp-exp{background:var(--bg);border-radius:10px;padding:10px 12px;margin:6px 0 10px;font-size:.95rem}
.xp-ref{margin:6px 0 0;font-size:.85rem;color:var(--muted)}.xp-chk{font-style:italic}
.xp-nav{display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;margin-top:8px}
.xp-info{font-weight:700}.xp-note{font-size:.9rem;color:var(--muted)}
.xp-clockrow{display:flex;justify-content:space-between;align-items:center;font-weight:700;margin-bottom:8px}
.xp-clock{font-variant-numeric:tabular-nums;background:var(--navy);color:#fff;border-radius:6px;padding:.2rem .6rem}.xp-clock.low{background:var(--red)}
.xp-pal{display:flex;flex-wrap:wrap;gap:4px;margin-top:12px}
.xp-pal button{font:inherit;font-size:.78rem;width:2.1rem;height:2.1rem;border:1px solid var(--line);border-radius:6px;background:var(--bg);color:var(--ink);cursor:pointer}
.xp-pal .done{background:var(--ok-soft);border-color:var(--ok)}.xp-pal .cur{outline:2px solid var(--navy)}.xp-pal .flag{border-color:var(--red);border-width:2px}
.xp-score{font-family:var(--f-display);font-size:3rem;line-height:1;margin:0}
.xp-bar{margin:6px 0}.xp-bl{display:flex;justify-content:space-between;font-size:.88rem;gap:8px}
.xp-m{position:relative;height:8px;background:var(--bg);border-radius:4px;overflow:hidden}.xp-m i{position:absolute;left:0;top:0;bottom:0;background:var(--navy)}.xp-m b{position:absolute;left:70%;top:0;bottom:0;width:2px;background:var(--red)}
.xp-rv{border-top:1px solid var(--line);padding-top:8px;margin-top:8px}.xp-small{font-size:.88rem;color:var(--muted)}
.xp-empty{color:var(--muted)}
.qa{border:1px solid var(--line);border-radius:10px;background:var(--surface);padding:12px 14px;margin:0 0 10px}
.qa p{margin:0 0 6px}.qa ol{margin:0 0 6px;padding-left:1.4rem}.qa details{font-size:.95rem}.qa summary{cursor:pointer;font-weight:700;color:var(--navy)}
.qa .sub{color:var(--muted);font-size:.93em;display:block}
"""

def esc(s): return H.escape(str(s), quote=True)

def tbl(head, rows):
    h = "".join(f"<th>{esc(x)}</th>" for x in head)
    b = "".join("<tr>" + "".join((f"<th>{c}</th>" if i == 0 else f"<td>{c}</td>") for i, c in enumerate(r)) + "</tr>" for r in rows)
    return f'<div class="tbl"><table><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table></div>'

def page(title, desc, url, body, ld, titles, extra_head=""):
    out = G.page(title, desc, url, body, ld, titles)
    out = out.replace('<meta property="og:type" content="article">', '<meta property="og:type" content="website">')
    out = out.replace("</style>", EXTRA_CSS + "</style>" + extra_head, 1)
    return out

SW = {"en": ("Journeyman", "Master", "Residential"), "es": ("Journeyman", "Master", "Residential"), "zh": ("学徒电工", "电工师傅", "住宅布线电工")}
ACC = {"en": {"about": "About these practice questions", "sources": "Sources"},
       "es": {"about": "Sobre estas preguntas de práctica", "sources": "Fuentes"},
       "zh": {"about": "关于这些练习题", "sources": "资料来源"}}
EXAMS = [("texas-journeyman-electrician", 0), ("texas-master-electrician", 1), ("texas-residential-wireman", 2)]
def exname(slug, l):
    return dict((sl, SW[l][i]) for sl, i in EXAMS).get(slug, "")

def _ov(o, a, l):
    """outline cell: count, or 'practice only' for an area left out of the mock"""
    v = (o.get(str(a), o.get(int(a))) if isinstance(o, dict) else o[int(a)])
    return v if v is not None else {"zh": "仅练习", "es": "Solo práctica"}.get(l, "Practice only")


def make_hub(TXd, OUT, slug, url, titles, desc, sources, bankfile, totals, jsrc, about, extra_links="", areas=None, family=None, eyebrow="TDLR · PSI · 2026 NEC", guide_href="/guides/texas-electrician-license"):
    arts, tails = [], []
    AR = areas or AREAS
    FAM = family or [(sl, {lg: SW[lg][i] for lg in LANGS}) for sl, i in EXAMS]
    keys = sorted(AR["en"], key=int)
    for l in LANGS:
        t = TXd[l]; hl = "" if l == "en" else "#" + l
        sw = "".join(f'<a href="/exam-prep/{sl}{hl}"' + (' aria-current="page"' if sl == slug else "") + f'>{nm[l]}</a>' for sl, nm in FAM)
        swb = f'<div class="xsw" role="navigation" aria-label="Exam">{sw}</div>' if len(FAM) > 1 else ""
        here = dict(FAM).get(slug, {}).get(l, "")
        chips = "".join(f"<li>{c}</li>" for c in t["chips"])
        facts = "".join(f"<dt>{esc(a)}</dt><dd>{esc(b)}</dd>" for a, b in t["facts"])
        if "cols" in OUT:
            nc = len(OUT["cols"][l])
            gt = f'style="grid-template-columns:minmax(0,1fr) repeat({nc},2.6rem);gap:4px;font-size:.86rem"'
            head = "".join(f"<b>{esc(cname)}</b>" for cname in OUT["cols"][l])
            rows = "".join(f'<div class="orow" {gt}><span>{esc(AR[l][str(a)])}</span>' + "".join(f"<b>{v if v else '–'}</b>" for v in OUT["rows"][str(a)]) + "</div>" for a in keys)
            outline = (f'<div class="ogrid"><div class="orow oh" {gt}><span>{t["th"][0]}</span>{head}</div>{rows}'
                       f'<div class="orow ot" {gt}><span>{"合计" if l == "zh" else "Total"}</span>' + "".join(f"<b>{v}</b>" for v in OUT["tot"]) + "</div></div>")
        elif "a" in OUT:
            rows = "".join(f'<div class="orow o1"><span>{esc(AR[l][str(a)])}</span><b>{_ov(OUT["a"], a, l)}</b></div>' for a in keys)
            outline = (f'<div class="ogrid"><div class="orow o1 oh"><span>{t["th"][0]}</span><b>{t["th"][1]}</b></div>{rows}'
                       f'<div class="orow o1 ot"><span>{"合计" if l == "zh" else "Total"}</span><b>{totals[0]}</b></div></div>')
        else:
            rows = "".join(f'<div class="orow"><span>{esc(AR[l][str(a)])}</span><b>{OUT["k"][int(a)]}</b><b>{OUT["c"][int(a)]}</b></div>' for a in keys)
            outline = (f'<div class="ogrid"><div class="orow oh"><span>{t["th"][0]}</span><b>{t["th"][1]}</b><b>{t["th"][2]}</b></div>{rows}'
                       f'<div class="orow ot"><span>{"合计" if l == "zh" else "Total"}</span><b>{totals[0]}</b><b>{totals[1]}</b></div></div>')
        tips = "".join(f"<li>{x}</li>" for x in t["tips"])
        hid = "" if l == "en" else " hidden"
        arts.append(f'''<article lang="{HTML_LANG[l]}" data-lang="{l}"{hid}>
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/#{l}">{G.T[l]["home"].replace("← ","")}</a><span>/</span><a href="/exam-prep{hl}">{t["crumb"]}</a><span>/</span><span>{here}</span></nav>
  {swb}
  <p class="eyebrow">{eyebrow}</p>
  <h1 class="xh1">{t["h1s"]}</h1>
  <p class="xsub">{t["sub"]}</p>
  <ul class="xchips">{chips}</ul>
</article>''')
        tails.append(f'''<article lang="{HTML_LANG[l]}" data-lang="{l}"{hid} class="xp-info">
  <details class="acc"><summary>{t["facts_h"]}</summary><dl class="facts">{facts}</dl><p class="note">{t["facts_note"]}</p></details>
  <details class="acc"><summary>{t["outline_h"]}</summary>{outline}<p class="note">{t["outline_note"]}</p></details>
  <details class="acc"><summary>{t["tips_h"]}</summary><ul class="steps">{tips}</ul></details>
  <details class="acc"><summary>{ACC[l]["about"]}</summary><p>{t["lead"]}</p><p class="date">{G.T[l]["checked"]} {CHECKED[l]}</p></details>
  <div class="xlinks"><a href="/exam-prep/{slug}-questions{hl}"><b>{t["list_a"]}</b></a>{extra_links.format(hl=hl, **t) if extra_links else ""}<a href="{guide_href}{hl}">{t["guide"]}</a></div>
  <div class="cta"><div><b>{t["cta_t"]}</b><p>{t["cta_b"]}</p></div><a href="/join?src={jsrc}#{l}">{t["cta"]}</a></div>
  <details class="acc"><summary>{ACC[l]["sources"]}</summary><ol class="sources">{"".join(f'<li><a href="{u}" rel="noopener">{esc(n)}</a></li>' for n, u in sources)}</ol></details>
  <p class="disc">{t["disc"]}</p>
</article>''')
    body = "\n".join(arts) + '\n<section class="xp" id="xp" aria-live="polite"><noscript>Turn on JavaScript to use the practice test, or read <a href="/exam-prep/' + slug + '-questions">all questions with answers</a>.</noscript></section>\n' + "\n".join(tails)
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": titles["en"], "description": desc, "url": url, "inLanguage": ["en", "es", "zh"], "dateModified": MODIFIED,
           "about": {"@type": "Thing", "name": about},
           "publisher": {"@type": "Organization", "@id": SITE + "/#org", "name": "ConstructionExam.org"}},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Exam practice", "item": SITE + "/exam-prep"},
            {"@type": "ListItem", "position": 3, "name": titles["en"], "item": url}]}]
    scripts = f'\n<script src="/assets/{bankfile}" defer></script>\n<script src="/assets/examprep.js" defer></script>\n'
    out = page(titles["en"], desc, url, body, ld, titles).replace("</body>", scripts + "</body>")
    os.makedirs("exam-prep", exist_ok=True)
    __import__("langsplit").emit(f"exam-prep/{slug}.html", out)

def hub():
    make_hub(TX, B.OUTLINE, SLUG, URL, TITLES, DESC, SOURCES, "tx-je-bank.js", ("56 (+3)", "24 (+2)"), "exam-prep", "Texas Journeyman Electrician exam",
             '<a href="/exam-prep/texas-master-electrician{hl}">{mlink}</a>')

def qpage():
    arts = []
    for l in LANGS:
        t = TX[l]
        secs = []
        for p in ("k", "c"):
            items = []
            for a in range(1, 11):
                xs = [x for x in B.Q if x["p"] == p and x["t"] == a]
                if not xs: continue
                items.append(f"<h3>{esc(AREAS[l][str(a)])}</h3>")
                for n, x in enumerate(xs):
                    # fixed, varied answer position so the page doesn't always show A
                    rot = (int(x["id"][1:]) * 7) % 4
                    order = [(i + rot) % 4 for i in range(4)]
                    pos = order.index(0)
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
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/#{l}">{G.T[l]["home"].replace("← ","")}</a><span>/</span><a href="/exam-prep{hl}">{t["crumb"]}</a><span>/</span><a href="/exam-prep/{SLUG}{hl}">{exname(SLUG, l)}</a></nav>
  <h1>{t["q_h1"]}</h1>
  <p class="date">{G.T[l]["checked"]} {CHECKED[l]}</p>
  <p>{t["q_lead"]}</p>
  {"".join(secs)}
  <p><a href="/exam-prep/{SLUG}{hl}"><b>{t["back"]}</b></a></p>
  <div class="cta"><div><b>{t["cta_t"]}</b><p>{t["cta_b"]}</p></div><a href="/join?src=exam-prep#{l}">{t["cta"]}</a></div>
  <p class="disc">{t["disc"]}</p>
</article>''')
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": QTITLES["en"], "description": QDESC, "url": QURL, "inLanguage": ["en", "es", "zh"], "dateModified": MODIFIED},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Texas Journeyman Electrician practice test", "item": URL},
            {"@type": "ListItem", "position": 3, "name": "Questions and answers", "item": QURL}]}]
    __import__("langsplit").emit(f"exam-prep/{SLUG}-questions.html", page(QTITLES["en"], QDESC, QURL, "\n".join(arts), ld, QTITLES))

if __name__ == "__main__":
    open("assets/tx-je-bank.js", "w").write(bank_js())
    hub(); qpage()
    print("exam-prep/" + SLUG, "exam-prep/" + SLUG + "-questions", "assets/tx-je-bank.js")
