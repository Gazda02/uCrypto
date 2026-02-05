from __future__ import annotations

import base64
import binascii
import os
from typing import Optional

from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from vaultapp.models.encrypted_payload import EncryptedPayload


class AesGcmEncryptor:
    """
    Odpowiedzialność: szyfrowanie i deszyfrowanie AES-256-GCM.
    Wejście: bytes (plaintext), klucz 32B, opcjonalny AAD.
    Wyjście: EncryptedPayload z polami base64.
    """

    NONCE_SIZE = 12  # 96-bit nonce dla GCM
    TAG_SIZE = 16    # 128-bit tag

    def __init__(self, key: bytes) -> None:
        if not isinstance(key, (bytes, bytearray)):
            raise TypeError("Key must be bytes")
        if len(key) != 32:
            raise ValueError("Key must be 32 bytes for AES-256-GCM")
        self._key = bytes(key)
        self._aesgcm = AESGCM(self._key)

    def encrypt(self, plaintext: bytes, *, aad: Optional[bytes] = None) -> EncryptedPayload:
        """
        Szyfruje bytes do AES-256-GCM.

        Args:
            plaintext: dane do zaszyfrowania (bytes)
            aad: opcjonalne dane uwierzytelnione (bytes)

        Returns:
            EncryptedPayload z polami base64
        """
        if not isinstance(plaintext, (bytes, bytearray)):
            raise TypeError("Plaintext must be bytes")
        if aad is not None and not isinstance(aad, (bytes, bytearray)):
            raise TypeError("aad must be bytes or None")

        nonce = os.urandom(self.NONCE_SIZE)
        ciphertext_with_tag = self._aesgcm.encrypt(nonce, bytes(plaintext), aad)

        # AESGCM zwraca: ciphertext || tag
        ciphertext = ciphertext_with_tag[:-self.TAG_SIZE]
        tag = ciphertext_with_tag[-self.TAG_SIZE:]

        return EncryptedPayload(
            nonce_b64=base64.b64encode(nonce).decode("ascii"),
            ciphertext_b64=base64.b64encode(ciphertext).decode("ascii"),
            tag_b64=base64.b64encode(tag).decode("ascii"),
        )

    def decrypt(self, payload: EncryptedPayload, *, aad: Optional[bytes] = None) -> bytes:
        """
        Deszyfruje AES-256-GCM.

        Args:
            payload: EncryptedPayload z base64 nonce/ciphertext/tag
            aad: opcjonalne dane uwierzytelnione (bytes)

        Returns:
            plaintext (bytes)
        """
        if aad is not None and not isinstance(aad, (bytes, bytearray)):
            raise TypeError("aad must be bytes or None")

        try:
            nonce = base64.b64decode(payload.nonce_b64, validate=True)
            ciphertext = base64.b64decode(payload.ciphertext_b64, validate=True)
            tag = base64.b64decode(payload.tag_b64, validate=True)
        except binascii.Error as exc:
            raise ValueError("Invalid base64 in EncryptedPayload") from exc

        if len(nonce) != self.NONCE_SIZE:
            raise ValueError("Invalid nonce length for AES-GCM")
        if len(tag) != self.TAG_SIZE:
            raise ValueError("Invalid tag length for AES-GCM")

        ciphertext_with_tag = ciphertext + tag
        return self._aesgcm.decrypt(nonce, ciphertext_with_tag, aad)