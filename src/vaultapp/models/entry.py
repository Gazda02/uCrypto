from __future__ import annotations

from uuid import uuid4
from dataclasses import dataclass, field


@dataclass(frozen=True, slots=True)
class Entry:
    title: str
    username: str
    password: str
    url: str
    notes: str
    id: str | None = None

    def __post_init__(self) -> None:
        if not self.id:
            object.__setattr__(self, "id", str(uuid4()))