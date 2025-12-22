from fastapi import APIRouter
from crud.crud import get_users_flight
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends
from core.models import db_helper
from auth.dependencies import get_current_user
router = APIRouter(prefix = "/flight", tags = ["Flight"])


@router.get('', summary = "Получить данные о полете")
async def get_flight(session: AsyncSession = Depends(db_helper.session_getter), current_user = Depends(get_current_user)):
    return await get_users_flight(session = session, current_user_id = current_user.id)