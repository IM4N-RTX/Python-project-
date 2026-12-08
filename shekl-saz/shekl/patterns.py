"""Tarh-haye algorithmi (farzand-haye CellShape)."""

import math

from .base import CellShape, empty_grid


class Chessboard(CellShape):
    name = "Shatranji"

    def __init__(self, squares, square_size):
        self.squares = squares
        self.square_size = square_size

    def grid(self):
        size = self.squares * self.square_size
        k = self.square_size
        return [[(r // k + c // k) % 2 == 0 for c in range(size)]
                for r in range(size)]


class Spiral(CellShape):
    name = "Marpich"

    def __init__(self, size):
        self.size = size

    def grid(self):
        n = self.size
        cells = empty_grid(n, n)
        r, c = 0, 0
        cells[r][c] = True
        # Tool-e khat-ha: n-1, n-1, n-1, n-3, n-3, n-5, n-5, ...
        lengths = [n - 1] * 3
        step = n - 3
        while step > 0:
            lengths += [step, step]
            step -= 2
        directions = ((0, 1), (1, 0), (0, -1), (-1, 0))
        for i, length in enumerate(lengths):
            dr, dc = directions[i % 4]
            for _ in range(length):
                r, c = r + dr, c + dc
                cells[r][c] = True
        return cells


class Wave(CellShape):
    name = "Mowj"

    def __init__(self, width, amplitude):
        self.width = width
        self.amplitude = amplitude

    def grid(self):
        a = self.amplitude
        period = max(8, a * 4)
        cells = empty_grid(2 * a + 1, self.width)
        previous = None
        for c in range(self.width):
            r = a - round(a * math.sin(2 * math.pi * c / period))
            low, high = r, r
            if previous is not None:  # khat-e peyvaste
                if previous < r:
                    low = previous + 1
                elif previous > r:
                    high = previous - 1
            for row in range(low, high + 1):
                cells[row][c] = True
            previous = r
        return cells
