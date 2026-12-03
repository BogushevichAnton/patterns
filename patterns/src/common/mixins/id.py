"""Миксин для поля id."""

from sqlalchemy.orm import Mapped, mapped_column


class IdMixin:
    """Миксин SQLAlchemy для добавления первичного ключа `id`.

    Attributes:
        id: Целочисленный первичный ключ записи в таблице.

    """

    id: Mapped[int] = mapped_column(primary_key=True)
