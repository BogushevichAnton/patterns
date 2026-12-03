"""Доменные модели note."""

from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from patterns.src.common import Base
from patterns.src.common.mixins import IdMixin, TimestampMixin


class Note(IdMixin, TimestampMixin, Base):
    """ORM-модель заметки, представляющая сущность в базе данных.

    Содержит основные поля заметки и наследует первичный ключ `id` от `IdMixin`,
    а также временные метки `created_at` и `updated_at` от `TimestampMixin`.

    Attributes:
        id: Уникальный идентификатор заметки (наследуется от `IdMixin`).
        title: Заголовок заметки (максимум 50 символов).
        description: Текстовое описание заметки (максимум 100 символов).
        created_at: Дата и время создания заметки.
        updated_at: Дата и время последнего обновления заметки.

    """

    title: Mapped[str] = mapped_column(String(50), nullable=False)
    description: Mapped[str] = mapped_column(String(100))
