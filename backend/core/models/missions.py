from core.models.base import Base
from sqlalchemy import ForeignKey, func
from datetime import datetime
from sqlalchemy.orm import Mapped, relationship, mapped_column
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .flights import Flight


class Mission(Base):
    __tablename__ = "missions"  # Название таблицы

    # Столбцы таблицы
    misson_name: Mapped[str] = mapped_column(nullable=False)
    difficulty: Mapped[str] = mapped_column(nullable=False)

    # Связи - передача
    flights: Mapped[list["Flight"]] = relationship(back_populates="mission")  # Передача id в таблицу flights.py

