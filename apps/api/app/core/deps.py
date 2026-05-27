from typing import Annotated
from fastapi import Depends, Header, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from app.core.db import get_session
from app.core.security import decode_token
from app.core.errors import Forbidden

DbSession = Annotated[AsyncSession, Depends(get_session)]


class Principal:
    def __init__(self, user_id: str, org_id: str | None, role: str | None):
        self.user_id = user_id
        self.org_id = org_id
        self.role = role


async def get_principal(authorization: str | None = Header(None)) -> Principal:
    if not authorization or not authorization.lower().startswith("bearer "):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Missing token")
    token = authorization.split(" ", 1)[1]
    try:
        payload = decode_token(token)
    except Exception:
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Invalid token")
    if payload.get("type") != "access":
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Wrong token type")
    return Principal(payload["sub"], payload.get("org_id"), payload.get("role"))


CurrentUser = Annotated[Principal, Depends(get_principal)]


def require_roles(*roles: str):
    async def _check(p: CurrentUser) -> Principal:
        if p.role not in roles:
            raise Forbidden(f"Requires role: {', '.join(roles)}")
        return p
    return _check 
