#!/usr/bin/env python3
"""Florida CILB Division I Contract Administration practice pages: /fl/contract-administration.html (+ -questions). Bank: exam_flca.py.
Facts checked 2026-12-25 against DBPR exam at a glance, the construction candidate booklet, the Contract Administration
content outlines (January 2020), the 2026 and 2027 GC/BC/RC reference lists, NASCLA's Florida page and F.A.C. 61G4-15.004."""
import os, sys
sys.path.insert(0, os.path.dirname(__file__))
import exam_flca as B
import examprep_gen as GEN

SLUG = "florida-contract-administration"
N = len(B.Q)

AREAS = {
    "en": {"1": "Preconstruction", "2": "Project Contracts", "3": "Licenses, Permits and Approvals", "4": "Construction Procedures"},
    "es": {"1": "Preconstrucción", "2": "Contratos de obra", "3": "Licencias, permisos y aprobaciones", "4": "Procedimientos de construcción"},
    "zh": {"1": "施工前准备", "2": "工程合同", "3": "执照、许可和审批", "4": "施工管理程序"},
}
MOCK_TITLES = {
    "gc": {"en": "General contractor mock (60 questions)", "es": "Prueba de contratista general (60 preguntas)", "zh": "总包承包商模拟考试（60 题）"},
    "bc": {"en": "Building contractor mock (50 questions)", "es": "Prueba de contratista de edificación (50 preguntas)", "zh": "建筑承包商模拟考试（50 题）"},
    "rc": {"en": "Residential contractor mock (45 questions)", "es": "Prueba de contratista residencial (45 preguntas)", "zh": "住宅承包商模拟考试（45 题）"},
}
LABELS = {
    "en": {"k": "Florida Contract Administration", "mockinfo": "{n} questions · {m} minutes · 70% to pass",
           "mocknote": "Each mock draws questions per area in about the same shares as the official outline for that license. Answers are shown after you submit.",
           "pass": "Pass (70% or better, like the real exam)", "fail": "Not yet: you need 70%",
           "ref": "Source:", "check": "Check this against the current statute or rule."},
    "es": {"k": "Florida Administración de Contratos", "mockinfo": "{n} preguntas · {m} minutos · 70% para aprobar",
           "mocknote": "Cada prueba toma preguntas por área en proporciones parecidas al temario oficial de esa licencia. Las respuestas se muestran al entregar.",
           "pass": "Aprobado (70% o más, como en el examen real)", "fail": "Todavía no: necesita 70%",
           "ref": "Fuente:", "check": "Verifique esto con el estatuto o la regla vigente."},
    "zh": {"k": "Florida 合同管理", "mockinfo": "{n} 题 · {m} 分钟 · 70% 及格",
           "mocknote": "每套模拟考试按该执照官方大纲各板块的比例抽题。交卷后才显示答案。",
           "pass": "通过（70% 及以上，和真考一样）", "fail": "还差一点：要答对 70%",
           "ref": "出处：", "check": "请对照现行法条或规定核对这一条。"},
}

TX = {
 "en": {
  "crumb": "Florida", "h1s": "Florida Contractor Contract Administration Practice Test",
  "sub": f"Free practice for the Florida CILB Contract Administration exam for general, building and residential contractors: {N} questions with answers and sources, plus three timed mocks.",
  "chips": ["GC 60 · BC 50 · RC 45", "4.5 hours", "70% to pass", "Open book"],
  "lead": f"<b>{N} practice questions</b> across the 4 areas of the Florida Contract Administration outline, each with the answer, a plain explanation and its source. Lien law, construction defect, public-work, licensing and permit questions were checked against the 2026 Florida Statutes and CILB rules; estimating, contract and scheduling questions are general contract-administration practice.",
  "facts_h": "The exam at a glance",
  "facts": [("What it is", "One of the three exams a Florida certified general, building or residential contractor applicant takes: Business & Finance, Contract Administration and Project Management"),
            ("Format", "General contractor 60 questions, building contractor 50, residential contractor 45; 4.5 hours; computer-based at Pearson VUE centers, offered daily. You register through Professional Testing, Inc. (PTI) first"),
            ("Passing score", "70%. Scores are not rounded"),
            ("Books", "Open book, approved reference list only. It includes AIA A201, A401 and A701, the Contractors Manual (with Florida lien law and Chapter 489), OSHA 29 CFR 1926 and the 2023 Florida Building Code. Highlighting and underlining are allowed; no notes or movable tabs"),
            ("AIA documents", "The AIA contract forms are copyrighted and sold by AIA. Our questions cover contract concepts in general terms and do not quote AIA clauses, so read A201, A401 and A701 yourself before the exam"),
            ("NASCLA and Florida", "Florida accepts the NASCLA commercial exam in place of the Florida trade exams for these licenses, but you still need Business & Finance and a Florida Building Code exam")],
  "facts_note": "From DBPR's exam-at-a-glance page, the construction candidate booklet, the Contract Administration content outlines and the 2026 and 2027 reference lists, NASCLA's Florida page and rule 61G4-15.004, checked December 2026.",
  "outline_h": "What is on the exam", "th": ["Area", "Questions (GC)"],
  "outline_note": "Approximate questions per area for the general contractor exam: the official outline gives percentages (each can vary about 3%); we multiplied them by 60. The building (50) and residential (45) mocks use the same method with their own outlines.",
  "tips_h": "How to pass: tips that work",
  "tips": ["<b>Project contracts are the biggest area.</b> About 24 of 60 questions: contract types, change orders, payment, retainage, closeout, lien law and construction defect claims.",
           "<b>Know Florida deadlines cold.</b> Lien law notices, Chapter 558 notice and response periods and public-work bond notices are easy points if you have the day counts tabbed.",
           "<b>Practice estimating and scheduling math.</b> Square-foot estimates, markup, liquidated damages and CPM float come up every time.",
           "<b>Read the AIA forms before test day.</b> A201, A401 and A701 are in the room; know where change orders, payment and claims sit so you can find them fast.",
           "<b>Tab and highlight before test day.</b> Movable tabs are not allowed, so mark the books the way the rules permit."],
  "list_a": "See all Florida Contract Administration questions with answers →",
  "guide": "Florida DBPR: construction examinations ↗",
  "cta_t": "", "cta_b": "", "cta": "",
  "disc": "Practice questions written by ConstructionExam.org from Florida statutes and rules and general contract-administration practice. They are not actual or recalled exam questions and do not copy the AIA documents or other reference books. Laws change; check DBPR and the current reference list before you test.",
  "q_h1": "Florida Contract Administration Practice Questions and Answers",
  "q_lead": f"All {N} Florida Contract Administration practice questions with the correct answer and an explanation. Try them first in the <a href=\"/exam-prep/{SLUG}\">practice test and timed mock exams</a>.",
  "q_part": {"k": "Questions", "c": "Questions"}, "show": "Show answer", "answer": "Answer", "ref": "Source", "back": "← Practice test",
 },
 "es": {
  "crumb": "Florida", "h1s": "Examen de práctica de Administración de Contratos de Florida para contratistas",
  "sub": f"Práctica gratis para el examen Contract Administration de la CILB de Florida para contratistas generales, de edificación y residenciales: {N} preguntas con respuestas y fuentes, y tres exámenes de prueba cronometrados.",
  "chips": ["GC 60 · BC 50 · RC 45", "4.5 horas", "70% para aprobar", "Libro abierto"],
  "lead": f"<b>{N} preguntas de práctica</b> de las 4 áreas del temario de Administración de Contratos de Florida, cada una con la respuesta, una explicación sencilla y su fuente. Las preguntas de gravámenes, defectos de construcción, obra pública, licencias y permisos se revisaron con los Estatutos de Florida de 2026 y las reglas de la CILB; las de estimación, contratos y programación son prácticas generales de administración de contratos.",
  "facts_h": "El examen en breve",
  "facts": [("Qué es", "Uno de los tres exámenes que toma el solicitante a contratista certificado general, de edificación o residencial en Florida: Negocios y Finanzas, Administración de Contratos y Administración de Proyectos"),
            ("Formato", "Contratista general 60 preguntas, de edificación 50, residencial 45; 4.5 horas; por computadora en centros Pearson VUE, todos los días. Primero se registra con Professional Testing, Inc. (PTI)"),
            ("Para aprobar", "70%. La nota no se redondea"),
            ("Libros", "Libro abierto, solo la lista de referencias aprobada. Incluye AIA A201, A401 y A701, el Contractors Manual (con la ley de gravámenes de Florida y el Capítulo 489), OSHA 29 CFR 1926 y el Código de Construcción de Florida 2023. Se puede resaltar y subrayar; no notas ni pestañas movibles"),
            ("Documentos AIA", "Los formularios de contrato de AIA tienen derechos de autor y los vende AIA. Nuestras preguntas tratan los conceptos de contrato en términos generales y no citan cláusulas de AIA; lea usted A201, A401 y A701 antes del examen"),
            ("NASCLA y Florida", "Florida acepta el examen comercial de NASCLA en lugar de los exámenes de oficio de Florida para estas licencias, pero igual necesita Negocios y Finanzas y un examen del Código de Construcción de Florida")],
  "facts_note": "Según la página de exámenes y el folleto para candidatos del DBPR, los temarios de Administración de Contratos y las listas de referencias de 2026 y 2027, la página de NASCLA sobre Florida y la regla 61G4-15.004, revisado en diciembre de 2026.",
  "outline_h": "Qué viene en el examen", "th": ["Área", "Preguntas (GC)"],
  "outline_note": "Preguntas aproximadas por área para el examen de contratista general: el temario oficial da porcentajes (cada uno puede variar cerca de 3%); los multiplicamos por 60. Las pruebas de edificación (50) y residencial (45) usan el mismo método con su propio temario.",
  "tips_h": "Cómo aprobar: consejos que funcionan",
  "tips": ["<b>Contratos de obra es el área más grande.</b> Unas 24 de 60 preguntas: tipos de contrato, órdenes de cambio, pagos, retención, cierre, ley de gravámenes y reclamos por defectos de construcción.",
           "<b>Domine los plazos de Florida.</b> Los avisos de la ley de gravámenes, los plazos del Capítulo 558 y los avisos de fianzas de obra pública son puntos fáciles si tiene marcados los días.",
           "<b>Practique estimación y programación.</b> Estimados por pie cuadrado, margen, daños liquidados y holgura CPM salen siempre.",
           "<b>Lea los formularios AIA antes del examen.</b> A201, A401 y A701 están en la sala; sepa dónde están órdenes de cambio, pagos y reclamos para encontrarlos rápido.",
           "<b>Marque y resalte antes del examen.</b> No se permiten pestañas movibles; marque los libros como lo permiten las reglas."],
  "list_a": "Ver todas las preguntas de Administración de Contratos de Florida con respuestas →",
  "guide": "DBPR de Florida: exámenes de construcción ↗",
  "cta_t": "", "cta_b": "", "cta": "",
  "disc": "Preguntas de práctica escritas por ConstructionExam.org a partir de los estatutos y reglas de Florida y prácticas generales de administración de contratos. No son preguntas reales ni recordadas del examen y no copian los documentos AIA ni otros libros de referencia. Las leyes cambian; revise el DBPR y la lista de referencias vigente antes del examen.",
  "q_h1": "Preguntas y respuestas de práctica de Administración de Contratos de Florida",
  "q_lead": f"Las {N} preguntas de práctica de Administración de Contratos de Florida con la respuesta correcta y una explicación. Pruébelas primero en el <a href=\"/exam-prep/{SLUG}#es\">examen de práctica y los exámenes cronometrados</a>.",
  "q_part": {"k": "Preguntas", "c": "Preguntas"}, "show": "Ver respuesta", "answer": "Respuesta", "ref": "Fuente", "back": "← Examen de práctica",
 },
 "zh": {
  "crumb": "Florida", "h1s": "Florida 承包商合同管理考试练习",
  "sub": f"Florida 承包商执照委员会（CILB）总包、建筑、住宅承包商合同管理考试（Contract Administration）免费练习：{N} 道题附答案和出处，还有三套限时模拟考试。",
  "chips": ["总包 60 · 建筑 50 · 住宅 45", "4.5 小时", "70% 及格", "开卷"],
  "lead": f"覆盖 Florida 合同管理考试大纲全部 4 个板块的 <b>{N} 道练习题</b>，每题都有答案、通俗解析和出处。留置权、施工缺陷、公共工程、执照和许可的题对照 2026 年 Florida 州法和 CILB 规章核对过；估价、合同和进度计划的题按合同管理通行做法出。",
  "facts_h": "考试概况",
  "facts": [("这是什么考试", "Florida 认证总包、建筑、住宅承包商申请人要考三门：商务与财务、合同管理、项目管理。这是其中的合同管理"),
            ("题型和时间", "总包 60 题，建筑 50 题，住宅 45 题；4.5 小时；在 Pearson VUE 考场机考，每天都能考。要先在 Professional Testing, Inc.（PTI）报名"),
            ("及格线", "70%，分数不四舍五入"),
            ("参考书", "开卷，只能带批准清单上的书，包括 AIA A201、A401、A701，Contractors Manual（内含 Florida 留置权法和第 489 章）、OSHA 29 CFR 1926 和 2023 年 Florida 建筑规范。可以划线、画重点，不能写笔记、不能贴可移动标签"),
            ("AIA 合同文件", "AIA 合同范本有版权，由 AIA 出售。我们的题目只按一般合同概念出，不引用 AIA 条款，考前请自己读 A201、A401、A701"),
            ("和 NASCLA 的关系", "Florida 认可 NASCLA 商业总包考试，可以顶替这几种执照的 Florida 专业考试，但商务与财务和一门 Florida 建筑规范考试还是要考")],
  "facts_note": "依据 DBPR 考试概览页和考生手册、合同管理考试大纲、2026 和 2027 年参考书清单、NASCLA 的 Florida 页面和 61G4-15.004 条，2026 年 12 月核对。",
  "outline_h": "考什么", "th": ["板块", "题数（总包）"],
  "outline_note": "总包考试各板块大约题数：官方大纲只给百分比（各板块上下浮动约 3%），我们乘以 60 算出。建筑（50 题）和住宅（45 题）模拟考试按各自的大纲同样计算。",
  "tips_h": "怎么考过：管用的方法",
  "tips": ["<b>工程合同板块最大。</b>60 题里约 24 题：合同类型、变更单、付款、保留金、竣工收尾、留置权法和施工缺陷索赔。",
           "<b>记牢 Florida 的期限。</b>留置权各项通知、第 558 章的通知和答复期限、公共工程保函通知，书上标好天数就是送分题。",
           "<b>多练估价和进度计算。</b>按平方英尺估价、加价、误期赔偿和 CPM 浮动时间每次都考。",
           "<b>考前读 AIA 合同范本。</b>A201、A401、A701 可以带进考场，记住变更、付款、索赔在哪一条，翻书才快。",
           "<b>考前给书画好重点。</b>不能贴可移动标签，按规定做标记。"],
  "list_a": "查看 Florida 合同管理全部题目和答案 →",
  "guide": "Florida DBPR：施工类考试 ↗",
  "cta_t": "", "cta_b": "", "cta": "",
  "disc": "本练习题由 ConstructionExam.org 根据 Florida 州法和规章以及合同管理通行做法原创编写，不是真题，也不是考生回忆的题目，没有照搬 AIA 合同文件和其他参考书。法律会变，考前请查看 DBPR 和最新的参考书清单。",
  "q_h1": "Florida 合同管理练习题和答案",
  "q_lead": f"全部 {N} 道 Florida 合同管理练习题，附正确答案和解析。建议先在<a href=\"/exam-prep/{SLUG}#zh\">练习和限时模拟考试</a>里做一遍。",
  "q_part": {"k": "题目", "c": "题目"}, "show": "显示答案", "answer": "答案", "ref": "出处", "back": "← 返回练习",
 },
}

FAMILY = [("florida-business-finance", {"en": "Florida Business & Finance", "es": "Florida Negocios y Finanzas", "zh": "Florida 商务与财务"}),
          (SLUG, {"en": "Florida Contract Administration", "es": "Florida Administración de Contratos", "zh": "Florida 合同管理"}),
          ("florida-project-management", {"en": "Florida Project Management", "es": "Florida Administración de Proyectos", "zh": "Florida 项目管理"})]

CFG = dict(
    slug=SLUG, bank=B, key="ce-flca-",
    tr={"es": os.path.join(os.path.dirname(__file__), "exam_flca_es.json"), "zh": os.path.join(os.path.dirname(__file__), "exam_flca_zh.json")},
    areas=AREAS, tx=TX, labels=LABELS, titles_mock=MOCK_TITLES, mocks=["gc", "bc", "rc"], passfrac=0.7,
    titles={"en": "Florida Contractor Contract Administration Practice Test",
            "es": "Examen de práctica: Administración de Contratos de Florida",
            "zh": "Florida 承包商合同管理考试练习（免费三语）"},
    qtitles={"en": "Florida Contract Administration Practice Questions",
             "es": "Preguntas de práctica: Administración de Contratos de Florida",
             "zh": "Florida 合同管理练习题和答案"},
    desc=f"Free Florida CILB Contract Administration practice test for general, building and residential contractors: {N} questions with answers and sources, plus three timed mocks.",
    qdesc=f"All {N} Florida Contract Administration practice questions with answers, explanations and sources.",
    sources=[("DBPR: construction examinations at a glance", "https://www2.myfloridalicense.com/servop/testing/documents/exam_glance.pdf"),
             ("DBPR: construction examinations and content outlines", "https://www2.myfloridalicense.com/examination-information/construction-examinations/"),
             ("DBPR: construction examination reference lists", "https://www2.myfloridalicense.com/examination-information/construction-examinations-reference-lists/"),
             ("Florida Statutes 2026 (Chapters 489, 553, 558, 713, 255, 218)", "https://www.flsenate.gov/Laws/Statutes/2026/"),
             ("Florida Administrative Code 61G4 (CILB rules)", "https://www.flrules.org/gateway/Division.asp?DivID=263"),
             ("NASCLA: Florida Construction Industry Licensing Board", "https://www.nascla.org/commercial-exam-participating-state-agencies/florida-construction-industry-licensing-board")],
    bankfile="flca-bank.js", totals=("60", ""), jsrc="exam-prep-flca",
    about="Florida contractor Contract Administration exam",
    family=FAMILY,
    eyebrow="Florida · CILB · contract administration", guide_href="https://www2.myfloridalicense.com/examination-information/construction-examinations/",
    checked={"en": "December 25, 2026", "es": "25 de diciembre de 2026", "zh": "2026 年 12 月 25 日"}, modified="2026-12-25",
    hub_outline={"a": {int(k): v for k, v in B.REAL.items()}},
)

if __name__ == "__main__":
    GEN.build(CFG)
