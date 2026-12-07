"""Core conversion logic for Uzbek Latin <-> Cyrillic."""

from __future__ import annotations

# Characters used in the current official Uzbek Latin alphabet.
TURNED_COMMA = "\u02bb"  # ʻ  (used in oʻ and gʻ)
APOSTROPHE = "\u02bc"  # ʼ  (tutuq belgisi, Cyrillic ъ)

# Different keyboards produce different apostrophes; treat them all the same.
_APOSTROPHE_VARIANTS = "'`\u2018\u2019\u02bb\u02bc\u2032\u00b4"

_CYR_VOWELS = set("аеёиоуўэюя")

_CYR_TO_LAT = {
    "а": "a", "б": "b", "в": "v", "г": "g", "д": "d", "е": "e", "ё": "yo",
    "ж": "j", "з": "z", "и": "i", "й": "y", "к": "k", "л": "l", "м": "m",
    "н": "n", "о": "o", "п": "p", "р": "r", "с": "s", "т": "t", "у": "u",
    "ф": "f", "х": "x", "ц": "ts", "ч": "ch", "ш": "sh", "ъ": APOSTROPHE,
    "ь": "", "э": "e", "ю": "yu", "я": "ya", "ў": "o" + TURNED_COMMA,
    "қ": "q", "ғ": "g" + TURNED_COMMA, "ҳ": "h",
}

# Latin digraphs (checked before single letters), all map to ONE Cyrillic letter.
_LAT_DIGRAPHS = {
    "sh": "ш", "ch": "ч", "yo": "ё", "yu": "ю", "ya": "я",
    "ts": "ц", "o'": "ў", "g'": "ғ",
}

_LAT_TO_CYR = {
    "a": "а", "b": "б", "d": "д", "e": "е", "f": "ф", "g": "г", "h": "ҳ",
    "i": "и", "j": "ж", "k": "к", "l": "л", "m": "м", "n": "н", "o": "о",
    "p": "п", "q": "қ", "r": "р", "s": "с", "t": "т", "u": "у", "v": "в",
    "x": "х", "y": "й", "z": "з",
}


def _normalize_apostrophes(text: str) -> str:
    for ch in _APOSTROPHE_VARIANTS:
        text = text.replace(ch, "'")
    return text


def _is_cyrillic_letter(ch: str) -> bool:
    return ch.lower() in _CYR_TO_LAT


def _apply_case(value: str, src: str, text: str, i: int) -> str:
    """Give `value` the capitalisation of the source letter `src`."""
    if not src.isupper():
        return value
    if len(value) == 1:
        return value.upper()
    # Multi-letter result: SH vs Sh depends on neighbours (ШАҲАР -> SHAHAR).
    nxt = text[i + 1] if i + 1 < len(text) else ""
    prv = text[i - 1] if i > 0 else ""
    if (nxt.isupper() and _is_cyrillic_letter(nxt)) or (
        prv.isupper() and _is_cyrillic_letter(prv)
    ):
        return value.upper()
    return value.capitalize()


def to_latin(text: str) -> str:
    """Convert Uzbek Cyrillic text to the Latin alphabet."""
    out: list[str] = []
    for i, ch in enumerate(text):
        low = ch.lower()
        if low not in _CYR_TO_LAT:
            out.append(ch)
            continue

        prev = text[i - 1].lower() if i > 0 else ""
        at_word_start = not prev.isalpha()

        if low == "е" and (at_word_start or prev in _CYR_VOWELS):
            value = "ye"
        elif low == "ц" and at_word_start:
            value = "s"
        else:
            value = _CYR_TO_LAT[low]
        out.append(_apply_case(value, ch, text, i))
    return "".join(out)


def to_cyrillic(text: str) -> str:
    """Convert Uzbek Latin text to the Cyrillic alphabet."""
    text = _normalize_apostrophes(text)
    out: list[str] = []
    i = 0
    n = len(text)
    while i < n:
        ch = text[i]
        pair = text[i : i + 2].lower()

        if pair in _LAT_DIGRAPHS:
            value = _LAT_DIGRAPHS[pair]
            out.append(value.upper() if ch.isupper() else value)
            i += 2
            continue

        low = ch.lower()
        prev_out = out[-1].lower() if out else ""
        at_word_start = not prev_out.isalpha()

        if pair == "ye":
            # "ye" -> е at word start or after a vowel, otherwise "йе".
            if at_word_start or prev_out in _CYR_VOWELS:
                value = "е"
            else:
                value = "йе"
            out.append(value.capitalize() if ch.isupper() else value)
            i += 2
            continue

        if low == "e" and at_word_start:
            value = "э"
        elif low == "'":
            value = "ъ"
        elif low in _LAT_TO_CYR:
            value = _LAT_TO_CYR[low]
        else:
            out.append(ch)
            i += 1
            continue

        out.append(value.upper() if ch.isupper() else value)
        i += 1
    return "".join(out)


def detect_script(text: str) -> str:
    """Return 'cyrillic', 'latin' or 'unknown' based on letter counts."""
    cyr = sum(1 for c in text if "\u0400" <= c <= "\u04ff")
    lat = sum(1 for c in text if c.isascii() and c.isalpha())
    if cyr == 0 and lat == 0:
        return "unknown"
    return "cyrillic" if cyr >= lat else "latin"


def convert(text: str) -> str:
    """Detect the script of `text` and convert it to the other one."""
    script = detect_script(text)
    if script == "cyrillic":
        return to_latin(text)
    if script == "latin":
        return to_cyrillic(text)
    return text
