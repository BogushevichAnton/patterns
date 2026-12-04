"""Модуль сервиса."""

from fastapi import HTTPException, status

from patterns.src.common.protocol import UoW

from .repository import NoteRepository
from .schemas import Note, NoteRequest, NoteUpdate


class NoteService:
    """Сервис сценариев использования (Use Cases) для управления заметками.

    Координирует работу репозитория заметок и управление транзакциями (UoW),
    преобразуя ORM-модели в Pydantic-схемы.

    Attributes:
        _db_uow: Единица работы (Unit of Work) для управления транзакциями БД.
        _repository: Репозиторий для выполнения CRUD-операций c заметками.

    """

    def __init__(self, *, db_uow: UoW, repository: NoteRepository) -> None:
        """Инициализирует сервис управления заметками.

        Args:
            db_uow: Единица работы (Unit of Work) для управления транзакциями БД.
            repository: Репозиторий для выполнения операций с заметками в БД.

        """
        self._db_uow = db_uow
        self._repository = repository

    async def get_notes(
        self,
        *,
        offset: int = 0,
        limit: int = 10,
        sort_by: str = "id",
        sort_order: str = "asc",
    ) -> tuple[list[Note], int]:
        """Возвращает список заметок и их общее количество.

        Args:
            offset: Смещение (количество пропускаемых записей).
            limit: Максимальное количество возвращаемых записей.
            sort_by: Имя поля для сортировки.
            sort_order: Направление сортировки (`"asc"` или `"desc"`).

        Returns:
            Кортеж из списка DTO-схем заметок и общего количества записей.

        """
        notes_orm, total = await self._repository.get_notes(
            offset=offset,
            limit=limit,
            sort_by=sort_by,
            sort_order=sort_order,
        )
        return [Note.model_validate(note) for note in notes_orm], total

    async def create(self, *, note: NoteRequest) -> Note:
        """Создает новую заметку в рамках транзакции.

        Args:
            note: Входные данные для создания заметки.

        Returns:
            DTO-схема созданной заметки.

        """
        async with self._db_uow:
            note_orm = await self._repository.create(
                title=note.title,
                description=note.description,
            )
            return Note.model_validate(note_orm)

    async def get_by_id(self, *, note_id: int) -> Note:
        """Возвращает заметку по её идентификатору.

        Args:
            note_id: Уникальный идентификатор заметки.

        Returns:
            DTO-схема найденной заметки.

        """
        note_orm = await self._repository.get_by_id(note_id=note_id)
        if not note_orm:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail=f"Заметка с id={note_id} не найдена",
            )
        return Note.model_validate(note_orm)

    async def update_by_id(self, *, note_id: int, note: NoteUpdate) -> Note:
        """Частично обновляет существующую заметку по идентификатору.

        Args:
            note_id: Уникальный идентификатор обновляемой заметки.
            note: Поля заметки для обновления.

        Returns:
            DTO-схема обновленной заметки.

        Raises:
            HTTPException: 400, если не передано ни одного поля для обновления;
                404, если заметка с указанным `note_id` не найдена.

        """
        update_data = note.model_dump(exclude_unset=True)
        if not update_data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Данные не были переданы",
            )
        async with self._db_uow:
            update_note = await self._repository.update_by_id(
                note_id=note_id, values=update_data
            )
            if not update_note:
                msg = f"Заметка c id={note_id} не найдена"
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=msg,
                )

            return Note.model_validate(update_note)

    async def delete_by_id(self, *, note_id: int) -> None:
        """Удаляет существующую заметку по идентификатору.

        Args:
            note_id: Уникальный идентификатор обновляемой заметки.

        Returns:
            DTO-схема обновленной заметки.

        Raises:
            HTTPException: 400, если не передано ни одного поля для обновления;
                404, если заметка с указанным `note_id` не найдена.

        """
        async with self._db_uow:
            update_note = await self._repository.delete_by_id(note_id=note_id)
            if not update_note:
                msg = f"Заметка c id={note_id} не найдена"
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=msg,
                )
