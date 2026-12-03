"""Доменные модели note."""

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from patterns.src.common import Base
from patterns.src.common.mixins import IdMixin


class Note(IdMixin, Base):
    """ORM-модель заметки, представляющая сущность в базе данных.

    Содержит основные поля заметки и наследует первичный ключ `id` от `IdMixin`.

    Attributes:
        id: Уникальный идентификатор заметки (наследуется от `IdMixin`).
        title: Заголовок заметки (максимум 50 символов).
        description: Текстовое описание заметки (максимум 100 символов).

    """

    title: Mapped[str] = mapped_column(String(50), nullable=False)
    description: Mapped[str] = mapped_column(String(100))
