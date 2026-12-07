import uzlat

PAIRS = [
    ("Oʻzbekiston", "Ўзбекистон"),
    ("Toshkent", "Тошкент"),
    ("Gʻuzor", "Ғузор"),
    ("yosh", "ёш"),
    ("Ertalab", "Эрталаб"),
    ("ekologiya", "экология"),
    ("Yevropa", "Европа"),
    ("maʼno", "маъно"),
    ("Oʻzbekiston Respublikasi", "Ўзбекистон Республикаси"),
    ("SHAHAR", "ШАҲАР"),
    ("qalam", "қалам"),
    ("choy", "чой"),
]


def test_latin_to_cyrillic():
    for lat, cyr in PAIRS:
        assert uzlat.to_cyrillic(lat) == cyr, (lat, uzlat.to_cyrillic(lat), cyr)


def test_cyrillic_to_latin():
    for lat, cyr in PAIRS:
        assert uzlat.to_latin(cyr) == lat, (cyr, uzlat.to_latin(cyr), lat)


def test_apostrophe_variants():
    for apo in ["'", "`", "\u2018", "\u2019", "\u02bb", "\u02bc"]:
        assert uzlat.to_cyrillic(f"o{apo}zbek") == "ўзбек"
        assert uzlat.to_cyrillic(f"g{apo}isht") == "ғишт"


def test_non_letters_untouched():
    assert uzlat.to_cyrillic("Salom, 2026!") == "Салом, 2026!"
    assert uzlat.to_latin("Салом, 2026!") == "Salom, 2026!"


def test_detect_and_convert():
    assert uzlat.detect_script("Салом") == "cyrillic"
    assert uzlat.detect_script("Salom") == "latin"
    assert uzlat.detect_script("123") == "unknown"
    assert uzlat.convert("Салом") == "Salom"
    assert uzlat.convert("Salom") == "Салом"
