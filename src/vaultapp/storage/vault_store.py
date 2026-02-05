from __future__ import annotations

import json
import os
from dataclasses import asdict
from pathlib import Path
from typing import Protocol, Any

from vaultapp.crypto import EncryptedPayload

class IVaultStore(Protocol):
    def read(self) -> tuple[dict[str, Any], EncryptedPayload]: ...
    def write(self, header: dict[str, Any], payload: EncryptedPayload) -> None: ...


class VaultStoreJson(IVaultStore):
    """
    Odpowiedzialność: zapis/odczyt zaszyfrowanego sejfu do pliku JSON.
    Nie zna AAD, nie szyfruje, nie serializuje modeli.
    """

    def __init__(self, path: Path) -> None:
        self._path = path

    def read(self) -> tuple[dict[str, Any], EncryptedPayload]:
        if not self._path.exists():
            raise FileNotFoundError(f"Vault file not found: {self._path}")

        with self._path.open("r", encoding="utf-8") as f:
            obj = json.load(f)

        header = obj["header"]
        payload = obj["payload"]

        return header, EncryptedPayload(
            nonce_b64=payload["nonce_b64"],
            ciphertext_b64=payload["ciphertext_b64"],
            tag_b64=payload["tag_b64"],
        )

    def write(self, header: dict[str, Any], payload: EncryptedPayload) -> None:
        data = {
            "header": header,
            "payload": asdict(payload),
        }
        text = json.dumps(data, ensure_ascii=False, separators=(",", ":"), sort_keys=True)

        tmp_path = self._path.with_suffix(self._path.suffix + ".tmp")
        tmp_path.parent.mkdir(parents=True, exist_ok=True)

        with tmp_path.open("w", encoding="utf-8") as f:
            f.write(text)
            f.flush()
            os.fsync(f.fileno())

        os.replace(tmp_path, self._path)