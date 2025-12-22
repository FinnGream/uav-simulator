from fastapi import APIRouter, Depends, HTTPException
from pydantic import ValidationError
from sqlalchemy.ext.asyncio import AsyncSession
from starlette.status import HTTP_409_CONFLICT
from core.models import db_helper, User
from core.config import settings
from sqlalchemy import select
from auth.auth import get_password_hash
from core.schemas.user_schema import UserCreate


router = APIRouter(prefix="/register", tags=["Auth"])


@router.post('', summary = "Регистрация пользователя в ИС")
async def register_api(
        user_data: UserCreate,
        session: AsyncSession = Depends(db_helper.session_getter)
) -> dict:

    try:
        user = await session.scalar(
            select(User).where(User.login == user_data.login)
        )

        if user is not None:
            raise HTTPException(status_code=HTTP_409_CONFLICT, detail="Логин уже используется")

        new_user = User(
            login = user_data.login,
            f_name = user_data.f_name,
            l_name = user_data.l_name,
            passwd = get_password_hash(user_data.passwd),
        )

        session.add(new_user)
        await session.commit()
        await session.refresh(new_user)
        return {"message": "Пользователь зарегистрирован"}

    except ValidationError as e:
        raise HTTPException(
            status_code=422,
            detail=e.errors()
        )