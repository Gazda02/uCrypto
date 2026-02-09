from __future__ import annotations

import json
import os
from dataclasses import asdict
from pathlib import Path
from typing import Protocol, Any

from vaultapp.errors import NoPathError
from vaultapp.models import EncryptedPayload

class IVaultStore(Protocol):
    def read(self, filename: str) -> tuple[dict[str, Any], EncryptedPayload]: ...
    def write(self, filename: str, header: dict[str, Any], payload: EncryptedPayload) -> None: ...
    def get_path(self) -> Path: ...
    def set_path(self, path: Path) -> None: ...


class VaultStoreJson(IVaultStore):
    """
    Odpowiedzialność: zapis/odczyt zaszyfrowanego sejfu do pliku JSON.
    Nie zna AAD, nie szyfruje, nie serializuje modeli.
    """

    def __init__(self, path: Path | None) -> None:
        self._path = path

    def read(self, filename: str) -> tuple[dict[str, Any], EncryptedPayload]:
        path = self._prepare_path(filename)

        if not path.exists():
            raise FileNotFoundError(f"Vault file not found: {path}")

        with path.open("r", encoding="utf-8") as f:
            obj = json.load(f)

        header = obj["header"]
        payload = obj["payload"]

        return header, EncryptedPayload(
            nonce_b64=payload["nonce_b64"],
            ciphertext_b64=payload["ciphertext_b64"],
            tag_b64=payload["tag_b64"],
        )

    def write(self, filename: str, header: dict[str, Any], payload: EncryptedPayload) -> None:
        path = self._prepare_path(filename)

        data = {
            "header": header,
            "payload": asdict(payload),
        }
        text = json.dumps(data, ensure_ascii=False, separators=(",", ":"), sort_keys=True)

        tmp_path = self._prepare_path(filename, '.json.tmp')
        tmp_path.parent.mkdir(parents=True, exist_ok=True)

        with tmp_path.open("w", encoding="utf-8") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())

        os.replace(tmp_path, path)

    def get_path(self) -> Path | None:
        return self._path

    def set_path(self, path: Path | None) -> None:
        self._path = path

    def _prepare_path(self, filename: str, extension: str = '.json') -> Path:
        if not self._path:
            raise NoPathError(f"No path set")
        new_path = self._path / filename
        return new_path.with_suffix(extension)