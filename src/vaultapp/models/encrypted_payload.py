from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class EncryptedPayload:
    nonce_b64: str
    ciphertext_b64: str
    tag_b64: str