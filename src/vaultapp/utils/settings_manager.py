import json
from pathlib import Path


class SettingsManager:
    def __init__(self, path: Path) -> None:
        self._path = path

    def load(self) -> dict:
        if not self._path.exists():
            return {}
        return json.loads(self._path.read_text(encoding="utf-8"))

    def save(self, data: dict) -> None:
        self._path.write_text(json.dumps(data, indent=2), encoding="utf-8")