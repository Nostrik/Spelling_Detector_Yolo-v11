import hashlib
import secrets
import getpass

password = getpass.getpass("Insert password: ")

salt = secrets.token_bytes(16)

password_hash = hashlib.pbkdf2_hmac(
    "sha256",
    password.encode("utf-8"),
    salt,
    600_000,
)

print("\nСкопируй значения в secrets.toml:")
print("salt =", salt.hex())
print("password_hash =", password_hash.hex())
