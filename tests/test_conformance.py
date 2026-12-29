from evalnorm import exact_match, f1
from evalnorm.conformance import CASES, run


def test_reference_exact_match_passes_every_strict_case():
    report = run(exact_match, kind="em")
    assert report.ok, report.summary()


def test_reference_f1_passes_every_strict_case():
    report = run(f1, kind="f1")
    assert report.ok, report.summary()


def test_case_ids_are_unique():
    ids = [c.id for c in CASES]
    assert len(ids) == len(set(ids))


def test_runner_catches_a_naive_scorer():
    naive = lambda g, p, lang: float(g.strip().lower() == p.strip().lower())
    report = run(naive, kind="em")
    failed = {r.case.id for r in report.failures}
    assert {"hi-danda", "zh-fullstop", "en-curly-dq", "vi-nfd"} <= failed


def test_runner_reports_scorer_errors_instead_of_crashing():
    def broken(g, p, lang):
        raise ValueError("boom")

    report = run(broken, kind="em")
    assert all(r.passed is None and "boom" in r.error for r in report.results)


def test_runner_language_filter():
    report = run(exact_match, kind="em", langs={"hi"})
    assert report.results and all(r.case.lang == "hi" for r in report.results)
