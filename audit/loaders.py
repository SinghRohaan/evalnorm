"""Load scoring functions from the cloned harness sources *in isolation*.

We never import the full harness packages for lm-eval / HELM / simple-evals
(they pull in torch, datasets, etc.). Instead we parse the real source file
with `ast`, pick the top-level definitions we need, and exec them in a fresh
namespace. The code that runs is byte-for-byte the upstream code at the
cloned commit. lighteval and inspect_ai are imported normally (installed
editable from the clones into .venv).
"""

from __future__ import annotations

import ast
import importlib.util
import os
import pathlib
import sys
import types

ROOT = pathlib.Path(__file__).resolve().parent
REPOS = pathlib.Path(os.environ.get("EVALNORM_AUDIT_REPOS", ROOT / "repos"))


def load_module(path: pathlib.Path, name: str) -> types.ModuleType:
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def extract(path: pathlib.Path, names: list[str], prelude: str = "") -> dict:
    """Exec selected top-level defs/assignments of `path` in a fresh namespace."""
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src)
    keep = []
    for node in tree.body:
        if isinstance(node, (ast.Import, ast.ImportFrom)):
            continue
        n = None
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            n = node.name
        elif isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name):
            n = node.targets[0].id
        elif isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            n = node.target.id
        if n in names:
            # drop decorators (registries) - they only register, never transform
            if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
                node.decorator_list = []
            keep.append(node)
    missing = set(names) - {
        getattr(n, "name", None) or getattr(getattr(n, "targets", [None])[0], "id", None)
        or getattr(getattr(n, "target", None), "id", None)
        for n in keep
    }
    if missing:
        raise RuntimeError(f"{path}: could not find {missing}")
    ns: dict = {}
    exec(prelude, ns)
    exec(compile(ast.Module(body=keep, type_ignores=[]), str(path), "exec"), ns)
    return ns


STD = """
import re, string, sys, unicodedata, collections, json, math
from collections import Counter
from functools import lru_cache
from typing import *
import numpy as np
"""


def lm_eval():
    base = REPOS / "lm-evaluation-harness" / "lm_eval"
    squad = load_module(base / "api" / "squad_metrics.py", "lme_squad_metrics")
    metrics = extract(base / "api" / "metrics.py", ["_punctuation_table", "exact_match_hf_evaluate"], STD)
    mlqa = extract(
        base / "tasks" / "mlqa" / "utils.py",
        ["PUNCT", "WHITESPACE_LANGS", "MIXED_SEGMENTATION_LANGS", "whitespace_tokenize",
         "mixed_segmentation", "normalize_answer", "f1_score", "exact_match_score"],
        STD,
    )
    tydi = extract(
        base / "tasks" / "tydiqa" / "utils.py",
        ["PUNCT", "whitespace_tokenize", "normalize_answer", "f1_score", "exact_match_score"],
        STD,
    )
    regex = extract(
        base / "filters" / "extraction.py",
        ["RegexFilter"],
        STD + "\nclass Filter: pass\n",
    )
    return types.SimpleNamespace(squad=squad, metrics=metrics, mlqa=mlqa, tydi=tydi,
                                 RegexFilter=regex["RegexFilter"], base=base)


def helm():
    p = REPOS / "helm" / "src" / "helm" / "benchmark" / "metrics" / "evaluate_reference_metrics.py"
    return extract(
        p,
        ["normalize_text", "exact_match", "quasi_exact_match", "prefix_exact_match",
         "quasi_prefix_exact_match", "f1_score"],
        STD + "\nfrom nltk.metrics.scores import f_measure\n",
    )


def simple_evals():
    base = REPOS / "simple-evals"
    drop = extract(
        base / "drop_eval.py",
        ["_remove_articles", "_white_space_fix", "EXCLUDE", "_remove_punc", "_lower", "_tokenize",
         "_normalize_answer", "_is_number", "_normalize_number", "_answer_to_bags", "_align_bags",
         "_compute_f1", "_match_numbers_if_present", "get_drop_metrics", "drop_metric"],
        STD + "\nfrom scipy.optimize import linear_sum_assignment\n",
    )
    mgsm = extract(base / "mgsm_eval.py", ["LANG_TO_ANSWER_PREFIX", "parse_answer", "score_mgsm"], STD)
    common = extract(
        base / "common.py",
        ["MULTILINGUAL_ANSWER_PATTERN_TEMPLATE", "MULTILINGUAL_ANSWER_REGEXES",
         "normalize_response", "normalize_extracted_answer"],
        STD,
    )
    return types.SimpleNamespace(drop=drop, mgsm=mgsm, common=common)
