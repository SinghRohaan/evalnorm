"""Multilingual scoring-bug audit for LLM eval harnesses.

Feeds (gold, prediction) pairs through each harness's real scoring function.
Each pair is labelled with what a correct scorer *should* do:

  same     prediction is the gold answer with an invisible / orthographic
           difference (trailing danda, curly quotes, NFD vs NFC, ...)
           -> should get FULL credit.
  partial  prediction overlaps the gold (e.g. gold + one extra word)
           -> token-F1 metrics should give 0 < score < 1.
  diff     prediction is a *different* answer
           -> should get LESS than full credit (else: false positive).

Run:  .venv/bin/python -W ignore audit.py [--md results.md] [--json results.json]
"""

from __future__ import annotations

import argparse
import asyncio
import json
import sys
import unicodedata
import warnings
from dataclasses import dataclass, field
from typing import Callable

warnings.filterwarnings("ignore")
import logging

logging.disable(logging.CRITICAL)

import loaders

NFD = lambda s: unicodedata.normalize("NFD", s)  # noqa: E731


# --------------------------------------------------------------------------
# Test cases
# --------------------------------------------------------------------------
# Cases live in the package so the audit and the conformance suite never drift.
sys.path.insert(0, str(__import__("pathlib").Path(__file__).resolve().parents[1] / "src"))
from evalnorm.conformance.cases import CASES, Case  # noqa: E402
import evalnorm  # noqa: E402


# --------------------------------------------------------------------------
# Adapters: (gold, pred, lang) -> score in [0, 1]
# --------------------------------------------------------------------------
@dataclass
class Metric:
    harness: str
    name: str
    kind: str  # em | f1
    fn: Callable[[str, str, str], float]
    langs: set[str] | None = None  # None = language-agnostic
    where: str = ""


METRICS: list[Metric] = []


def add(harness, name, kind, where, langs=None):
    def deco(fn):
        METRICS.append(Metric(harness, name, kind, fn, langs, where))
        return fn

    return deco


# ---- lm-evaluation-harness ----
LME = loaders.lm_eval()


@add("lm-eval", "squad compute_exact", "em", "lm_eval/api/squad_metrics.py:compute_exact (xquad, squadv2, coqa, ...)")
def _(g, p, l):
    return float(LME.squad.compute_exact(g, p))


@add("lm-eval", "squad compute_f1", "f1", "lm_eval/api/squad_metrics.py:compute_f1")
def _(g, p, l):
    return float(LME.squad.compute_f1(g, p))


@add("lm-eval", "exact_match(ignore_case,ignore_punct)", "em",
     "lm_eval/api/metrics.py:exact_match_hf_evaluate")
def _(g, p, l):
    return float(LME.metrics["exact_match_hf_evaluate"]([p], [g], ignore_case=True, ignore_punctuation=True)["exact_match"])


MLQA_LANGS = {"en", "es", "hi", "vi", "de", "ar", "zh"}


@add("lm-eval", "mlqa exact_match_score", "em", "lm_eval/tasks/mlqa/utils.py:exact_match_score", MLQA_LANGS)
def _(g, p, l):
    return float(LME.mlqa["exact_match_score"](p, g, l))


@add("lm-eval", "mlqa f1_score", "f1", "lm_eval/tasks/mlqa/utils.py:f1_score", MLQA_LANGS)
def _(g, p, l):
    return float(LME.mlqa["f1_score"](p, g, l))


TYDI_LANGS = {"ar", "bn", "en", "fi", "id", "ko", "ru", "sw", "te"}


@add("lm-eval", "tydiqa f1_score", "f1", "lm_eval/tasks/tydiqa/utils.py:f1_score", TYDI_LANGS)
def _(g, p, l):
    return float(LME.tydi["f1_score"](p, g, l))


# ---- lighteval ----
from lighteval.metrics.metrics_sample import ExactMatches, F1_score  # noqa: E402
from lighteval.metrics.normalizations import get_multilingual_normalizer  # noqa: E402
from lighteval.utils.language import Language  # noqa: E402

_LV_LANG = {
    "hi": Language.HINDI, "bn": Language.BENGALI, "ur": Language.URDU, "ar": Language.ARABIC,
    "zh": Language.CHINESE, "ja": Language.JAPANESE, "en": Language.ENGLISH, "fr": Language.FRENCH,
    "de": Language.GERMAN, "vi": Language.VIETNAMESE, "ko": Language.KOREAN, "el": Language.GREEK,
    "fa": Language.PERSIAN, "th": Language.THAI, "es": Language.SPANISH, "tr": Language.TURKISH,
    "hy": Language.ARMENIAN, "ta": Language.TAMIL, "am": Language.AMHARIC, "my": Language.BURMESE, "km": Language.KHMER,
}
_lv_norm_raw = get_multilingual_normalizer.__wrapped__ if hasattr(get_multilingual_normalizer, "__wrapped__") else get_multilingual_normalizer
_lv_cache: dict = {}


def _lv(l):
    if l not in _lv_cache:
        n = _lv_norm_raw(_LV_LANG[l])
        _lv_cache[l] = (
            ExactMatches(normalize_gold=n, normalize_pred=n, type_exact_match="full"),
            F1_score(normalize_gold=n, normalize_pred=n),
        )
    return _lv_cache[l]


@add("lighteval", "em (default, strip only)", "em", "metrics/metrics.py Metrics.exact_match -> ExactMatches(strip_strings=True)")
def _(g, p, l):
    return float(ExactMatches(strip_strings=True).compute_one_item(g, p))


@add("lighteval", "f1 (default, no normaliser)", "f1", "metrics/metrics.py Metrics.f1_score -> F1_score()")
def _(g, p, l):
    return float(F1_score().compute_one_item(g, p))


@add("lighteval", "MultilingualQuasiExactMatch", "em",
     "metrics/dynamic_metrics.py:MultilingualQuasiExactMatchMetric + normalizations.get_multilingual_normalizer",
     set(_LV_LANG))
def _(g, p, l):
    return float(_lv(l)[0].compute_one_item(g, p))


@add("lighteval", "MultilingualQuasiF1", "f1", "metrics/dynamic_metrics.py:MultilingualQuasiF1ScoreMetric", set(_LV_LANG))
def _(g, p, l):
    return float(_lv(l)[1].compute_one_item(g, p))


# ---- inspect_ai ----
from inspect_ai.scorer._classification import max_exact_score, max_f1_score  # noqa: E402
from inspect_ai.scorer._common import match_str  # noqa: E402


@add("inspect_ai", "match(location='exact')", "em", "scorer/_common.py:match_str")
def _(g, p, l):
    return float(match_str(p, g, location="exact")[1])


@add("inspect_ai", "match() default (end)", "em", "scorer/_common.py:match_str location='end'")
def _(g, p, l):
    return float(match_str(p, g, location="end")[1])


@add("inspect_ai", "exact()", "em", "scorer/_classification.py:max_exact_score")
def _(g, p, l):
    return float(max_exact_score(p, [g]))


@add("inspect_ai", "f1()", "f1", "scorer/_classification.py:max_f1_score")
def _(g, p, l):
    return float(max_f1_score(p, [g]))


# ---- HELM ----
HELM = loaders.helm()


@add("helm", "exact_match", "em", "benchmark/metrics/evaluate_reference_metrics.py:exact_match")
def _(g, p, l):
    return float(HELM["exact_match"](g, p))


@add("helm", "quasi_exact_match", "em", "evaluate_reference_metrics.py:quasi_exact_match / normalize_text")
def _(g, p, l):
    return float(HELM["quasi_exact_match"](g, p))


@add("helm", "f1_score", "f1", "evaluate_reference_metrics.py:f1_score")
def _(g, p, l):
    return float(HELM["f1_score"](g, p))


SEAHELM = loaders.extract(
    loaders.REPOS / "helm/src/helm/benchmark/metrics/seahelm_metrics.py", ["SEAHELMQAMetric"],
    loaders.STD + "\nclass Metric: pass\nfrom pythainlp.tokenize import word_tokenize\n",
)["SEAHELMQAMetric"]


@add("helm", "SEAHELMQAMetric squad_exact_match", "em",
     "benchmark/metrics/seahelm_metrics.py:SEAHELMQAMetric (xquad_th, indicqa, tydiqa-id)", {"th", "ta", "id", "en"})
def _(g, p, l):
    return float(SEAHELM(l).squad_exact_match_score(g, p))


@add("helm", "SEAHELMQAMetric squad_f1", "f1", "seahelm_metrics.py:SEAHELMQAMetric.squad_f1_score", {"th", "ta", "id", "en"})
def _(g, p, l):
    return float(SEAHELM(l).squad_f1_score(g, p))


# ---- simple-evals ----
SE = loaders.simple_evals()


@add("simple-evals", "drop_metric EM", "em", "drop_eval.py:drop_metric")
def _(g, p, l):
    return float(SE.drop["drop_metric"](p, [g])[0])


@add("simple-evals", "drop_metric F1", "f1", "drop_eval.py:drop_metric (F1 on 0-100 scale)")
def _(g, p, l):
    return float(SE.drop["drop_metric"](p, [g])[1]) / 100.0


# --------------------------------------------------------------------------
# ---- evalnorm (reference) ----
@add("evalnorm", "exact_match (reference)", "em", "src/evalnorm/metrics.py:exact_match")
def _(g, p, l):
    return evalnorm.exact_match(g, p, l)


@add("evalnorm", "f1 (reference)", "f1", "src/evalnorm/metrics.py:f1")
def _(g, p, l):
    return evalnorm.f1(g, p, l)


def verdict(case: Case, m: Metric, score: float) -> str:
    """PASS / FAIL / n/a"""
    if case.expect == "partial":
        if m.kind != "f1":
            return "n/a"
        return "PASS" if 0.0 < score < 1.0 else "FAIL"
    if case.expect == "same":
        return "PASS" if score >= 0.999 else "FAIL"
    if case.expect == "diff":
        return "PASS" if score < 0.999 else "FAIL"
    raise ValueError(case.expect)


def run():
    rows = []
    for m in METRICS:
        for c in CASES:
            if m.langs is not None and c.lang not in m.langs:
                continue
            try:
                s = m.fn(c.gold, c.pred, c.lang)
                err = None
            except Exception as e:  # noqa: BLE001
                s, err = float("nan"), f"{type(e).__name__}: {e}"[:120]
            v = "ERROR" if err else verdict(c, m, s)
            rows.append(dict(harness=m.harness, metric=m.name, kind=m.kind, where=m.where, case=c.id,
                             cat=c.cat, lang=c.lang, gold=c.gold, pred=c.pred, expect=c.expect,
                             debatable=c.debatable, note=c.note, score=None if err else round(s, 3),
                             verdict=v, error=err))
    return rows


# --------------------------------------------------------------------------
# Numeric answer extraction (MGSM-style): response text -> extracted -> score
# --------------------------------------------------------------------------
NUM_CASES = [
    # (id, lang, gold, response (lm-eval/inspect style), number-as-written + trailing punct for simple-evals "Prefix: N")
    ("en-ascii", "en", "42", "The answer is 42.", "42"),
    ("bn-ascii", "bn", "42", "উত্তর হল 42।", "42।"),
    ("bn-native", "bn", "42", "উত্তর হল ৪২।", "৪২।"),
    ("te-native", "te", "42", "సమాధానం ౪౨.", "౪౨."),
    ("th-native", "th", "42", "คำตอบคือ ๔๒", "๔๒"),
    ("zh-nospace", "zh", "42", "答案是42。", "42。"),
    ("zh-fw", "zh", "42", "答案是 ４２。", "４２。"),
    ("ja-fw", "ja", "42", "答えは４２です。", "４２です。"),
    ("hi-native", "hi", "42", "उत्तर: ४२", "४२"),
    ("ar-native", "ar", "42", "الإجابة: ٤٢", "٤٢"),
    ("fr-nnbsp-thousands", "fr", "1000", "La réponse est 1\u202f000.", "1\u202f000."),
]


def mgsm_lme_filters(lang):
    """Return (strict_regex, flexible_regex) from lm-eval native_cot yaml for lang, if present."""
    import re
    p = LME.base / "tasks" / "mgsm" / "native_cot" / f"mgsm_native_cot_{lang}.yaml"
    if not p.exists():
        return None
    txt = p.read_text(encoding="utf-8")
    pats = re.findall(r"regex_pattern: (.*)", txt)
    return pats[0], pats[1]


def run_numeric():
    rows = []
    em = LME.metrics["exact_match_hf_evaluate"]
    for cid, lang, gold, resp, num in NUM_CASES:
        out = dict(case=cid, lang=lang, gold=gold, response=resp, note=num)
        f = mgsm_lme_filters(lang)
        if f:
            for name, pat, gs in (("lm-eval mgsm_native_cot strict", f[0], 0), ("lm-eval mgsm_native_cot flexible", f[1], -1)):
                rf = LME.RegexFilter(regex_pattern=pat, group_select=gs)
                ext = rf.apply([[resp]], None)[0][0]
                ok = em([ext], [gold], ignore_case=True, ignore_punctuation=True)["exact_match"] == 1.0
                out[name] = (ext, bool(ok))
        else:
            out["lm-eval mgsm_native_cot strict"] = ("(no task)", None)
            out["lm-eval mgsm_native_cot flexible"] = ("(no task)", None)
        prefix = SE.mgsm["LANG_TO_ANSWER_PREFIX"].get(lang) or {"hi": "उत्तर", "ar": "الإجابة"}.get(lang)
        resp_se = f"{prefix}: {num}"
        ext = SE.mgsm["parse_answer"](resp_se, prefix)
        out["simple-evals mgsm parse_answer+score"] = (ext, bool(SE.mgsm["score_mgsm"](gold, ext)))
        ans, ok = match_str(resp, gold, location="end", numeric=True)
        out["inspect_ai match(numeric=True)"] = (ans, ok)
        rows.append(out)
    return rows


# --------------------------------------------------------------------------
def to_markdown(rows, nrows):
    metrics = []
    for r in rows:
        k = (r["harness"], r["metric"])
        if k not in metrics:
            metrics.append(k)
    cats = []
    for c in CASES:
        if c.cat not in cats:
            cats.append(c.cat)
    out = []
    out.append("## Summary: failures per harness/metric and category\n")
    out.append("Cells: FAIL count / applicable cases (debatable cases excluded; partial only counted for F1).\n")
    out.append("| harness | metric | " + " | ".join(cats) + " | total fail |")
    out.append("|---|---|" + "---|" * (len(cats) + 1))
    for h, mname in metrics:
        cells = []
        tot = 0
        for cat in cats:
            rs = [r for r in rows if r["harness"] == h and r["metric"] == mname and r["cat"] == cat
                  and not r["debatable"] and r["verdict"] in ("PASS", "FAIL", "ERROR")]
            f = sum(r["verdict"] != "PASS" for r in rs)
            tot += f
            cells.append(f"{f}/{len(rs)}" if rs else "–")
        out.append(f"| {h} | {mname} | " + " | ".join(cells) + f" | **{tot}** |")

    out.append("\n## Full matrix (score; ✗ = wrong verdict)\n")
    ids = [c.id for c in CASES]
    out.append("| case | expect | " + " | ".join(f"{h}<br>{m}" for h, m in metrics) + " |")
    out.append("|---|---|" + "---|" * len(metrics))
    idx = {(r["harness"], r["metric"], r["case"]): r for r in rows}
    for c in CASES:
        cells = []
        for h, m in metrics:
            r = idx.get((h, m, c.id))
            if r is None:
                cells.append("")
            elif r["verdict"] == "n/a":
                cells.append("·")
            elif r["verdict"] == "ERROR":
                cells.append("ERR")
            else:
                mark = "" if r["verdict"] == "PASS" else " ✗"
                cells.append(f"{r['score']:g}{mark}")
        d = " (debatable)" if c.debatable else ""
        out.append(f"| {c.id}{d} | {c.expect} | " + " | ".join(cells) + " |")

    out.append("\n## Numeric extraction (MGSM-style)\n")
    keys = [k for k in nrows[0] if k not in ("case", "lang", "gold", "response", "note")]
    out.append("| case | response | " + " | ".join(keys) + " |")
    out.append("|---|---|" + "---|" * len(keys))
    for r in nrows:
        cells = []
        for k in keys:
            ext, ok = r[k]
            cells.append("–" if ok is None else f"`{ext}` {'✓' if ok else '✗'}")
        out.append(f"| {r['case']} | {r['response']} | " + " | ".join(cells) + " |")
    out.append("\n## Errors\n")
    for r in rows:
        if r["verdict"] == "ERROR":
            out.append(f"- {r['harness']} {r['metric']} {r['case']}: {r['error']}")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--md", default="results.md")
    ap.add_argument("--json", default="results.json")
    a = ap.parse_args()
    rows = run()
    nrows = run_numeric()
    md = to_markdown(rows, nrows)
    with open(a.md, "w", encoding="utf-8") as f:
        f.write(md)
    with open(a.json, "w", encoding="utf-8") as f:
        json.dump(dict(rows=rows, numeric=nrows), f, ensure_ascii=False, indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
    print(md)


if __name__ == "__main__":
    main()
