from pathlib import Path

import pytest

from vaultapp.models import EncryptedPayload
from vaultapp.storage.vault_store import VaultStoreJson


@pytest.fixture
def store_fixture(tmp_path: Path) -> VaultStoreJson:
    path = tmp_path
    return VaultStoreJson(path)

@pytest.fixture
def filename_fixture() -> str:
    return "vault-001.json"

def test_vault_store_write_read(store_fixture, filename_fixture):
    store = store_fixture
    filename = filename_fixture

    payload = EncryptedPayload(
        nonce_b64="bm9uY2U=",
        ciphertext_b64="Y2lwaGVydGV4dA==",
        tag_b64="dGFn",
    )

    header = {
        "format": "qtpy-vault",
        "version": 1,
        "vault_id": "vault-001",
        "kdf": {"name": "argon2id", "salt_b64": "c2FsdA==", "t": 3, "m": 65536, "p": 1},
    }

    store.write(filename, header, payload)

    loaded_header, loaded_payload = store.read(filename)

    assert loaded_header == header
    assert loaded_payload == payload


def test_vault_store_file_not_found(store_fixture, filename_fixture):
    store = store_fixture
    filename = filename_fixture

    try:
        store.read(filename)
        assert False, "Expected FileNotFoundError"
    except FileNotFoundError:
        assert True