"""PixelArt: tarh-haye pixeli ke be har arz va ertefa bozorg mishavand."""

from .base import CellShape


class PixelArt(CellShape):
    """Yek tarh-e pixeli ('#' = por, '.' = khali)."""

    def __init__(self, name, art, width=None, height=None):
        self.name = name
        self._art = art
        self.width = width or len(art[0])
        self.height = height or len(art)

    def attributes(self):
        return {"width": self.width, "height": self.height}

    def grid(self):
        # Bozorg-namayi ba ravesh-e nazdik-tarin hamsaye
        src_h, src_w = len(self._art), len(self._art[0])
        return [
            [self._art[(2 * r + 1) * src_h // (2 * self.height)]
                      [(2 * c + 1) * src_w // (2 * self.width)] == "#"
             for c in range(self.width)]
            for r in range(self.height)
        ]
