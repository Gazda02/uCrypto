import os
import pytest

from vaultapp.crypto.aes_gcm import AesGcmEncryptor
from vaultapp.models import EncryptedPayload


@pytest.fixture
def encryptor_fixture() -> AesGcmEncryptor:
    key = os.urandom(32)
    return AesGcmEncryptor(key)


def test_encrypt_decrypt_roundtrip(encryptor_fixture):
    encryptor = encryptor_fixture

    plaintext = b"hello world"
    aad = b"qtpy-vault|v1"

    payload = encryptor.encrypt(plaintext, aad=aad)
    assert isinstance(payload, EncryptedPayload)

    decrypted = encryptor.decrypt(payload, aad=aad)
    assert decrypted == plaintext


def test_decrypt_fails_with_wrong_aad(encryptor_fixture):
    encryptor = encryptor_fixture

    payload = encryptor.encrypt(b"secret", aad=b"aad-1")

    with pytest.raises(Exception):
        encryptor.decrypt(payload, aad=b"aad-2")


def test_encrypt_rejects_non_bytes(encryptor_fixture):
    encryptor = encryptor_fixture

    with pytest.raises(TypeError):
        encryptor.encrypt("not-bytes")  # type: ignore[arg-type]