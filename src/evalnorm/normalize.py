"""Script-aware answer normalisation for LLM evaluation.

The goal is narrow: two answers that differ only in orthography (punctuation,
quotes, Unicode composition, invisible characters, width, case, optional spaces
in unsegmented scripts) should normalise to the same string, while answers that
differ in meaning (3.5 vs 35, 2-3 vs 23, -5 vs 5) must not.

Every rule here is exercised by `evalnorm.conformance.CASES`.
"""

from __future__ import annotations

import re
import unicodedata

__all__ = ["UNSEGMENTED_LANGS", "normalize", "tokenize"]

# Characters that carry no visible content and only break string equality.
_INVISIBLE = {
    "\u200b",  # zero width space
    "\u200c",  # zero width non-joiner (orthographically optional in fa/hi)
    "\u200d",  # zero width joiner
    "\u2060",  # word joiner
    "\ufeff",  # BOM / zero width no-break space
    "\u00ad",  # soft hyphen
}

# Separators that sit *between digits* and change the number's meaning.
_DECIMAL_SEPS = {".", "\u066b"}  # ASCII full stop, Arabic decimal separator
_THOUSANDS_SEPS = {"\u066c", "\u202f", "\u00a0", "'", "\u2019"}  # Arabic thousands sep, NNBSP, NBSP, Swiss apostrophes
_RANGE_DASHES = {"-", "\u2010", "\u2011", "\u2012", "\u2013", "\u2014", "\u2212", "~", "\uff5e", "\u301c"}
_MINUS = {"-", "\u2212", "\u2012", "\u2013"}

# Punctuation deleted (not spaced) inside a word: apostrophes and abbreviation dots.
_IN_WORD_JOINERS = {"'", "\u2019", "\u02bc", ".", "\u00b7"}

# Languages that write a decimal comma (3,5 == 3.5).
_DECIMAL_COMMA_LANGS = {
    "de",
    "fr",
    "es",
    "it",
    "pt",
    "ru",
    "nl",
    "pl",
    "tr",
    "cs",
    "sv",
    "da",
    "fi",
    "nb",
    "id",
    "vi",
    "uk",
    "ro",
}

# Scripts written without spaces between words: tokenise by character and treat
# spaces between their characters as optional.
UNSEGMENTED_LANGS = {"zh", "ja", "th", "lo", "km", "my", "bo"}
_UNSEGMENTED_RANGES = (
    (0x0E00, 0x0E7F),  # Thai
    (0x0E80, 0x0EFF),  # Lao
    (0x0F00, 0x0FFF),  # Tibetan
    (0x1000, 0x109F),  # Myanmar
    (0x1780, 0x17FF),  # Khmer
    (0x3040, 0x30FF),  # Hiragana, Katakana
    (0x3400, 0x4DBF),  # CJK Ext A
    (0x4E00, 0x9FFF),  # CJK Unified
    (0xF900, 0xFAFF),  # CJK Compatibility
    (0x20000, 0x2FA1F),  # CJK Ext B+
)

ARTICLES = {
    "en": {"a", "an", "the"},
    "de": {"der", "die", "das", "den", "dem", "des", "ein", "eine", "einen", "einem", "einer", "eines"},
    "fr": {"le", "la", "les", "l", "un", "une", "des"},
    "es": {"el", "la", "los", "las", "un", "una", "unos", "unas"},
    "it": {"il", "lo", "la", "i", "gli", "le", "l", "un", "uno", "una"},
    "pt": {"o", "a", "os", "as", "um", "uma", "uns", "umas"},
}


def _is_unsegmented(ch: str) -> bool:
    cp = ord(ch)
    return any(lo <= cp <= hi for lo, hi in _UNSEGMENTED_RANGES)


def _fold_width(text: str) -> str:
    """NFKC only the full-width / half-width forms block, nothing else.

    Full NFKC would also rewrite superscripts, ligatures and Arabic presentation
    forms, which can change meaning (x² vs x2).
    """
    out = []
    for ch in text:
        cp = ord(ch)
        if 0xFF00 <= cp <= 0xFFEF or ch == "\u3000":
            out.append(unicodedata.normalize("NFKC", ch))
        else:
            out.append(ch)
    return "".join(out)


def _ascii_digits(text: str) -> str:
    out = []
    for ch in text:
        d = unicodedata.decimal(ch, None) if not ch.isascii() else None
        out.append(str(d) if d is not None else ch)
    return "".join(out)


def _is_punct(ch: str) -> bool:
    return unicodedata.category(ch).startswith("P")


def _protect_numbers(text: str, lang: str | None) -> str:
    """Rewrite separators that sit between digits into a canonical form.

    Runs after digits are ASCII. Keeps 3.5 != 35, 2-3 != 23 and -5 != 5 while
    letting 1,000 == 1000 and 3,5 == 3.5 (decimal-comma languages).
    """
    out: list[str] = []
    n = len(text)
    for i, ch in enumerate(text):
        prev = text[i - 1] if i > 0 else ""
        nxt = text[i + 1] if i + 1 < n else ""
        between_digits = prev.isdigit() and nxt.isdigit()
        comma_decimal = lang in _DECIMAL_COMMA_LANGS
        if between_digits and ch in (",", "."):
            run = re.match(r"\d+", text[i + 1 :])
            group_of_three = bool(run and len(run.group()) == 3 and not text[i + 1 + 3 : i + 2 + 3].isdigit())
            is_decimal = (ch == ",") == comma_decimal
            if is_decimal:
                out.append("\x01")  # decimal point placeholder (survives punctuation stripping)
            elif group_of_three:
                out.append("")  # thousands separator
            else:
                out.append("\x01" if ch == "." else ch)
        elif between_digits and ch in _DECIMAL_SEPS:
            out.append("\x01")
        elif between_digits and ch in _THOUSANDS_SEPS:
            out.append("")
        elif between_digits and ch in _RANGE_DASHES:
            out.append("\x02")  # range dash placeholder
        elif ch in _MINUS and nxt.isdigit() and (not prev or prev.isspace() or _is_punct(prev)):
            out.append("\x03")  # sign placeholder
        else:
            out.append(ch)
    return "".join(out)


def _strip_punct(text: str) -> str:
    """Delete punctuation inside a word (U.S.A. -> USA, O'Neill -> ONeill);
    turn it into a space elsewhere so neighbouring words don't fuse."""
    out = []
    n = len(text)
    for i, ch in enumerate(text):
        if not _is_punct(ch):
            out.append(ch)
            continue
        prev = text[i - 1] if i > 0 else " "
        nxt = text[i + 1] if i + 1 < n else " "
        inside = not prev.isspace() and not nxt.isspace() and not _is_punct(prev) and not _is_punct(nxt)
        joiner = ch in _IN_WORD_JOINERS
        out.append("" if inside and joiner and prev.isalnum() and nxt.isalnum() else " ")
    return "".join(out)


def normalize(text: str, lang: str | None = None, *, drop_articles: bool = True) -> str:
    """Normalise an answer string for comparison.

    Steps: NFC; drop invisible characters; fold full/half-width forms; map every
    Unicode decimal digit to ASCII; protect numeric separators; replace all
    Unicode punctuation with spaces; case-fold; drop articles for `lang`;
    collapse whitespace and remove optional spaces inside unsegmented scripts.
    """
    if text is None:
        return ""
    lang = (lang or "").lower().split("-")[0] or None
    s = unicodedata.normalize("NFC", text)
    s = "".join(ch for ch in s if ch not in _INVISIBLE)
    s = _fold_width(s)
    s = _ascii_digits(s)
    s = _protect_numbers(s, lang)
    s = _strip_punct(s)
    s = s.replace("\x01", ".").replace("\x02", "-").replace("\x03", "-")
    # 3.500 == 3.5 and 3.0 == 3: trailing zeros after a decimal point are insignificant.
    s = re.sub(r"(\d)\.(\d*?)0+(?!\d)", lambda m: m.group(1) + ("." + m.group(2) if m.group(2) else ""), s)
    s = s.casefold()
    # casefold turns Turkish İ into i + combining dot above; drop the dot.
    s = unicodedata.normalize("NFC", s.replace("i\u0307", "i"))
    words = s.split()
    if drop_articles:
        arts = ARTICLES.get(lang or "en", set())
        if arts:
            words = [w for w in words if w not in arts] or words
    s = " ".join(words)
    # Spaces between two unsegmented-script characters are optional.
    chars = list(s)
    for i in range(1, len(chars) - 1):
        if chars[i] == " " and _is_unsegmented(chars[i - 1]) and _is_unsegmented(chars[i + 1]):
            chars[i] = ""
    return "".join(chars)


def tokenize(text: str, lang: str | None = None) -> list[str]:
    """Tokens for token-level F1.

    Whitespace words, except that characters of unsegmented scripts (Chinese,
    Japanese, Thai, Lao, Khmer, Myanmar, Tibetan) become one token each, with
    combining marks attached to their base character.
    """
    norm = normalize(text, lang)
    tokens: list[str] = []
    for word in norm.split():
        buf = ""
        for ch in word:
            if _is_unsegmented(ch):
                if buf and not _is_unsegmented(buf[-1]):
                    tokens.append(buf)
                    buf = ""
                if unicodedata.category(ch).startswith("M") and tokens and not buf:
                    tokens[-1] += ch
                elif unicodedata.category(ch).startswith("M") and buf:
                    buf += ch
                else:
                    if buf:
                        tokens.append(buf)
                    buf = ch
            else:
                if buf and _is_unsegmented(buf[-1]):
                    tokens.append(buf)
                    buf = ""
                buf += ch
        if buf:
            tokens.append(buf)
    return tokens
