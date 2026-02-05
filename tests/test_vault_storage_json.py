from pathlib import Path

import pytest

from vaultapp.models import EncryptedPayload
from vaultapp.storage.vault_store import VaultStoreJson


@pytest.fixture
def store_fixture(tmp_path: Path) -> VaultStoreJson:
    path = tmp_path / "vault.json"
    return VaultStoreJson(path)

def test_vault_store_write_read(store_fixture):
    store = store_fixture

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

    store.write(header, payload)

    loaded_header, loaded_payload = store.read()

    assert loaded_header == header
    assert loaded_payload == payload


def test_vault_store_file_not_found(store_fixture):
    store = store_fixture

    try:
        store.read()
        assert False, "Expected FileNotFoundError"
    except FileNotFoundError:
        assert True