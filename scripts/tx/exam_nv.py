# -*- coding: utf-8 -*-
"""Nevada Construction Management Survey (CMS, Business and Law): practice bank (English master).

Original questions by ConstructionExam.org. State-law items checked against NRS/NAC on leg.state.nv.us and
tax.nv.gov; business-management items are generic U.S. questions (the exam's only allowed book is a paid
Nevada manual, which we do not copy). English master: exam_nv_en.json (option 0 correct). Translations:
exam_nv_{es,zh}.json. Exam format: PSI candidate bulletins updated 2026-03-25: 60 scored questions, 120 minutes,
45 correct to pass, open book.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
_raw = json.load(open(os.path.join(HERE, "exam_nv_en.json"), encoding="utf-8"))
Q = [dict(id=x["id"], p="k", t=x["t"], q=x["q"], o=x["o"], e=x["e"], r=x["r"], v="v") for x in _raw]

# scored questions per area on the real exam (PSI bulletin, same for A, B and C classes)
REAL = {"1": 12, "2": 10, "3": 7, "4": 6, "5": 5, "6": 5, "7": 5, "8": 4, "9": 3, "10": 3}
OUTLINE = {"full": dict(REAL)}
MOCK = {"full": {"n": 60, "min": 120, "areas": list(REAL)}}

for x in Q:
    assert len(x["o"]) == 4 and len(set(x["o"])) == 4, x["id"]
for a, n in REAL.items():
    assert sum(1 for x in Q if str(x["t"]) == a) >= n, ("area too small for the mock", a)
