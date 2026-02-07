from __future__ import annotations

from uuid import uuid4
from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Entry:
    title: str
    username: str
    password: str
    url: str
    notes: str
    id: str = str(uuid4())