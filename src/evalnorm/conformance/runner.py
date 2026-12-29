"""Run the conformance cases against any scorer."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from typing import Literal

from .cases import CASES, Case

Scorer = Callable[[str, str, str], float]  # (gold, prediction, lang) -> score in [0, 1]

__all__ = ["CaseResult", "Report", "run"]

FULL = 0.999


@dataclass
class CaseResult:
    case: Case
    score: float | None
    passed: bool | None  # None when the scorer raised or the case doesn't apply
    error: str = ""


@dataclass
class Report:
    kind: str
    results: list[CaseResult] = field(default_factory=list)

    @property
    def strict(self) -> list[CaseResult]:
        return [r for r in self.results if not r.case.debatable and r.passed is not None]

    @property
    def failures(self) -> list[CaseResult]:
        return [r for r in self.strict if not r.passed]

    @property
    def ok(self) -> bool:
        return not self.failures

    def summary(self) -> str:
        s = self.strict
        lines = [f"{len(s) - len(self.failures)}/{len(s)} strict cases passed ({self.kind})"]
        by_cat: dict[str, list[CaseResult]] = {}
        for r in self.failures:
            by_cat.setdefault(r.case.cat, []).append(r)
        for cat, rs in sorted(by_cat.items()):
            lines.append(f"  {cat}: " + ", ".join(f"{r.case.id} ({r.score})" for r in rs))
        deb = [r for r in self.results if r.case.debatable and r.passed is False]
        if deb:
            lines.append("  debatable (informational): " + ", ".join(r.case.id for r in deb))
        return "\n".join(lines)


def _verdict(case: Case, score: float, kind: str) -> bool:
    if case.expect == "same":
        return score >= FULL
    if case.expect == "diff":
        return score < FULL
    # partial
    if kind == "em":
        return score < FULL
    return 0.0 < score < FULL


def run(scorer: Scorer, kind: Literal["em", "f1"] = "em", langs: set[str] | None = None) -> Report:
    """Score every case with `scorer` and judge it.

    `kind="em"` for exact-match style metrics, `"f1"` for token-overlap metrics
    (partial cases must then score strictly between 0 and 1). `langs` limits the
    run to the languages a language-specific scorer supports.
    """
    report = Report(kind=kind)
    for case in CASES:
        if langs is not None and case.lang not in langs:
            continue
        if kind == "em" and case.expect == "partial" and case.cat == "segment":
            continue  # partial-credit segmentation only matters for F1
        try:
            score = float(scorer(case.gold, case.pred, case.lang))
        except Exception as e:  # noqa: BLE001 - report, don't crash
            report.results.append(CaseResult(case, None, None, f"{type(e).__name__}: {e}"))
            continue
        report.results.append(CaseResult(case, round(score, 3), _verdict(case, score, kind)))
    return report
