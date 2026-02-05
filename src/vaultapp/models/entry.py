from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Entry:
    id: str
    title: str
    username: str
    password: str
    url: str = ""
    notes: str = ""