"""DTO схемы note."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class BaseScnhema(BaseModel):
    """Базовая Pydantic-схема c поддержкой маппинга из ORM-моделей.

    Включает `from_attributes=True` для автоматического преобразования
    атрибутов объектов SQLAlchemy в поля схемы.
    """

    model_config = ConfigDict(from_attributes=True)


class IdMixin:
    """Миксин, добавляющий поле целочисленного идентификатора `id`."""

    id: int = Field(..., description="Идентификатор")


class Note(IdMixin, BaseScnhema):
    """DTO-схема для представления данных заметки в ответах API.

    Используется для сериализации ORM-модели `Note` при возврате клиенту.
    """

    title: str = Field(..., description="Наименование заметки")
    description: str = Field(..., description="Описание заметки")
    created_at: datetime = Field(..., description="Дата и время создания заметки")
    updated_at: datetime = Field(..., description="Дата и время последнего обновления")


class NoteRequest(BaseModel):
    """DTO-схема входных данных для создания новой заметки.

    Выполняет валидацию длины заголовка и описания при получении запроса.
    """

    model_config = ConfigDict(extra="forbid")
    title: str = Field(
        ..., description="Наименование заметки", min_length=5, max_length=50
    )
    description: str = Field(..., description="Описание заметки", max_length=100)


class NoteUpdate(BaseModel):
    """DTO-схема входных данных для частичного обновления заметки (PATCH).

    Все поля опциональны; обновляются только переданные в запросе значения.
    """

    title: str | None = Field(
        None, description="Наименование заметки", min_length=5, max_length=50
    )
    description: str | None = Field(
        None, description="Описание заметки", max_length=100
    )
