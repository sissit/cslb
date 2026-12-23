# -*- coding: utf-8 -*-
"""Georgia Business & Law exam (State Licensing Board for Residential and General Contractors, PSI): practice bank.

Original questions by ConstructionExam.org. State-law items checked against O.C.G.A. (Justia copies), Board rules
Ch. 553 and the Board FAQ; business items are generic U.S. questions (the only listed reference is a paid
Georgia-NASCLA guide, which we do not copy). English master: exam_ga_en.json (option 0 correct).
Translations: exam_ga_{es,zh}.json. Exam format: PSI bulletin (4/28/2025): 50 questions, 120 minutes, 35 to pass, open book.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
_raw = json.load(open(os.path.join(HERE, "exam_ga_en.json"), encoding="utf-8"))
Q = [dict(id=x["id"], p="k", t=x["t"], q=x["q"], o=x["o"], e=x["e"], r=x["r"], v="v") for x in _raw]

# questions per area on the real exam (PSI bulletin 4/28/2025)
REAL = {"1": 5, "2": 7, "3": 7, "4": 5, "5": 5, "6": 6, "7": 6, "8": 4, "9": 5}
OUTLINE = {"full": dict(REAL)}
MOCK = {"full": {"n": 50, "min": 120, "areas": list(REAL)}}

for x in Q:
    assert len(x["o"]) == 4 and len(set(x["o"])) == 4, x["id"]
for a, n in REAL.items():
    assert sum(1 for x in Q if str(x["t"]) == a) >= n, ("area too small for the mock", a)
