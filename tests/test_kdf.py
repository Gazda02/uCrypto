import pytest

from vaultapp.crypto.kdf import Argon2idKdf


def test_from_profile_medium_returns_params():
    salt = b"\x01" * 16
    params = Argon2idKdf.from_profile("medium", salt)

    assert params.salt == salt
    assert params.time_cost == 3
    assert params.memory_cost == 128_000
    assert params.parallelism == 2
    assert params.hash_len == 32


def test_from_profile_unknown_raises():
    salt = b"\x02" * 16
    with pytest.raises(ValueError, match="Unknown KDF profile"):
        Argon2idKdf.from_profile("very_high", salt)


def test_from_params_validates_min_limits():
    salt = b"\x03" * 16
    with pytest.raises(ValueError, match="time_cost too low"):
        Argon2idKdf.from_params(salt, time_cost=0, memory_cost=8000, parallelism=1)

    with pytest.raises(ValueError, match="memory_cost too low"):
        Argon2idKdf.from_params(salt, time_cost=1, memory_cost=100, parallelism=1)

    with pytest.raises(ValueError, match="parallelism too low"):
        Argon2idKdf.from_params(salt, time_cost=1, memory_cost=8000, parallelism=0)


def test_derive_key_is_deterministic_for_same_inputs():
    salt = b"\x05" * 16
    params = Argon2idKdf.from_profile("low", salt)

    key1 = Argon2idKdf.derive_key("password123", params)
    key2 = Argon2idKdf.derive_key("password123", params)

    assert key1 == key2
    assert isinstance(key1, bytes)
    assert len(key1) == 32


def test_derive_key_changes_with_password():
    salt = b"\x06" * 16
    params = Argon2idKdf.from_profile("low", salt)

    key1 = Argon2idKdf.derive_key("password123", params)
    key2 = Argon2idKdf.derive_key("password124", params)

    assert key1 != key2


def test_derive_key_changes_with_salt():
    salt1 = b"\x07" * 16
    salt2 = b"\x08" * 16

    params1 = Argon2idKdf.from_profile("low", salt1)
    params2 = Argon2idKdf.from_profile("low", salt2)

    key1 = Argon2idKdf.derive_key("password123", params1)
    key2 = Argon2idKdf.derive_key("password123", params2)

    assert key1 != key2


def test_to_header_contains_expected_fields():
    salt = b"\x09" * 16
    params = Argon2idKdf.from_profile("high", salt)

    header = params.to_header()

    assert header["name"] == "argon2id"
    assert header["salt"] == salt
    assert header["t"] == 4
    assert header["m"] == 256_000
    assert header["p"] == 2
    assert header["hash_len"] == 32