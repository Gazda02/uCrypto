from __future__ import annotations

import json
from dataclasses import asdict
from typing import Any, Dict, List

from vaultapp.models.data_vault import DataVault
from vaultapp.models.entry import Entry


class VaultSerializer:
    """
    Odpowiedzialność: DataVault <-> bytes (JSON UTF-8).
    Szyfrator nie zna JSON-a, operuje wyłącznie na bytes.
    """

    @staticmethod
    def serialize(vault: DataVault) -> bytes:
        data = asdict(vault)
        json_text = json.dumps(
            data,
            ensure_ascii=False,
            separators=(",", ":"),
            sort_keys=True
        )
        return json_text.encode("utf-8")

    @staticmethod
    def deserialize(data: bytes) -> DataVault:
        if not isinstance(data, (bytes, bytearray)):
            raise TypeError("data must be bytes")

        obj = json.loads(data.decode("utf-8"))
        return VaultSerializer._from_dict(obj)

    @staticmethod
    def _from_dict(obj: Dict[str, Any]) -> DataVault:
        entries_raw: List[Dict[str, Any]] = obj.get("entries", [])
        entries = [Entry(**e) for e in entries_raw]

        return DataVault(
            vault_uuid=obj["vault_uuid"],
            revision=obj["revision"],
            updated_at=obj["updated_at"],
            entries=entries,
        )