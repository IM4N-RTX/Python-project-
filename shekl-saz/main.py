#!/usr/bin/env python3
"""Shekl-Saz — noghte-ye shoroo-e barname."""

import argparse
import sys

from shekl import __version__, theme
from shekl.app import App, valid_char
from shekl.registry import CATALOG


def parse_args(argv=None):
    parser = argparse.ArgumentParser(
        prog="shekl-saz",
        description="Rasm-e 50 shekl dar terminal. Bedoon-e argument, menu "
                    "baz mishavad.")
    parser.add_argument("-s", "--shekl", type=int, metavar="N",
                        help="shomare-ye shekl (1 ta 50)")
    parser.add_argument("-p", "--params", type=int, nargs="+", metavar="ADAD",
                        help="andaze-ha be tartib (ba --list bebin)")
    parser.add_argument("-k", "--karakter", default="█", help="yek karakter")
    parser.add_argument("-r", "--rang", default=theme.DEFAULT_COLOR,
                        choices=list(theme.COLORS), help="rang")
    parser.add_argument("--tukhali", action="store_true",
                        help="faghat labe-ye shekl")
    parser.add_argument("-l", "--list", action="store_true",
                        help="fehrest-e shekl-ha va vorudi-hayeshan")
    parser.add_argument("--no-color", action="store_true", help="bedoon-e rang")
    parser.add_argument("--version", action="version", version=__version__)
    args = parser.parse_args(argv)
    if args.params and args.shekl is None:
        parser.error("-p faghat hamrah-e -s kar mikonad")
    if not valid_char(args.karakter):
        parser.error("-k bayad daghighan yek karakter bashe")
    return parser, args


def print_list():
    for entry in CATALOG.values():
        params = ", ".join("{} [{}-{}]".format(p.label, p.minimum, p.maximum)
                           for p in entry.params)
        print("{:>3}  {:<20} {}".format(entry.number, entry.name, params))


def draw_once(parser, args):
    entry = CATALOG.get(args.shekl)
    if entry is None:
        parser.error("shomare-ye shekl bayad beyn-e 1 va {} bashe".format(
            len(CATALOG)))
    values = args.params or [p.default for p in entry.params]
    if len(values) != len(entry.params):
        parser.error("{} be {} adad niaz darad: {}".format(
            entry.name, len(entry.params),
            ", ".join(p.label for p in entry.params)))
    for value, p in zip(values, entry.params):
        if not p.minimum <= value <= p.maximum:
            parser.error("{} bayad beyn-e {} va {} bashe".format(
                p.label, p.minimum, p.maximum))
    try:
        shape = entry.create(values)
    except ValueError as problem:
        parser.error(str(problem))

    app = App()
    app.char, app.color, app.hollow = args.karakter, args.rang, args.tukhali
    app.draw(shape)
    app.history.add(entry.number, values, app.char, app.color, app.hollow)


def main(argv=None):
    theme.setup()
    parser, args = parse_args(argv)
    if args.no_color:
        theme.setup(no_color=True)

    if args.list:
        print_list()
    elif args.shekl is not None:
        draw_once(parser, args)
    else:
        app = App()
        app.char, app.color, app.hollow = args.karakter, args.rang, args.tukhali
        try:
            app.run()
        except (KeyboardInterrupt, EOFError):
            app.goodbye()
    return 0


if __name__ == "__main__":
    sys.exit(main())
