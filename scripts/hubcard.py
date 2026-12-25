#!/usr/bin/env python3
"""Home-page question card data: assets/hub-cards.js.

Picks a few short questions from every exam bank so the home page (/, /zh/, /es/) can show
one random question at a time with instant feedback. Run after the exam banks are built
(scripts/build.py calls it last). CSLB questions come from content/questions*.js (read with node);
the other exams come from their generated assets/<exam>-bank.js (window.XPDATA, option 0 correct)."""
import json, os, subprocess

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PER_EXAM = 8

# key, bank file (None = CSLB), filter, names, link (relative to the home page of each language)
EXAMS = [
    ("ca-law", None, "law", {"en": "California CSLB · Law & Business", "zh": "加州 CSLB · 法律与商务", "es": "California CSLB · Leyes y Negocios"}, "ca/practice.html"),
    ("ca-b", None, "b", {"en": "California CSLB · General Building (B)", "zh": "加州 CSLB · B 类总包", "es": "California CSLB · Construcción General (B)"}, "ca/practice.html"),
    ("nascla", "nascla-bank.js", None, {"en": "NASCLA · Commercial General Building", "zh": "NASCLA 商业总包（多州通用）", "es": "NASCLA · Construcción Comercial General"}, "us/nascla-commercial.html"),
    ("nv", "nv-bank.js", None, {"en": "Nevada · Business and Law (CMS)", "zh": "Nevada · 商务与法律（CMS）", "es": "Nevada · Negocios y Leyes (CMS)"}, "nv/business-law.html"),
    ("az", "az-bank.js", None, {"en": "Arizona · Statutes and Rules (SRE)", "zh": "Arizona · 法规考试（SRE）", "es": "Arizona · Estatutos y Reglamentos (SRE)"}, "az/statutes-rules.html"),
    ("ga", "ga-bank.js", None, {"en": "Georgia · Business and Law", "zh": "Georgia · 商务与法律", "es": "Georgia · Negocios y Leyes"}, "ga/business-law.html"),
    ("nc", "nc-bank.js", None, {"en": "North Carolina · Business and Law", "zh": "North Carolina · 商务与法律", "es": "Carolina del Norte · Negocios y Leyes"}, "nc/business-law.html"),
    ("fl", "fl-bank.js", None, {"en": "Florida · Business and Finance", "zh": "Florida · 商务与财务", "es": "Florida · Negocios y Finanzas"}, "fl/business-finance.html"),
    ("flca", "flca-bank.js", None, {"en": "Florida · Contract Administration", "zh": "Florida · 合同管理", "es": "Florida · Administración de Contratos"}, "fl/contract-administration.html"),
    ("flpm", "flpm-bank.js", None, {"en": "Florida · Project Management", "zh": "Florida · 项目管理", "es": "Florida · Administración de Proyectos"}, "fl/project-management.html"),
    ("tx-je", "tx-je-bank.js", None, {"en": "Texas · Journeyman Electrician", "zh": "德州 · 学徒电工", "es": "Texas · Journeyman Electrician"}, "tx/journeyman-electrician.html"),
    ("tx-me", "tx-me-bank.js", None, {"en": "Texas · Master Electrician", "zh": "德州 · 电工师傅", "es": "Texas · Master Electrician"}, "tx/master-electrician.html"),
    ("tx-plumb", "tx-plumb-bank.js", None, {"en": "Texas · Journeyman Plumber", "zh": "德州 · 水管工", "es": "Texas · Journeyman Plumber"}, "tx/journeyman-plumber.html"),
    ("tx-acr", "tx-acr-bank.js", None, {"en": "Texas · HVAC (ACR)", "zh": "德州 · 暖通 ACR", "es": "Texas · HVAC (ACR)"}, "tx/hvac-acr-license.html"),
    ("epa", "epa608-bank.js", None, {"en": "EPA 608 (federal)", "zh": "EPA 608 冷媒证（全美）", "es": "EPA 608 (federal)"}, "us/epa-608-certification.html"),
]


def short(d):
    """Card-friendly: short stem and options, no tables or blank lines."""
    if not d.get("q") or not d.get("e") or len(d.get("o") or []) != 4 or not all(d["o"]):
        return False
    return len(d["q"]) <= 220 and all(len(o) <= 110 for o in d["o"]) and "\n" not in d["q"]


def spread(items, n):
    if len(items) <= n:
        return items
    step = len(items) / n
    return [items[int(i * step)] for i in range(n)]


def cslb():
    js = ("global.window={};require('./content/questions.js');require('./content/questions.es.js');"
          "process.stdout.write(JSON.stringify({q:window.QUESTIONS,es:window.QUESTIONS_ES}))")
    d = json.loads(subprocess.run(["node", "-e", js], cwd=ROOT, capture_output=True, text=True, check=True).stdout)
    out = []
    for q in d["q"]:
        es = d["es"].get(q["id"])
        if not es:
            continue
        a = q["a"]
        order = [a] + [i for i in range(4) if i != a]          # correct option first, like the other banks
        out.append({"id": q["id"], "x": q["x"],
                    "en": {"q": q["q"], "o": [q["o"][i][0] for i in order], "e": q.get("ee") or q["e"]},
                    "zh": {"q": q["z"], "o": [q["o"][i][1] for i in order], "e": q["e"]},
                    "es": {"q": es[0], "o": [es[1][i] for i in order], "e": es[2]}})
    return out


def xp(fname):
    p = os.path.join(ROOT, "assets", fname)
    if not os.path.exists(p):
        return None
    s = open(p, encoding="utf-8").read()
    s = s[s.index("={", s.index("window.")) + 1:].rstrip().rstrip(";")    # window.XPDATA= or window.TXJE=
    return json.loads(s)["q"]


def main():
    exams, cards = {}, []
    ca = cslb()
    for key, bank, flt, names, href in EXAMS:
        if bank is None:
            pool = [q for q in ca if q["x"] == flt]
        else:
            qs = xp(bank)
            if qs is None:
                continue                                       # bank not built yet
            pool = [{"id": q["id"], "en": q["en"], "zh": q["zh"], "es": q["es"]} for q in qs]
        pool = [q for q in pool if all(short(q[l]) for l in ("en", "zh", "es"))]
        picks = spread(pool, PER_EXAM)
        if not picks:
            continue
        exams[key] = {"n": names, "h": href}
        for q in picks:
            cards.append({"x": key, "id": q["id"], "en": q["en"], "zh": q["zh"], "es": q["es"]})
    js = ("/* Home-page question card: a few practice questions from each exam (option 0 is correct). "
          "Original questions by ConstructionExam.org; not actual exam items. Built by scripts/hubcard.py. */\n"
          "window.HUBCARDS=" + json.dumps({"exams": exams, "q": cards}, ensure_ascii=False, separators=(",", ":")) + ";\n")
    open(os.path.join(ROOT, "assets", "hub-cards.js"), "w", encoding="utf-8").write(js)
    print("assets/hub-cards.js", len(cards), "questions from", len(exams), "exams")


if __name__ == "__main__":
    main()
