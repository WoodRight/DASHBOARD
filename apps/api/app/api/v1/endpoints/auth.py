from fastapi import APIRouter, status
from sqlalchemy import select
from app.core.deps import DbSession
from app.core.security import (
    hash_password, verify_password, create_access_token, create_refresh_token, decode_token,
)
from app.core.errors import BadRequest
from app.models import User, Organization, Membership, RoleEnum
from app.schemas.auth import RegisterIn, LoginIn, TokenPair, RefreshIn
from app.services.org_service import slugify

router = APIRouter()


@router.post("/register", response_model=TokenPair, status_code=status.HTTP_201_CREATED)
async def register(data: RegisterIn, db: DbSession):
    existing = (await db.execute(select(User).where(User.email == data.email))).scalar_one_or_none()
    if existing:
        raise BadRequest("Email уже зарегистрирован", code="email_exists")

    user = User(
        email=data.email,
        password_hash=hash_password(data.password),
        full_name=data.full_name,
    )
    db.add(user)
    await db.flush()

    org = Organization(name=data.org_name, slug=slugify(data.org_name))
    db.add(org)
    await db.flush()

    ms = Membership(org_id=org.id, user_id=user.id, role=RoleEnum.admin)
    db.add(ms)
    await db.commit()

    access = create_access_token(str(user.id), str(org.id), RoleEnum.admin.value)
    refresh = create_refresh_token(str(user.id))
    return TokenPair(access_token=access, refresh_token=refresh)


@router.post("/login", response_model=TokenPair)
async def login(data: LoginIn, db: DbSession):
    user = (await db.execute(select(User).where(User.email == data.email))).scalar_one_or_none()
    if not user or not verify_password(data.password, user.password_hash or ""):
        raise BadRequest("Неверный email или пароль", code="invalid_credentials", status=401)

    ms = (await db.execute(select(Membership).where(Membership.user_id == user.id))).scalars().first()
    org_id = str(ms.org_id) if ms else None
    role = ms.role.value if ms else None

    access = create_access_token(str(user.id), org_id, role)
    refresh = create_refresh_token(str(user.id))
    return TokenPair(access_token=access, refresh_token=refresh)


@router.post("/refresh", response_model=TokenPair)
async def refresh_token(data: RefreshIn, db: DbSession):
    try:
        payload = decode_token(data.refresh_token)
    except Exception:
        raise BadRequest("Невалидный refresh token", code="invalid_token", status=401)
    if payload.get("type") != "refresh":
        raise BadRequest("Не refresh-токен", code="wrong_type", status=401)

    user_id = payload["sub"]
    ms = (await db.execute(select(Membership).where(Membership.user_id == user_id))).scalars().first()
    org_id = str(ms.org_id) if ms else None
    role = ms.role.value if ms else None

    access = create_access_token(user_id, org_id, role)
    new_refresh = create_refresh_token(user_id)
    return TokenPair(access_token=access, refresh_token=new_refresh) 
