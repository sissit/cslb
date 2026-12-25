# -*- coding: utf-8 -*-
"""Florida CILB Division I Contract Administration exam (General, Building, Residential): practice bank.

Original questions by ConstructionExam.org (2026-12-25). Florida items checked against the 2026 Florida Statutes
(Chapters 489, 553, 558, 713, 255, 218, 95, 725) and F.A.C. 61G4; estimating, scheduling and contract-concept items are
general contract-administration practice. AIA documents and the paid reference books are not copied or cited.
English master: exam_flca_en.json (option 0 correct). Translations: exam_flca_{es,zh}.json.
Exam format (DBPR exam at a glance, construction candidate booklet): GC 60, BC 50, RC 45 questions; 4.5 hours;
70% to pass; open book. The exam uses the 2023 FBC until July 31, 2027 (2027 reference list); recheck code items then.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
_raw = json.load(open(os.path.join(HERE, "exam_flca_en.json"), encoding="utf-8"))
Q = [dict(id=x["id"], p="k", t=x["t"], q=x["q"], o=x["o"], e=x["e"], r=x["r"], v="v") for x in _raw]

# questions per area on each real exam: DBPR outline percentages x exam length (our arithmetic; each area +/-3%)
# 1 preconstruction (GC 27%, BC 28%, RC 29%), 2 project contracts (40/38/40%), 3 licenses, permits, approvals (20/20/20%),
# 4 construction procedures (13/14/11%)
OUTLINE = {"gc": {"1": 16, "2": 24, "3": 12, "4": 8}, "bc": {"1": 14, "2": 19, "3": 10, "4": 7}, "rc": {"1": 13, "2": 18, "3": 9, "4": 5}}
REAL = dict(OUTLINE["gc"])
MOCK = {"gc": {"n": 60, "min": 270, "areas": ["1", "2", "3", "4"]},
        "bc": {"n": 50, "min": 270, "areas": ["1", "2", "3", "4"]},
        "rc": {"n": 45, "min": 270, "areas": ["1", "2", "3", "4"]}}

for x in Q:
    assert len(x["o"]) == 4 and len(set(x["o"])) == 4, x["id"]
for a, n in REAL.items():
    assert sum(1 for x in Q if str(x["t"]) == a) >= n, ("area too small for the mock", a)
