"""Kelas-haye paye: GeometricShape (valed), Polygon va CellShape.

Har shekl be soorat-e yek jadval (grid) az True/False sakhte mishavad va
method-e display() an ra ba karakter va rang-e delkhah dar console chap mikonad.
"""

import math
import unicodedata
from abc import ABC, abstractmethod

from . import theme

SOLID_CHARS = "█▓▒░■▀▄"
_EPS = 1e-7


def empty_grid(rows, cols):
    return [[False] * cols for _ in range(rows)]


def outline(grid):
    """Faghat khane-haye labe-ye shekl ra negah midarad (halat-e tu-khali)."""
    rows, cols = len(grid), len(grid[0])

    def filled(r, c):
        return 0 <= r < rows and 0 <= c < cols and grid[r][c]

    return [
        [
            grid[r][c] and not (
                filled(r - 1, c) and filled(r + 1, c)
                and filled(r, c - 1) and filled(r, c + 1)
            )
            for c in range(cols)
        ]
        for r in range(rows)
    ]


def is_wide(char):
    """Karakter-haye pahn (mesl-e emoji) do sotoon ja migirand."""
    return unicodedata.east_asian_width(char) in ("W", "F")


def cell_text(char, compact=False):
    """Har khane-ye shekl 2 sotoon ast ta morabba vaghean morabba dide shavad."""
    if is_wide(char):
        return char, "  "
    if compact:
        return char, " "
    if char in SOLID_CHARS:
        return char * 2, "  "
    return char + " ", "  "


class GeometricShape(ABC):
    """Kelas-e valed-e hame-ye shekl-ha."""

    name = "Shekl-e Hendesi"
    unit = "vahed"

    @abstractmethod
    def area(self):
        """Masahat-e shekl."""

    @abstractmethod
    def perimeter(self):
        """Mohit-e shekl."""

    @abstractmethod
    def grid(self):
        """Shekl be soorat-e list-e satr-ha az True/False."""

    def attributes(self):
        """Vijegi-haye in shekl (mesl-e zel', shoa', ...)."""
        return {k: v for k, v in vars(self).items() if not k.startswith("_")}

    def render(self, char="█", color=theme.DEFAULT_COLOR, hollow=False,
               compact=False):
        """Khorooji-ye matni-ye shekl (list-e satr-ha)."""
        cells = self.grid()
        if hollow:
            cells = outline(cells)
        on, off = cell_text(char, compact)
        palette = theme.COLORS.get(color, theme.COLORS[theme.DEFAULT_COLOR])[1]
        rows, cols = len(cells), len(cells[0])
        span = rows + cols * 0.5

        lines = []
        for r, row in enumerate(cells):
            last = max((c for c, v in enumerate(row) if v), default=-1)
            parts, current = [], None
            for c in range(last + 1):
                if not row[c]:
                    parts.append(off)
                    continue
                shade = palette[int((r + c * 0.5) / span * len(palette))]
                if shade != current:
                    parts.append(theme.code(shade))
                    current = shade
                parts.append(on)
            if current is not None:
                parts.append(theme.reset())
            lines.append("".join(parts))
        return lines

    def display(self, char="█", color=theme.DEFAULT_COLOR, hollow=False,
                compact=False, indent=4):
        """Shekl ra dar console namayesh midahad."""
        for line in self.render(char, color, hollow, compact):
            print(" " * indent + line)

    def __str__(self):
        values = ", ".join(
            "{}={}".format(k, v) for k, v in self.attributes().items())
        return "{}({})".format(self.name, values)


class Polygon(GeometricShape):
    """Chand-zelei: faghat ras-ha lazem ast; masahat, mohit va rasm khodkar ast."""

    @abstractmethod
    def vertices(self):
        """List-e (x, y) ras-ha be tartib. Mehvar-e y be samt-e paeen ast."""

    def _edges(self):
        points = self.vertices()
        return list(zip(points, points[1:] + points[:1]))

    def area(self):
        # Formoul-e band-e kafsh (Shoelace)
        total = sum(x1 * y2 - x2 * y1 for (x1, y1), (x2, y2) in self._edges())
        return abs(total) / 2

    def perimeter(self):
        return sum(math.hypot(x2 - x1, y2 - y1)
                   for (x1, y1), (x2, y2) in self._edges())

    def grid(self):
        # Rasm be ravesh-e scanline: baraye har satr, mahal-e ghat'e zel'-ha
        xs = [x for x, _ in self.vertices()]
        ys = [y for _, y in self.vertices()]
        min_x, min_y = min(xs), min(ys)
        width, height = max(xs) - min_x, max(ys) - min_y
        cols, rows = max(1, round(width)), max(1, round(height))
        cells = empty_grid(rows, cols)

        for r in range(rows):
            y = min_y + (r + 0.5) * height / rows
            crossings = sorted(
                x1 + (y - y1) * (x2 - x1) / (y2 - y1)
                for (x1, y1), (x2, y2) in self._edges()
                if min(y1, y2) <= y < max(y1, y2)
            )
            for left, right in zip(crossings[::2], crossings[1::2]):
                a = (left - min_x) * cols / width
                b = (right - min_x) * cols / width
                hits = [c for c in range(cols)
                        if a - _EPS <= c + 0.5 <= b + _EPS]
                if not hits:  # nok-e tiz: hadaghal yek khane
                    middle = (a + b) / 2
                    if abs(middle - round(middle)) < 1e-6:
                        hits = [round(middle) - 1, round(middle)]
                    else:
                        hits = [int(middle)]
                for c in hits:
                    cells[r][min(max(c, 0), cols - 1)] = True
        return cells


class CellShape(GeometricShape):
    """Tarh-haye khane-i: masahat = tedad-e khane-ha, mohit = labe-haye azad."""

    unit = "khane"

    def area(self):
        return sum(sum(row) for row in self.grid())

    def perimeter(self):
        cells = self.grid()
        rows, cols = len(cells), len(cells[0])
        edges = 0
        for r in range(rows):
            for c in range(cols):
                if not cells[r][c]:
                    continue
                for nr, nc in ((r - 1, c), (r + 1, c), (r, c - 1), (r, c + 1)):
                    if not (0 <= nr < rows and 0 <= nc < cols and cells[nr][nc]):
                        edges += 1
        return edges
