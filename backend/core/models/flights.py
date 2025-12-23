from core.models.base import Base
from sqlalchemy import ForeignKey, func
from datetime import datetime
from sqlalchemy.orm import Mapped, relationship, mapped_column
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .users import User
    from .missions import Mission
    from .telemetrys import Telemetry
    from .control_logs import Control_Log
    from .errors import Error
    from .analytics_results import Analytics_Result
    from .reports import Report

class Flight(Base):
    __tablename__ = "flights"  # Название таблицы

    # Столбцы таблицы
    user_id: Mapped[int] = mapped_column(  # Запись полученного из users.py внешнего ключа в "user_id"
        ForeignKey("users.id"),
        nullable=False
    )
    mission_id: Mapped[int] = mapped_column(  # Запись полученного из missions.py внешнего ключа в "missions_id"
        ForeignKey("missions.id"),
        nullable=False
    )
    start_time: Mapped[datetime | None]
    end_time: Mapped[datetime | None]
    description: Mapped[str] = mapped_column(nullable=True, default="")
    total_time: Mapped[datetime | None]

    # Связи - прием
    user: Mapped["User"] = relationship(back_populates="flights")  # Прием id из таблицы users.py
    mission: Mapped["Mission"] = relationship(back_populates="flights")  # Прием id из таблицы missions.py

    # Связи - передача
    telemetrys: Mapped[list["Telemetry"]] = relationship(back_populates="flight")  # Передача id в таблицу telemetrys.py
    control_logs: Mapped[list["Control_Log"]] = relationship(
        back_populates="flight")  # Передача id в таблицу control_logs.py
    errors: Mapped[list["Error"]] = relationship(back_populates="flight")  # Передача id в таблицу errors.py
    analytics_results: Mapped[list["Analytics_Result"]] = relationship(
        back_populates="flight")  # Передача id в таблицу analytics_results.py
    reports: Mapped[list["Report"]] = relationship(back_populates="flight")  # Передача id в таблицу reports.py
