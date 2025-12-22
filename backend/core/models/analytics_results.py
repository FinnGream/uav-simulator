from core.models.base import Base
from sqlalchemy import ForeignKey, func
from datetime import datetime
from sqlalchemy.orm import Mapped, relationship, mapped_column
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .flights import Flight
    from .users import User


class Analytics_Result(Base):
    __tablename__ = "analytics_results"  # Название таблицы

    # Столбцы таблицы
    flight_id: Mapped[int] = mapped_column(  # Запись полученного из flights.py внешнего ключа в "flight_id"
        ForeignKey("flights.id"),
        nullable=False
    )
    user_id: Mapped[int] = mapped_column(  # Запись полученного из users.py внешнего ключа в "flight_id"
        ForeignKey("users.id"),
        nullable=False
    )
    totalscore: Mapped[int] = mapped_column(nullable=False)

    # Связи - прием
    flight: Mapped["Flight"] = relationship(back_populates="analytics_results")  # Прием id из таблицы flights.py
    user: Mapped["User"] = relationship(back_populates="users")  # Прием id из таблицы users.py

