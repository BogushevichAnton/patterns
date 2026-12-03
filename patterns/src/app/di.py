"""Провайдеры зависимостей (Dependency Injection) для сервисов приложения."""

from typing import Annotated

from fastapi import Depends

from patterns.core.db.di import UoWDep
from patterns.src.notes.repository import NoteRepository
from patterns.src.notes.service import NoteService


def get_note_service(db_uow: UoWDep) -> NoteService:
    """Создает и возвращает экземпляр сервиса заметок с внедренными зависимостями.

    Args:
        db_uow: Зависимость единицы работы (Unit of Work) для управления сессией БД.

    Returns:
        Настроенный экземпляр `NoteService`.

    """
    return NoteService(db_uow=db_uow, repository=NoteRepository(session=db_uow.session))


NoteServiceDep = Annotated[NoteService, Depends(get_note_service)]
