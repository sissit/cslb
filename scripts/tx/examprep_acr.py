#!/usr/bin/env python3
"""Texas TDLR ACR (HVAC) license practice pages: /exam-prep/texas-hvac-acr-license (+ -questions). Bank: exam_tx_acr.py."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import exam_tx_acr as B
import examprep_gen as GEN

SLUG = "texas-hvac-acr-license"
N = len(B.Q)
NK = sum(1 for x in B.Q if x["p"] == "k"); NC = N - NK

# PSI candidate bulletin 5994 (updated 7/9/2026): scored questions per subject area.
# Columns: Env A, Env B, Com A, Com B, Certified Technician. "Testing, Diagnostics and Service" (27) on the CT exam is split 14/13
# between our Service (10) and Testing (11) areas.
ROWS = {  # area: [EnvA, EnvB, ComA, ComB, CT]
    "1": [18, 15, 6, 5, 0], "2": [6, 5, 10, 8, 9], "3": [6, 5, 3, 3, 3], "4": [6, 5, 14, 11, 6], "5": [14, 12, 12, 10, 0],
    "6": [11, 9, 20, 17, 0], "7": [6, 5, 11, 9, 3], "8": [6, 5, 10, 8, 9], "9": [6, 5, 7, 6, 3], "10": [12, 10, 11, 9, 14],
    "11": [12, 10, 6, 5, 13], "12": [6, 5, 6, 5, 0], "13": [6, 5, 2, 2, 0], "14": [5, 4, 2, 2, 0],
}
COLS = ["ea", "eb", "ca", "cb", "ct"]
OUTLINE = {m: {a: ROWS[a][i] for a in ROWS if ROWS[a][i]} for i, m in enumerate(COLS)}
for m, n in zip(COLS, (120, 100, 120, 100, 60)):
    assert sum(OUTLINE[m].values()) == n, m
MIN = {"ea": 230, "eb": 170, "ca": 230, "cb": 170, "ct": 112}
B.OUTLINE = OUTLINE
B.MOCK = {m: {"n": sum(OUTLINE[m].values()), "min": MIN[m], "areas": list(OUTLINE[m])} for m in COLS}

AREAS = {
 "en": {"1": "Air distribution", "2": "Basic refrigeration components", "3": "Combustion air", "4": "Controls",
        "5": "Equipment requirements and design", "6": "HVACR systems", "7": "Piping", "8": "Refrigeration principles",
        "9": "Safety", "10": "Service", "11": "Testing", "12": "Texas laws and rules", "13": "Ventilation", "14": "Venting"},
 "es": {"1": "Distribución de aire", "2": "Componentes básicos de refrigeración", "3": "Aire de combustión", "4": "Controles",
        "5": "Requisitos y diseño de equipos", "6": "Sistemas HVACR", "7": "Tuberías", "8": "Principios de refrigeración",
        "9": "Seguridad", "10": "Servicio", "11": "Pruebas", "12": "Leyes y reglas de Texas", "13": "Ventilación", "14": "Ventilación de gases (venting)"},
 "zh": {"1": "送风系统（air distribution）", "2": "制冷基本部件", "3": "燃烧空气（combustion air）", "4": "控制",
        "5": "设备要求与设计", "6": "暖通制冷系统（HVACR systems）", "7": "管道", "8": "制冷原理",
        "9": "安全", "10": "维修（service）", "11": "测试（testing）", "12": "德州法律和规章", "13": "通风（ventilation）", "14": "排烟和排气（venting）"},
}
MOCK_TITLES = {
 "ct": {"en": "Mock exam: Certified Technician", "es": "Examen de prueba: Técnico Certificado", "zh": "模拟考试：认证技工（Certified Technician）"},
 "ea": {"en": "Mock exam: Environmental Air, Class A", "es": "Examen de prueba: Aire Ambiental, Clase A", "zh": "模拟考试：环境空调（Environmental）A 类"},
 "eb": {"en": "Mock exam: Environmental Air, Class B", "es": "Examen de prueba: Aire Ambiental, Clase B", "zh": "模拟考试：环境空调（Environmental）B 类"},
 "ca": {"en": "Mock exam: Commercial Refrigeration, Class A", "es": "Examen de prueba: Refrigeración Comercial, Clase A", "zh": "模拟考试：商业制冷（Commercial Refrigeration）A 类"},
 "cb": {"en": "Mock exam: Commercial Refrigeration, Class B", "es": "Examen de prueba: Refrigeración Comercial, Clase B", "zh": "模拟考试：商业制冷（Commercial Refrigeration）B 类"},
}
LABELS = {
 "en": {"k": "Knowledge", "c": "Calculations", "mockinfo": "{n} questions · {m} minutes · 70% to pass (like the real PSI exam)",
        "mocknote": "Questions are drawn in the same topic mix as the PSI outline. Answers are shown after you submit.",
        "ref": "Source:", "check": "Typical field value: check the manufacturer's data."},
 "es": {"k": "Conocimiento", "c": "Cálculos", "mockinfo": "{n} preguntas · {m} minutos · 70% para aprobar (como el examen real de PSI)",
        "mocknote": "Las preguntas siguen la misma mezcla de temas del programa de PSI. Las respuestas se muestran al entregar.",
        "ref": "Fuente:", "check": "Valor típico de campo: revise los datos del fabricante."},
 "zh": {"k": "知识题", "c": "计算题", "mockinfo": "{n} 题 · {m} 分钟 · 70 分及格（和 PSI 真考一样）",
        "mocknote": "按 PSI 考试大纲的考点比例抽题。交卷后才显示答案。",
        "ref": "出处：", "check": "这是现场常见数值，请以厂家资料为准。"},
}

TX = {
 "en": {
  "crumb": "Texas", "h1s": "Texas HVAC (ACR) License Practice Test",
  "sub": f"Free practice for the TDLR air conditioning and refrigeration exams given by PSI: {N} questions with answers, plus timed mock exams for Certified Technician, Environmental and Commercial Class A and B.",
  "chips": ["5 PSI exams", "70% to pass", "Open book", "2024 IMC · IFGC · UMC"],
  "lead": f"Free practice for the Texas ACR exams: <b>{NK} knowledge</b> and <b>{NC} calculation</b> questions across all 14 PSI subject areas, each with the answer and a plain explanation. Code questions were checked against the 2024 IMC and IFGC, the Texas law and TDLR rules, and OSHA Part 1904. A few questions use typical field values and say so.",
  "facts_h": "The exams at a glance",
  "facts": [("Who gives them", "PSI, for the Texas Department of Licensing and Regulation (TDLR)"),
            ("Contractor exams", "Environmental Air or Commercial Refrigeration, Class A or Class B. Class A: 120 scored questions, 230 minutes, $74. Class B: 100 questions, 170 minutes, $60 (PSI fees)"),
            ("Certified Technician", "60 scored questions, 112 minutes, $60. No Texas law questions"),
            ("Passing score", "70%"),
            ("Codes", "From September 1, 2026: 2024 IMC, 2024 IFGC and 2024 UMC. Do not use code exceptions unless the question tells you to"),
            ("Books", "Open book. Bring your own bound references; permanent tabs only; notes and highlights made before exam day"),
            ("Class A vs B", "Class B is limited to 25 tons cooling or 1.5 million Btu/h heating output; Class A has no size limit (Tex. Occ. Code 1302.253)"),
            ("Who can test", "Contractor: 48 months of experience under a licensed contractor in the past 72 months, or certified technician for 12 months plus 36 months in the past 48. Certified technician: 24 months of experience or an approved training program")],
  "facts_note": "From the PSI candidate bulletin (updated July 9, 2026), Tex. Occ. Code ch. 1302 and TDLR. Fees and rules can change: check PSI and TDLR before you schedule.",
  "outline_h": "What is on each exam (scored questions per topic)", "th": ["Topic"],
  "outline_note": "EA/EB = Environmental Air Class A/B, CA/CB = Commercial Refrigeration Class A/B, CT = Certified Technician. PSI lists the technician exam's 27 \"testing, diagnostics and service\" questions as one topic; we split them between Service and Testing.",
  "tips_h": "How to pass: tips that work",
  "tips": ["<b>Tab your code books before exam day.</b> The IMC chapters on access (306), condensate (307), ducts (6), exhaust and dryer ducts (5) and refrigeration (11), and IFGC combustion air (304), gas piping (4) and venting (5) come up again and again.",
           "<b>Know the formulas cold.</b> Sensible heat = 1.08 × CFM × ΔT, latent = 0.68 × CFM × Δgrains, total = 4.5 × CFM × Δh, water = 500 × gpm × ΔT, 1 ton = 12,000 Btu/h, psia = psig + 14.7.",
           "<b>Superheat and subcooling.</b> Superheat = suction line temperature − saturation temperature. Subcooling = saturation temperature − liquid line temperature. Learn what high and low readings mean.",
           "<b>Combustion air by the numbers.</b> 50 cu ft per 1,000 Btu/h indoors; outdoor openings 1 sq in per 4,000 (direct or vertical), 2,000 (horizontal) or 3,000 (one opening) Btu/h.",
           "<b>Do not skip Texas law.</b> It is only 5 or 6 questions on the contractor exams, but they are easy points: Class A/B limits, vehicle lettering, advertising, invoices, records and insurance.",
           "<b>Follow the PSI rule on exceptions.</b> If the question does not say \"exception\", use the main rule."],
  "list_a": "See all HVAC (ACR) questions with answers →",
  "guide": "Texas HVAC license guide →",
  "cta_t": "Licensed HVAC tech or contractor in Houston?", "cta_b": "Sign up once. We call you when a job fits your license and pay. Free for workers.", "cta": "Sign up free",
  "disc": "ConstructionExam.org is an independent study site. This practice test is not affiliated with or endorsed by TDLR, PSI, ICC or IAPMO. All questions are original practice questions written from public information, not actual or recalled exam questions. Code answers cite section numbers only; check every requirement in your own code books.",
  "q_h1": "Texas HVAC (ACR) License Practice Questions and Answers",
  "q_lead": f"All {N} Texas ACR practice questions with the correct answer and an explanation. Try them first in the <a href=\"/exam-prep/{SLUG}\">practice test and timed mock exams</a>.",
  "q_part": {"k": "Knowledge questions", "c": "Calculation questions"}, "show": "Show answer", "answer": "Answer", "ref": "Source", "back": "← Practice test",
 },
 "es": {
  "crumb": "Texas", "h1s": "Examen de práctica para la licencia de HVAC (ACR) en Texas",
  "sub": f"Práctica gratis para los exámenes de aire acondicionado y refrigeración de TDLR que da PSI: {N} preguntas con respuestas y exámenes de prueba con tiempo para Técnico Certificado, Ambiental y Comercial Clase A y B.",
  "chips": ["5 exámenes de PSI", "70% para aprobar", "Libro abierto", "IMC · IFGC · UMC 2024"],
  "lead": f"Práctica gratis para los exámenes ACR de Texas: <b>{NK} preguntas de conocimiento</b> y <b>{NC} de cálculo</b> en las 14 áreas de PSI, cada una con la respuesta y una explicación sencilla. Las preguntas del código se revisaron con el IMC y el IFGC 2024, la ley y las reglas de TDLR y la Parte 1904 de OSHA. Algunas usan valores típicos de campo y lo indican.",
  "facts_h": "Los exámenes en breve",
  "facts": [("Quién los da", "PSI, para el Departamento de Licencias y Regulación de Texas (TDLR)"),
            ("Exámenes de contratista", "Aire Ambiental o Refrigeración Comercial, Clase A o Clase B. Clase A: 120 preguntas calificadas, 230 minutos, $74. Clase B: 100 preguntas, 170 minutos, $60 (cuotas de PSI)"),
            ("Técnico Certificado", "60 preguntas calificadas, 112 minutos, $60. Sin preguntas de ley de Texas"),
            ("Para aprobar", "70%"),
            ("Códigos", "Desde el 1 de septiembre de 2026: IMC 2024, IFGC 2024 y UMC 2024. No use excepciones del código a menos que la pregunta lo diga"),
            ("Libros", "Libro abierto. Lleve sus propias referencias encuadernadas; solo pestañas permanentes; notas y subrayado hechos antes del examen"),
            ("Clase A o B", "La Clase B se limita a 25 toneladas de enfriamiento o 1.5 millones de Btu/h de calefacción; la Clase A no tiene límite (Código de Ocupaciones 1302.253)"),
            ("Quién puede presentarlo", "Contratista: 48 meses de experiencia bajo un contratista con licencia en los últimos 72, o técnico certificado por 12 meses más 36 meses en los últimos 48. Técnico certificado: 24 meses de experiencia o un programa aprobado")],
  "facts_note": "Según el boletín de PSI (actualizado el 9 de julio de 2026), el Código de Ocupaciones de Texas cap. 1302 y TDLR. Las cuotas y reglas pueden cambiar: revise PSI y TDLR antes de programar.",
  "outline_h": "Qué viene en cada examen (preguntas que cuentan por tema)", "th": ["Tema"],
  "outline_note": "EA/EB = Aire Ambiental Clase A/B, CA/CB = Refrigeración Comercial Clase A/B, CT = Técnico Certificado. PSI cuenta las 27 preguntas de \"pruebas, diagnóstico y servicio\" del técnico como un solo tema; nosotros las dividimos entre Servicio y Pruebas.",
  "tips_h": "Cómo aprobar: consejos que funcionan",
  "tips": ["<b>Ponga pestañas a sus códigos antes del examen.</b> Del IMC: acceso (306), condensado (307), ductos (cap. 6), extracción y ductos de secadora (cap. 5) y refrigeración (cap. 11). Del IFGC: aire de combustión (304), tubería de gas (cap. 4) y ventilación de gases (cap. 5).",
           "<b>Apréndase las fórmulas.</b> Calor sensible = 1.08 × CFM × ΔT, latente = 0.68 × CFM × Δgranos, total = 4.5 × CFM × Δh, agua = 500 × gpm × ΔT, 1 tonelada = 12,000 Btu/h, psia = psig + 14.7.",
           "<b>Sobrecalentamiento y subenfriamiento.</b> Sobrecalentamiento = temperatura de la línea de succión − temperatura de saturación. Subenfriamiento = temperatura de saturación − temperatura de la línea de líquido. Aprenda qué significan las lecturas altas y bajas.",
           "<b>Aire de combustión en números.</b> 50 pies³ por cada 1,000 Btu/h adentro; aberturas al exterior de 1 pulg² por cada 4,000 (directas o verticales), 2,000 (horizontales) o 3,000 (una sola abertura) Btu/h.",
           "<b>No deje la ley de Texas.</b> Son solo 5 o 6 preguntas en los exámenes de contratista, pero son puntos fáciles: límites de Clase A/B, letreros de vehículos, publicidad, facturas, registros y seguro.",
           "<b>Siga la regla de PSI sobre excepciones.</b> Si la pregunta no dice \"excepción\", use la regla principal."],
  "list_a": "Ver todas las preguntas de HVAC (ACR) con respuestas →",
  "guide": "Guía de la licencia de HVAC en Texas →",
  "cta_t": "¿Técnico o contratista de HVAC con licencia en Houston?", "cta_b": "Regístrese una vez. Le llamamos cuando haya un trabajo que le convenga. Gratis para trabajadores.", "cta": "Regístrese gratis",
  "disc": "ConstructionExam.org es un sitio de estudio independiente. Este examen de práctica no está afiliado ni respaldado por TDLR, PSI, ICC ni IAPMO. Todas las preguntas son originales, escritas con información pública; no son preguntas reales ni recordadas del examen. Las respuestas del código citan solo números de sección; verifique cada requisito en sus propios libros.",
  "q_h1": "Preguntas y respuestas de práctica para la licencia de HVAC (ACR) en Texas",
  "q_lead": f"Las {N} preguntas de práctica ACR de Texas con la respuesta correcta y una explicación. Pruébelas primero en el <a href=\"/exam-prep/{SLUG}#es\">examen de práctica y los exámenes con tiempo</a>.",
  "q_part": {"k": "Preguntas de conocimiento", "c": "Preguntas de cálculo"}, "show": "Ver respuesta", "answer": "Respuesta", "ref": "Fuente", "back": "← Examen de práctica",
 },
 "zh": {
  "crumb": "德州", "h1s": "德州暖通（ACR）执照考试练习",
  "sub": f"TDLR 空调制冷执照考试（PSI 承办）免费练习：{N} 道题附答案和解析，还有认证技工、环境空调和商业制冷 A、B 类的限时模拟考试。",
  "chips": ["PSI 5 种考试", "70 分及格", "开卷", "2024 版 IMC · IFGC · UMC"],
  "lead": f"德州暖通制冷（ACR）执照考试免费练习：覆盖 PSI 全部 14 个考点，<b>知识题 {NK} 道</b>、<b>计算题 {NC} 道</b>，每题都有答案和通俗解析。规范类题目对照 2024 版 IMC、IFGC、德州法律和 TDLR 规章、OSHA 1904 部分核对过。少数题用的是现场常见数值，题里会注明。",
  "facts_h": "考试概况",
  "facts": [("谁来考", "PSI，受德州许可和监管厅（TDLR）委托"),
            ("承包商考试", "环境空调（Environmental Air）或商业制冷（Commercial Refrigeration），分 A 类、B 类。A 类：120 道计分题，230 分钟，$74；B 类：100 题，170 分钟，$60（PSI 收费）"),
            ("认证技工（Certified Technician）", "60 道计分题，112 分钟，$60。不考德州法律"),
            ("及格线", "70%"),
            ("规范版本", "2026 年 9 月 1 日起：2024 版 IMC、IFGC、UMC。题目没要求就不用规范的例外条款"),
            ("带书", "开卷。自带装订好的参考书，只能用永久书签；笔记和划线要在考前做好"),
            ("A 类和 B 类", "B 类限 25 冷吨以下，或制热输出 150 万 Btu/h 以下；A 类不限规模（德州职业法典 1302.253）"),
            ("报考条件", "承包商：过去 72 个月内在持照承包商手下干满 48 个月；或持认证技工证满 12 个月，并在过去 48 个月内干满 36 个月。认证技工：24 个月经验，或读完批准的培训课程")],
  "facts_note": "依据 PSI 考生公告（2026 年 7 月 9 日更新）、德州职业法典第 1302 章和 TDLR。费用和规定可能变化，预约前请到 PSI 和 TDLR 核对。",
  "outline_h": "每种考试考什么（各考点计分题数）", "th": ["考点"],
  "outline_note": "EA/EB = 环境空调 A/B 类，CA/CB = 商业制冷 A/B 类，CT = 认证技工。PSI 把认证技工考试的 27 道“测试、诊断和维修”题算一个考点，我们把它们分到“维修”和“测试”两个考点里。",
  "tips_h": "怎么考过：管用的方法",
  "tips": ["<b>考前给规范书贴好书签。</b>IMC 的检修通道（306）、冷凝水（307）、风管（第 6 章）、排风和干衣机排气（第 5 章）、制冷（第 11 章），IFGC 的燃烧空气（304）、燃气管道（第 4 章）、排烟（第 5 章），这些反复考。",
           "<b>公式要背熟。</b>显热 = 1.08 × CFM × ΔT，潜热 = 0.68 × CFM × Δ含湿量（grains），全热 = 4.5 × CFM × Δh，水 = 500 × gpm × ΔT，1 冷吨 = 12,000 Btu/h，psia = psig + 14.7。",
           "<b>过热度和过冷度。</b>过热度 = 吸气管温度 − 饱和温度；过冷度 = 饱和温度 − 液管温度。读数偏高偏低分别说明什么，要弄懂。",
           "<b>燃烧空气记数字。</b>室内取风每 1,000 Btu/h 要 50 立方英尺空间；室外开口每 4,000 Btu/h 1 平方英寸（直通或竖向风管）、2,000（水平风管）、3,000（单开口）。",
           "<b>德州法律别放弃。</b>承包商考试只有 5 到 6 题，但很好拿分：A/B 类规模限制、车身标字、广告、发票、记录保存、保险。",
           "<b>按 PSI 的规定处理例外。</b>题目没说“例外”，就按主条款答。"],
  "list_a": "查看暖通（ACR）全部题目和答案 →",
  "guide": "德州暖通执照指南 →",
  "cta_t": "在休斯顿、有执照的暖通技工或承包商？", "cta_b": "登记一次就行。有合适的工作我们打电话给你。工人免费。", "cta": "免费报名",
  "disc": "ConstructionExam.org 是独立的备考学习网站。本练习题与 TDLR、PSI、ICC、IAPMO 没有任何关联，也未经其认可。全部题目都是根据公开资料原创编写的练习题，不是考试真题或回忆题。规范类答案只引用条款号，每条要求请用你自己的规范书核对。",
  "q_h1": "德州暖通（ACR）执照练习题和答案",
  "q_lead": f"全部 {N} 道德州 ACR 练习题，附正确答案和解析。建议先在<a href=\"/exam-prep/{SLUG}#zh\">练习和限时模拟考试</a>里做一遍。",
  "q_part": {"k": "知识题", "c": "计算题"}, "show": "显示答案", "answer": "答案", "ref": "出处", "back": "← 返回练习",
 },
}
COLNAMES = {l: ["EA", "EB", "CA", "CB", "CT"] for l in ("en", "es", "zh")}

CFG = dict(
    slug=SLUG, bank=B, key="aft-acr-",
    tr={"es": os.path.join(os.path.dirname(__file__), "exam_tx_acr_es.json"), "zh": os.path.join(os.path.dirname(__file__), "exam_tx_acr_zh.json")},
    areas=AREAS, tx=TX, labels=LABELS, titles_mock=MOCK_TITLES, mocks=["ct", "ea", "eb", "ca", "cb"], **{"pass": 70},
    titles={"en": "Texas HVAC (ACR) License Practice Test (Free)",
            "es": "Examen de práctica para la licencia de HVAC (ACR) en Texas",
            "zh": "德州暖通（ACR）执照考试练习"},
    qtitles={"en": "Texas HVAC (ACR) Practice Questions and Answers",
             "es": "Preguntas y respuestas de práctica ACR de Texas",
             "zh": "德州暖通（ACR）执照练习题和答案"},
    desc=f"Free Texas ACR (HVAC) license practice test: {N} questions with answers and timed mock exams for Technician, Class A and Class B. English, Spanish, Chinese.",
    qdesc=f"All {N} Texas ACR license practice questions with answers and explanations, checked against the 2024 IMC and IFGC and TDLR rules.",
    sources=[("PSI: Texas ACR candidate information bulletin", "https://test-takers.psiexams.com/api/content/bulletin/5994"),
             ("TDLR: Air conditioning and refrigeration", "https://www.tdlr.texas.gov/acr/acr.htm"),
             ("Texas Occupations Code ch. 1302", "https://statutes.capitol.texas.gov/Docs/OC/htm/OC.1302.htm"),
             ("2024 International Mechanical Code", "https://codes.iccsafe.org/content/IMC2024P1"),
             ("2024 International Fuel Gas Code", "https://codes.iccsafe.org/content/IFGC2024P1"),
             ("OSHA 29 CFR Part 1904 (eCFR)", "https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XVII/part-1904")],
    bankfile="tx-acr-bank.js", totals=("", ""), jsrc="exam-prep-acr",
    about="Texas TDLR air conditioning and refrigeration contractor and technician exams",
    family=[(SLUG, {"en": "HVAC (ACR)", "es": "HVAC (ACR)", "zh": "暖通（ACR）"})],
    eyebrow="TDLR · PSI · 2024 IMC / IFGC / UMC", guide_href="/guides/texas-hvac-license",
    hub_outline={"cols": COLNAMES, "rows": ROWS, "tot": [120, 100, 120, 100, 60]},
)

if __name__ == "__main__":
    GEN.build(CFG)
