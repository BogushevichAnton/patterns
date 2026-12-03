"""Модуль репозитория для работы c БД."""

from collections.abc import Sequence

from sqlalchemy import asc, desc, select, update
from sqlalchemy.ext.asyncio import AsyncSession

from .domain import Note


class NoteRepository:
    """Репозиторий для доступа к данным заметок в базе данных.

    Инкапсулирует SQL-запросы на выборку и изменение ORM-моделей `Note`
    через асинхронную сессию SQLAlchemy без управления границами транзакций.

    Attributes:
        _session: Асинхронная сессия SQLAlchemy для выполнения запросов.

    """

    def __init__(self, *, session: AsyncSession) -> None:
        """Инициализирует репозиторий заметок.

        Args:
            session: Асинхронная сессия SQLAlchemy для работы с базой данных.

        """
        self._session = session

    async def get_notes(
        self,
        *,
        offset: int = 0,
        limit: int = 10,
        sort_by: str = "id",
        sort_order: str = "asc",
    ) -> Sequence[Note]:
        """Возвращает пагинированную и отсортированную выборку заметок из БД.

        Args:
            offset: Смещение (количество пропускаемых записей).
            limit: Максимальное количество возвращаемых записей.
            sort_by: Имя поля модели `Note` для сортировки.
            sort_order: Направление сортировки (`"asc"` или `"desc"`).

        Returns:
            Последовательность ORM-моделей `Note`.

        """
        sort_column = getattr(Note, sort_by, Note.id)
        order_func = asc if sort_order == "asc" else desc

        stmt = (
            select(Note).order_by(order_func(sort_column)).offset(offset).limit(limit)
        )
        result = await self._session.execute(stmt)
        return result.scalars().all()

    async def create(self, **kwargs) -> Note:
        """Создает новую ORM-модель заметки и сбрасывает изменения в сессию БД.

        Args:
            **kwargs: Атрибуты модели `Note` (например, `title`, `description`).

        Returns:
            Созданная ORM-модель `Note` с заполненным идентификатором.

        """
        note_orm = Note(**kwargs)
        self._session.add(note_orm)
        await self._session.flush()
        return note_orm

    async def get_by_id(self, note_id: int) -> Note:
        """Ищет заметку в БД по её идентификатору.

        Args:
            note_id: Уникальный идентификатор заметки.

        Returns:
            ORM-модель `Note`, если запись найдена, иначе `None`.

        """
        stmt = select(Note).where(Note.id == note_id)
        result = await self._session.execute(stmt)
        return result.scalar_one_or_none()

    async def update_by_id(self, note_id, values: dict) -> Note | None:
        """Обновляет поля заметки по идентификатору с возвратом обновленной записи.

        Args:
            note_id: Уникальный идентификатор обновляемой заметки.
            values: Словарь обновляемых полей и их новых значений.

        Returns:
            Обновленная ORM-модель `Note`, если запись существует, иначе `None`.

        """
        stmt = update(Note).where(Note.id == note_id).values(**values).returning(Note)
        result = await self._session.execute(stmt)
        return result.scalar_one_or_none()
