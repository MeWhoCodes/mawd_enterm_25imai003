import hashlib
import hmac
import os


_iterat = 600_000
_salt_sz = 16


def has_password(password: str) -> str:
    salt = os.urandom(_salt_sz)
    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        _iterat,
    )
    return f"{salt.hex()}:{password_hash.hex()}"


def verify_password(password: str, saved: str) -> bool:
    salt_hex, hash_hex = saved.split(":", 1)
    salt = bytes.fromhex(salt_hex)
    expected_hash = bytes.fromhex(hash_hex)
    password_hash = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode("utf-8"),
        salt,
        _iterat,
    )
    return hmac.compare_digest(password_hash, expected_hash)


password = "mewhoCodes"
saved = has_password(password)

print(verify_password(password, saved))
print(verify_password("mewho", saved))

##------------------------------------------------------------------
"""
Two reasons to store salted hashes instead of plaintext passwords:

1. A database leak won’t directly expose the actual passwords since its encrypted.
2. A unique salt makes identical passwords hash different for different users
    making hash attacks less efffective and shared passwords harder to spot. PBKDF2 also makes password guesses more computationally expensive.

"""