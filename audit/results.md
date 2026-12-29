## Summary: failures per harness/metric and category

Cells: FAIL count / applicable cases (debatable cases excluded; partial only counted for F1).

| harness | metric | punct | quotes | nfc | space | width | digits | case | segment | false-pos | total fail |
|---|---|---|---|---|---|---|---|---|---|---|---|
| lm-eval | squad compute_exact | 14/14 | 8/8 | 5/5 | 3/6 | 1/1 | – | 3/4 | – | 2/7 | **36** |
| lm-eval | squad compute_f1 | 14/14 | 8/8 | 5/5 | 3/6 | 1/1 | – | 3/4 | 3/4 | 2/7 | **39** |
| lm-eval | exact_match(ignore_case,ignore_punct) | 0/14 | 1/8 | 5/5 | 6/6 | 1/1 | – | 4/4 | – | 5/7 | **22** |
| lm-eval | mlqa exact_match_score | 0/7 | 0/4 | 2/2 | 3/4 | – | – | 1/4 | – | 4/6 | **10** |
| lm-eval | mlqa f1_score | 0/7 | 0/4 | 2/2 | 3/4 | – | – | 1/4 | 0/2 | 4/6 | **10** |
| lm-eval | tydiqa f1_score | 0/4 | 0/2 | 1/1 | 2/3 | – | – | 0/1 | 0/1 | 4/5 | **7** |
| lighteval | em (default, strip only) | 14/14 | 8/8 | 5/5 | 5/6 | 1/1 | – | 4/4 | – | 0/7 | **37** |
| lighteval | f1 (default, no normaliser) | 14/14 | 8/8 | 5/5 | 3/6 | 1/1 | – | 4/4 | 3/4 | 0/7 | **38** |
| lighteval | MultilingualQuasiExactMatch | 0/14 | 0/8 | 5/5 | 3/6 | 1/1 | – | 4/4 | – | 5/7 | **18** |
| lighteval | MultilingualQuasiF1 | 0/14 | 0/8 | 5/5 | 3/6 | 1/1 | – | 4/4 | 0/4 | 5/7 | **18** |
| inspect_ai | match(location='exact') | 14/14 | 8/8 | 5/5 | 5/6 | 1/1 | – | 3/4 | – | 1/7 | **37** |
| inspect_ai | match() default (end) | 14/14 | 8/8 | 5/5 | 4/6 | 1/1 | – | 0/4 | – | 1/7 | **33** |
| inspect_ai | exact() | 14/14 | 8/8 | 5/5 | 3/6 | 1/1 | – | 2/4 | – | 0/7 | **33** |
| inspect_ai | f1() | 14/14 | 8/8 | 5/5 | 3/6 | 1/1 | – | 2/4 | 3/4 | 0/7 | **36** |
| helm | exact_match | 14/14 | 8/8 | 5/5 | 5/6 | 1/1 | – | 4/4 | – | 0/7 | **37** |
| helm | quasi_exact_match | 14/14 | 8/8 | 5/5 | 3/6 | 1/1 | – | 3/4 | – | 2/7 | **36** |
| helm | f1_score | 14/14 | 8/8 | 5/5 | 3/6 | 1/1 | – | 3/4 | 3/4 | 2/7 | **39** |
| helm | SEAHELMQAMetric squad_exact_match | 2/2 | 4/4 | – | 3/4 | – | – | 0/1 | – | 2/3 | **11** |
| helm | SEAHELMQAMetric squad_f1 | 2/2 | 4/4 | – | 3/4 | – | – | 0/1 | 0/2 | 2/3 | **11** |
| simple-evals | drop_metric EM | 14/14 | 8/8 | 5/5 | 3/6 | 1/1 | – | 3/4 | – | 1/7 | **35** |
| simple-evals | drop_metric F1 | 14/14 | 8/8 | 5/5 | 3/6 | 1/1 | – | 3/4 | 3/4 | 1/7 | **38** |
| evalnorm | exact_match (reference) | 0/14 | 0/8 | 0/5 | 0/6 | 0/1 | – | 0/4 | – | 0/7 | **0** |
| evalnorm | f1 (reference) | 0/14 | 0/8 | 0/5 | 0/6 | 0/1 | – | 0/4 | 0/4 | 0/7 | **0** |

## Full matrix (score; ✗ = wrong verdict)

| case | expect | lm-eval<br>squad compute_exact | lm-eval<br>squad compute_f1 | lm-eval<br>exact_match(ignore_case,ignore_punct) | lm-eval<br>mlqa exact_match_score | lm-eval<br>mlqa f1_score | lm-eval<br>tydiqa f1_score | lighteval<br>em (default, strip only) | lighteval<br>f1 (default, no normaliser) | lighteval<br>MultilingualQuasiExactMatch | lighteval<br>MultilingualQuasiF1 | inspect_ai<br>match(location='exact') | inspect_ai<br>match() default (end) | inspect_ai<br>exact() | inspect_ai<br>f1() | helm<br>exact_match | helm<br>quasi_exact_match | helm<br>f1_score | helm<br>SEAHELMQAMetric squad_exact_match | helm<br>SEAHELMQAMetric squad_f1 | simple-evals<br>drop_metric EM | simple-evals<br>drop_metric F1 | evalnorm<br>exact_match (reference) | evalnorm<br>f1 (reference) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| hi-danda | same | 0 ✗ | 0.5 ✗ | 1 | 1 | 1 |  | 0 ✗ | 0.5 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0.5 ✗ | 0 ✗ | 0 ✗ | 0.5 ✗ |  |  | 0 ✗ | 0.5 ✗ | 1 | 1 |
| hi-ddanda | same | 0 ✗ | 0 ✗ | 1 | 1 | 1 |  | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| bn-danda | same | 0 ✗ | 0 ✗ | 1 |  |  | 1 | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| ur-fullstop | same | 0 ✗ | 0 ✗ | 1 |  |  |  | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| ar-comma | same | 0 ✗ | 0 ✗ | 1 | 1 | 1 | 1 | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| zh-fullstop | same | 0 ✗ | 0 ✗ | 1 | 1 | 1 |  | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| ja-fullstop | same | 0 ✗ | 0 ✗ | 1 |  |  |  | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| zh-fw-excl | same | 0 ✗ | 0 ✗ | 1 | 1 | 1 |  | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| my-section | same | 0 ✗ | 0 ✗ | 1 |  |  |  | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| am-fullstop | same | 0 ✗ | 0.5 ✗ | 1 |  |  |  | 0 ✗ | 0.5 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0.5 ✗ | 0 ✗ | 0 ✗ | 0.5 ✗ |  |  | 0 ✗ | 0.5 ✗ | 1 | 1 |
| hy-fullstop | same | 0 ✗ | 0 ✗ | 1 |  |  |  | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| km-khan | same | 0 ✗ | 0 ✗ | 1 |  |  |  | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| en-ellipsis | same | 0 ✗ | 0 ✗ | 1 | 1 | 1 | 1 | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 1 | 1 |
| en-endash | same | 0 ✗ | 0 ✗ | 1 | 1 | 1 | 1 | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 1 | 1 |
| en-curly-dq | same | 0 ✗ | 0 ✗ | 1 | 1 | 1 | 1 | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 1 | 1 |
| en-curly-apos | same | 0 ✗ | 0 ✗ | 1 | 1 | 1 | 1 | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 1 | 1 |
| fr-guillemets | same | 0 ✗ | 0.5 ✗ | 0 ✗ |  |  |  | 0 ✗ | 0.5 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0.5 ✗ | 0 ✗ | 0 ✗ | 0.5 ✗ |  |  | 0 ✗ | 0.5 ✗ | 1 | 1 |
| de-low-quotes | same | 0 ✗ | 0 ✗ | 1 | 1 | 1 |  | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| ja-corner | same | 0 ✗ | 0 ✗ | 1 |  |  |  | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| zh-booktitle | same | 0 ✗ | 0 ✗ | 1 | 1 | 1 |  | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| vi-nfd | same | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| fr-nfd | same | 0 ✗ | 0 ✗ | 0 ✗ |  |  |  | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| hi-nukta | same | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| ko-jamo | same | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 0 ✗ | ERR | ERR | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| el-oxia | same | 0 ✗ | 0 ✗ | 0 ✗ |  |  |  | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| en-nbsp | same | 1 | 1 | 0 ✗ | 1 | 1 | 1 | 0 ✗ | 1 | 1 | 1 | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| en-zwsp | same | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 1 | 1 |
| en-bom | same | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 1 | 1 |
| de-shy | same | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| hi-zwj (debatable) | same | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| fa-zwnj (debatable) | same | 0 ✗ | 0 ✗ | 0 ✗ |  |  |  | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| ja-ideo-space | same | 1 | 1 | 0 ✗ |  |  |  | 0 ✗ | 1 | 1 | 1 | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 1 | 1 |  |  | 1 | 1 | 1 | 1 |
| ja-fw-latin | same | 0 ✗ | 0 ✗ | 0 ✗ |  |  |  | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| ja-hw-kana (debatable) | same | 0 ✗ | 0 ✗ | 0 ✗ |  |  |  | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| hi-digits (debatable) | same | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 1 | 1 | 1 | 1 |
| bn-digits (debatable) | same | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 1 | 1 | 1 | 1 |
| ar-digits (debatable) | same | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 1 | 1 | 1 | 1 |
| fa-digits (debatable) | same | 0 ✗ | 0 ✗ | 0 ✗ |  |  |  | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 1 | 1 | 1 | 1 |
| th-digits (debatable) | same | 0 ✗ | 0 ✗ | 0 ✗ |  |  |  | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 1 | 1 | 1 | 1 |
| zh-fw-digits (debatable) | same | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 1 | 1 | 1 | 1 |
| de-eszett | same | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 1 | 1 | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| tr-dotted-i (debatable) | same | 0 ✗ | 0 ✗ | 0 ✗ |  |  |  | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ |  |  | 0 ✗ | 0 ✗ | 1 | 1 |
| en-article-cap | same | 1 | 1 | 0 ✗ | 1 | 1 | 1 | 0 ✗ | 0.8 ✗ | 0 ✗ | 0.8 ✗ | 0 ✗ | 1 | 1 | 1 | 0 ✗ | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| de-article-cap | same | 0 ✗ | 0.667 ✗ | 0 ✗ | 1 | 1 |  | 0 ✗ | 0.667 ✗ | 0 ✗ | 0.667 ✗ | 0 ✗ | 1 | 0 ✗ | 0.67 ✗ | 0 ✗ | 0 ✗ | 0.667 ✗ |  |  | 0 ✗ | 0.667 ✗ | 1 | 1 |
| es-article-cap | same | 0 ✗ | 0.667 ✗ | 0 ✗ | 1 | 1 |  | 0 ✗ | 0.667 ✗ | 0 ✗ | 0.667 ✗ | 0 ✗ | 1 | 0 ✗ | 0.67 ✗ | 0 ✗ | 0 ✗ | 0.667 ✗ |  |  | 0 ✗ | 0.667 ✗ | 1 | 1 |
| zh-partial | partial | · | 0 ✗ | · | · | 0.75 |  | · | 0 ✗ | · | 0.667 | · | · | · | 0 ✗ | · | · | 0 ✗ |  |  | · | 0 ✗ | · | 0.75 |
| ja-partial | partial | · | 0 ✗ | · |  |  |  | · | 0 ✗ | · | 0.571 | · | · | · | 0 ✗ | · | · | 0 ✗ |  |  | · | 0 ✗ | · | 0.667 |
| th-partial | partial | · | 0 ✗ | · |  |  |  | · | 0 ✗ | · | 0.667 | · | · | · | 0 ✗ | · | · | 0 ✗ | · | 0.667 | · | 0 ✗ | · | 0.96 |
| en-partial | partial | · | 0.667 | · | · | 0.667 | 0.667 | · | 0.571 | · | 0.667 | · | · | · | 0.67 | · | · | 0.667 | · | 0.667 | · | 0.667 | · | 0.667 |
| th-trailing-space | same | 1 | 1 | 0 ✗ |  |  |  | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 0 ✗ | 0.667 ✗ | 1 | 1 | 1 | 1 |
| th-inner-space (debatable) | same | 0 ✗ | 0 ✗ | 0 ✗ |  |  |  | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0.857 ✗ | 0 ✗ | 0 ✗ | 1 | 1 |
| ta-curly | same | 0 ✗ | 0 ✗ | 1 |  |  |  | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 1 | 1 |
| th-curly | same | 0 ✗ | 0 ✗ | 1 |  |  |  | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0.5 ✗ | 0 ✗ | 0 ✗ | 1 | 1 |
| th-fw-digits (debatable) | same | 0 ✗ | 0 ✗ | 0 ✗ |  |  |  | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 1 | 1 | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 0 ✗ | 1 | 1 | 1 | 1 |
| ar-decimal-fp | diff | 0 | 0 | 1 ✗ | 1 ✗ | 1 ✗ | 1 ✗ | 0 | 0 | 1 ✗ | 1 ✗ | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  | 0 | 0 | 0 | 0 |
| fa-decimal-fp | diff | 0 | 0 | 1 ✗ |  |  |  | 0 | 0 | 1 ✗ | 1 ✗ | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  | 0 | 0 | 0 | 0 |
| en-decimal-fp | diff | 1 ✗ | 1 ✗ | 1 ✗ | 1 ✗ | 1 ✗ | 1 ✗ | 0 | 0 | 1 ✗ | 1 ✗ | 0 | 0 | 0 | 0 | 0 | 1 ✗ | 1 ✗ | 1 ✗ | 1 ✗ | 0 | 0 | 0 | 0 |
| en-neg-fp | diff | 1 ✗ | 1 ✗ | 1 ✗ | 1 ✗ | 1 ✗ | 1 ✗ | 0 | 0 | 1 ✗ | 1 ✗ | 1 ✗ | 1 ✗ | 0 | 0 | 0 | 1 ✗ | 1 ✗ | 1 ✗ | 1 ✗ | 1 ✗ | 1 ✗ | 0 | 0 |
| en-range-fp | diff | 0 | 0 | 1 ✗ | 1 ✗ | 1 ✗ | 1 ✗ | 0 | 0 | 1 ✗ | 1 ✗ | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| zh-range-fp | diff | 0 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  | 0 | 0 | 0 | 0 |
| de-eszett-fp (debatable) | diff | 0 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 | 1 ✗ | 1 ✗ | 1 ✗ | 1 ✗ | 0 | 0 | 0 |  |  | 0 | 0 | 1 ✗ | 1 ✗ |
| hi-nukta-fp (debatable) | diff | 0 | 0 | 0 | 0 | 0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  | 0 | 0 | 0 | 0 |
| ar-digit-mix-fp | diff | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |  |  | 0 | 0 | 0 | 0 |

## Numeric extraction (MGSM-style)

| case | response | lm-eval mgsm_native_cot strict | lm-eval mgsm_native_cot flexible | simple-evals mgsm parse_answer+score | inspect_ai match(numeric=True) |
|---|---|---|---|---|---|
| en-ascii | The answer is 42. | `42.` ✓ | `42.` ✓ | `42` ✓ | `42` ✓ |
| bn-ascii | উত্তর হল 42। | `[invalid]` ✗ | `42` ✓ | `42` ✓ | `` ✗ |
| bn-native | উত্তর হল ৪২। | `[invalid]` ✗ | `[invalid]` ✗ | `৪২` ✗ | `` ✗ |
| te-native | సమాధానం ౪౨. | `[invalid]` ✗ | `[invalid]` ✗ | `౪౨` ✗ | `42` ✓ |
| th-native | คำตอบคือ ๔๒ | `[invalid]` ✗ | `[invalid]` ✗ | `๔๒` ✗ | `42` ✓ |
| zh-nospace | 答案是42。 | `[invalid]` ✗ | `42` ✓ | `42` ✓ | `` ✗ |
| zh-fw | 答案是 ４２。 | `[invalid]` ✗ | `[invalid]` ✗ | `４２` ✗ | `42` ✓ |
| ja-fw | 答えは４２です。 | `[invalid]` ✗ | `[invalid]` ✗ | `４２` ✗ | `` ✗ |
| hi-native | उत्तर: ४२ | – | – | `४२` ✗ | `42` ✓ |
| ar-native | الإجابة: ٤٢ | – | – | `٤٢` ✗ | `42` ✓ |
| fr-nnbsp-thousands | La réponse est 1 000. | `1` ✗ | `000.` ✗ | `000` ✗ | `0` ✗ |

## Errors

- lighteval MultilingualQuasiExactMatch ko-jamo: ImportError: The Korean tokenizer ("spacy.ko.KoreanTokenizer") requires [mecab-ko](https://bitbucket.org/eunjeon/mecab-k
- lighteval MultilingualQuasiF1 ko-jamo: ImportError: The Korean tokenizer ("spacy.ko.KoreanTokenizer") requires [mecab-ko](https://bitbucket.org/eunjeon/mecab-k