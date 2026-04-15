import os
import secrets
import string
from typing import Optional


class PswdGeneratorService:
    SALT_LENGTH = 32

    def generate_password(self, length: int, char_types: dict, salt: Optional[bytes] = None) -> str:
        if length <= 0:
            raise ValueError("Length must be a positive integer")

        if not salt:
            salt = os.urandom(32)
        elif len(salt) != self.SALT_LENGTH:
            raise ValueError("Salt length must be equal to 32 bytes")

        alphabet = ""
        if char_types.get("upper_case"):
            alphabet += string.ascii_uppercase
        if char_types.get("lower_case"):
            alphabet += string.ascii_lowercase
        if char_types.get("numbers"):
            alphabet += string.digits
        if char_types.get("symbols"):
            # This may be customizable
            alphabet += r"""!"#$%&'()*+,-./:;<=>?@[\]^_`{|}~"""

        if not alphabet:
            raise ValueError("At least one character type must be enabled")

        # Mix provided salt into the RNG stream (doesn't replace OS CSPRNG),
        # but makes output depend on salt too.
        # We do it by using salt to pick a starting offset and to perturb selection.
        salt_int = int.from_bytes(salt, "big", signed=False)

        # Use secrets for cryptographic randomness
        pwd_chars = []
        n = len(alphabet)
        for i in range(length):
            # secrets.randbelow is CSPRNG; xor with salt-derived offset for salt influence
            r = secrets.randbelow(n)
            idx = (r + (salt_int + i) % n) % n
            pwd_chars.append(alphabet[idx])

        return "".join(pwd_chars)