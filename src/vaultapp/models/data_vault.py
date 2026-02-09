from __future__ import annotations

from dataclasses import dataclass, field
from datetime import datetime
from uuid import uuid4

from .entry import Entry


@dataclass(frozen=True, slots=True)
class DataVault:
    vault_uuid: str = field(default=str(uuid4()))
    revision: int = field(default=0)
    updated_at: str = field(default=str(datetime.now()))
    entries: list[Entry] = field(default_factory=list)
