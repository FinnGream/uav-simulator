from fastapi import APIRouter, Depends
from auth.dependencies import get_current_user
from core.models import User

router = APIRouter(prefix="/me", tags=["Auth"])

@router.get('/users', summary = "Проверка состояния пользователя")
async def get_me(current_user: User = Depends(get_current_user)):
    return {
        "id": current_user.id,
        "login": current_user.login,
        "role": current_user.role,
        "f_name": current_user.f_name,
        "l_name": current_user.l_name,
    }
