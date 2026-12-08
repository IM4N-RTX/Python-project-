"""Fehrest-e 50 shekl: shomare -> esm, daste, vorudi-ha va kelas."""

from collections import namedtuple
from functools import partial

from . import designs as d
from . import geometry as g
from . import patterns as p
from .pixelart import PixelArt

MAX_WIDTH = 60
MAX_HEIGHT = 40

Param = namedtuple("Param", "label default minimum maximum")


class Entry(namedtuple("Entry", "number name category factory params")):
    """Yek satr az menu."""

    def create(self, values=None):
        if values is None:
            values = [param.default for param in self.params]
        return self.factory(*values)


def _p(label, default, minimum, maximum):
    return Param(label, default, minimum, maximum)


GEOMETRY = "Ashkal-e Hendesi"
PATTERN = "Tarh-ha"
GAME = "Bazi"
VEHICLE = "Vasayel-e Naghliye"
TECH = "Technology"

CATEGORIES = (GEOMETRY, PATTERN, GAME, VEHICLE, TECH)

_SHAPES = [
    # --- Ashkal-e hendesi: 1 ta 18 ---
    (g.Square, GEOMETRY, [_p("Zel'", 10, 2, 40)]),
    (g.Rectangle, GEOMETRY, [_p("Arz", 16, 2, 60), _p("Ertefa", 8, 2, 40)]),
    (g.Triangle, GEOMETRY, [_p("Ghaede", 19, 3, 59), _p("Ertefa", 10, 2, 40)]),
    (g.Circle, GEOMETRY, [_p("Shoa'", 7, 2, 20)]),
    (g.Rhombus, GEOMETRY, [_p("Ghotr-e ofoghi", 15, 3, 59),
                           _p("Ghotr-e amudi", 13, 3, 39)]),
    (g.Hexagon, GEOMETRY, [_p("Zel'", 7, 3, 22)]),
    (g.Pentagon, GEOMETRY, [_p("Zel'", 9, 4, 24)]),
    (g.Octagon, GEOMETRY, [_p("Zel'", 6, 3, 16)]),
    (g.Ellipse, GEOMETRY, [_p("Shoa'-e ofoghi", 12, 2, 29),
                           _p("Shoa'-e amudi", 6, 2, 19)]),
    (g.RightTriangle, GEOMETRY, [_p("Ghaede", 12, 2, 60),
                                 _p("Ertefa", 10, 2, 40)]),
    (g.Trapezoid, GEOMETRY, [_p("Ghaede-ye bala", 10, 1, 58),
                             _p("Ghaede-ye paeen", 20, 3, 60),
                             _p("Ertefa", 8, 2, 40)]),
    (g.Parallelogram, GEOMETRY, [_p("Ghaede", 16, 2, 40),
                                 _p("Ertefa", 8, 2, 40),
                                 _p("Shib", 6, 0, 20)]),
    (g.Star, GEOMETRY, [_p("Shoa'", 11, 6, 22)]),
    (g.Ring, GEOMETRY, [_p("Shoa'-e khareji", 9, 3, 20),
                        _p("Shoa'-e dakheli", 5, 1, 19)]),
    (g.Cross, GEOMETRY, [_p("Tool", 15, 3, 39), _p("Zekhamat", 5, 1, 37)]),
    (g.Arrow, GEOMETRY, [_p("Tool", 22, 6, 60), _p("Arz", 11, 3, 39)]),
    (g.Heart, GEOMETRY, [_p("Arz", 19, 7, 45)]),
    (g.Crescent, GEOMETRY, [_p("Shoa'", 9, 4, 20)]),
    # --- Tarh-ha: 19 ta 23 ---
    (p.Chessboard, PATTERN, [_p("Tedad-e khane", 8, 2, 12),
                             _p("Andaze-ye har khane", 2, 1, 3)]),
    (p.Spiral, PATTERN, [_p("Andaze", 17, 5, 39)]),
    (p.Wave, PATTERN, [_p("Arz", 40, 8, 60), _p("Damane", 4, 1, 12)]),
    (g.Hourglass, PATTERN, [_p("Arz", 15, 3, 59), _p("Ertefa", 13, 3, 39)]),
    (g.Stairs, PATTERN, [_p("Tedad-e pelle", 6, 2, 12),
                         _p("Andaze-ye har pelle", 2, 1, 3)]),
]

_PIXEL = [
    # --- Bazi: 24 ta 34 ---
    ("Shamshir", GAME, d.SWORD),
    ("Separ", GAME, d.SHIELD),
    ("Taj", GAME, d.CROWN),
    ("Jaam-e Ghahremani", GAME, d.TROPHY),
    ("Taas", GAME, d.DICE),
    ("Daste-ye Bazi", GAME, d.GAMEPAD),
    ("Sandogh-e Ganj", GAME, d.CHEST),
    ("Kelid", GAME, d.KEY),
    ("Majoon-e Jadooyi", GAME, d.POTION),
    ("Bomb", GAME, d.BOMB),
    ("Ghal'e", GAME, d.CASTLE),
    # --- Vasayel-e naghliye: 35 ta 42 ---
    ("Mashin", VEHICLE, d.CAR),
    ("Kamion", VEHICLE, d.TRUCK),
    ("Otobus", VEHICLE, d.BUS),
    ("Havapeyma", VEHICLE, d.AIRPLANE),
    ("Mooshak", VEHICLE, d.ROCKET),
    ("Ghayegh", VEHICLE, d.BOAT),
    ("Ghatar", VEHICLE, d.TRAIN),
    ("Helikopter", VEHICLE, d.HELICOPTER),
    # --- Technology: 43 ta 50 ---
    ("Laptop", TECH, d.LAPTOP),
    ("Terminal", TECH, d.TERMINAL),
    ("Mobile", TECH, d.PHONE),
    ("WiFi", TECH, d.WIFI),
    ("Abr (Cloud)", TECH, d.CLOUD),
    ("Database", TECH, d.DATABASE),
    ("Pardazande (CPU)", TECH, d.CPU),
    ("Robot", TECH, d.ROBOT),
]


def _build():
    catalog = {}
    for factory, category, params in _SHAPES:
        number = len(catalog) + 1
        catalog[number] = Entry(number, factory.name, category,
                                factory, tuple(params))
    for name, category, art in _PIXEL:
        number = len(catalog) + 1
        height, width = len(art), len(art[0])
        params = (_p("Arz", width, width, MAX_WIDTH),
                  _p("Ertefa", height, height, MAX_HEIGHT))
        catalog[number] = Entry(number, name, category,
                                partial(PixelArt, name, art), params)
    return catalog


CATALOG = _build()
