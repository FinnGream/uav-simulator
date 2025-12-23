from fastapi import FastAPI, APIRouter, Response,Depends, Request
from auth.dependencies import get_current_user
from core.config import settings
from core.models import User


router = APIRouter(prefix="/logout",tags=["Auth"])
@router.post('', summary = "Выход пользователя из ИС")
async def logout_user(response: Response, request: Request, current_user: User = Depends(get_current_user)):
    response.delete_cookie(key="user_access_token")
    return {"message": "Пользователь вышел из системы"}