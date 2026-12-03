"""
Persian text normalization utilities for AdabAI.

This module provides deterministic normalization functions
for Persian and Arabic-script text.
"""

import re
import unicodedata


# Arabic characters that have Persian equivalents.
CHARACTER_MAP = {
    "ي": "ی",
    "ى": "ی",
    "ك": "ک",
    "ة": "ه",
    "ۀ": "ه",
    "ؤ": "و",
    "إ": "ا",
    "أ": "ا",
    "ٱ": "ا",
    "ئ": "ی",
}

# Persian and Arabic diacritic marks.
DIACRITICS_PATTERN = re.compile(
    r"[\u064B-\u065F\u0670]"
)

# Tatweel (character elongation).
TATWEEL = "\u0640"

# All common whitespace characters.
WHITESPACE_PATTERN = re.compile(r"\s+")

# Spaces and zero-width non-joiners.
MATCHING_SEPARATOR_PATTERN = re.compile(
    r"[\s\u200c\u200d]+"
)


def normalize_text(text: str) -> str:
    """
    Normalize Persian text while preserving its readability.

    Operations:
    - Unicode normalization
    - Arabic-to-Persian character conversion
    - Diacritic removal
    - Tatweel removal
    - Whitespace normalization

    Args:
        text: Original input text.

    Returns:
        Normalized text.
    """

    if not isinstance(text, str):
        raise TypeError("Input must be a string.")

    # Unicode canonical normalization.
    text = unicodedata.normalize("NFC", text)

    # Character mapping.
    text = "".join(
        CHARACTER_MAP.get(char, char)
        for char in text
    )

    # Remove diacritics.
    text = DIACRITICS_PATTERN.sub("", text)

    # Remove tatweel.
    text = text.replace(TATWEEL, "")

    # Normalize whitespace.
    text = WHITESPACE_PATTERN.sub(" ", text)

    return text.strip()


def normalize_for_matching(text: str) -> str:
    """
    Generate a canonical representation for text matching.

    Unlike normalize_text, this function removes spaces
    and zero-width characters to improve phrase matching.

    Args:
        text: Input text.

    Returns:
        Canonical text representation.
    """

    text = normalize_text(text)

    # Remove separators between words.
    text = MATCHING_SEPARATOR_PATTERN.sub("", text)

    return text


def normalize_batch(texts: list[str]) -> list[str]:
    """
    Normalize multiple text inputs.

    Args:
        texts: List of input strings.

    Returns:
        List of normalized strings.
    """

    return [
        normalize_text(text)
        for text in texts
    ]