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
    vault_uuid: str | None = None

    def __post_init__(self) -> None:
        if not self.vault_uuid:
            object.__setattr__(self, "vault_uuid", str(uuid4()))