from dataclasses import dataclass
from typing import Any

from argon2.low_level import Type, hash_secret_raw

from vaultapp.utils import generate_salt


class Argon2idKdf:
    PROFILES: dict[str, dict[str, int]] = {
        "low": {"t": 2, "m": 64_000, "p": 1},
        "medium": {"t": 3, "m": 128_000, "p": 2},
        "high": {"t": 4, "m": 256_000, "p": 2},
        "ultra": {"t": 6, "m": 512_000, "p": 4},
    }

    MIN_LIMITS = {"t": 1, "m": 8_000, "p": 1}

    @dataclass(frozen=True)
    class Params:
        salt: bytes
        time_cost: int = 2
        memory_cost: int = 65536
        parallelism: int = 1
        hash_len: int = 32

        def to_header(self) -> dict[str, Any]:
            return {
                "name": "argon2id",
                "salt": self.salt,
                "t": self.time_cost,
                "m": self.memory_cost,
                "p": self.parallelism,
                "hash_len": self.hash_len,
            }

    @classmethod
    def from_profile(cls, profile: str, salt: bytes | None) -> "Argon2idKdf.Params":
        key = profile.lower().strip()

        if key not in cls.PROFILES:
            raise ValueError(f"Unknown KDF profile: {profile}")

        p = cls.PROFILES[key]

        return cls.from_params(
            salt,
            time_cost=p["t"],
            memory_cost=p["m"],
            parallelism=p["p"],
        )

    @classmethod
    def from_params(
        cls,
        salt: bytes | None,
        *,
        time_cost: int = 2,
        memory_cost: int = 65536,
        parallelism: int = 1,
    ) -> "Argon2idKdf.Params":

        if salt is None or len(salt) < 16:
            salt = generate_salt(16)

        cls.validate(time_cost, memory_cost, parallelism)
        return cls.Params(
            salt=salt,
            time_cost=time_cost,
            memory_cost=memory_cost,
            parallelism=parallelism,
        )

    @classmethod
    def validate(
        cls,
        time_cost: int,
        memory_cost: int,
        parallelism: int,
    ) -> None:

        if time_cost < cls.MIN_LIMITS["t"]:
            raise ValueError("time_cost too low")
        if memory_cost < cls.MIN_LIMITS["m"]:
            raise ValueError("memory_cost too low")
        if parallelism < cls.MIN_LIMITS["p"]:
            raise ValueError("parallelism too low")

    @staticmethod
    def derive_key(password: str, params: "Argon2idKdf.Params") -> bytes:
        return hash_secret_raw(
            secret=password.encode("utf-8"),
            salt=params.salt,
            time_cost=params.time_cost,
            memory_cost=params.memory_cost,
            parallelism=params.parallelism,
            hash_len=params.hash_len,
            type=Type.ID,
        )