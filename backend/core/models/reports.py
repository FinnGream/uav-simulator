from core.models.base import Base
from sqlalchemy import ForeignKey, func
from datetime import datetime
from sqlalchemy.orm import Mapped, relationship, mapped_column
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .flights import Flight


class Report(Base):
    __tablename__ = "reports"  # Название таблицы

    # Столбцы таблицы
    flight_id: Mapped[int] = mapped_column(  # Запись полученного из flights.py внешнего ключа в "flight_id"
        ForeignKey("flights.id"),
        nullable=False
    )
    file_path: Mapped[str] = mapped_column(nullable=False)
    created_at: Mapped[datetime] = mapped_column(server_default=func.now())

    # Связи - прием
    flight: Mapped["Flight"] = relationship(back_populates="reports")  # Прием id из таблицы flights.py