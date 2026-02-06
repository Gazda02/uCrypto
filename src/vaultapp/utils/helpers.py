import hashlib
import os
from pathlib import Path


def generate_salt(size: int = 32) -> bytes:
    return os.urandom(size)


def sha256_file(path: Path, *, chunk_size: int = 1024 * 1024) -> str:
    hasher = hashlib.sha256()
    with path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(chunk_size), b""):
            hasher.update(chunk)
    return hasher.hexdigest().lower()


def compare_checksums(base_hash: str, path: Path) -> bool:
    return base_hash.lower() == sha256_file(path)