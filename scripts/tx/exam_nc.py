# -*- coding: utf-8 -*-
"""North Carolina Business and Law exam (NC Licensing Board for General Contractors, PSI): practice bank.

Original questions by ConstructionExam.org, checked against G.S. 87, 44A, 22C, 113A, 143-134.1 (ncleg.gov) and
21 NCAC 12A. English master: exam_nc_en.json (option 0 correct). Translations: exam_nc_{es,zh}.json.
Exam format: PSI bulletin 451 (updated 11/19/2025): 40 questions, 90 minutes, 70% to pass, open book.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
_raw = json.load(open(os.path.join(HERE, "exam_nc_en.json"), encoding="utf-8"))
Q = [dict(id=x["id"], p="k", t=x["t"], q=x["q"], o=x["o"], e=x["e"], r=x["r"], v="v") for x in _raw]

# questions per area on the real exam (PSI bulletin 451)
REAL = {"1": 21, "2": 8, "3": 5, "4": 3, "5": 3}
OUTLINE = {"full": dict(REAL)}
MOCK = {"full": {"n": 40, "min": 90, "areas": list(REAL)}}

for x in Q:
    assert len(x["o"]) == 4 and len(set(x["o"])) == 4, x["id"]
for a, n in REAL.items():
    assert sum(1 for x in Q if str(x["t"]) == a) >= n, ("area too small for the mock", a)
