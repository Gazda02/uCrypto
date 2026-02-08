from __future__ import annotations

from dataclasses import dataclass, field
from typing import List
from uuid import uuid4

from .entry import Entry


@dataclass(frozen=True, slots=True)
class DataVault:
    revision: int
    updated_at: str
    entries: List[Entry] = field(default_factory=list)
    vault_uuid: str = field(default_factory=lambda: str(uuid4()))