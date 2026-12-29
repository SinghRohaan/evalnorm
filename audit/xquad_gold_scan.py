"""Scan XQuAD gold answers for characters that lm-eval's SQuAD normaliser mishandles.

Usage: python xquad_gold_scan.py /path/to/xquad   (clone of google-deepmind/xquad)
"""
import json
import pathlib
import sys
import unicodedata

import loaders

squad = loaders.lm_eval().squad
TERM = {"hi": "।", "zh": "。", "ar": "،", "th": "", "el": ";", "ru": ".", "en": ".", "de": ".", "es": ".",
        "ro": ".", "tr": ".", "vi": "."}

root = pathlib.Path(sys.argv[1])
print("| lang | answers | not NFC | non-ASCII punct in gold | Cf/NBSP in gold | EM if model adds native full stop | EM if model wraps answer in curly quotes |")
print("|---|---|---|---|---|---|---|")
for f in sorted(root.glob("xquad.*.json")):
    lang = f.name.split(".")[1]
    data = json.loads(f.read_text(encoding="utf-8"))["data"]
    golds = [a["text"] for art in data for p in art["paragraphs"] for qa in p["qas"] for a in qa["answers"][:1]]
    n = len(golds)
    not_nfc = sum(unicodedata.normalize("NFC", g) != g for g in golds)
    nonascii_p = sum(any(unicodedata.category(c).startswith("P") and ord(c) > 127 for c in g) for g in golds)
    cf = sum(any(unicodedata.category(c) == "Cf" or c == "\u00a0" for c in g) for g in golds)
    t = TERM.get(lang, ".")
    em_term = sum(squad.compute_exact(g, g + t) for g in golds) / n if t else float("nan")
    em_q = sum(squad.compute_exact(g, "“" + g + "”") for g in golds) / n
    print(f"| {lang} | {n} | {not_nfc} | {nonascii_p} ({nonascii_p/n:.1%}) | {cf} | "
          f"{'n/a' if not t else f'{em_term:.1%} (`{t}`)'} | {em_q:.1%} |")
