#!/usr/bin/env python3
"""Generic builder for a stand-alone exam practice test (its own topic areas, no NEC pool).
Used by exam builders such as examprep_epa.py and examprep_acr.py. Each builder passes a cfg dict:
  slug, bank (module with Q, OUTLINE, MOCK), tr (dict lang->json path), areas ({lang: {"1": name}}),
  tx ({lang: texts, same keys as the electrician pages}), titles, qtitles, desc, qdesc, sources,
  key (localStorage prefix), totals, jsrc, about, family (list of (slug, {lang: label})), eyebrow,
  bankfile, extra_links (optional)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(__file__))
import guides as G
import examprep as J

SITE = G.SITE; LANGS = G.LANGS; HTML_LANG = G.HTML_LANG
esc = J.esc

def load_tr(cfg):
    B = cfg["bank"]
    TR = {l: json.load(open(p)) for l, p in cfg["tr"].items()}
    # 2026-12-23: corrections after re-checking each bank against its primary sources (exam_fix_others.json, keyed by bank module)
    _fp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "exam_fix_others.json")
    if os.path.exists(_fp):
        _fx = json.load(open(_fp, encoding="utf-8")).get(B.__name__, {})
        for x in B.Q:
            if x["id"] in _fx.get("en", {}): x.update(_fx["en"][x["id"]])
        for l in TR:
            for _id, _f in _fx.get(l, {}).items():
                if _id in TR[l]["q"]: TR[l]["q"][_id].update(_f)
    for l in TR:
        assert set(TR[l]["q"]) == {x["id"] for x in B.Q}, l
        for x in B.Q:
            assert len(TR[l]["q"][x["id"]]["o"]) == 4, (l, x["id"])
    return TR

def bank_js(cfg, TR):
    B = cfg["bank"]; q = []
    for x in B.Q:
        o = {"id": x["id"], "p": x["p"], "t": x["t"], "r": x["r"], "v": x["v"], "en": {"q": x["q"], "o": x["o"], "e": x["e"]}}
        for l in ("es", "zh"):
            y = TR[l]["q"][x["id"]]; o[l] = {"q": y["q"], "o": y["o"], "e": y["e"]}
        q.append(o)
    mock = {}
    for mid, m in B.MOCK.items():
        mock[mid] = dict(m)
        if "titles_mock" in cfg: mock[mid]["title"] = cfg["titles_mock"][mid]
    data = {"key": cfg["key"], "areas": cfg["areas"], "outline": B.OUTLINE, "mock": mock, "q": q}
    if cfg.get("mocks"): data["mocks"] = cfg["mocks"]
    if cfg.get("labels"): data["labels"] = cfg["labels"]
    if cfg.get("pass"): data["pass"] = cfg["pass"]
    if cfg.get("passfrac"): data["passfrac"] = cfg["passfrac"]   # exact pass mark, e.g. 81/115
    return (f"/* {cfg['about']} practice questions. Original questions by ConstructionExam.org; not actual or recalled exam items. */\n"
            "window.XPDATA=" + json.dumps(data, ensure_ascii=False, separators=(",", ":")) + ";\n")

def qpage(cfg, TR):
    B = cfg["bank"]; slug = cfg["slug"]; AR = cfg["areas"]
    url = f"{SITE}/exam-prep/{slug}"; qurl = url + "-questions"
    here = dict(cfg["family"])[slug]
    arts = []
    keys = sorted(AR["en"], key=int)
    for l in LANGS:
        t = cfg["tx"][l]; secs = []
        for p in ("k", "c"):
            items = []
            for a in keys:
                xs = [x for x in B.Q if x["p"] == p and str(x["t"]) == a]
                if not xs: continue
                items.append(f"<h3>{esc(AR[l][a])}</h3>")
                for x in xs:
                    rot = (int("".join(ch for ch in x["id"] if ch.isdigit())) * 7) % 4
                    order = [(i + rot) % 4 for i in range(4)]; pos = order.index(0)
                    if l == "en": main, subt = x, None
                    elif l == "es": main, subt = TR["es"]["q"][x["id"]], x
                    else: main, subt = x, TR["zh"]["q"][x["id"]]
                    def two(f, i=None):
                        m = main[f] if i is None else main[f][i]
                        s = "" if subt is None else (subt[f] if i is None else subt[f][i])
                        return esc(m) + (f'<span class="sub">{esc(s)}</span>' if s and s != m else "")
                    opts = "".join(f"<li>{two('o', i)}</li>" for i in order)
                    items.append(f'<div class="qa" id="{x["id"]}"><p><b>{x["id"]}.</b> {two("q")}</p><ol type="A">{opts}</ol>'
                                 f'<details><summary>{t["show"]}</summary><p><b>{t["answer"]}: {"ABCD"[pos]}</b>. {two("e")}</p><p class="note">{t["ref"]}: {esc(x["r"])}</p></details></div>')
            if items:
                secs.append(f'<h2>{t["q_part"][p]}</h2>' + "".join(items))
        hl = "" if l == "en" else "#" + l
        arts.append(f'''<article lang="{HTML_LANG[l]}" data-lang="{l}"{"" if l=="en" else " hidden"}>
  <nav class="crumbs" aria-label="Breadcrumb"><a href="/#{l}">{G.T[l]["home"].replace("← ","")}</a><span>/</span><a href="/exam-prep{hl}">{t["crumb"]}</a><span>/</span><a href="/exam-prep/{slug}{hl}">{here[l]}</a></nav>
  <h1>{t["q_h1"]}</h1>
  <p class="date">{G.T[l]["checked"]} {J.CHECKED[l]}</p>
  <p>{t["q_lead"]}</p>
  {"".join(secs)}
  <p><a href="/exam-prep/{slug}{hl}"><b>{t["back"]}</b></a></p>
  <div class="cta"><div><b>{t["cta_t"]}</b><p>{t["cta_b"]}</p></div><a href="/join?src={cfg["jsrc"]}#{l}">{t["cta"]}</a></div>
  <p class="disc">{t["disc"]}</p>
</article>''')
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": cfg["qtitles"]["en"], "description": cfg["qdesc"], "url": qurl, "inLanguage": ["en", "es", "zh"], "dateModified": J.MODIFIED},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Home", "item": SITE + "/"},
            {"@type": "ListItem", "position": 2, "name": "Exam practice", "item": SITE + "/exam-prep"},
            {"@type": "ListItem", "position": 3, "name": cfg["titles"]["en"], "item": url},
            {"@type": "ListItem", "position": 4, "name": "Questions and answers", "item": qurl}]}]
    __import__("langsplit").emit(f"exam-prep/{slug}-questions.html", J.page(cfg["qtitles"]["en"], cfg["qdesc"], qurl, "\n".join(arts), ld, cfg["qtitles"]))

def build(cfg):
    TR = load_tr(cfg)
    open(f"assets/{cfg['bankfile']}", "w").write(bank_js(cfg, TR))
    url = f"{SITE}/exam-prep/{cfg['slug']}"
    _chk, _mod = J.CHECKED, J.MODIFIED
    if cfg.get("checked"): J.CHECKED, J.MODIFIED = cfg["checked"], cfg["modified"]
    J.make_hub(cfg["tx"], cfg.get("hub_outline", cfg["bank"].OUTLINE), cfg["slug"], url, cfg["titles"], cfg["desc"], cfg["sources"], cfg["bankfile"],
               cfg["totals"], cfg["jsrc"], cfg["about"], cfg.get("extra_links", ""), areas=cfg["areas"], family=cfg["family"], eyebrow=cfg["eyebrow"], guide_href=cfg.get("guide_href", "/guides"))
    qpage(cfg, TR)
    J.CHECKED, J.MODIFIED = _chk, _mod
    print("exam-prep/" + cfg["slug"], "assets/" + cfg["bankfile"])
