"""uzlat: Uzbek Latin <-> Cyrillic transliteration.

>>> import uzlat
>>> uzlat.to_cyrillic("Oʻzbekiston")
'Ўзбекистон'
>>> uzlat.to_latin("Тошкент")
'Toshkent'
"""

from .converter import detect_script, to_cyrillic, to_latin, convert

__all__ = ["to_cyrillic", "to_latin", "convert", "detect_script"]
__version__ = "0.1.0"
