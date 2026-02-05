from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ValidationData:
    vault_uuid: str
    revision: int
    updated_at: str