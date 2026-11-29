"""Модуль сервиса."""

from fastapi import HTTPException, status

from patterns.src.common.protocol import UoW

from .repository import NoteRepository
from .schemas import Note, NoteRequest, NoteUpdate


class NoteService:

    def __init__(self, *, db_uow: UoW, repository: NoteRepository) -> None:
        self._db_uow = db_uow
        self._repository = repository

    async def get_notes(
        self,
        *,
        offset: int = 0,
        limit: int = 10,
        sort_by: str = "id",
        sort_order: str = "asc",
    ) -> list[Note]:
        notes_orm = await self._repository.get_notes(
            offset=offset,
            limit=limit,
            sort_by=sort_by,
            sort_order=sort_order,
        )
        return [Note.model_validate(note) for note in notes_orm]

    async def create(self, *, note: NoteRequest) -> Note:
        async with self._db_uow:
            note_orm = await self._repository.create(
                title=note.title,
                description=note.description,
            )
            return Note.model_validate(note_orm)

    async def get_by_id(self, *, note_id: int) -> Note:
        note_orm = await self._repository.get_by_id(note_id=note_id)
        return Note.model_validate(note_orm)

    async def update_by_id(self, *, note_id: int, note: NoteUpdate) -> Note:
        update_data = note.model_dump(exclude_unset=True)
        if not update_data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Данные не были переданы",
            )
        async with self._db_uow:
            existing_note = await self._repository.get_by_id(note_id=note_id)
            if not existing_note:
                msg = f"Заметка c id={note_id} не найдена"
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=msg,
                )
            update_note = await self._repository.update_by_id(
                note_id=note_id, values=update_data
            )
            if not update_note:
                msg = f"Заметка c id={note_id} была удалена"
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail=msg,
                )

            return update_note
