#!/usr/bin/env python3
"""Texas Tradesman Plumber-Limited (TSBPE) written-exam practice pages: /exam-prep/texas-tradesman-plumber (+ -questions). Bank: exam_tx_trd.py (2018/2021 IRC)."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import exam_tx_trd as B
import examprep_gen as GEN

SLUG = "texas-tradesman-plumber"
N = len(B.Q)
NK = sum(1 for x in B.Q if x["p"] == "k"); NC = N - NK
# PSI/Pearson publishes topic areas but no weights; this mix is our own choice (stated on the page).
OUT = {"1": 10, "2": 9, "3": 9, "4": 12, "5": 14, "6": 10, "7": 6, "8": 10, "9": 5}
assert sum(OUT.values()) == 85
B.OUTLINE = {"a": OUT}
B.MOCK = {"a": {"n": 85, "min": 120, "areas": list(OUT)}}

AREAS = {
 "en": {"1": "Definitions and general regulations", "2": "Fixtures", "3": "Water heaters", "4": "Water supply and distribution", "5": "Sanitary drainage",
        "6": "Vents", "7": "Traps", "8": "Fuel gas", "9": "Texas plumbing law"},
 "es": {"1": "Definiciones y reglas generales", "2": "Muebles sanitarios (fixtures)", "3": "Calentadores de agua", "4": "Suministro y distribución de agua", "5": "Drenaje sanitario",
        "6": "Ventilación (vents)", "7": "Trampas (traps)", "8": "Gas combustible", "9": "Ley de plomería de Texas"},
 "zh": {"1": "定义和通用规定", "2": "卫生器具（fixtures）", "3": "热水器", "4": "给水和配水", "5": "排水（sanitary drainage）",
        "6": "通气（vents）", "7": "存水弯（traps）", "8": "燃气", "9": "德州水管工法律"},
}
LABELS = {
 "en": {"k": "Knowledge", "c": "Calculations", "mockinfo": "{n} questions · {m} minutes · 70% to pass (like the real written exam)",
        "mocknote": "TSBPE does not publish topic weights, so our mock uses our own mix of all nine topics. Answers are shown after you submit.",
        "ref": "Source:", "check": "Check this in your code book."},
 "es": {"k": "Conocimiento", "c": "Cálculos", "mockinfo": "{n} preguntas · {m} minutos · 70% para aprobar (como el examen escrito real)",
        "mocknote": "TSBPE no publica cuántas preguntas hay por tema; nuestra prueba usa nuestra propia mezcla de los nueve temas. Las respuestas se muestran al entregar.",
        "ref": "Fuente:", "check": "Verifique esto en su libro del código."},
 "zh": {"k": "知识题", "c": "计算题", "mockinfo": "{n} 题 · {m} 分钟 · 70 分及格（和真正的笔试一样）",
        "mocknote": "TSBPE 没有公布每个考点考几题，模考按我们自己定的比例从九个考点抽题。交卷后才显示答案。",
        "ref": "出处：", "check": "请用规范书核对这一条。"},
}

TX = {
 "en": {
  "crumb": "Texas", "h1s": "Texas Tradesman Plumber-Limited Practice Test",
  "sub": f"Free practice for the TSBPE tradesman plumber-limited written exam (2018 IRC): {N} questions with answers and a timed 85-question mock exam.",
  "chips": ["85 questions · 120 min", "70% to pass", "Closed book", "IRC plumbing · fuel gas · Texas law"],
  "lead": f"Free practice for the written part of the Texas tradesman plumber-limited exam: <b>{NK} knowledge</b> and <b>{NC} calculation</b> questions in all nine exam topics, each with the answer and a plain explanation. The tradesman exam uses the International Residential Code (IRC) plumbing and fuel gas chapters. Every code value here was checked in both the 2018 IRC and the 2021 IRC, and we left out the few values that changed. Texas law questions come from Occupations Code chapter 1301.",
  "facts_h": "The exam at a glance",
  "facts": [("Who gives it", "Texas State Board of Plumbing Examiners (TSBPE). Written exam on computer at Pearson VUE; practical exam at TSBPE sites"),
            ("Written exam", "85 multiple-choice questions, 120 minutes, 70% to pass. Closed book: no code book in the room"),
            ("Practical exam", "Six hands-on tasks in 240 minutes, including pipe joining and a DWV layout"),
            ("Code", "2018 International Residential Code, plumbing chapters 25 to 32 and fuel gas chapter 24, plus Texas plumbing law and rules. A rule moving to the 2021 editions was listed as adopted in the Texas Register of November 13, 2026; confirm with TSBPE when it takes effect and which edition your exam uses"),
            ("Topics", "Definitions, general regulations, fixtures, water heaters, water supply, sanitary drainage, vents, traps, fuel gas, Texas law"),
            ("Who can test", "Registered plumber's apprentice with 4,000 hours (or an approved CTE plumbing program) plus 24 hours of approved training"),
            ("Next step", "Tradesman holders can later sit the journeyman exam"),
            ("Language", "Computer exam in English; a Spanish written exam can be requested in Austin")],
  "facts_note": "From the Pearson VUE TSBPE candidate handbook and tradesman review course, TSBPE pages and Texas Occupations Code ch. 1301, checked December 2026. Fees and rules change: check TSBPE before you apply.",
  "outline_h": "Topics in our mock exam", "th": ["Topic", "Questions"],
  "outline_note": "TSBPE lists the topics but not how many questions each has. This is our own mix for practice.",
  "tips_h": "How to pass: tips that work",
  "tips": ["<b>Study the IRC, not the IPC.</b> Some numbers differ: in the IRC a 1.6 gpf water closet is 3 dfu, a floor drain adds 0 dfu, a roof vent ends at least 6 in. above the roof, and a gas test lasts at least 10 minutes.",
           "<b>Slope:</b> 1/4 in. per ft for 2-1/2 in. and smaller drains, 1/8 in. per ft for 3 in. and larger.",
           "<b>Trap to vent:</b> 1-1/4 in. trap 5 ft, 1-1/2 in. 6 ft, 2 in. 8 ft, 3 in. 12 ft, 4 in. 16 ft. Trap seal 2 to 4 in.",
           "<b>Standpipe:</b> 18 to 42 in. above the trap weir, 2 in. trap. Fixture outlet to trap weir no more than 24 in. down and 30 in. across.",
           "<b>Water heaters:</b> T&amp;P opens at 210 °F or less and 150 psi or less; discharge ends 2 pipe diameters to 6 in. above the floor; garage ignition source 18 in. up.",
           "<b>Practice the practical too.</b> The written exam is only half."],
  "list_a": "See all tradesman plumber questions with answers →",
  "guide": "Texas plumbing license guide →",
  "cta_t": "Plumber in Houston?", "cta_b": "Sign up once. We call you when a job fits your license and pay. Free for workers.", "cta": "Sign up free",
  "disc": "ConstructionExam.org is an independent study site. This practice test is not affiliated with or endorsed by TSBPE, Pearson VUE or ICC. All questions are original practice questions written from public information, not actual or recalled exam questions. Code answers cite section numbers only; check every requirement in your own code book.",
  "q_h1": "Texas Tradesman Plumber Practice Questions and Answers",
  "q_lead": f"All {N} tradesman plumber-limited practice questions with the correct answer and an explanation. Try them first in the <a href=\"/exam-prep/{SLUG}\">practice test and timed mock exam</a>.",
  "q_part": {"k": "Knowledge questions", "c": "Calculation questions"}, "show": "Show answer", "answer": "Answer", "ref": "Source", "back": "← Practice test",
 },
 "es": {
  "crumb": "Texas", "h1s": "Examen de práctica para Tradesman Plumber-Limited en Texas",
  "sub": f"Práctica gratis para el examen escrito de tradesman plumber-limited de TSBPE (IRC 2018): {N} preguntas con respuestas y un examen de prueba de 85 preguntas con tiempo.",
  "chips": ["85 preguntas · 120 min", "70% para aprobar", "Sin libro", "IRC plomería · gas · ley de Texas"],
  "lead": f"Práctica gratis para la parte escrita del examen de tradesman plumber-limited en Texas: <b>{NK} preguntas de conocimiento</b> y <b>{NC} de cálculo</b> en los nueve temas, cada una con la respuesta y una explicación sencilla. El examen de tradesman usa los capítulos de plomería y gas del Código Residencial Internacional (IRC). Cada valor se revisó en el IRC 2018 y en el IRC 2021, y dejamos fuera los pocos valores que cambiaron. Las preguntas de ley vienen del Código de Ocupaciones, capítulo 1301.",
  "facts_h": "El examen en breve",
  "facts": [("Quién lo da", "La Junta Estatal de Examinadores de Plomería de Texas (TSBPE). Examen escrito en computadora en Pearson VUE; examen práctico en sedes de TSBPE"),
            ("Examen escrito", "85 preguntas de opción múltiple, 120 minutos, 70% para aprobar. Sin libro: no se permite el código en la sala"),
            ("Examen práctico", "Seis tareas prácticas en 240 minutos, incluidas uniones de tubería y un sistema DWV"),
            ("Código", "Código Residencial Internacional 2018, capítulos de plomería 25 a 32 y de gas 24, más la ley y reglas de plomería de Texas. Una regla para pasar a las ediciones 2021 apareció como adoptada en el Texas Register del 13 de noviembre de 2026; confirme con TSBPE cuándo entra en vigor y qué edición usa su examen"),
            ("Temas", "Definiciones, reglas generales, muebles sanitarios, calentadores, suministro de agua, drenaje sanitario, ventilación, trampas, gas, ley de Texas"),
            ("Quién puede presentarlo", "Aprendiz de plomero registrado con 4,000 horas (o un programa CTE de plomería aprobado) más 24 horas de capacitación aprobada"),
            ("Siguiente paso", "Con la licencia de tradesman luego puede presentar el examen de journeyman"),
            ("Idioma", "Examen en computadora en inglés; se puede pedir un examen escrito en español en Austin")],
  "facts_note": "Según el manual del candidato y el curso de repaso de tradesman de Pearson VUE para TSBPE, las páginas de TSBPE y el Código de Ocupaciones de Texas cap. 1301, revisado en diciembre de 2026. Las cuotas y reglas cambian: revise TSBPE antes de solicitar.",
  "outline_h": "Temas de nuestro examen de prueba", "th": ["Tema", "Preguntas"],
  "outline_note": "TSBPE publica los temas pero no cuántas preguntas tiene cada uno. Esta es nuestra propia mezcla para practicar.",
  "tips_h": "Cómo aprobar: consejos que funcionan",
  "tips": ["<b>Estudie el IRC, no el IPC.</b> Algunos números cambian: en el IRC un inodoro de 1.6 gpf vale 3 dfu, una coladera de piso suma 0 dfu, la ventila termina al menos 6 pulg. sobre el techo y la prueba de gas dura al menos 10 minutos.",
           "<b>Pendiente:</b> 1/4 pulg. por pie para drenajes de 2-1/2 pulg. y menores, 1/8 pulg. por pie para 3 pulg. y mayores.",
           "<b>Trampa a ventila:</b> trampa de 1-1/4 pulg. 5 pies, 1-1/2 pulg. 6 pies, 2 pulg. 8 pies, 3 pulg. 12 pies, 4 pulg. 16 pies. Sello de 2 a 4 pulg.",
           "<b>Tubo vertical de lavadora:</b> 18 a 42 pulg. sobre el vertedero de la trampa, trampa de 2 pulg. De la salida del mueble al vertedero no más de 24 pulg. hacia abajo ni 30 pulg. de lado.",
           "<b>Calentadores:</b> la T&amp;P abre a 210 °F o menos y 150 psi o menos; la descarga termina entre 2 diámetros y 6 pulg. sobre el piso; en cochera, la fuente de ignición a 18 pulg.",
           "<b>Practique también el práctico.</b> El escrito es solo la mitad."],
  "list_a": "Ver todas las preguntas de tradesman plumber con respuestas →",
  "guide": "Guía de la licencia de plomería en Texas →",
  "cta_t": "¿Plomero en Houston?", "cta_b": "Regístrese una vez. Le llamamos cuando haya un trabajo que le convenga. Gratis para trabajadores.", "cta": "Regístrese gratis",
  "disc": "ConstructionExam.org es un sitio de estudio independiente. Este examen de práctica no está afiliado ni respaldado por TSBPE, Pearson VUE ni ICC. Todas las preguntas son originales, escritas con información pública; no son preguntas reales ni recordadas del examen. Las respuestas del código citan solo números de sección; verifique cada requisito en su propio libro.",
  "q_h1": "Preguntas y respuestas de práctica para Tradesman Plumber en Texas",
  "q_lead": f"Las {N} preguntas de práctica de tradesman plumber-limited con la respuesta correcta y una explicación. Pruébelas primero en el <a href=\"/exam-prep/{SLUG}#es\">examen de práctica y el examen con tiempo</a>.",
  "q_part": {"k": "Preguntas de conocimiento", "c": "Preguntas de cálculo"}, "show": "Ver respuesta", "answer": "Respuesta", "ref": "Fuente", "back": "← Examen de práctica",
 },
 "zh": {
  "crumb": "德州", "h1s": "德州水管工（Tradesman Plumber-Limited）执照考试练习",
  "sub": f"TSBPE 水管工（Tradesman Plumber-Limited）笔试免费练习（2018 版 IRC）：{N} 道题附答案，还有 85 题的限时模拟考试。",
  "chips": ["85 题 · 120 分钟", "70 分及格", "闭卷", "IRC 水管 · 燃气 · 德州法律"],
  "lead": f"德州 Tradesman Plumber-Limited 执照笔试免费练习：覆盖九个考点，<b>知识题 {NK} 道</b>、<b>计算题 {NC} 道</b>，每题都有答案和通俗解析。Tradesman 考试用的是国际住宅规范（IRC）的水管和燃气章节。每个规范数值都在 2018 版和 2021 版 IRC 里核对过，两版不一样的少数数值没有出题。法律题依据德州职业法典第 1301 章。",
  "facts_h": "考试概况",
  "facts": [("谁来考", "德州水管工考试委员会（TSBPE）。笔试在 Pearson VUE 考点用电脑考；实操在 TSBPE 考点考"),
            ("笔试", "85 道单选题，120 分钟，70 分及格。闭卷：考场里不能带规范书"),
            ("实操", "240 分钟六项实操，包括管道连接和排水通气（DWV）系统"),
            ("规范", "2018 版国际住宅规范（IRC）第 25 到 32 章水管部分和第 24 章燃气部分，加上德州水管工法律和规章。改用 2021 版的规则已列入 2026 年 11 月 13 日德州公报（Texas Register）的正式通过部分，考前请向 TSBPE 确认何时生效、考试用哪一版"),
            ("考点", "定义、通用规定、卫生器具、热水器、给水、排水、通气、存水弯、燃气、德州法律"),
            ("报考条件", "注册水管学徒做满 4,000 小时（或完成批准的职业技术教育水管课程），加 24 小时批准的培训"),
            ("下一步", "拿到 Tradesman 执照后可以再考 Journeyman"),
            ("语言", "电脑考试是英文；可以申请在奥斯汀考西班牙文笔试")],
  "facts_note": "依据 Pearson VUE 的 TSBPE 考生手册和 Tradesman 复习课程、TSBPE 网站以及德州职业法典第 1301 章，2026 年 12 月核对。费用和规定会变，申请前请到 TSBPE 核对。",
  "outline_h": "我们模考里的考点", "th": ["考点", "题数"],
  "outline_note": "TSBPE 只公布考点，没公布每个考点考几题。这是我们自己定的练习比例。",
  "tips_h": "怎么考过：管用的方法",
  "tips": ["<b>要学 IRC，不是 IPC。</b>有些数字不一样：IRC 里 1.6 gpf 坐便器是 3 个排水当量（dfu），地漏本身不加当量，屋面通气管至少高出屋面 6 英寸，燃气试压至少 10 分钟。",
           "<b>坡度：</b>2-1/2 英寸及以下排水管每英尺 1/4 英寸，3 英寸及以上每英尺 1/8 英寸。",
           "<b>存水弯到通气管：</b>1-1/4 英寸 5 英尺，1-1/2 英寸 6 英尺，2 英寸 8 英尺，3 英寸 12 英尺，4 英寸 16 英尺。水封 2 到 4 英寸。",
           "<b>洗衣机排水立管：</b>高出存水弯堰口 18 到 42 英寸，存水弯 2 英寸。器具出口到存水弯堰口垂直不超过 24 英寸、水平不超过 30 英寸。",
           "<b>热水器：</b>温压阀（T&amp;P）在 210 °F 以内、150 psi 以内开启；排放管出口离地 2 倍管径到 6 英寸；车库里点火源离地 18 英寸。",
           "<b>实操也要练。</b>笔试只是一半。"],
  "list_a": "查看 Tradesman 水管工全部题目和答案 →",
  "guide": "德州水管工执照指南 →",
  "cta_t": "在休斯顿的水管工？", "cta_b": "登记一次就行。有合适的工作我们打电话给你。工人免费。", "cta": "免费报名",
  "disc": "ConstructionExam.org 是独立的备考学习网站。本练习题与 TSBPE、Pearson VUE、ICC 没有任何关联，也未经其认可。全部题目都是根据公开资料原创编写的练习题，不是考试真题或回忆题。规范类答案只引用条款号，每条要求请用你自己的规范书核对。",
  "q_h1": "德州 Tradesman 水管工练习题和答案",
  "q_lead": f"全部 {N} 道 Tradesman 水管工练习题，附正确答案和解析。建议先在<a href=\"/exam-prep/{SLUG}#zh\">练习和限时模拟考试</a>里做一遍。",
  "q_part": {"k": "知识题", "c": "计算题"}, "show": "显示答案", "answer": "答案", "ref": "出处", "back": "← 返回练习",
 },
}

CFG = dict(
    slug=SLUG, bank=B, key="aft-trd-",
    tr={"es": os.path.join(os.path.dirname(__file__), "exam_tx_trd_es.json"), "zh": os.path.join(os.path.dirname(__file__), "exam_tx_trd_zh.json")},
    areas=AREAS, tx=TX, labels=LABELS, titles_mock={"a": {"en": "Mock exam: tradesman written (85 questions)", "es": "Examen de prueba: escrito de tradesman (85 preguntas)", "zh": "模拟考试：Tradesman 笔试（85 题）"}},
    mocks=["a"], **{"pass": 70},
    titles={"en": "Texas Tradesman Plumber Practice Test (IRC, Free)",
            "es": "Examen de práctica Tradesman Plumber de Texas (TSBPE, IRC)",
            "zh": "德州 Tradesman 水管工执照考试练习"},
    qtitles={"en": "Texas Tradesman Plumber Practice Questions (IRC)",
             "es": "Preguntas y respuestas de práctica Tradesman Plumber de Texas",
             "zh": "德州 Tradesman 水管工练习题和答案"},
    desc=f"Free Texas tradesman plumber-limited (TSBPE) practice test: {N} IRC and Texas law questions with answers and a timed 85-question mock exam. EN, ES, ZH.",
    qdesc=f"All {N} Texas tradesman plumber-limited practice questions with answers and explanations, checked against the 2018 and 2021 IRC.",
    sources=[("TSBPE: tradesman plumber-limited license", "https://tsbpe.texas.gov/license-types/tradesman/"),
             ("Pearson VUE: TSBPE candidate handbook", "https://www.pearsonvue.com/us/en/tsbpe.html"),
             ("TSBPE: rule 367.2 amendment (2021 codes)", "https://tsbpe.texas.gov/proposedruleamendments/"),
             ("2018 International Residential Code", "https://codes.iccsafe.org/content/IRC2018P6"),
             ("2021 International Residential Code", "https://codes.iccsafe.org/content/IRC2021P2"),
             ("Texas Occupations Code ch. 1301", "https://statutes.capitol.texas.gov/Docs/OC/htm/OC.1301.htm")],
    bankfile="tx-trd-bank.js", totals=("85", ""), jsrc="exam-prep-trd",
    about="Texas tradesman plumber-limited license exam (TSBPE)",
    family=[("texas-tradesman-plumber", {"en": "Tradesman", "es": "Tradesman", "zh": "Tradesman"}), ("texas-journeyman-plumber", {"en": "Journeyman (IPC)", "es": "Journeyman (IPC)", "zh": "Journeyman（IPC）"}), ("texas-journeyman-plumber-upc", {"en": "Journeyman (UPC)", "es": "Journeyman (UPC)", "zh": "Journeyman（UPC）"})],
    eyebrow="TSBPE · Pearson VUE · IRC", guide_href="/guides/texas-plumbing-license",
)

if __name__ == "__main__":
    GEN.build(CFG)
