# evalnorm

**LLM evaluation tools score correct answers as wrong when they aren't written in English punctuation.** evalnorm is a conformance suite that measures this, plus a small, dependency-free reference scorer that gets it right.

```text
gold:        नई दिल्ली
prediction:  नई दिल्ली।          ← same answer, ends with a danda like every Hindi sentence

lm-evaluation-harness  squad exact match   0      ✗
lighteval              default em          0      ✗
inspect_ai             exact() / match()   0      ✗
HELM                   quasi_exact_match   0      ✗
openai/simple-evals    drop_metric         0      ✗
evalnorm               exact_match         1      ✓
```

## Why this exists

I found that EleutherAI's `lm-evaluation-harness` gave **an exact-match score of 0 to every correct Hindi answer that ended in a danda (।)** on XQuAD, because its SQuAD normaliser only strips ASCII punctuation ([fix: EleutherAI/lm-evaluation-harness#5141](https://github.com/EleutherAI/lm-evaluation-harness/pull/5141), independently verified on all 1,190 Hindi references). Then I checked whether it was a one-off.

It isn't. The same class of bug is in every major harness, across many scripts, and it's being fixed one issue at a time. evalnorm turns the bug class into a test suite anyone can run against their scorer, and a reference implementation they can adopt.

## Results: 5 harnesses, 21 scoring functions, 63 cases

Failures per category, on the main branch of each harness at the commits in [`audit/README.md`](audit/README.md). Debatable cases are excluded from the counts.

| harness | metric | script punctuation | quotes | NFC/NFD | invisible chars | full-width | case/articles | CJK/Thai partial F1 | false positives | **total** |
|---|---|---|---|---|---|---|---|---|---|---|
| lm-eval | squad `compute_exact` | 14/14 | 8/8 | 5/5 | 3/6 | 1/1 | 3/4 | – | 2/7 | **36** |
| lm-eval | squad `compute_f1` | 14/14 | 8/8 | 5/5 | 3/6 | 1/1 | 3/4 | 3/4 | 2/7 | **39** |
| lm-eval | `exact_match` (ignore case + punct) | 0/14 | 1/8 | 5/5 | 6/6 | 1/1 | 4/4 | – | 5/7 | **22** |
| lm-eval | mlqa `f1_score` | 0/7 | 0/4 | 2/2 | 3/4 | – | 1/4 | 0/2 | 4/6 | **10** |
| lighteval | `MultilingualQuasiF1` | 0/14 | 0/8 | 5/5 | 3/6 | 1/1 | 4/4 | 0/4 | 5/7 | **18** |
| lighteval | default `f1` | 14/14 | 8/8 | 5/5 | 3/6 | 1/1 | 4/4 | 3/4 | 0/7 | **38** |
| inspect_ai | `match()` | 14/14 | 8/8 | 5/5 | 4/6 | 1/1 | 0/4 | – | 1/7 | **33** |
| inspect_ai | `f1()` | 14/14 | 8/8 | 5/5 | 3/6 | 1/1 | 2/4 | 3/4 | 0/7 | **36** |
| HELM | `f1_score` | 14/14 | 8/8 | 5/5 | 3/6 | 1/1 | 3/4 | 3/4 | 2/7 | **39** |
| HELM | SEA-HELM QA F1 | 2/2 | 4/4 | – | 3/4 | – | 0/1 | 0/2 | 2/3 | **11** |
| simple-evals | `drop_metric` F1 | 14/14 | 8/8 | 5/5 | 3/6 | 1/1 | 3/4 | 3/4 | 1/7 | **38** |
| **evalnorm** | `f1` (reference) | **0/14** | **0/8** | **0/5** | **0/6** | **0/1** | **0/4** | **0/4** | **0/7** | **0** |

Full matrix with every score: [`audit/results.md`](audit/results.md).

What the categories mean:

- **Script punctuation**: danda `।` `॥` (Hindi, Marathi, Bengali, Nepali), `。` (Chinese, Japanese), `۔` (Urdu), `،` (Arabic), `။` (Burmese), `።` (Amharic), `։` (Armenian), `។` (Khmer), `…`.
- **Quotes**: `“ ”`, `’`, `« »`, `„ “`, `「 」`, `《 》`.
- **NFC/NFD**: the same text in two Unicode encodings, e.g. Hindi `ज़` written precomposed or as `ज` + nukta. 2.6% of XQuAD's Hindi gold answers use the precomposed form.
- **Invisible characters**: zero-width space, BOM, soft hyphen, NBSP, ideographic space.
- **False positives** matter as much: a naive Unicode fix makes `3.5` equal `35`, `٣٫٥` equal `٣٥` and `2–3` equal `23`. evalnorm keeps them apart.

## Use it

```bash
pip install git+https://github.com/SinghRohaan/evalnorm
```

```python
from evalnorm import exact_match, f1, normalize

exact_match("नई दिल्ली", "नई दिल्ली।", lang="hi")   # 1.0
exact_match("3.5", "35", lang="en")                  # 0.0
exact_match("3,5", "3.5", lang="de")                 # 1.0  (decimal comma)
f1("毛泽东", "毛泽东主席", lang="zh")                  # 0.75 (character tokens)
normalize("“Paris”…", "fr")                          # 'paris'
```

Zero dependencies, standard library only.

### Test your own scorer

Any callable `(gold, prediction, lang) -> float` works:

```bash
python -m evalnorm conformance mypackage.scoring:exact_match --kind em
python -m evalnorm conformance mypackage.scoring:token_f1 --kind f1 -v
```

```python
from evalnorm.conformance import run

report = run(my_scorer, kind="em")
print(report.summary())
assert report.ok  # use it as a CI gate
```

The command exits non-zero when a strict case fails, so it can gate CI.

## What the reference normaliser does

In order: Unicode NFC → drop invisible characters → fold full-width and half-width forms (only that block, not full NFKC, which would turn `x²` into `x2`) → map every Unicode decimal digit to ASCII → protect separators between digits (decimal points, language-aware decimal commas, thousands separators, range dashes, minus signs) → remove all Unicode punctuation → case-fold, including Turkish `İ` → drop articles for the answer's language → treat spaces between Chinese, Japanese, Thai, Lao, Khmer, Burmese and Tibetan characters as optional.

Token F1 tokenises those unsegmented scripts by character, so a partly correct Thai or Chinese answer gets partial credit instead of collapsing to exact match.

Every rule is pinned by a conformance case. Cases where reasonable scorers disagree (native digits vs ASCII, ZWJ/ZWNJ, half-width kana, `Maße` vs `Masse`) are marked `debatable`, reported separately and never fail a run.

## Status and roadmap

- [x] v0.1: 63 conformance cases, reference normaliser, audit of 5 harnesses
- [ ] Measure the effect on real model outputs: re-score published per-sample predictions on XQuAD, MLQA, TyDi QA, IndicQA and MGSM, and report how many "errors" are scoring artefacts and whether model rankings change
- [ ] Answer extraction: MGSM-style numbers in native digits, multiple-choice letters in Indic and Arabic scripts
- [ ] Nightly re-run of the audit against each harness's main branch
- [ ] Adoption PRs: one shared normaliser per harness instead of dozens of one-off fixes

Issues and new cases are welcome, especially from native speakers of languages not covered yet.

## Licence

MIT. XQuAD data used in the audit scripts is CC BY-SA 4.0 and is not redistributed here.
