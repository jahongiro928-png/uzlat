"""Command line interface: python -m uzlat "text" """

import argparse
import sys

from . import convert, to_cyrillic, to_latin


def main() -> None:
    parser = argparse.ArgumentParser(
        prog="uzlat",
        description="Convert Uzbek text between Latin and Cyrillic.",
    )
    parser.add_argument("text", nargs="*", help="text to convert (default: read stdin)")
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--to-latin", action="store_true", help="force Cyrillic -> Latin")
    group.add_argument("--to-cyrillic", action="store_true", help="force Latin -> Cyrillic")
    args = parser.parse_args()

    text = " ".join(args.text) if args.text else sys.stdin.read()
    if args.to_latin:
        result = to_latin(text)
    elif args.to_cyrillic:
        result = to_cyrillic(text)
    else:
        result = convert(text)
    print(result, end="" if not args.text else "\n")


if __name__ == "__main__":
    main()
