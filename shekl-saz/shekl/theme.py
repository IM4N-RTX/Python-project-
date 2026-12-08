"""Tem-e abi-sabz va rang-haye ANSI."""

import os
import sys
from collections import OrderedDict

RESET = "\033[0m"
BOLD = "\033[1m"

# Rang-haye asli-ye tem (256-color)
BLUE = 33
CYAN = 44
TEAL = 43
GREEN = 48
GRAY = 244
WHITE = 255
RED = 203
YELLOW = 221

GRADIENT = (27, 33, 39, 38, 44, 43, 49, 48)

# kelid -> (esm-e namayeshi, code-haye rang)
COLORS = OrderedDict([
    ("abi-sabz", ("Abi-Sabz (teyfi)", GRADIENT)),
    ("abi", ("Abi", (33,))),
    ("sabz", ("Sabz", (42,))),
    ("firoozei", ("Firoozei", (44,))),
    ("ghermez", ("Ghermez", (196,))),
    ("narenji", ("Narenji", (208,))),
    ("zard", ("Zard", (226,))),
    ("banafsh", ("Banafsh", (135,))),
    ("soorati", ("Soorati", (205,))),
    ("sefid", ("Sefid", (255,))),
    ("rangin-kaman", ("Rangin-Kaman", (196, 208, 226, 46, 51, 33, 129))),
])
DEFAULT_COLOR = "abi-sabz"

_enabled = False


def _enable_windows_ansi():
    """Rang-haye ANSI ra dar console-e Windows faal mikonad."""
    try:
        import ctypes

        kernel32 = ctypes.windll.kernel32
        handle = kernel32.GetStdHandle(-11)
        mode = ctypes.c_ulong()
        if not kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            return False
        return bool(kernel32.SetConsoleMode(handle, mode.value | 0x0004))
    except Exception:
        return False


def setup(no_color=False):
    """Yek bar dar shoroo-e barname seda zade mishavad."""
    global _enabled
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, ValueError):
            pass

    if no_color or os.environ.get("NO_COLOR"):
        _enabled = False
    elif os.environ.get("FORCE_COLOR"):
        _enabled = True
    elif not sys.stdout.isatty():
        _enabled = False
    elif os.name == "nt":
        _enabled = _enable_windows_ansi()
    else:
        _enabled = True


def enabled():
    return _enabled


def code(color_number, bold=False):
    if not _enabled:
        return ""
    return "{}\033[38;5;{}m".format(BOLD if bold else "", color_number)


def reset():
    return RESET if _enabled else ""


def paint(text, color_number, bold=False):
    return "{}{}{}".format(code(color_number, bold), text, reset())


def gradient(text, colors=GRADIENT, bold=False):
    """Matn ra ba teyf-e rangi rang mikonad."""
    if not _enabled or not text:
        return text
    size = len(text)
    out = []
    for i, char in enumerate(text):
        out.append(code(colors[i * len(colors) // size], bold) + char)
    return "".join(out) + RESET
