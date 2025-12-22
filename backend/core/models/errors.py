from core.models.base import Base
from sqlalchemy import ForeignKey, func
from datetime import datetime
from sqlalchemy.orm import Mapped, relationship, mapped_column
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .flights import Flight


class Error(Base):
    __tablename__ = "errors"  # Название таблицы

    # Столбцы таблицы
    flight_id: Mapped[int] = mapped_column(  # Запись полученного из flights.py внешнего ключа в "flight_id"
        ForeignKey("flights.id"),
        nullable=False
    )
    error_type: Mapped[str] = mapped_column(nullable=False)

    # Связи - прием
    flight: Mapped["Flight"] = relationship(back_populates="errors")  # Прием id из таблицы flights.py

