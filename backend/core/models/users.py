from core.models.base import Base
from sqlalchemy import ForeignKey, func
from datetime import datetime
from sqlalchemy.orm import Mapped, relationship, mapped_column
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .missions import Mission
    from .telemetrys import Telemetry
    from .flights import Flight
    from .control_logs import Control_Log


class User(Base):
    __tablename__ = "users"  # Название таблицы

    # Столбцы таблицы
    login: Mapped[str] = mapped_column(nullable=False)
    passwd: Mapped[str] = mapped_column(nullable=False)
    role: Mapped[str] = mapped_column(nullable=False, default="traine")
    f_name: Mapped[str] = mapped_column(nullable=False)
    l_name: Mapped[str] = mapped_column(nullable=False)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

    # Связи - передача
    flights: Mapped[list["Flight"]] = relationship(back_populates="user")  # Передача id в таблицу flights.py
