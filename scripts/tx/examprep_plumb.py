#!/usr/bin/env python3
"""Texas Journeyman Plumber (TSBPE) written-exam practice pages: /exam-prep/texas-journeyman-plumber (+ -questions). Bank: exam_tx_plumb.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import exam_tx_plumb as B
import examprep_gen as GEN

SLUG = "texas-journeyman-plumber"
N = len(B.Q)
NK = sum(1 for x in B.Q if x["p"] == "k"); NC = N - NK
# PSI/Pearson publishes topic areas but no weights; this mix is our own choice (stated on the page).
OUT = {"1": 12, "2": 10, "3": 10, "4": 14, "5": 16, "6": 12, "7": 8, "8": 12, "9": 6}
assert sum(OUT.values()) == 100
B.OUTLINE = {"a": OUT}
B.MOCK = {"a": {"n": 100, "min": 120, "areas": list(OUT)}}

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
  "crumb": "Texas", "h1s": "Texas Journeyman Plumber Practice Test",
  "sub": f"Free practice for the TSBPE journeyman plumber written exam (IPC and IFGC path): {N} questions with answers and a timed 100-question mock exam.",
  "chips": ["100 questions · 120 min", "70% to pass", "Closed book", "IPC · IFGC · Texas law"],
  "lead": f"Free practice for the written part of the Texas journeyman plumber exam: <b>{NK} knowledge</b> and <b>{NC} calculation</b> questions in all nine exam topics, each with the answer and a plain explanation. Code values were checked in both the 2018 and the 2021 International Plumbing Code, so the questions hold under both editions. Texas law questions come from Occupations Code chapter 1301.",
  "facts_h": "The exam at a glance",
  "facts": [("Who gives it", "Texas State Board of Plumbing Examiners (TSBPE). Written exam on computer at Pearson VUE; practical exam at TSBPE sites in Austin and Waco"),
            ("Written exam", "100 multiple-choice questions, 120 minutes, 70% to pass. Closed book: no code book in the room"),
            ("Practical exam", "Six tasks in 240 minutes: joining PVC, copper, steel and cast iron; spotting correct and incorrect water heater installs; designing and building a two-story DWV system in a scale model"),
            ("Codes", "Study the IPC with the IFGC, or the UPC. Texas has used the 2018 editions; a rule moving to the 2021 editions was listed as adopted in the Texas Register of November 13, 2026; confirm with TSBPE when it takes effect and which edition your exam uses"),
            ("Topics", "Definitions, general regulations, fixtures, water heaters, water supply, sanitary drainage, vents, traps, fuel gas, plus Texas plumbing law and rules"),
            ("Retakes", "Up to 5 written attempts within 1 year, with waits of 30, 60 and then 90 days after failures"),
            ("Who can test", "8,000 hours of plumbing work as a registered apprentice plus 48 hours of approved training (or an approved apprenticeship)"),
            ("Language", "Computer exam in English; a Spanish written exam can be requested in Austin")],
  "facts_note": "From the Pearson VUE TSBPE candidate handbook and review course, TSBPE pages and Texas Occupations Code ch. 1301, checked December 2026. Fees and rules change: check TSBPE before you apply.",
  "outline_h": "Topics in our mock exam", "th": ["Topic", "Questions"],
  "outline_note": "TSBPE lists the topics but not how many questions each has. This is our own mix for practice.",
  "tips_h": "How to pass: tips that work",
  "tips": ["<b>It is closed book.</b> You must remember the numbers: slopes, trap distances, fixture units, test pressures and clearances.",
           "<b>Slope:</b> 1/4 in. per ft for 2-1/2 in. and smaller drains, 1/8 in. for 3 to 6 in., 1/16 in. for 8 in. and larger.",
           "<b>Trap to vent:</b> 1-1/4 in. trap 5 ft, 1-1/2 in. 6 ft, 2 in. 8 ft, 3 in. 12 ft, 4 in. 16 ft. Trap seal 2 to 4 in.",
           "<b>Water heaters:</b> T&amp;P set no higher than 210 °F and 150 psi, discharge full size to an air gap in the same room, pan at least 1-1/2 in. deep with a 3/4 in. drain.",
           "<b>Tests:</b> DWV air test 5 psi for 15 minutes (never air-test plastic), water supply at working pressure or 50 psi air, gas test 1-1/2 times working pressure and at least 3 psig.",
           "<b>Practice the practical too.</b> The written exam is only half; build DWV models and joints before test day."],
  "list_a": "See all journeyman plumber questions with answers →",
  "guide": "Texas plumbing license guide →",
  "cta_t": "Licensed plumber in Houston?", "cta_b": "Sign up once. We call you when a job fits your license and pay. Free for workers.", "cta": "Sign up free",
  "disc": "ConstructionExam.org is an independent study site. This practice test is not affiliated with or endorsed by TSBPE, Pearson VUE, ICC or IAPMO. All questions are original practice questions written from public information, not actual or recalled exam questions. Code answers cite section numbers only; check every requirement in your own code book.",
  "q_h1": "Texas Journeyman Plumber Practice Questions and Answers",
  "q_lead": f"All {N} journeyman plumber practice questions with the correct answer and an explanation. Try them first in the <a href=\"/exam-prep/{SLUG}\">practice test and timed mock exam</a>.",
  "q_part": {"k": "Knowledge questions", "c": "Calculation questions"}, "show": "Show answer", "answer": "Answer", "ref": "Source", "back": "← Practice test",
 },
 "es": {
  "crumb": "Texas", "h1s": "Examen de práctica para Journeyman Plumber en Texas",
  "sub": f"Práctica gratis para el examen escrito de journeyman plumber de TSBPE (ruta IPC e IFGC): {N} preguntas con respuestas y un examen de prueba de 100 preguntas con tiempo.",
  "chips": ["100 preguntas · 120 min", "70% para aprobar", "Sin libro", "IPC · IFGC · ley de Texas"],
  "lead": f"Práctica gratis para la parte escrita del examen de journeyman plumber en Texas: <b>{NK} preguntas de conocimiento</b> y <b>{NC} de cálculo</b> en los nueve temas del examen, cada una con la respuesta y una explicación sencilla. Los valores del código se revisaron en el IPC 2018 y en el 2021, así que las preguntas valen con las dos ediciones. Las preguntas de ley vienen del Código de Ocupaciones, capítulo 1301.",
  "facts_h": "El examen en breve",
  "facts": [("Quién lo da", "La Junta Estatal de Examinadores de Plomería de Texas (TSBPE). Examen escrito en computadora en Pearson VUE; examen práctico en las sedes de TSBPE en Austin y Waco"),
            ("Examen escrito", "100 preguntas de opción múltiple, 120 minutos, 70% para aprobar. Sin libro: no se permite el código en la sala"),
            ("Examen práctico", "Seis tareas en 240 minutos: unir PVC, cobre, acero y hierro fundido; identificar instalaciones de calentador correctas e incorrectas; diseñar y armar un sistema DWV de dos pisos en un modelo a escala"),
            ("Códigos", "Estudie el IPC con el IFGC, o el UPC. Texas ha usado las ediciones 2018; una regla para pasar a las ediciones 2021 apareció como adoptada en el Texas Register del 13 de noviembre de 2026; confirme con TSBPE cuándo entra en vigor y qué edición usa su examen"),
            ("Temas", "Definiciones, reglas generales, muebles sanitarios, calentadores de agua, suministro de agua, drenaje sanitario, ventilación, trampas, gas combustible, y la ley y reglas de plomería de Texas"),
            ("Repetir", "Hasta 5 intentos del escrito en 1 año, con esperas de 30, 60 y luego 90 días después de reprobar"),
            ("Quién puede presentarlo", "8,000 horas de trabajo como aprendiz registrado más 48 horas de capacitación aprobada (o un programa de aprendizaje aprobado)"),
            ("Idioma", "Examen en computadora en inglés; se puede pedir un examen escrito en español en Austin")],
  "facts_note": "Según el manual del candidato y el curso de repaso de Pearson VUE para TSBPE, las páginas de TSBPE y el Código de Ocupaciones de Texas cap. 1301, revisado en diciembre de 2026. Las cuotas y reglas cambian: revise TSBPE antes de solicitar.",
  "outline_h": "Temas de nuestro examen de prueba", "th": ["Tema", "Preguntas"],
  "outline_note": "TSBPE publica los temas pero no cuántas preguntas tiene cada uno. Esta es nuestra propia mezcla para practicar.",
  "tips_h": "Cómo aprobar: consejos que funcionan",
  "tips": ["<b>Es sin libro.</b> Tiene que recordar los números: pendientes, distancias de trampa a ventila, unidades de descarga, presiones de prueba y espacios libres.",
           "<b>Pendiente:</b> 1/4 pulg. por pie para drenajes de 2-1/2 pulg. y menores, 1/8 pulg. para 3 a 6 pulg., 1/16 pulg. para 8 pulg. y mayores.",
           "<b>Trampa a ventila:</b> trampa de 1-1/4 pulg. 5 pies, 1-1/2 pulg. 6 pies, 2 pulg. 8 pies, 3 pulg. 12 pies, 4 pulg. 16 pies. Sello de trampa de 2 a 4 pulg.",
           "<b>Calentadores:</b> válvula T&amp;P a no más de 210 °F y 150 psi, descarga de tamaño completo a un espacio de aire en el mismo cuarto, charola de al menos 1-1/2 pulg. de fondo con drenaje de 3/4 pulg.",
           "<b>Pruebas:</b> prueba de aire del DWV a 5 psi por 15 minutos (nunca con aire en plástico), agua a la presión de trabajo o aire a 50 psi, gas a 1-1/2 veces la presión de trabajo y al menos 3 psig.",
           "<b>Practique también el práctico.</b> El escrito es solo la mitad; arme modelos DWV y uniones antes del examen."],
  "list_a": "Ver todas las preguntas de journeyman plumber con respuestas →",
  "guide": "Guía de la licencia de plomería en Texas →",
  "cta_t": "¿Plomero con licencia en Houston?", "cta_b": "Regístrese una vez. Le llamamos cuando haya un trabajo que le convenga. Gratis para trabajadores.", "cta": "Regístrese gratis",
  "disc": "ConstructionExam.org es un sitio de estudio independiente. Este examen de práctica no está afiliado ni respaldado por TSBPE, Pearson VUE, ICC ni IAPMO. Todas las preguntas son originales, escritas con información pública; no son preguntas reales ni recordadas del examen. Las respuestas del código citan solo números de sección; verifique cada requisito en su propio libro.",
  "q_h1": "Preguntas y respuestas de práctica para Journeyman Plumber en Texas",
  "q_lead": f"Las {N} preguntas de práctica de journeyman plumber con la respuesta correcta y una explicación. Pruébelas primero en el <a href=\"/exam-prep/{SLUG}#es\">examen de práctica y el examen con tiempo</a>.",
  "q_part": {"k": "Preguntas de conocimiento", "c": "Preguntas de cálculo"}, "show": "Ver respuesta", "answer": "Respuesta", "ref": "Fuente", "back": "← Examen de práctica",
 },
 "zh": {
  "crumb": "德州", "h1s": "德州水管工（Journeyman Plumber）执照考试练习",
  "sub": f"TSBPE 水管工（Journeyman）笔试免费练习（IPC 和 IFGC 方向）：{N} 道题附答案，还有 100 题的限时模拟考试。",
  "chips": ["100 题 · 120 分钟", "70 分及格", "闭卷", "IPC · IFGC · 德州法律"],
  "lead": f"德州水管工（Journeyman Plumber）执照笔试部分免费练习：覆盖九个考点，<b>知识题 {NK} 道</b>、<b>计算题 {NC} 道</b>，每题都有答案和通俗解析。规范数值在 2018 版和 2021 版 IPC 里都核对过，所以无论考试用哪一版，这些题都成立。法律题依据德州职业法典第 1301 章。",
  "facts_h": "考试概况",
  "facts": [("谁来考", "德州水管工考试委员会（TSBPE）。笔试在 Pearson VUE 考点用电脑考；实操在 TSBPE 的奥斯汀和韦科考点考"),
            ("笔试", "100 道单选题，120 分钟，70 分及格。闭卷：考场里不能带规范书"),
            ("实操", "240 分钟六项：PVC、铜管、钢管、铸铁管的连接；辨认热水器安装对错；在缩尺模型上设计并安装两层楼的排水通气（DWV）系统"),
            ("规范", "可以学 IPC 加 IFGC，也可以学 UPC。德州一直采用 2018 版；改用 2021 版的规则已列入 2026 年 11 月 13 日德州公报（Texas Register）的正式通过部分，考前请向 TSBPE 确认何时生效、考试用哪一版"),
            ("考点", "定义、通用规定、卫生器具、热水器、给水、排水、通气、存水弯、燃气，加上德州水管工法律和规章"),
            ("补考", "一年内笔试最多考 5 次；没过要等 30 天、60 天，之后每次 90 天"),
            ("报考条件", "作为注册学徒做满 8,000 小时，加 48 小时批准的培训（或参加批准的学徒计划）"),
            ("语言", "电脑考试是英文；可以申请在奥斯汀考西班牙文笔试")],
  "facts_note": "依据 Pearson VUE 的 TSBPE 考生手册和复习课程、TSBPE 网站以及德州职业法典第 1301 章，2026 年 12 月核对。费用和规定会变，申请前请到 TSBPE 核对。",
  "outline_h": "我们模考里的考点", "th": ["考点", "题数"],
  "outline_note": "TSBPE 只公布考点，没公布每个考点考几题。这是我们自己定的练习比例。",
  "tips_h": "怎么考过：管用的方法",
  "tips": ["<b>闭卷考试。</b>数字必须记住：坡度、存水弯到通气管的距离、排水当量（dfu）、试压压力和间距。",
           "<b>坡度：</b>2-1/2 英寸及以下的排水管每英尺 1/4 英寸，3 到 6 英寸每英尺 1/8 英寸，8 英寸及以上每英尺 1/16 英寸。",
           "<b>存水弯到通气管：</b>1-1/4 英寸存水弯 5 英尺，1-1/2 英寸 6 英尺，2 英寸 8 英尺，3 英寸 12 英尺，4 英寸 16 英尺。水封 2 到 4 英寸。",
           "<b>热水器：</b>温压阀（T&amp;P）设定不超过 210 °F 和 150 psi，排放管全口径排到同一房间的空气隙，接水盘至少 1-1/2 英寸深、3/4 英寸排水管。",
           "<b>试压：</b>排水通气系统气压试验 5 psi 保持 15 分钟（塑料管不能用气压试），给水按工作压力水压或 50 psi 气压，燃气按工作压力的 1.5 倍且不低于 3 psig。",
           "<b>实操也要练。</b>笔试只是一半，考前要多练 DWV 模型和管道连接。"],
  "list_a": "查看水管工全部题目和答案 →",
  "guide": "德州水管工执照指南 →",
  "cta_t": "在休斯顿、有执照的水管工？", "cta_b": "登记一次就行。有合适的工作我们打电话给你。工人免费。", "cta": "免费报名",
  "disc": "ConstructionExam.org 是独立的备考学习网站。本练习题与 TSBPE、Pearson VUE、ICC、IAPMO 没有任何关联，也未经其认可。全部题目都是根据公开资料原创编写的练习题，不是考试真题或回忆题。规范类答案只引用条款号，每条要求请用你自己的规范书核对。",
  "q_h1": "德州水管工（Journeyman）练习题和答案",
  "q_lead": f"全部 {N} 道水管工练习题，附正确答案和解析。建议先在<a href=\"/exam-prep/{SLUG}#zh\">练习和限时模拟考试</a>里做一遍。",
  "q_part": {"k": "知识题", "c": "计算题"}, "show": "显示答案", "answer": "答案", "ref": "出处", "back": "← 返回练习",
 },
}

CFG = dict(
    slug=SLUG, bank=B, key="aft-plb-",
    tr={"es": os.path.join(os.path.dirname(__file__), "exam_tx_plumb_es.json"), "zh": os.path.join(os.path.dirname(__file__), "exam_tx_plumb_zh.json")},
    areas=AREAS, tx=TX, labels=LABELS, titles_mock={"a": {"en": "Mock exam: journeyman written (100 questions)", "es": "Examen de prueba: escrito de journeyman (100 preguntas)", "zh": "模拟考试：水管工笔试（100 题）"}},
    mocks=["a"], **{"pass": 70},
    titles={"en": "Texas Journeyman Plumber Practice Test (IPC, Free)",
            "es": "Examen de práctica Journeyman Plumber de Texas (TSBPE)",
            "zh": "德州水管工（Journeyman）执照考试练习"},
    qtitles={"en": "Texas Journeyman Plumber Practice Questions (IPC)",
             "es": "Preguntas y respuestas de práctica Journeyman Plumber de Texas",
             "zh": "德州水管工练习题和答案"},
    desc=f"Free Texas journeyman plumber (TSBPE) practice test, IPC path: {N} questions with answers and a timed 100-question mock exam. English, Spanish, Chinese.",
    qdesc=f"All {N} Texas journeyman plumber practice questions with answers and explanations, checked against the 2018 and 2021 IPC.",
    sources=[("TSBPE: license types and exams", "https://tsbpe.texas.gov/"),
             ("Pearson VUE: TSBPE candidate handbook", "https://www.pearsonvue.com/us/en/tsbpe.html"),
             ("TSBPE: rule 367.2 amendment (2021 codes)", "https://tsbpe.texas.gov/proposedruleamendments/"),
             ("2021 International Plumbing Code", "https://codes.iccsafe.org/content/IPC2021P2"),
             ("2018 International Plumbing Code", "https://codes.iccsafe.org/content/IPC2018"),
             ("Texas Occupations Code ch. 1301", "https://statutes.capitol.texas.gov/Docs/OC/htm/OC.1301.htm")],
    bankfile="tx-plumb-bank.js", totals=("100", ""), jsrc="exam-prep-plumb",
    about="Texas journeyman plumber license exam (TSBPE)",
    family=[("texas-tradesman-plumber", {"en": "Tradesman", "es": "Tradesman", "zh": "Tradesman"}), (SLUG, {"en": "Journeyman (IPC)", "es": "Journeyman (IPC)", "zh": "Journeyman（IPC）"}), ("texas-journeyman-plumber-upc", {"en": "Journeyman (UPC)", "es": "Journeyman (UPC)", "zh": "Journeyman（UPC）"})],
    eyebrow="TSBPE · Pearson VUE · IPC / IFGC", guide_href="/guides/texas-plumbing-license",
)

if __name__ == "__main__":
    GEN.build(CFG)
