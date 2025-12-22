from core.models.base import Base
from sqlalchemy import ForeignKey, func
from datetime import datetime
from sqlalchemy.orm import Mapped, relationship, mapped_column
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .flights import Flight


class Control_Log(Base):
    __tablename__ = "control_logs"  # Название таблицы

    # Столбцы таблицы
    flight_id: Mapped[int] = mapped_column(  # Запись полученного из flights.py внешнего ключа в "flight_id"
        ForeignKey("flights.id"),
        nullable=False
    )
    action: Mapped[str] = mapped_column(nullable=False)
    timestamp_control_log: Mapped[datetime] = mapped_column(server_default=func.now())

    # Связи - прием
    flight: Mapped["Flight"] = relationship(back_populates="control_logs")  # Прием id из таблицы flights.py

