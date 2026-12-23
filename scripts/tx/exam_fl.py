# -*- coding: utf-8 -*-
"""Florida CILB Business & Finance exam (DBPR, PTI / Pearson VUE): practice bank.

Original questions by ConstructionExam.org. Florida items checked against the 2026 Florida Statutes (flsenate.gov)
and F.A.C. 61G4; accounting, payroll and safety items against IRS, OSHA and DOL pages; business items are generic
(the reference books are paid and not copied). English master: exam_fl_en.json (option 0 correct).
Translations: exam_fl_{es,zh}.json. Exam format: 120 questions, 6.5 hours, 70% to pass, open book.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
_raw = json.load(open(os.path.join(HERE, "exam_fl_en.json"), encoding="utf-8"))
Q = [dict(id=x["id"], p="k", t=x["t"], q=x["q"], o=x["o"], e=x["e"], r=x["r"], v="v") for x in _raw]

# approx. questions per area on the real exam: DBPR outline percentages x 120 (our arithmetic; weights vary about 3%)
REAL = {"1": 13, "2": 31, "3": 12, "4": 38, "5": 8, "6": 18}
OUTLINE = {"full": dict(REAL)}
MOCK = {"full": {"n": 120, "min": 390, "areas": list(REAL)}}

for x in Q:
    assert len(x["o"]) == 4 and len(set(x["o"])) == 4, x["id"]
for a, n in REAL.items():
    assert sum(1 for x in Q if str(x["t"]) == a) >= n, ("area too small for the mock", a)
