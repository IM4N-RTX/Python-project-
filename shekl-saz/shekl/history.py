"""Tarikhche-ye shekl-ha (zakhire dar yek file-e JSON)."""

import json
import os
from datetime import datetime
from pathlib import Path


def default_path():
    custom = os.environ.get("SHEKL_HISTORY")
    return Path(custom) if custom else Path.home() / ".shekl_saz_history.json"


class History:
    def __init__(self, path=None, limit=50):
        self.path = Path(path) if path else default_path()
        self.limit = limit
        self._items = self._load()

    def _load(self):
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return []
        keys = {"number", "values", "char", "color", "hollow", "time"}
        if not isinstance(data, list):
            return []
        return [item for item in data
                if isinstance(item, dict) and keys <= set(item)][-self.limit:]

    def _save(self):
        try:
            self.path.write_text(
                json.dumps(self._items, ensure_ascii=False, indent=1),
                encoding="utf-8")
        except OSError:
            pass  # agar zakhire nashod, tarikhche faghat dar hafeze mimanad

    def add(self, number, values, char, color, hollow):
        self._items.append({
            "number": number,
            "values": list(values),
            "char": char,
            "color": color,
            "hollow": hollow,
            "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
        })
        del self._items[:-self.limit]
        self._save()

    def clear(self):
        self._items = []
        self._save()

    def __len__(self):
        return len(self._items)

    def __getitem__(self, index):
        return self._items[index]

    def __iter__(self):
        return iter(self._items)
