"""Базовые схемы для api."""

from typing import Literal

from pydantic import BaseModel, Field


class FilterBase[sortT](BaseModel):
    """Базовая generic-схема параметров сортировки для эндпоинтов API.

    Параметризуется типом `sortT` (обычно `Literal[...]`), ограничивающим
    список допустимых полей для сортировки в конкретном ресурсе.
    """

    sort_by: sortT = Field(default="id", description="Поле для сортировки")
    sort_order: Literal["asc", "desc"] = Field(
        default="asc", description="Направление сортировки"
    )


class PaginationBase(BaseModel):
    """Базовая схема параметров пагинации (offset/limit) для эндпоинтов API."""

    offset: int = Field(
        default=0,
        ge=0,
        description="Количество записей, которое нужно пропустить от начала списка",
    )
    limit: int = Field(
        default=10,
        ge=1,
        le=30,
        description="Максимальное количество записей на странице",
    )


class PaginationResponse[ItemT](BaseModel):
    """Универсальная generic-схема ответа с пагинацией.

    Параметризуется типом элементов списка `ItemT`.
    """

    items: list[ItemT] = Field(description="Список элементов на текущей странице")
    total: int = Field(ge=0, description="Общее количество записей в базе данных")
    offset: int = Field(ge=0, description="Смещение от начала выборки")
    limit: int = Field(ge=1, description="Максимальное количество записей на странице")


class MessageResponse(BaseModel):
    """Универсальная DTO-схема ответа с текстовым сообщением.

    Используется для возврата статуса выполнения операции
    (например, при удалении записи) без передачи данных самой сущности.

    Attributes:
        detail: Текстовое описание результата выполнения операции.

    """

    detail: str
