"""Exact match and token F1 built on `evalnorm.normalize`."""

from __future__ import annotations

from collections import Counter
from collections.abc import Iterable

from .normalize import normalize, tokenize

__all__ = ["exact_match", "f1", "max_over_golds"]


def exact_match(gold: str, pred: str, lang: str | None = None) -> float:
    """1.0 if the answers are equal after normalisation, else 0.0."""
    return float(normalize(gold, lang) == normalize(pred, lang))


def f1(gold: str, pred: str, lang: str | None = None) -> float:
    """SQuAD-style token F1 with script-aware tokenisation."""
    g, p = tokenize(gold, lang), tokenize(pred, lang)
    if not g or not p:
        return float(g == p)
    common = Counter(g) & Counter(p)
    same = sum(common.values())
    if same == 0:
        return 0.0
    precision, recall = same / len(p), same / len(g)
    return 2 * precision * recall / (precision + recall)


def max_over_golds(metric, golds: Iterable[str], pred: str, lang: str | None = None) -> float:
    """Best score of `pred` against any accepted gold answer."""
    scores = [metric(g, pred, lang) for g in golds]
    return max(scores) if scores else 0.0
