from fastapi import APIRouter, Depends, Response, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from starlette import status
from core.models import db_helper
from core.config import settings
from core.schemas.auth_schema import AuthSchema
from auth.auth import get_password_hash, verify_password, authenticate_user, create_access_token



router = APIRouter(prefix="/login", tags=["Auth"])

@router.post('', summary = "Вход пользователя в ИС")
async def login_user(user_data: AuthSchema,
                    response: Response,
                     session: AsyncSession = Depends(db_helper.session_getter),
                      ):
    
    check = await authenticate_user(
        session = session,
        login = user_data.login,
        passwd = user_data.passwd,
    )
    if check is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Неверный логин или пароль",
        )

    
    access_token = create_access_token(
        {"sub": str(check.id)},
    )

    
    response.set_cookie(key="user_access_token", value=access_token, httponly=True)
    return {"access_token": access_token}