# Harness audit

`audit.py` feeds every conformance case through the real scoring functions of five eval harnesses and records which ones score equivalent answers below full credit, or different answers at full credit.

## Harness versions audited

| harness | commit | date |
|---|---|---|
| [EleutherAI/lm-evaluation-harness](https://github.com/EleutherAI/lm-evaluation-harness) | `65a25f43` | 2026-12-21 |
| [huggingface/lighteval](https://github.com/huggingface/lighteval) | `b97a653` | 2026-10-29 |
| [UKGovernmentBEIS/inspect_ai](https://github.com/UKGovernmentBEIS/inspect_ai) | `b2ed122` | 2026-12-28 |
| [stanford-crfm/helm](https://github.com/stanford-crfm/helm) | `63754d0` | 2026-06-05 |
| [openai/simple-evals](https://github.com/openai/simple-evals) | `652c89d` | 2026-04-22 |

## Functions tested

- **lm-eval**: `lm_eval/api/squad_metrics.py` (`compute_exact`, `compute_f1`, used by xquad, squadv2, coqa and others); `lm_eval/api/metrics.py:exact_match_hf_evaluate`; `tasks/mlqa/utils.py` and `tasks/tydiqa/utils.py`.
- **lighteval**: `metrics/metrics_sample.py` (`ExactMatches`, `F1_score`); `metrics/dynamic_metrics.py` (`MultilingualQuasiExactMatchMetric`, `MultilingualQuasiF1ScoreMetric`).
- **inspect_ai**: `scorer/_common.py:match_str` (behind `match()`); `scorer/_classification.py` (behind `exact()`, `f1()`).
- **HELM**: `metrics/evaluate_reference_metrics.py` (`exact_match`, `quasi_exact_match`, `f1_score`); `metrics/seahelm_metrics.py:SEAHELMQAMetric`.
- **simple-evals**: `drop_eval.py:drop_metric`.

`loaders.py` parses the upstream source files and executes only the scoring functions, so torch and datasets aren't needed for lm-eval, HELM and simple-evals. lighteval and inspect_ai are installed editable from their clones.

## Reproduce

```bash
mkdir repos && cd repos
git clone https://github.com/EleutherAI/lm-evaluation-harness && git -C lm-evaluation-harness checkout 65a25f43
git clone https://github.com/huggingface/lighteval && git -C lighteval checkout b97a653
git clone https://github.com/UKGovernmentBEIS/inspect_ai && git -C inspect_ai checkout b2ed122
git clone https://github.com/stanford-crfm/helm && git -C helm checkout 63754d0
git clone https://github.com/openai/simple-evals && git -C simple-evals checkout 652c89d
cd ..
python -m venv .venv && .venv/bin/pip install -e repos/lighteval -e repos/inspect_ai
.venv/bin/python -W ignore audit.py --md results.md --json results.json
```

`xquad_gold_scan.py /path/to/xquad` scans the real XQuAD gold answers (clone of google-deepmind/xquad) for characters the SQuAD normaliser mishandles.

## Known limits

- lighteval's Korean cases need the `mecab-ko` tokenizer; without it they are reported as errors, not failures.
- The audit tests scoring functions in isolation, not full harness runs. It shows which answers would be mis-scored, not how often models produce them; measuring that on real model outputs is the next milestone.
- Many individual bugs are already reported upstream (for example lm-eval #4675, #5029, #5141; inspect_ai #6798, #6890; HELM #4389). The point here is the shared test suite, not any single bug.
