from fastapi import APIRouter, Query, Depends, Path
from crud.crud import ( 
    get_users, 
    get_missions, 
    get_flights_from_users, 
    get_analytics_results, 
    get_errors 
)
from sqlalchemy.ext.asyncio import AsyncSession
from core.models import db_helper
from auth.dependencies import get_current_moderator


router = APIRouter(prefix = "/moderators", tags = ["Moderator"])


@router.get('/users', summary = "Список всех пользователей")
async def get_all_users(session: AsyncSession = Depends(db_helper.session_getter), current_user = Depends(get_current_moderator)):
    # Получить список всех пользователей (для инструктора)
    return await get_users(session = session)


@router.get('/user_flights', summary = "Полеты конкретного пользователя")
async def get_all_flights_from_users(user_id: int = Query(...), session: AsyncSession = Depends(db_helper.session_getter), current_user = Depends(get_current_moderator)):
    # Получить все полеты указанного пользователя
    return await get_flights_from_users(session = session, user_id = user_id)


@router.get('/analytics_results', summary = "Аналитика по полету")
async def get_all_analytics_results(session: AsyncSession = Depends(db_helper.session_getter), current_user = Depends(get_current_moderator)):
    # Получить аналитику по конкретному полету
    return await get_analytics_results(session = session, flight_id = flight_id)


@router.get('/errors', summary = "Ошибки по полету")
async def get_all_errors(session: AsyncSession = Depends(db_helper.session_getter), current_user = Depends(get_current_moderator)):
    # Получить ошибки по конкретному полету
    return await get_errors(session = session, flight_id = flight_id)


@router.get('/missions', summary = "Список всех миссий")
async def get_all_missions(session: AsyncSession = Depends(db_helper.session_getter), current_user = Depends(get_current_moderator)):
    # Получить список всех миссий (для инструктора)
    return await get_missions(session = session)