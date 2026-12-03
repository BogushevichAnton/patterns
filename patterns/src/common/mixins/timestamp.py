"""Миксины временных меток для ORM-моделей SQLAlchemy."""

from datetime import datetime

from sqlalchemy import DateTime, func
from sqlalchemy.orm import Mapped, mapped_column


class TimestampMixin:
    """Миксин SQLAlchemy для автоматического отслеживания времени создания и обновления.

    Attributes:
        created_at: Дата и время создания записи (устанавливается сервером БД).
        updated_at: Дата и время последнего обновления записи (обновляется сервером БД).

    """

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )
    updated_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        onupdate=func.now(),
        nullable=False,
    )
