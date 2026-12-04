"""Эндпоинты API для управления заметками."""

from typing import Annotated, Literal

from fastapi import APIRouter, Query

from patterns.src.api.schemas import (
    FilterBase,
    MessageResponse,
    PaginationBase,
    PaginationResponse,
)
from patterns.src.app.di import NoteServiceDep
from patterns.src.notes.schemas import Note, NoteRequest, NoteUpdate

router = APIRouter(prefix="/note")


@router.get("")
async def get_notes(
    service: NoteServiceDep,
    pagination_base: Annotated[PaginationBase, Query()],
    filter_base: Annotated[FilterBase[Literal["id", "title"]], Query()],
) -> PaginationResponse[Note]:
    """Возвращает список заметок с учетом пагинации и сортировки.

    Args:
        service: Зависимость сервиса управления заметками.
        pagination_base: Параметры пагинации (`offset`, `limit`).
        filter_base: Параметры сортировки (`sort_by`, `sort_order`).

    Returns:
        Пагинированный ответ со списком заметок и общим количеством записей.

    """
    items, total = await service.get_notes(
        offset=pagination_base.offset,
        limit=pagination_base.limit,
        sort_by=filter_base.sort_by,
        sort_order=filter_base.sort_order,
    )
    return PaginationResponse[Note](
        items=items,
        total=total,
        limit=pagination_base.limit,
        offset=pagination_base.offset,
    )


@router.post("")
async def create_note(
    note: NoteRequest,
    service: NoteServiceDep,
) -> Note:
    """Создает новую заметку.

    Args:
        note: Данные для создания заметки.
        service: Зависимость сервиса управления заметками.

    Returns:
        Созданная заметка.

    """
    return await service.create(note=note)


@router.get("/{note_id}")
async def get_by_id(
    note_id: int,
    service: NoteServiceDep,
) -> Note:
    """Возвращает заметку по её идентификатору.

    Args:
        note_id: Уникальный идентификатор заметки.
        service: Зависимость сервиса управления заметками.

    Returns:
        Найденная заметка.

    """
    return await service.get_by_id(note_id=note_id)


@router.patch("/{note_id}")
async def update_by_id(
    note_id: int,
    note: NoteUpdate,
    service: NoteServiceDep,
) -> Note:
    """Частично обновляет существующую заметку по её идентификатору.

    Args:
        note_id: Уникальный идентификатор обновляемой заметки.
        note: Поля заметки для обновления.
        service: Зависимость сервиса управления заметками.

    Returns:
        Обновленная заметка.

    """
    return await service.update_by_id(note_id=note_id, note=note)


@router.delete("/{note_id}", response_model=MessageResponse)
async def delete_by_id(
    note_id: int,
    service: NoteServiceDep,
) -> Note:
    """Частично обновляет существующую заметку по её идентификатору.

    Args:
        note_id: Уникальный идентификатор обновляемой заметки.
        note: Поля заметки для обновления.
        service: Зависимость сервиса управления заметками.

    Returns:
        Обновленная заметка.

    """
    await service.delete_by_id(note_id=note_id)
    msg = f"Заметка с id={note_id} успешно удалена"
    return MessageResponse(detail=msg)
