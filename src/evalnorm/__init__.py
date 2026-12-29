"""evalnorm: script-aware answer normalisation and a conformance suite for LLM eval scorers."""

from .metrics import exact_match, f1, max_over_golds
from .normalize import normalize, tokenize

__all__ = ["exact_match", "f1", "max_over_golds", "normalize", "tokenize"]
__version__ = "0.1.0"
