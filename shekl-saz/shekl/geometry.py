"""Shekl-haye hendesi (kelas-haye farzand)."""

import math

from .base import GeometricShape, Polygon, empty_grid


class Rectangle(Polygon):
    name = "Mostatil"

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def vertices(self):
        return [(0, 0), (self.width, 0),
                (self.width, self.height), (0, self.height)]

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)


class Square(Rectangle):
    """Morabba yek mostatil ast ke arz va ertefa-ye an barabar ast."""

    name = "Morabba"

    def __init__(self, side):
        super().__init__(side, side)
        self.side = side

    def attributes(self):
        return {"side": self.side}


class Triangle(Polygon):
    """Mosallas-e motesavi-ol-saghein."""

    name = "Mosallas"

    def __init__(self, base, height):
        self.base = base
        self.height = height

    def vertices(self):
        return [(self.base / 2, 0), (self.base, self.height), (0, self.height)]

    def area(self):
        return self.base * self.height / 2

    def perimeter(self):
        return self.base + 2 * math.hypot(self.base / 2, self.height)


class RightTriangle(Polygon):
    name = "Mosallas-e Ghaem"

    def __init__(self, base, height):
        self.base = base
        self.height = height

    def vertices(self):
        return [(0, 0), (self.base, self.height), (0, self.height)]


class Rhombus(Polygon):
    name = "Lowzi"

    def __init__(self, diagonal_x, diagonal_y):
        self.diagonal_x = diagonal_x
        self.diagonal_y = diagonal_y

    def vertices(self):
        w, h = self.diagonal_x, self.diagonal_y
        return [(w / 2, 0), (w, h / 2), (w / 2, h), (0, h / 2)]


class RegularPolygon(Polygon):
    """Chand-zelei-ye montazam. Farzand-ha faghat sides va rotation midahand."""

    sides = 3
    rotation = -90  # darje

    def __init__(self, side):
        self.side = side

    def vertices(self):
        radius = self.side / (2 * math.sin(math.pi / self.sides))
        points = []
        for i in range(self.sides):
            angle = math.radians(self.rotation + i * 360 / self.sides)
            points.append((round(radius * math.cos(angle), 9),
                           round(radius * math.sin(angle), 9)))
        return points

    def area(self):
        return self.sides * self.side ** 2 / (4 * math.tan(math.pi / self.sides))

    def perimeter(self):
        return self.sides * self.side


class Pentagon(RegularPolygon):
    name = "Panj-Zelei"
    sides = 5
    rotation = -90


class Hexagon(RegularPolygon):
    name = "Shesh-Zelei"
    sides = 6
    rotation = 0


class Octagon(RegularPolygon):
    name = "Hasht-Zelei"
    sides = 8
    rotation = 22.5


class Ellipse(GeometricShape):
    name = "Beyzi"

    def __init__(self, radius_x, radius_y):
        self.radius_x = radius_x
        self.radius_y = radius_y

    def area(self):
        return math.pi * self.radius_x * self.radius_y

    def perimeter(self):
        # Taghrib-e Ramanujan
        a, b = self.radius_x, self.radius_y
        return math.pi * (3 * (a + b) - math.sqrt((3 * a + b) * (a + 3 * b)))

    def grid(self):
        a, b = self.radius_x, self.radius_y
        return [
            [((c - a) / (a + 0.4)) ** 2 + ((r - b) / (b + 0.4)) ** 2 <= 1
             for c in range(2 * a + 1)]
            for r in range(2 * b + 1)
        ]


class Circle(Ellipse):
    """Dayere yek beyzi ast ba do shoa'-e barabar."""

    name = "Dayere"

    def __init__(self, radius):
        super().__init__(radius, radius)
        self.radius = radius

    def attributes(self):
        return {"radius": self.radius}

    def perimeter(self):
        return 2 * math.pi * self.radius


class Trapezoid(Polygon):
    name = "Zoozanaghe"

    def __init__(self, top, bottom, height):
        if top >= bottom:
            raise ValueError("Ghaede-ye bala bayad kuchiktar az paeen bashe.")
        self.top = top
        self.bottom = bottom
        self.height = height

    def vertices(self):
        gap = (self.bottom - self.top) / 2
        return [(gap, 0), (gap + self.top, 0),
                (self.bottom, self.height), (0, self.height)]


class Parallelogram(Polygon):
    name = "Motevazi-ol-Azla"

    def __init__(self, base, height, slant):
        self.base = base
        self.height = height
        self.slant = slant

    def vertices(self):
        return [(self.slant, 0), (self.slant + self.base, 0),
                (self.base, self.height), (0, self.height)]


class Star(Polygon):
    name = "Setare"

    def __init__(self, radius):
        self.radius = radius

    def vertices(self):
        inner = self.radius * math.sin(math.radians(18)) / math.sin(
            math.radians(126))
        points = []
        for i in range(10):
            r = self.radius if i % 2 == 0 else inner
            angle = math.radians(-90 + i * 36)
            points.append((r * math.cos(angle), r * math.sin(angle)))
        return points


class Ring(GeometricShape):
    name = "Halghe"

    def __init__(self, outer, inner):
        if inner >= outer:
            raise ValueError("Shoa'-e dakheli bayad kuchiktar az khareji bashe.")
        self.outer = outer
        self.inner = inner

    def area(self):
        return math.pi * (self.outer ** 2 - self.inner ** 2)

    def perimeter(self):
        return 2 * math.pi * (self.outer + self.inner)

    def grid(self):
        size = 2 * self.outer + 1
        return [
            [self.inner - 0.4
             < math.hypot(c - self.outer, r - self.outer)
             <= self.outer + 0.4
             for c in range(size)]
            for r in range(size)
        ]


class Cross(Polygon):
    name = "Be-alave"

    def __init__(self, length, thickness):
        if thickness >= length:
            raise ValueError("Zekhamat bayad kamtar az tool bashe.")
        self.length = length
        self.thickness = thickness

    def vertices(self):
        n = self.length
        a = (n - self.thickness) / 2
        b = a + self.thickness
        return [(a, 0), (b, 0), (b, a), (n, a), (n, b), (b, b),
                (b, n), (a, n), (a, b), (0, b), (0, a), (a, a)]


class Arrow(Polygon):
    name = "Felesh"

    def __init__(self, length, width):
        self.length = length
        self.width = width

    def vertices(self):
        n, w = self.length, self.width
        neck = n - min(w / 2, n - 1)
        top, bottom = w / 3, 2 * w / 3
        return [(0, top), (neck, top), (neck, 0), (n, w / 2),
                (neck, w), (neck, bottom), (0, bottom)]


class Heart(Polygon):
    name = "Ghalb"

    def __init__(self, width):
        self.width = width

    def vertices(self):
        scale = self.width / 32
        points = []
        for i in range(180):
            t = 2 * math.pi * i / 180
            x = 16 * math.sin(t) ** 3
            y = (13 * math.cos(t) - 5 * math.cos(2 * t)
                 - 2 * math.cos(3 * t) - math.cos(4 * t))
            points.append((round(x * scale, 9), -y * scale))
        return points


class Crescent(GeometricShape):
    """Helal: yek dayere menha-ye dayere-ye ham-andaze-ye jabeja shode."""

    name = "Helal"
    _SHIFT = 0.6

    def __init__(self, radius):
        self.radius = radius

    def area(self):
        r = self.radius
        d = self._SHIFT * r
        overlap = (2 * r * r * math.acos(d / (2 * r))
                   - d / 2 * math.sqrt(4 * r * r - d * d))
        return math.pi * r * r - overlap

    def perimeter(self):
        # Kaman-e biruni + kaman-e daruni = mohit-e yek dayere-ye kamel
        return 2 * math.pi * self.radius

    def grid(self):
        r = self.radius
        size = 2 * r + 1
        cells = empty_grid(size, size)
        for row in range(size):
            for col in range(size):
                in_outer = math.hypot(col - r, row - r) <= r + 0.4
                in_cut = math.hypot(col - r - self._SHIFT * r, row - r) <= r
                cells[row][col] = in_outer and not in_cut
        width = max(c for line in cells for c, v in enumerate(line) if v) + 1
        return [line[:width] for line in cells]


class Hourglass(Polygon):
    name = "Saat-e Sheni"

    def __init__(self, width, height):
        self.width = width
        self.height = height

    def vertices(self):
        w, h = self.width, self.height
        middle = (w / 2, h / 2)
        return [(0, 0), (w, 0), middle, (w, h), (0, h), middle]

    def area(self):
        return self.width * self.height / 2  # do mosallas


class Stairs(Polygon):
    name = "Pelle"

    def __init__(self, steps, step_size):
        self.steps = steps
        self.step_size = step_size

    def vertices(self):
        k, n = self.step_size, self.steps
        points = [(0, 0)]
        for i in range(n):
            points.append(((i + 1) * k, i * k))
            points.append(((i + 1) * k, (i + 1) * k))
        points.append((0, n * k))
        return points
