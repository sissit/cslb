# -*- coding: utf-8 -*-
"""Florida CILB Division I Project Management exam (General, Building, Residential): practice bank.

Original questions by ConstructionExam.org (2026-12-25). Safety items checked against eCFR 29 CFR 1926;
methods items against 29 CFR 1926, 44 CFR 60 and FEMA guidance; code items against the 2023 Florida Building Code,
8th Edition (ICC read-only view); accessibility items against the 2010 ADA Standards. Arithmetic items are general
construction practice. The paid reference books (AIA, BCSI, textbooks) are not copied.
English master: exam_flpm_en.json (option 0 correct). Translations: exam_flpm_{es,zh}.json.
Exam format (DBPR exam at a glance, construction candidate booklet): GC 60, BC 50, RC 45 questions; 4.5 hours;
70% to pass; open book. The exam uses the 2023 FBC until July 31, 2027 (2027 reference list); recheck code items then.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
_raw = json.load(open(os.path.join(HERE, "exam_flpm_en.json"), encoding="utf-8"))
Q = [dict(id=x["id"], p="k", t=x["t"], q=x["q"], o=x["o"], e=x["e"], r=x["r"], v="v") for x in _raw]

# questions per area on each real exam: DBPR outline percentages x exam length (our arithmetic; each area +/-3%)
# 1 methods/materials (GC 63%, BC 64%, RC 64%), 2 safety (20/20/18%), 3 plans, specs, codes, ADA (17/16/18%)
OUTLINE = {"gc": {"1": 38, "2": 12, "3": 10}, "bc": {"1": 32, "2": 10, "3": 8}, "rc": {"1": 29, "2": 8, "3": 8}}
REAL = dict(OUTLINE["gc"])
MOCK = {"gc": {"n": 60, "min": 270, "areas": ["1", "2", "3"]},
        "bc": {"n": 50, "min": 270, "areas": ["1", "2", "3"]},
        "rc": {"n": 45, "min": 270, "areas": ["1", "2", "3"]}}

for x in Q:
    assert len(x["o"]) == 4 and len(set(x["o"])) == 4, x["id"]
for a, n in REAL.items():
    assert sum(1 for x in Q if str(x["t"]) == a) >= n, ("area too small for the mock", a)
