from __future__ import annotations

from dataclasses import dataclass, field
from typing import List

from .entry import Entry


@dataclass(frozen=True, slots=True)
class DataVault:
    vault_uuid: str
    revision: int
    updated_at: str
    entries: List[Entry] = field(default_factory=list)