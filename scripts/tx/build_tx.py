#!/usr/bin/env python3
"""Build the Texas trade and EPA 608 practice tests (moved from americafirsttrades.com on 2026-12-22).

Run from the repo root:  python3 scripts/tx/build_tx.py   (scripts/build.py also runs it).
Writes tx/, us/, zh/tx/, zh/us/, es/tx/, es/us/ and assets/<exam>-bank.js.
Question masters: scripts/tx/exam_*.py (English) and exam_*_{es,zh}.json (translations).
Page text and layout: scripts/tx/examprep*.py; page shell: scripts/tx/guides.py; URLs: scripts/tx/langsplit.py."""
import os, runpy, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
BUILDERS = ["examprep", "examprep_me", "examprep_rw", "examprep_epa", "examprep_nascla", "examprep_nv", "examprep_az", "examprep_ga", "examprep_nc", "examprep_fl", "examprep_flpm", "examprep_flca", "examprep_acr",
            "examprep_plumb", "examprep_trd", "examprep_upc", "examprep_index"]


def build():
    """Run every builder; return [(alts {lang: url}, source path)] for the sitemap."""
    sys.path.insert(0, HERE)
    cwd = os.getcwd()
    os.chdir(ROOT)
    try:
        import langsplit
        langsplit.MANIFEST.clear()
        for b in BUILDERS:
            runpy.run_path(os.path.join(HERE, b + ".py"), run_name="__main__")
        return list(langsplit.MANIFEST)
    finally:
        os.chdir(cwd)


if __name__ == "__main__":
    pages = build()
    print(len(pages), "pages x 3 languages")
