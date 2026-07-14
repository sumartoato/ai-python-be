from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import hash_password
from app.models import UserModel
from app.schemas import RegisterRequest, UserResponse


async def get_user_by_username(db: AsyncSession, username: str) -> UserModel | None:
    result = await db.execute(select(UserModel).where(UserModel.username == username))
    return result.scalar_one_or_none()


async def get_user_by_email(db: AsyncSession, email: str) -> UserModel | None:
    result = await db.execute(select(UserModel).where(UserModel.email == email))
    return result.scalar_one_or_none()


async def create_user(db: AsyncSession, req: RegisterRequest) -> UserModel:
    user = UserModel(
        username=req.username,
        email=req.email,
        full_name=req.full_name,
        hashed_password=hash_password(req.password),
    )
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user


async def seed_admin(db: AsyncSession):
    """Buat user admin default jika belum ada."""
    existing = await get_user_by_username(db, "admin")
    if existing is None:
        admin = UserModel(
            username="admin",
            email="admin@example.com",
            full_name="Administrator",
            hashed_password=hash_password("admin123"),
        )
        db.add(admin)
        await db.commit()
        print("✅  User admin seeded")


def user_to_response(user: UserModel) -> UserResponse:
    return UserResponse(
        username=user.username,
        email=user.email,
        full_name=user.full_name,
        disabled=user.disabled,
    )
