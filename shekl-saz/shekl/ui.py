"""Ajza-ye zaheri-ye CLI: banner, kadr va vorudi gereftan."""

import shutil

from . import theme

_FONT = {
    "S": ("█▀▀", "▀▀█", "▀▀▀"),
    "H": ("█ █", "█▀█", "▀ ▀"),
    "E": ("█▀▀", "█▀▀", "▀▀▀"),
    "K": ("█ █", "█▀▄", "▀ ▀"),
    "L": ("█  ", "█  ", "▀▀▀"),
    "A": ("▄▀▄", "█▀█", "▀ ▀"),
    "Z": ("▀▀█", "▄▀ ", "▀▀▀"),
    " ": ("  ", "  ", "  "),
    "-": ("   ", "▀▀▀", "   "),
}


class Back(Exception):
    """Karbar 'b' zad va mikhahad be menu bargardad."""


def term_width():
    return shutil.get_terminal_size((90, 30)).columns


def width():
    return max(40, min(term_width() - 2, 84))


def clear():
    if theme.enabled():
        print("\033[2J\033[3J\033[H", end="")


def banner():
    clear()
    inner = width() - 2
    print(theme.gradient("╭" + "─" * inner + "╮"))
    side = theme.paint("│", theme.BLUE)
    for row in range(3):
        word = " ".join(_FONT[ch][row] for ch in "SHEKL-SAZ")
        print(side + theme.gradient(word.center(inner), bold=True) + side)
    subtitle = "rasm-e 50 shekl dar terminal  •  Python OOP"
    print(side + theme.paint(subtitle.center(inner), theme.GRAY) + side)
    print(theme.gradient("╰" + "─" * inner + "╯"))


def title(text):
    rest = max(0, width() - len(text) - 5)
    print()
    print(theme.paint("── ", theme.BLUE)
          + theme.paint(text, theme.GREEN, bold=True)
          + " " + theme.gradient("─" * rest))


def info(label, value):
    print("  {} {}".format(
        theme.paint("{:<14}".format(label), theme.CYAN),
        theme.paint(value, theme.WHITE)))


def error(text):
    print(theme.paint("  ✗ " + text, theme.RED))


def success(text):
    print(theme.paint("  ✓ " + text, theme.GREEN))


def key(letter, label):
    return theme.paint("[{}]".format(letter), theme.GREEN, bold=True) + " " + label


def ask(label, hint=""):
    prompt = theme.paint("  ❯ ", theme.GREEN, bold=True) + label
    if hint:
        prompt += theme.paint(" " + hint, theme.CYAN)
    return input(prompt + ": " + theme.reset()).strip()


def ask_int(label, minimum, maximum, default):
    """Adad migirad; Enter = pishfarz, b = bazgasht."""
    while True:
        text = ask(label, "({}-{}) [{}]".format(minimum, maximum, default))
        if not text:
            return default
        if text.lower() == "b":
            raise Back
        try:
            value = int(text)
        except ValueError:
            error("Lotfan faghat adad vared kon.")
            continue
        if minimum <= value <= maximum:
            return value
        error("Adad bayad beyn-e {} va {} bashe.".format(minimum, maximum))
