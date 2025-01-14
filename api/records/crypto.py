from cryptography.fernet import Fernet

from records.settings import FIELD_KEY


def decrypt_field(token: str) -> str:
    return Fernet(FIELD_KEY).decrypt(token.encode()).decode()
