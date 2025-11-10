from passlib.context import CryptContext

# bcrypt alone refuses passwords >72 bytes; bcrypt_sha256 hashes first and removes the limit.
passwd_context = CryptContext(schemes=["bcrypt_sha256"], deprecated="auto")


def generate_passwd_hash(password: str) -> str:
    hash = passwd_context.hash(password)

    return hash


def verify_password(password: str, hash: str) -> bool:
    return passwd_context.verify(password, hash)
