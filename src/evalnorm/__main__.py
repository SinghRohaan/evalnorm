"""Command line: run the conformance suite against a scorer.

    python -m evalnorm conformance                      # evalnorm's own metrics
    python -m evalnorm conformance mypkg.scoring:em --kind em
    python -m evalnorm conformance mypkg.scoring:f1 --kind f1 --verbose

The scorer is any callable (gold, prediction, lang) -> float in [0, 1].
Exit code is 1 if any strict case fails, so it can gate CI.
"""

from __future__ import annotations

import argparse
import importlib
import sys

from . import exact_match, f1
from .conformance import run


def _load(spec: str):
    mod, _, attr = spec.partition(":")
    obj = importlib.import_module(mod)
    for part in attr.split("."):
        obj = getattr(obj, part)
    return obj


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="evalnorm")
    sub = p.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("conformance", help="run the conformance cases against a scorer")
    c.add_argument("scorer", nargs="?", help="module:callable taking (gold, pred, lang)")
    c.add_argument("--kind", choices=["em", "f1"], default=None)
    c.add_argument("--verbose", "-v", action="store_true")
    args = p.parse_args(argv)

    if args.scorer:
        targets = [(args.scorer, _load(args.scorer), args.kind or "em")]
    else:
        targets = [("evalnorm.exact_match", exact_match, "em"), ("evalnorm.f1", f1, "f1")]

    ok = True
    for name, fn, kind in targets:
        report = run(fn, kind=kind)
        print(f"{name}: {report.summary()}")
        if args.verbose:
            for r in report.results:
                mark = "ok " if r.passed else ("-- " if r.passed is None else "FAIL")
                print(f"  {mark} {r.case.id:18} {r.case.expect:7} score={r.score} {r.error}")
        ok &= report.ok
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
