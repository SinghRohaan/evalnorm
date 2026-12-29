import pytest

from evalnorm import exact_match, f1, max_over_golds, normalize, tokenize


@pytest.mark.parametrize(
    "a, b, lang",
    [
        ("नई दिल्ली।", "नई दिल्ली", "hi"),  # danda
        ("मुंबई॥", "मुंबई", "mr"),  # double danda
        ("१९४७।", "1947", "hi"),  # Devanagari digits + danda
        ("U.S.A.", "USA", "en"),  # abbreviation dots
        ("O’Neill", "O'Neill", "en"),  # curly apostrophe
        ("Delhi,Mumbai", "Delhi Mumbai", "en"),  # comma doesn't fuse words
        ("1,000", "1000", "en"),  # thousands separator
        ("2,000.50", "2000.5", "en"),
        ("3,5", "3.5", "de"),  # decimal comma
        ("3,500", "3.5", "de"),
        ("1.000.000", "1000000", "de"),
        ("3.0", "3", "en"),
        ("“北京”。", "北京", "zh"),
        ("東京 大学", "東京大学", "ja"),  # optional space in unsegmented script
        ("İstanbul", "istanbul", "tr"),
    ],
)
def test_equivalent_answers_match(a, b, lang):
    assert exact_match(a, b, lang) == 1.0, (normalize(a, lang), normalize(b, lang))


@pytest.mark.parametrize(
    "a, b, lang",
    [
        ("3.5", "35", "en"),
        ("3.05", "3.5", "en"),
        ("100", "10", "en"),
        ("-5", "5", "en"),
        ("2–3", "23", "en"),
        ("٣٫٥", "٣٥", "ar"),
        ("1,2,3", "123", "en"),
        ("फ़ोन", "फोन", "hi"),  # nukta is meaningful
        ("Paris", "Pariss", "en"),
    ],
)
def test_different_answers_do_not_match(a, b, lang):
    assert exact_match(a, b, lang) == 0.0, (normalize(a, lang), normalize(b, lang))


def test_articles_are_language_specific():
    assert exact_match("The Eiffel Tower", "Eiffel Tower", "en") == 1.0
    assert exact_match("Der Rhein", "Rhein", "de") == 1.0
    # "die" is an article in German but a word in English
    assert normalize("die hard", "en") == "die hard"


def test_unsegmented_scripts_tokenise_by_character():
    assert tokenize("毛泽东主席", "zh") == list("毛泽东主席")
    assert tokenize("กรุงเทพ", "th")[0] == "ก"


def test_thai_combining_marks_stay_on_their_base():
    # Every token starts with a base character, never a dangling vowel/tone mark.
    import unicodedata

    for tok in tokenize("ที่กรุงเทพมหานคร", "th"):
        assert not unicodedata.category(tok[0]).startswith("M")


def test_f1_partial_credit_in_hindi_and_chinese():
    assert 0 < f1("महात्मा गांधी", "गांधी।", "hi") < 1
    assert f1("毛泽东", "毛泽东主席", "zh") == pytest.approx(0.75)


def test_f1_empty_answers():
    assert f1("", "", "en") == 1.0
    assert f1("Paris", "", "en") == 0.0


def test_max_over_golds():
    assert max_over_golds(exact_match, ["Bombay", "मुंबई"], "मुंबई।", "hi") == 1.0


def test_none_is_empty():
    assert normalize(None) == ""
