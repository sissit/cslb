# -*- coding: utf-8 -*-
"""NASCLA Accredited Examination for Commercial General Building Contractors: practice bank (English master).

Original questions written by ConstructionExam.org from public sources (29 CFR 1926, 29 CFR 1904, EPA, IRS, DOL,
USCIS, IBC 2021/2024 where both editions agree) and general construction practice. Not actual or recalled exam items.
English master: exam_nascla_en.json (fields id, t, q, o (option 0 correct), e, r). Translations: exam_nascla_{es,zh}.json.
Exam format from the PSI candidate bulletin (updated 2025-12-31): 115 scored questions in 12 areas, 330 minutes,
open book, 81 correct to pass.
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
_raw = json.load(open(os.path.join(HERE, "exam_nascla_en.json"), encoding="utf-8"))
Q = [dict(id=x["id"], p="k", t=x["t"], q=x["q"], o=x["o"], e=x["e"], r=x["r"], v="v") for x in _raw]

# scored questions per area on the real exam (PSI bulletin)
REAL = {"1": 25, "2": 15, "3": 6, "4": 4, "5": 6, "6": 5, "7": 5, "8": 4, "9": 5, "10": 6, "11": 3, "12": 31}
OUTLINE = {"full": dict(REAL), "biz": {"1": 25, "12": 31}}
MOCK = {
    "full": {"n": 115, "min": 330, "areas": list(REAL)},
    "biz": {"n": 56, "min": 160, "areas": ["1", "12"]},
}

for x in Q:
    assert len(x["o"]) == 4 and len(set(x["o"])) == 4, x["id"]
for a, n in REAL.items():
    assert sum(1 for x in Q if str(x["t"]) == a) >= n, ("area too small for the mock", a)
