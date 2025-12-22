from sqlalchemy.ext.asyncio import AsyncSession
from core.models import Flight, User, Mission, Analytics_Result, Error
from sqlalchemy import Result, select

async def get_users_flight(session: AsyncSession,current_user_id: int) -> list[Flight]:
    stmt = select(Flight).where(Flight.user_id == current_user_id)
    result: Result = await session.execute(stmt)
    flights = result.scalars().all()
    return list(flights)


async def get_users(session: AsyncSession) -> list[User]:
    stmt = select(User).order_by(User.id)
    result: Result = await session.execute(stmt)
    users = result.scalars().all()
    return list(users)


async def get_missions(session: AsyncSession) -> list[Mission]:
    stmt = select(Mission).order_by(Mission.id)
    result: Result = await session.execute(stmt)
    missions = result.scalars().all()
    return list(missions)


async def get_flights_from_users(user_id: int, session: AsyncSession) -> list[Flight]:
    stmt = select(Flight).where(Flight.user_id == user_id)
    result: Result = await session.execute(stmt)
    flights = result.scalars().all()
    return list(flights)


async def get_analytics_results(flight_id: int, session: AsyncSession) -> list[Analytics_Result]:
    stmt = select(Analytics_Result).where(Analytics_Result.flight_id == flight_id)
    result: Result = await session.execute(stmt)
    analytics_results = result.scalars().all()
    return list(analytics_results)


async def get_errors(flight_id: int, session: AsyncSession) -> list[Error]:
    stmt = select(Error).where(Error.flight_id == flight_id)
    result: Result = await session.execute(stmt)
    errors = result.scalars().all()
    return list(errors)