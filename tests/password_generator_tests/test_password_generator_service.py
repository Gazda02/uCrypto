import string

import pytest

from vaultapp.services import PswdGeneratorService


SYMBOLS = r"""!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~"""


def _all_chars_in(s: str, allowed: str) -> bool:
    return all(ch in allowed for ch in s)


def test_generates_correct_length():
    pswd_gen_service = PswdGeneratorService()
    pw = pswd_gen_service.generate_password(
        length=32,
        char_types={"upper_case": True, "lower_case": True, "numbers": True, "symbols": True},
    )
    assert len(pw) == 32


@pytest.mark.parametrize("length", [0, -1, -100])
def test_invalid_length_raises(length):
    pswd_gen_service = PswdGeneratorService()
    with pytest.raises(ValueError, match="Length must be a positive integer"):
        pswd_gen_service.generate_password(length=length, char_types={"lower_case": True})


def test_returns_different_string_each_time_without_salt():
    pswd_gen_service = PswdGeneratorService()
    char_types = {"upper_case": True, "lower_case": True, "numbers": True, "symbols": True}

    pw1 = pswd_gen_service.generate_password(length=32, char_types=char_types)
    pw2 = pswd_gen_service.generate_password(length=32, char_types=char_types)
    assert pw1 != pw2


def test_works_without_salt_and_with_salt():
    pswd_gen_service = PswdGeneratorService()
    char_types = {"upper_case": True, "lower_case": True, "numbers": True, "symbols": True}

    pw_no_salt = pswd_gen_service.generate_password(length=24, char_types=char_types)
    assert len(pw_no_salt) == 24
    assert isinstance(pw_no_salt, str)

    salt = b"\x01" * pswd_gen_service.SALT_LENGTH
    pw_with_salt = pswd_gen_service.generate_password(length=24, char_types=char_types, salt=salt)
    assert len(pw_with_salt) == 24
    assert isinstance(pw_with_salt, str)


def test_invalid_salt_length_raises():
    pswd_gen_service = PswdGeneratorService()
    with pytest.raises(ValueError, match="Salt length must be equal to 32 bytes"):
        pswd_gen_service.generate_password(
            length=10,
            char_types={"lower_case": True},
            salt=b"\x00" * 31,  # zła długość
        )


def test_requires_at_least_one_char_type():
    pswd_gen_service = PswdGeneratorService()
    with pytest.raises(ValueError, match="At least one character type must be enabled"):
        pswd_gen_service.generate_password(length=10, char_types={})


@pytest.mark.parametrize(
    "char_types,allowed",
    [
        ({"upper_case": True}, string.ascii_uppercase),
        ({"lower_case": True}, string.ascii_lowercase),
        ({"numbers": True}, string.digits),
        ({"symbols": True}, SYMBOLS),
        ({"upper_case": True, "numbers": True}, string.ascii_uppercase + string.digits),
        ({"lower_case": True, "symbols": True}, string.ascii_lowercase + SYMBOLS),
        (
            {"upper_case": True, "lower_case": True, "numbers": True, "symbols": True},
            string.ascii_uppercase + string.ascii_lowercase + string.digits + SYMBOLS,
        ),
    ],
)
def test_generated_password_contains_only_allowed_characters(char_types, allowed):
    pswd_gen_service = PswdGeneratorService()
    pw = pswd_gen_service.generate_password(length=64, char_types=char_types)
    assert _all_chars_in(pw, allowed)
