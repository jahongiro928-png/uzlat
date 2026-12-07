# uzlat

Uzbek **Latin ⇄ Cyrillic** transliteration for Python. Zero dependencies.

## Install

```bash
pip install uzlat
```

## Usage

```python
import uzlat

uzlat.to_cyrillic("Oʻzbekiston")   # 'Ўзбекистон'
uzlat.to_latin("Ўзбекистон")       # 'Oʻzbekiston'
uzlat.convert("Салом")             # auto-detects script -> 'Salom'
```

Command line:

```bash
python -m uzlat "Toshkent"            # Тошкент
python -m uzlat --to-latin "Ғузор"    # Gʻuzor
```

## Features

- Handles digraphs: sh, ch, yo, yu, ya, ts, oʻ, gʻ
- Accepts any apostrophe variant
- Preserves capitalisation (`Sh` vs `SH`) and non-letter characters
- Context rules for `е/ye` and `э/e` at the start of words

## Known limitations

- Rules follow the common modern Uzbek orthography. Rare loanword
  exceptions are not special-cased.
- Ambiguous sequences such as `s'h` are not handled.

## Contributing

Issues and pull requests are welcome, especially for new test words and
edge cases. Run the tests with `python -m pytest`.

## License

MIT
