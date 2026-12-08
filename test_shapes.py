"""Test-ha (faghat ketabkhane-ye standard):  python -m unittest -v"""

import math
import os
import tempfile
import unittest

from shekl import designs, geometry as g
from shekl.base import GeometricShape, outline
from shekl.history import History
from shekl.registry import CATALOG


class CatalogTest(unittest.TestCase):
    def test_fifty_shapes(self):
        self.assertEqual(list(CATALOG), list(range(1, 51)))
        self.assertEqual(CATALOG[1].name, "Morabba")
        self.assertEqual(CATALOG[6].name, "Shesh-Zelei")

    def check(self, shape):
        self.assertIsInstance(shape, GeometricShape)
        cells = shape.grid()
        self.assertTrue(any(map(any, cells)), shape)
        self.assertEqual(len({len(row) for row in cells}), 1, shape)
        self.assertGreater(shape.area(), 0, shape)
        self.assertGreater(shape.perimeter(), 0, shape)
        self.assertTrue(shape.render("*", hollow=True))

    def test_defaults_and_limits(self):
        for entry in CATALOG.values():
            defaults = [p.default for p in entry.params]
            with self.subTest(entry.name):
                self.check(entry.create(defaults))
                for i, param in enumerate(entry.params):
                    for value in (param.minimum, param.maximum):
                        values = list(defaults)
                        values[i] = value
                        try:
                            shape = entry.create(values)
                        except ValueError:
                            continue  # tarkib-e gheyr-e mojaz
                        self.check(shape)

    def test_art_rows_have_equal_length(self):
        for name in dir(designs):
            if name.isupper():
                art = getattr(designs, name)
                self.assertEqual(len({len(row) for row in art}), 1, name)
                self.assertLessEqual(set("".join(art)), {"#", "."}, name)


class FormulaTest(unittest.TestCase):
    def test_square_and_rectangle(self):
        self.assertEqual((g.Square(5).area(), g.Square(5).perimeter()), (25, 20))
        rect = g.Rectangle(10, 4)
        self.assertEqual((rect.area(), rect.perimeter()), (40, 28))
        self.assertTrue(all(map(all, rect.grid())))
        self.assertEqual((len(rect.grid()), len(rect.grid()[0])), (4, 10))

    def test_triangles(self):
        tri = g.Triangle(6, 4)
        self.assertEqual((tri.area(), tri.perimeter()), (12, 16))
        right = g.RightTriangle(3, 4)
        self.assertAlmostEqual(right.area(), 6)
        self.assertAlmostEqual(right.perimeter(), 12)

    def test_circle_and_hexagon(self):
        self.assertAlmostEqual(g.Circle(3).area(), 9 * math.pi)
        self.assertAlmostEqual(g.Circle(3).perimeter(), 6 * math.pi)
        self.assertAlmostEqual(g.Hexagon(2).area(), 6 * math.sqrt(3))
        self.assertEqual(g.Hexagon(2).perimeter(), 12)

    def test_invalid_values(self):
        with self.assertRaises(ValueError):
            g.Ring(3, 5)
        with self.assertRaises(ValueError):
            g.Trapezoid(10, 5, 3)

    def test_hollow(self):
        edge = outline(g.Square(4).grid())
        self.assertEqual(sum(map(sum, edge)), 12)


class HistoryTest(unittest.TestCase):
    def test_save_load_clear(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "h.json")
            history = History(path, limit=2)
            for side in (3, 4, 5):
                history.add(1, [side], "#", "sabz", False)
            self.assertEqual([h["values"] for h in History(path)], [[4], [5]])
            history.clear()
            self.assertEqual(len(History(path)), 0)

    def test_broken_file(self):
        with tempfile.TemporaryDirectory() as folder:
            path = os.path.join(folder, "h.json")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write("{kharab")
            self.assertEqual(len(History(path)), 0)


if __name__ == "__main__":
    unittest.main()
