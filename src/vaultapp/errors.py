class VaultError(Exception):
    """Base domain error for the vault application."""


class InvalidPasswordError(VaultError):
    """Raised when password-derived key cannot decrypt the vault."""


class VaultCorruptedError(VaultError):
    """Raised when vault data/header is invalid or corrupted."""


class VaultIoError(VaultError):
    """Raised on IO/storage related failures."""


class VaultKdfError(VaultError):
    """Raised when KDF computation fails."""


class InvalidVaultFormatError(VaultError):
    """Raised when vault file is in wrong format."""


class InvalidVaultVersionError(VaultError):
    """Raised when vault file has wrong version."""


class CryptoError(Exception):
    """Base error for low-level cryptography failures."""


class EncryptionError(CryptoError):
    """Raised when encryption fails."""


class DecryptionError(CryptoError):
    """Raised when decryption fails."""


class KdfError(CryptoError):
    """Raised when KDF derivation fails."""


class SerializationError(Exception):
    """Raised when serialization/deserialization fails."""


class StorageError(Exception):
    """Raised when storage read/write fails."""


class NotFoundError(StorageError):
    """Raised when vault file is missing."""

class NoPathError(StorageError):
    """Raised when no path is set."""
