# -*- coding: utf-8 -*-
"""Arizona ROC Statutes and Rules Exam (SRE): practice bank (English master).

Original questions by ConstructionExam.org, checked against A.R.S. (azleg.gov), A.A.C. R4-9 (azsos.gov) and ADOR.
English master: exam_az_en.json (option 0 correct). Translations: exam_az_{es,zh}.json.
The SRE is an open-book online course and exam (Gmetrix), 70% to pass. ROC publishes no question count,
time limit or outline, so the areas and the 50-question / 90-minute mock below are OUR design.
Area 7 (liens, Title 33) is practice only: it is not in ROC's course booklet, so the mock leaves it out.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
_raw = json.load(open(os.path.join(HERE, "exam_az_en.json"), encoding="utf-8"))
Q = [dict(id=x["id"], p="k", t=x["t"], q=x["q"], o=x["o"], e=x["e"], r=x["r"], v="v") for x in _raw]

# OUR mock design (ROC publishes no outline): questions per area, areas 1-6 only
REAL = {"1": 14, "2": 8, "3": 6, "4": 8, "5": 6, "6": 8}
OUTLINE = {"full": dict(REAL)}
MOCK = {"full": {"n": 50, "min": 90, "areas": list(REAL)}}

for x in Q:
    assert len(x["o"]) == 4 and len(set(x["o"])) == 4, x["id"]
for a, n in REAL.items():
    assert sum(1 for x in Q if str(x["t"]) == a) >= n, ("area too small for the mock", a)
