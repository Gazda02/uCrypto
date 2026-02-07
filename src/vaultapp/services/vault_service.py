from __future__ import annotations

import binascii
import json
from pathlib import Path
from typing import Any, Dict
from base64 import b64encode, b64decode

from argon2.exceptions import HashingError
from cryptography.exceptions import InvalidTag

from vaultapp.crypto import AesGcmEncryptor
from vaultapp.crypto import Argon2idKdf
from vaultapp.models import DataVault
from vaultapp.storage import VaultSerializer, IVaultStore
from vaultapp.errors import *


class VaultService:
    FORMAT = "qtpy-vault"
    VERSION = 1

    def __init__(self, store: IVaultStore) -> None:
        self._store = store

    @staticmethod
    def _header_to_aad(header: Dict[str, Any]) -> bytes:
        return json.dumps(header, ensure_ascii=False, separators=(",", ":"), sort_keys=True).encode("utf-8")

    def _build_header(self, vault_id: str, kdf: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "format": self.FORMAT,
            "version": self.VERSION,
            "vault_id": vault_id,
            "kdf": kdf,
        }

    def _encrypt_and_store(
            self,
            filename: str,
            *,
            vault: DataVault,
            password: str,
            params: Argon2idKdf.Params,
    ) -> None:
        try:
            key = Argon2idKdf.derive_key(password, params)
        except HashingError as exc:
            raise KdfError("Key generation failed") from exc

        kdf = params.to_header()
        kdf["salt"] = b64encode(kdf["salt"]).decode("utf-8")

        header = self._build_header(vault.vault_uuid, kdf)
        vault = self._increment_revision(vault)

        try:
            plaintext = VaultSerializer.serialize(vault)
        except (TypeError, ValueError, json.JSONDecodeError) as exc:
            raise SerializationError('Serialization failed') from exc

        aad = self._header_to_aad(header)

        try:
            payload = AesGcmEncryptor(key).encrypt(plaintext, aad=aad)
            self._store.write(filename, header, payload)
        except (TypeError, ValueError) as exc:
            raise EncryptionError("Encryption failed") from exc
        except FileNotFoundError as exc:
            raise NotFoundError("File not found") from exc
        except IOError as exc:
            raise StorageError("Storage failed") from exc

    def _validate_header(self, header: Dict[str, Any]) -> None:
        if header.get("format") != self.FORMAT:
            raise InvalidVaultFormatError("Invalid vault format")
        if header.get("version") != self.VERSION:
            raise InvalidVaultVersionError("Unsupported vault version")

    def save_vault_with_profile(
            self,
            filename: str,
            *,
            vault: DataVault,
            password: str,
            profile: str,
            salt: bytes | None = None,
    ) -> None:
        try:
            params = Argon2idKdf.from_profile(profile, salt)
        except ValueError as exc:
            raise KdfError(f"Unknown KDF profile: {profile}") from exc

        self._encrypt_and_store(filename, vault=vault, password=password, params=params)

    def save_vault_with_params(
            self,
            filename: str,
            *,
            vault: DataVault,
            password: str,
            time_cost: int,
            memory_cost: int,
            parallelism: int,
            salt: bytes | None = None,
    ) -> None:
        try:
            params = Argon2idKdf.from_params(
                salt,
                time_cost=time_cost,
                memory_cost=memory_cost,
                parallelism=parallelism,
            )
        except ValueError as exc:
            raise KdfError(f"Parameters are to low") from exc

        self._encrypt_and_store(filename, vault=vault, password=password, params=params)

    def load_vault(self, filename: str, *, password: str) -> DataVault:
        header, plaintext = self._decrypt_vault(filename, password=password)

        try:
            data_vault = VaultSerializer.deserialize(plaintext)
        except (TypeError, ValueError, json.JSONDecodeError) as exc:
            raise SerializationError('Serialization failed') from exc

        if data_vault.vault_uuid == header['vault_id']:
            return data_vault
        else:
            raise VaultCorruptedError("Wrong vault UUID, file was corrupted")

    def update_vault(self, filename: str, *, vault: DataVault, old_password: str, new_password: str | None = None) -> None:
        if new_password is None:
            new_password = old_password

        header, _ = self._decrypt_vault(filename, password=old_password)
        time_cost = header["kdf"]["time_cost"]
        memory_cost = header["kdf"]["memory_cost"]
        parallelism = header["kdf"]["parallelism"]
        salt = header["kdf"]["salt"]

        self.save_vault_with_params(
            filename,
            vault=vault,
            password=new_password,
            time_cost=time_cost,
            memory_cost=memory_cost,
            parallelism=parallelism,
            salt=salt,
        )

    def _decrypt_vault(self, filename: str, *, password: str) -> tuple[dict[str, Any], bytes]:
        try:
            header, payload = self._store.read(filename)
        except FileNotFoundError as exc:
            raise NotFoundError("File not found") from exc
        except OSError as exc:
            raise StorageError("Storage failed") from exc

        self._validate_header(header)
        kdf = header["kdf"]

        try:
            salt = b64decode(kdf["salt"].encode("utf-8"))
            params = Argon2idKdf.from_params(
                salt,
                time_cost=kdf["t"],
                memory_cost=kdf["m"],
                parallelism=kdf["p"],
            )
            key = Argon2idKdf.derive_key(password, params)
        except (ValueError, TypeError) as exc:
            raise KdfError(f"Wrong parameters") from exc
        except HashingError as exc:
            raise KdfError("Key generation failed") from exc
        except (binascii.Error, KeyError) as exc:
            raise KdfError("Corrupted header") from exc

        aad = self._header_to_aad(header)

        try:
            plaintext = AesGcmEncryptor(key).decrypt(payload, aad=aad)
        except InvalidTag as exc:
            raise InvalidPasswordError("Invalid password") from exc
        except (ValueError, TypeError) as exc:
            raise DecryptionError("Decryption failed") from exc

        return header, plaintext

    @staticmethod
    def _increment_revision(vault: DataVault) -> DataVault:
        return DataVault(
            revision=vault.revision + 1,
            updated_at=vault.updated_at,
            entries=vault.entries,
            vault_uuid=vault.vault_uuid,
        )

    def get_path(self) -> Path:
        return self._store.get_path()

    def set_path(self, path: Path) -> None:
        self._store.set_path(path)

    def get_store(self) -> IVaultStore:
        return self._store

    def set_store(self, store: IVaultStore) -> None:
        self._store = store
