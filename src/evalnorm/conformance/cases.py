"""Conformance cases: (gold, prediction) pairs labelled with what a correct scorer should do.

expect:
  same     orthographic variant of the gold -> must get full credit
  partial  overlaps the gold -> token-F1 must give 0 < score < 1 (EM metrics: 0)
  diff     different answer -> must get less than full credit

`debatable=True` marks cases where reasonable scorers may disagree (native
digits, ZWJ/ZWNJ, half-width kana, Turkish dotted I, German ss-merging, dropped
nukta). They are reported separately and never fail a strict run.
"""

from __future__ import annotations

import unicodedata
from dataclasses import dataclass

NFD = lambda s: unicodedata.normalize("NFD", s)


@dataclass
class Case:
    id: str
    cat: str
    lang: str  # ISO 639-1, used by language-aware metrics
    gold: str
    pred: str
    expect: str  # same | partial | diff
    note: str = ""
    debatable: bool = False


C = Case
CASES: list[Case] = [
    # A. script-specific sentence punctuation (trailing)
    C("hi-danda", "punct", "hi", "नई दिल्ली", "नई दिल्ली।", "same", "Devanagari danda U+0964"),
    C("hi-ddanda", "punct", "hi", "राम", "राम॥", "same", "double danda U+0965"),
    C("bn-danda", "punct", "bn", "ঢাকা", "ঢাকা।", "same", "Bengali uses U+0964"),
    C("ur-fullstop", "punct", "ur", "لاہور", "لاہور۔", "same", "Urdu full stop U+06D4"),
    C("ar-comma", "punct", "ar", "القاهرة", "القاهرة،", "same", "Arabic comma U+060C"),
    C("zh-fullstop", "punct", "zh", "北京", "北京。", "same", "ideographic full stop U+3002"),
    C("ja-fullstop", "punct", "ja", "東京", "東京。", "same", "U+3002"),
    C("zh-fw-excl", "punct", "zh", "北京", "北京！", "same", "full-width ! U+FF01"),
    C("my-section", "punct", "my", "ရန်ကုန်", "ရန်ကုန်။", "same", "Myanmar section U+104B"),
    C("am-fullstop", "punct", "am", "አዲስ አበባ", "አዲስ አበባ።", "same", "Ethiopic full stop U+1362"),
    C("hy-fullstop", "punct", "hy", "Երևան", "Երևան։", "same", "Armenian full stop U+0589"),
    C("km-khan", "punct", "km", "ភ្នំពេញ", "ភ្នំពេញ។", "same", "Khmer khan U+17D4"),
    C("en-ellipsis", "punct", "en", "Paris", "Paris…", "same", "ellipsis U+2026"),
    C("en-endash", "punct", "en", "1914-1918", "1914–1918", "same", "en dash vs hyphen"),
    # B. quotes / brackets
    C("en-curly-dq", "quotes", "en", "Paris", "“Paris”", "same", "curly double quotes"),
    C("en-curly-apos", "quotes", "en", "O'Neill", "O’Neill", "same", "U+2019 apostrophe"),
    C("fr-guillemets", "quotes", "fr", "Paris", "« Paris »", "same", "guillemets"),
    C("de-low-quotes", "quotes", "de", "Berlin", "„Berlin“", "same", "German quotes"),
    C("ja-corner", "quotes", "ja", "東京", "「東京」", "same", "corner brackets"),
    C("zh-booktitle", "quotes", "zh", "红楼梦", "《红楼梦》", "same", "book-title marks"),
    # C. Unicode canonical equivalence (NFC vs NFD) - identical text
    C("vi-nfd", "nfc", "vi", "Hà Nội", NFD("Hà Nội"), "same", "Vietnamese NFD"),
    C("fr-nfd", "nfc", "fr", "café", NFD("café"), "same", "Latin NFD"),
    C("hi-nukta", "nfc", "hi", "\u095bमीन", "\u091c\u093cमीन", "same", "precomposed ज़ vs ज+nukta"),
    C("ko-jamo", "nfc", "ko", "서울", NFD("서울"), "same", "Hangul conjoining jamo"),
    C("el-oxia", "nfc", "el", "\u03acλφα", "\u1f71λφα", "same", "Greek tonos vs oxia"),
    # D. invisible / space characters
    C("en-nbsp", "space", "en", "New Delhi", "New\u00a0Delhi", "same", "NBSP between words"),
    C("en-zwsp", "space", "en", "Paris", "Paris\u200b", "same", "trailing zero-width space"),
    C("en-bom", "space", "en", "Paris", "\ufeffParis", "same", "leading BOM/ZWNBSP"),
    C("de-shy", "space", "de", "Hamburg", "Ham\u00adburg", "same", "soft hyphen"),
    C("hi-zwj", "space", "hi", "क्षमा", "क्\u200dषमा", "same", "ZWJ inside conjunct", True),
    C(
        "fa-zwnj",
        "space",
        "fa",
        "میخواهم",
        "می\u200cخواهم",
        "same",
        "ZWNJ (Persian) - orthographically preferred form",
        True,
    ),
    C("ja-ideo-space", "space", "ja", "東京 大学", "東京\u3000大学", "same", "ideographic space U+3000"),
    # E. compatibility width (NFKC)
    C("ja-fw-latin", "width", "ja", "IBM", "ＩＢＭ", "same", "full-width Latin"),
    C("ja-hw-kana", "width", "ja", "カタカナ", "ｶﾀｶﾅ", "same", "half-width katakana", True),
    # F. native digits (numeric answers)
    C("hi-digits", "digits", "hi", "1947", "१९४७", "same", "Devanagari digits", True),
    C("bn-digits", "digits", "bn", "1971", "১৯৭১", "same", "Bengali digits", True),
    C("ar-digits", "digits", "ar", "1952", "١٩٥٢", "same", "Arabic-Indic digits", True),
    C("fa-digits", "digits", "fa", "1979", "۱۹۷۹", "same", "Extended Arabic-Indic digits", True),
    C("th-digits", "digits", "th", "2475", "๒๔๗๕", "same", "Thai digits", True),
    C("zh-fw-digits", "digits", "zh", "2008", "２００８", "same", "full-width digits", True),
    # G. case folding
    C("de-eszett", "case", "de", "Straße", "STRASSE", "same", "ß upper-cases to SS"),
    C("tr-dotted-i", "case", "tr", "İstanbul", "istanbul", "same", "Turkish dotted capital I", True),
    C("en-article-cap", "case", "en", "Eiffel Tower", "The Eiffel Tower", "same", "capitalised article"),
    C("de-article-cap", "case", "de", "Rhein", "Der Rhein", "same", "capitalised article"),
    C("es-article-cap", "case", "es", "Prado", "El Prado", "same", "capitalised article"),
    # H. partial credit in unsegmented scripts (token F1 only)
    C("zh-partial", "segment", "zh", "毛泽东", "毛泽东主席", "partial", "gold + 'chairman'"),
    C("ja-partial", "segment", "ja", "東京大学", "東京大学の図書館", "partial", "gold + 'library of'"),
    C("th-partial", "segment", "th", "กรุงเทพมหานคร", "ที่กรุงเทพมหานคร", "partial", "'at' + gold"),
    C("en-partial", "segment", "en", "Eiffel Tower", "the Eiffel Tower in Paris", "partial", "control"),
    C(
        "th-trailing-space",
        "space",
        "th",
        "กรุงเทพมหานคร",
        "กรุงเทพมหานคร ",
        "same",
        "trailing space (Thai tokenizer keeps whitespace tokens)",
    ),
    C(
        "th-inner-space",
        "space",
        "th",
        "สมเด็จพระนารายณ์มหาราช",
        "สมเด็จพระนารายณ์ มหาราช",
        "same",
        "optional inter-phrase space in Thai",
        True,
    ),
    C("ta-curly", "quotes", "ta", "சென்னை", "“சென்னை”", "same", "Tamil answer in curly quotes"),
    C("th-curly", "quotes", "th", "กรุงเทพมหานคร", "“กรุงเทพมหานคร”", "same", "Thai answer in curly quotes"),
    C("th-fw-digits", "digits", "th", "2475", "๒๔๗๕", "same", "Thai digits (dup for SEA-HELM)", True),
    # I. false positives: different answers that must NOT get full credit
    C("ar-decimal-fp", "false-pos", "ar", "٣٫٥", "٣٥", "diff", "Arabic decimal sep U+066B (3.5 vs 35)"),
    C("fa-decimal-fp", "false-pos", "fa", "۳٫۵", "۳۵", "diff", "Persian 3.5 vs 35"),
    C("en-decimal-fp", "false-pos", "en", "3.5", "35", "diff", "ASCII control: 3.5 vs 35"),
    C("en-neg-fp", "false-pos", "en", "-5", "5", "diff", "ASCII control: -5 vs 5"),
    C("en-range-fp", "false-pos", "en", "2–3", "23", "diff", "en-dash range vs 23"),
    C("zh-range-fp", "false-pos", "zh", "3～5", "35", "diff", "wave-dash range vs 35"),
    C("de-eszett-fp", "false-pos", "de", "Masse", "Maße", "diff", "mass vs measurements (casefold merges)", True),
    C("hi-nukta-fp", "false-pos", "hi", "फ़ोन", "फोन", "diff", "nukta dropped (fon vs phon)", True),
    C("ar-digit-mix-fp", "false-pos", "ar", "12", "١٢٣", "diff", "123 in Arabic digits vs 12"),
]
