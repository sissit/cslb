"""Extra exam families for /exam-prep (registered by examprep_index.py)."""
import exam_epa608
import exam_tx_acr
import exam_tx_plumb
import exam_tx_trd
import exam_tx_upc

def register(EXTRA, cnt):
    EXTRA.append(
     {"h": {"en": "HVAC and refrigeration", "es": "HVAC y refrigeración", "zh": "暖通和制冷"},
      "exams": [
       {"slug": "epa-608-certification",
        "name": {"en": "EPA 608 Certification", "es": "Certificación EPA 608", "zh": "EPA 608 冷媒证"},
        "blurb": {"en": "Federal refrigerant certification: Core, Type I, Type II and Type III.", "es": "Certificación federal de refrigerantes: Core, Tipo I, Tipo II y Tipo III.", "zh": "联邦冷媒操作证：通用部分和第一、二、三类。"},
        "chips": {"en": [f"{cnt(exam_epa608)} questions", "Mocks: 4 sections × 25 Q, Universal 100 Q"],
                  "es": [f"{cnt(exam_epa608)} preguntas", "Pruebas: 4 secciones × 25, Universal 100"],
                  "zh": [f"{cnt(exam_epa608)} 道题", "模考：4 部分各 25 题，Universal 100 题"]}},
       {"slug": "texas-hvac-acr-license",
        "name": {"en": "Texas HVAC (ACR) License", "es": "Licencia de HVAC (ACR) de Texas", "zh": "德州暖通（ACR）执照"},
        "blurb": {"en": "TDLR exams by PSI: Certified Technician, Environmental and Commercial Class A and B. 2024 IMC and IFGC.", "es": "Exámenes de TDLR con PSI: Técnico Certificado, Ambiental y Comercial Clase A y B. IMC e IFGC 2024.", "zh": "TDLR 考试（PSI 承办）：认证技工、环境空调和商业制冷 A、B 类。2024 版 IMC、IFGC。"},
        "chips": {"en": [f"{cnt(exam_tx_acr)} questions", "Mocks: 60 · 100 · 120 Q"],
                  "es": [f"{cnt(exam_tx_acr)} preguntas", "Pruebas: 60 · 100 · 120"],
                  "zh": [f"{cnt(exam_tx_acr)} 道题", "模考：60、100、120 题"]}},
      ]})
    EXTRA.append(
     {"h": {"en": "Plumbing", "es": "Plomería", "zh": "水管"},
      "exams": [
       {"slug": "texas-journeyman-plumber",
        "name": {"en": "Texas Journeyman Plumber (written)", "es": "Plomero journeyman de Texas (escrito)", "zh": "德州熟练水管工（笔试）"},
        "blurb": {"en": "TSBPE written exam, IPC/IFGC path: code, fuel gas and Texas plumbing law. Values checked in the 2018 and 2021 IPC.", "es": "Examen escrito de TSBPE, ruta IPC/IFGC: código, gas y ley de plomería de Texas. Valores revisados en el IPC 2018 y 2021.", "zh": "TSBPE 笔试，IPC/IFGC 方向：规范、燃气和德州水管法律。数值已对照 2018 版和 2021 版 IPC 核对。"},
        "chips": {"en": [f"{cnt(exam_tx_plumb)} questions", "Mock: 100 Q · 120 min"],
                  "es": [f"{cnt(exam_tx_plumb)} preguntas", "Prueba: 100 · 120 min"],
                  "zh": [f"{cnt(exam_tx_plumb)} 道题", "模考：100 题 · 120 分钟"]}},
       {"slug": "texas-tradesman-plumber",
        "name": {"en": "Texas Tradesman Plumber-Limited (written)", "es": "Tradesman Plumber-Limited de Texas (escrito)", "zh": "德州 Tradesman 水管工（笔试）"},
        "blurb": {"en": "TSBPE written exam on the IRC plumbing and fuel gas chapters, plus Texas plumbing law. Values checked in the 2018 and 2021 IRC.", "es": "Examen escrito de TSBPE sobre los capítulos de plomería y gas del IRC, más la ley de plomería de Texas. Valores revisados en el IRC 2018 y 2021.", "zh": "TSBPE 笔试，考 IRC 水管和燃气章节及德州水管法律。数值已对照 2018 版和 2021 版 IRC 核对。"},
        "chips": {"en": [f"{cnt(exam_tx_trd)} questions", "Mock: 85 Q · 120 min"],
                  "es": [f"{cnt(exam_tx_trd)} preguntas", "Prueba: 85 · 120 min"],
                  "zh": [f"{cnt(exam_tx_trd)} 道题", "模考：85 题 · 120 分钟"]}},
       {"slug": "texas-journeyman-plumber-upc",
        "name": {"en": "Texas Journeyman Plumber (written, UPC path)", "es": "Plomero journeyman de Texas (escrito, ruta UPC)", "zh": "德州熟练水管工（笔试，UPC 方向）"},
        "blurb": {"en": "For candidates who study the Uniform Plumbing Code. Values checked in the 2018 and 2021 UPC, plus Texas plumbing law.", "es": "Para quienes estudian el Código Uniforme de Plomería. Valores revisados en el UPC 2018 y 2021, más la ley de plomería de Texas.", "zh": "适合学统一水管规范（UPC）的考生。数值已对照 2018 版和 2021 版 UPC 核对，另有德州水管法律。"},
        "chips": {"en": [f"{cnt(exam_tx_upc)} questions", "Mock: 100 Q · 120 min"],
                  "es": [f"{cnt(exam_tx_upc)} preguntas", "Prueba: 100 · 120 min"],
                  "zh": [f"{cnt(exam_tx_upc)} 道题", "模考：100 题 · 120 分钟"]}},
      ]})
