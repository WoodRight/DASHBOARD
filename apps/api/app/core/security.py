import base64
import datetime as dt
import secrets
from typing import Any
import jwt
from argon2 import PasswordHasher
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

from app.core.config import settings

_hasher = PasswordHasher()


def hash_password(pw: str) -> str:
    return _hasher.hash(pw)


def verify_password(pw: str, hashed: str) -> bool:
    try:
        return _hasher.verify(hashed, pw)
    except Exception:
        return False


def _now() -> dt.datetime:
    return dt.datetime.now(dt.timezone.utc)


def create_access_token(sub: str, org_id: str | None, role: str | None) -> str:
    payload = {
        "sub": sub,
        "org_id": org_id,
        "role": role,
        "type": "access",
        "iat": int(_now().timestamp()),
        "exp": int((_now() + dt.timedelta(minutes=settings.API_JWT_ACCESS_TTL_MIN)).timestamp()),
    }
    return jwt.encode(payload, settings.API_SECRET_KEY, algorithm="HS256")


def create_refresh_token(sub: str) -> str:
    exp = _now() + dt.timedelta(days=settings.API_JWT_REFRESH_TTL_DAYS)
    payload = {
        "sub": sub,
        "type": "refresh",
        "jti": secrets.token_hex(16),
        "iat": int(_now().timestamp()),
        "exp": int(exp.timestamp()),
    }
    return jwt.encode(payload, settings.API_SECRET_KEY, algorithm="HS256")


def decode_token(token: str) -> dict[str, Any]:
    return jwt.decode(token, settings.API_SECRET_KEY, algorithms=["HS256"])


def _kek() -> bytes:
    return base64.b64decode(settings.APP_KEK_BASE64)


def encrypt_secret(plaintext: str) -> bytes:
    aes = AESGCM(_kek())
    nonce = secrets.token_bytes(12)
    return nonce + aes.encrypt(nonce, plaintext.encode("utf-8"), None)


def decrypt_secret(blob: bytes) -> str:
    aes = AESGCM(_kek())
    return aes.decrypt(blob[:12], blob[12:], None).decode("utf-8") 
