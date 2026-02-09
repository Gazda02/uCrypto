import pytest
from cryptography.exceptions import InvalidTag

from vaultapp.errors import InvalidVaultFormatError, InvalidVaultVersionError
from vaultapp.models import DataVault, Entry
from vaultapp.services.vault_service import InvalidPasswordError, VaultService
from vaultapp.storage import IVaultStore


class DummyStore(IVaultStore):
    def __init__(self) -> None:
        self.header = None
        self.payload = None

    def write(self, filename, header, payload):
        self.header = header
        self.payload = payload

    def read(self, filename):
        return self.header, self.payload

    def get_path(self):
        pass


class DummyParams:
    def __init__(self, salt: bytes, t=3, m=128_000, p=2, hash_len=32) -> None:
        self.salt = salt
        self.time_cost = t
        self.memory_cost = m
        self.parallelism = p
        self.hash_len = hash_len

    def to_header(self):
        return {
            "name": "argon2id",
            "salt": self.salt,
            "t": self.time_cost,
            "m": self.memory_cost,
            "p": self.parallelism,
            "hash_len": self.hash_len,
        }


class DummyEncryptor:
    def __init__(self, key: bytes, *, raise_invalid=False, plaintext=b"plain"):
        self.key = key
        self.raise_invalid = raise_invalid
        self.plaintext = plaintext

    def encrypt(self, plaintext: bytes, aad: bytes):
        return b"payload"

    def decrypt(self, payload: bytes, aad: bytes):
        if self.raise_invalid:
            raise InvalidTag()
        return self.plaintext

@pytest.fixture
def vault_fixture() -> DataVault:
    return DataVault(
        vault_uuid="vault-001",
        revision=1,
        updated_at="2026-02-02T12:00:00Z",
        entries=[
            Entry(
                id="entry-001",
                title="Gmail",
                username="user@gmail.com",
                password="secret",
                url="https://mail.google.com",
                notes="",
            )
        ],
    )

@pytest.fixture
def filename_fixture() -> str:
    return "filename-001.json"


def test_save_vault_with_profile_writes_header(monkeypatch, vault_fixture, filename_fixture):
    store = DummyStore()
    service = VaultService(store)
    filename = filename_fixture

    def from_profile(profile, salt):
        return DummyParams(salt)

    def derive_key(password, params):
        return b"key"

    monkeypatch.setattr("vaultapp.services.vault_service.Argon2idKdf.from_profile", from_profile)
    monkeypatch.setattr("vaultapp.services.vault_service.Argon2idKdf.derive_key", derive_key)
    monkeypatch.setattr("vaultapp.services.vault_service.AesGcmEncryptor", lambda key: DummyEncryptor(key))

    vault = vault_fixture
    service.save_vault_with_profile(
        filename,
        vault=vault,
        password="secret",
        salt=b"\x01" * 16,
        profile="medium",
        vault_id="vault-1",
    )

    assert store.header["format"] == "qtpy-vault"
    assert store.header["version"] == 1
    assert store.header["vault_id"] == "vault-1"
    assert isinstance(store.header["kdf"]["salt"], str)
    assert store.payload == b"payload"


def test_load_vault_invalid_format(monkeypatch, filename_fixture):
    store = DummyStore()
    filename = filename_fixture
    store.header = {"format": "bad", "version": 1, "kdf": {}}
    store.payload = b"payload"

    service = VaultService(store)

    with pytest.raises(InvalidVaultFormatError, match="Invalid vault format"):
        service.load_vault(filename, password="secret")


def test_load_vault_invalid_version(monkeypatch, filename_fixture):
    store = DummyStore()
    filename = filename_fixture
    store.header = {"format": "qtpy-vault", "version": 2, "kdf": {}}
    store.payload = b"payload"

    service = VaultService(store)

    with pytest.raises(InvalidVaultVersionError, match="Unsupported vault version"):
        service.load_vault(filename, password="secret")


def test_load_vault_invalid_password_maps_invalidtag(monkeypatch, filename_fixture):
    store = DummyStore()
    filename = filename_fixture
    store.header = {
        "format": "qtpy-vault",
        "version": 1,
        "kdf": {
            "salt": "AA==",
            "t": 3,
            "m": 128000,
            "p": 2,
            "hash_len": 32,
        },
    }
    store.payload = b"payload"

    def from_params(salt, time_cost, memory_cost, parallelism):
        return DummyParams(salt, time_cost, memory_cost, parallelism)

    def derive_key(password, params):
        return b"key"

    monkeypatch.setattr("vaultapp.services.vault_service.Argon2idKdf.from_params", from_params)
    monkeypatch.setattr("vaultapp.services.vault_service.Argon2idKdf.derive_key", derive_key)
    monkeypatch.setattr(
        "vaultapp.services.vault_service.AesGcmEncryptor",
        lambda key: DummyEncryptor(key, raise_invalid=True),
    )

    service = VaultService(store)

    with pytest.raises(InvalidPasswordError, match="Invalid password"):
        service.load_vault(filename, password="secret")