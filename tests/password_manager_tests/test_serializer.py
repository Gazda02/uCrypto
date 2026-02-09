from vaultapp.models import DataVault, Entry
from vaultapp.storage import VaultSerializer


def test_serializer_roundtrip():
    vault = DataVault(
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

    data = VaultSerializer.serialize(vault)
    restored = VaultSerializer.deserialize(data)

    assert restored == vault