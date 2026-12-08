"""Barname-ye asli: menu, sakhtan-e shekl, tarikhche, rahnama va tanzimat."""

import unicodedata

from . import theme, ui
from .base import cell_text
from .history import History
from .registry import CATALOG, CATEGORIES

CHARACTERS = ("█", "▓", "▒", "░", "*", "#", "@", "●", "◆", "■", "+", "o")


def valid_char(text):
    """Faghat yek karakter-e ghabel-e didan."""
    return len(text) == 1 and unicodedata.category(text)[0] not in "CMZ"


class App:
    def __init__(self, history=None):
        self.history = history if history is not None else History()
        self.char = "█"
        self.color = theme.DEFAULT_COLOR
        self.hollow = False

    # ---------------------------------------------------------------- menu
    def run(self):
        notice = ""
        while True:
            ui.banner()
            self.show_catalog()
            self.show_commands()
            if notice:
                ui.error(notice)
                notice = ""
            choice = ui.ask("Entekhab-e shoma").lower()
            try:
                if choice == "q":
                    break
                elif choice == "h":
                    self.show_help()
                elif choice == "t":
                    self.show_history()
                elif choice == "r":
                    self.settings()
                elif choice.isdecimal() and int(choice) in CATALOG:
                    self.create(CATALOG[int(choice)])
                elif choice:
                    notice = "'{}' dar menu nist. Adad-e 1 ta {} ya h/t/r/q.".format(
                        choice, len(CATALOG))
            except ui.Back:
                pass
        self.goodbye()

    def show_catalog(self):
        columns = max(1, min(4, ui.width() // 21))
        for category in CATEGORIES:
            ui.title(category)
            entries = [e for e in CATALOG.values() if e.category == category]
            for i in range(0, len(entries), columns):
                line = "".join(
                    theme.paint("{:>3} ".format(e.number), theme.CYAN, bold=True)
                    + "{:<17}".format(e.name[:17])
                    for e in entries[i:i + columns])
                print(line.rstrip())

    def show_commands(self):
        print()
        print("  " + "   ".join([
            ui.key("h", "Rahnama"), ui.key("t", "Tarikhche"),
            ui.key("r", "Rang/Karakter"), ui.key("q", "Khorooj")]))
        print(theme.paint("  Alan: " + self.describe_style(), theme.GRAY))
        print()

    def describe_style(self):
        return "karakter '{}'  •  rang {}  •  {}".format(
            self.char, theme.COLORS[self.color][0],
            "tu-khali" if self.hollow else "tu-por")

    def goodbye(self):
        print()
        print(theme.gradient("  Khodahafez! Movaffagh bashi.", bold=True))

    def pause(self):
        print()
        ui.ask("Enter bezan ta bargardi")

    # ------------------------------------------------------- sakhtan-e shekl
    def create(self, entry):
        ui.banner()
        ui.title("{}. {}".format(entry.number, entry.name))
        print(theme.paint("  Enter = meghdar-e [pishfarz]   b = bazgasht",
                          theme.GRAY))
        while True:
            values = [ui.ask_int(p.label, p.minimum, p.maximum, p.default)
                      for p in entry.params]
            try:
                shape = entry.create(values)
                break
            except ValueError as problem:
                ui.error(str(problem))

        self.choose_char()
        self.choose_color()
        self.choose_style()
        self.draw(shape)
        self.history.add(entry.number, values, self.char, self.color,
                         self.hollow)
        self.pause()

    def draw(self, shape, char=None, color=None, hollow=None):
        char = self.char if char is None else char
        color = self.color if color is None else color
        hollow = self.hollow if hollow is None else hollow

        columns = len(shape.grid()[0])
        compact = columns * len(cell_text(char)[1]) + 4 > ui.term_width()

        ui.title(shape.name)
        print()
        shape.display(char, color, hollow, compact)
        print()
        unit = shape.unit
        square = unit if unit == "khane" else unit + "²"
        ui.info("Vijegi-ha", ", ".join(
            "{}={}".format(k, v) for k, v in shape.attributes().items()))
        ui.info("Masahat", "{} {}".format(self.number(shape.area()), square))
        ui.info("Mohit", "{} {}".format(
            self.number(shape.perimeter()),
            "labe" if unit == "khane" else unit))
        if compact:
            print(theme.paint(
                "  (Terminal baarik bood, shekl fesharde rasm shod.)",
                theme.YELLOW))

    @staticmethod
    def number(value):
        return "{:.2f}".format(value).rstrip("0").rstrip(".")

    # --------------------------------------------------------- rang va style
    def choose_char(self):
        ui.title("Karakter")
        items = ["{} {}".format(theme.paint("{:>2}".format(i), theme.CYAN), ch)
                 for i, ch in enumerate(CHARACTERS, 1)]
        for i in range(0, len(items), 6):
            print("  " + "      ".join(items[i:i + 6]))
        custom = len(CHARACTERS) + 1
        print("  " + theme.paint(str(custom), theme.CYAN) + " delkhah")
        while True:
            text = ui.ask("Karakter", "(1-{}) [Enter = {}]".format(
                custom, self.char))
            if not text:
                return
            if text.lower() == "b":
                raise ui.Back
            if text.isdecimal() and 1 <= int(text) <= len(CHARACTERS):
                self.char = CHARACTERS[int(text) - 1]
                return
            if text.isdecimal() and int(text) == custom:
                typed = ui.ask("Yek karakter type kon")
                if valid_char(typed):
                    self.char = typed
                    return
                ui.error("Faghat yek karakter (na faseleh).")
            else:
                ui.error("Gozine-ye na-motabar.")

    def choose_color(self):
        ui.title("Rang")
        keys = list(theme.COLORS)
        for i, name in enumerate(keys, 1):
            label, palette = theme.COLORS[name]
            sample = theme.gradient("██████", palette)
            end = "\n" if i % 3 == 0 or i == len(keys) else ""
            print("  {} {} {:<18}".format(
                theme.paint("{:>2}".format(i), theme.CYAN), sample, label),
                end=end)
        current = theme.COLORS[self.color][0]
        value = self._ask_keep("Rang", len(keys), current)
        if value:
            self.color = keys[value - 1]

    def choose_style(self):
        ui.title("Sabk")
        print("  {} tu-por     {} tu-khali".format(
            theme.paint("1", theme.CYAN), theme.paint("2", theme.CYAN)))
        value = self._ask_keep(
            "Sabk", 2, "tu-khali" if self.hollow else "tu-por")
        if value:
            self.hollow = value == 2

    def _ask_keep(self, label, maximum, current):
        """Shomare-ye gozine ya None (yani taghir nade)."""
        while True:
            text = ui.ask(label, "(1-{}) [Enter = {}]".format(maximum, current))
            if not text:
                return None
            if text.lower() == "b":
                raise ui.Back
            if text.isdecimal() and 1 <= int(text) <= maximum:
                return int(text)
            ui.error("Gozine-ye na-motabar.")

    def settings(self):
        ui.banner()
        self.choose_char()
        self.choose_color()
        self.choose_style()
        ui.success("Zakhire shod: " + self.describe_style())
        self.pause()

    # ------------------------------------------------------------ tarikhche
    def show_history(self):
        while True:
            ui.banner()
            ui.title("Tarikhche")
            if not len(self.history):
                print("  Hanooz chizi nakeshidi.")
                self.pause()
                return
            for i, item in enumerate(self.history, 1):
                entry = CATALOG.get(item["number"])
                name = entry.name if entry else "?"
                print("  {} {}  {:<20} {:<10} '{}' {}{}".format(
                    theme.paint("{:>2}".format(i), theme.CYAN, bold=True),
                    theme.paint(item["time"], theme.GRAY),
                    name,
                    "x".join(str(v) for v in item["values"]),
                    item["char"],
                    item["color"],
                    " (tu-khali)" if item["hollow"] else ""))
            print()
            print("  " + "   ".join([
                ui.key("shomare", "rasm-e dobare"),
                ui.key("p", "pak kardan"), ui.key("Enter", "bazgasht")]))
            text = ui.ask("Entekhab").lower()
            if text in ("", "b"):
                return
            if text == "p":
                self.history.clear()
                ui.success("Tarikhche pak shod.")
            elif text.isdecimal() and 1 <= int(text) <= len(self.history):
                self.redraw(self.history[int(text) - 1])
                self.pause()

    def redraw(self, item):
        try:
            shape = CATALOG[item["number"]].create(item["values"])
        except (KeyError, TypeError, ValueError):
            ui.error("In mored dige ghabel-e rasm nist.")
            return
        self.draw(shape, item["char"], item["color"], item["hollow"])

    # -------------------------------------------------------------- rahnama
    def show_help(self):
        ui.banner()
        ui.title("Rahnama")
        print("""
  1) Adad-e shekl ra bezan (1 ta 50). Mesal: 1 = Morabba, 6 = Shesh-Zelei
  2) Andaze-ha ra vared kon (arz, ertefa, shoa', ...)
  3) Karakter, rang va sabk (tu-por / tu-khali) ra entekhab kon
  4) Shekl hamrah ba masahat va mohit namayesh dade mishavad""")
        ui.title("Dastoor-ha")
        ui.info("1 ta 50", "sakhtan-e shekl")
        ui.info("h", "hamin safhe")
        ui.info("t", "tarikhche: didan, rasm-e dobare, pak kardan")
        ui.info("r", "taghir-e karakter, rang va sabk")
        ui.info("b", "bazgasht (vasat-e soal-ha)")
        ui.info("q", "khorooj  (Ctrl+C ham kar mikonad)")
        ui.title("Ejra-ye mostaghim (bedoon-e menu)")
        print('  python main.py -s 2 -p 20 8 -k "#" -r sabz')
        print("  python main.py --list")
        ui.title("Karakter-ha")
        print("  " + "  ".join(CHARACTERS) + "   + har karakter-e delkhah")
        print()
        print(theme.paint("  Nokte: Enter = meghdar-e pishfarz. Adad-e Farsi "
                          "ham ghabool ast.", theme.GRAY))
        print(theme.paint("  Rang-e karakter ra hamin ja ham mitooni avaz "
                          "koni:", theme.GRAY))
        self.choose_color()
        ui.success("Rang-e feli: " + theme.COLORS[self.color][0])
        self.pause()
