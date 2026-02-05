'''import sys
from app import MainWindow
from PySide6.QtWidgets import QApplication

def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())'''

from __future__ import annotations

import os
import pathlib

from vaultapp.crypto import AesGcmEncryptor
from vaultapp.models import DataVault, Entry
from vaultapp.storage import VaultSerializer
from vaultapp.utils.helpers import sha256_file


def main() -> None:
    # 1) Przykładowe dane
    vault = DataVault(
        vault_uuid="vault-001",
        revision=1,
        updated_at="2026-02-02T12:00:00Z",
        entries=[
            Entry(
                id="entry-001",
                title="Gmail",
                username="ja@gmail.com",
                password="MojeHaslo123!",
                url="https://mail.google.com",
                notes="",
            )
        ],
    )

    # 2) Serializacja do bytes
    serializer = VaultSerializer()
    plaintext = serializer.serialize(vault)

    # 3) Szyfrowanie
    key = os.urandom(32)
    encryptor = AesGcmEncryptor(key)
    aad = b"qtpy-vault|v1"
    encrypted = encryptor.encrypt(plaintext, aad=aad)

    # 4) Deszyfrowanie
    decrypted = encryptor.decrypt(encrypted, aad=aad)

    # 5) Deserializacja i weryfikacja
    vault_after = serializer.deserialize(decrypted)

    print("OK:", vault_after == vault)


if __name__ == "__main__":
    main()