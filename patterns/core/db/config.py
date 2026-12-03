"""Модуль конфигурации ДБ engine."""

from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine

from patterns.core.config import DatabaseConfig
from patterns.core.settings import settings
from patterns.core.utils import SingletonMeta


class DataBaseEngine(metaclass=SingletonMeta):
    """Синглтон-обертка для управления асинхронным движком базы данных.

    Attributes:
        engine: Асинхронный движок SQLAlchemy для подключения к БД.

    """

    def __init__(self, db_settings: DatabaseConfig):
        """Инициализирует асинхронный движок БД на основе конфигурации.

        Args:
            db_settings: Конфигурация подключения к базе данных.

        """
        self._config = db_settings
        self.engine = create_async_engine(url=self._config.url)

    async def dispose(self) -> None:
        """Закрывает пул соединений движка базы данных."""
        await self.engine.dispose()


class SessionFactory(metaclass=SingletonMeta):
    """Синглтон-фабрика для создания асинхронных сессий базы данных."""

    def __init__(self, engine: DataBaseEngine) -> None:
        """Инициализирует фабрику сессий.

        Args:
            engine: Экземпляр движка базы данных `DataBaseEngine`.

        """
        self._session = async_sessionmaker(
            bind=engine.engine,
            expire_on_commit=False,
        )

    @asynccontextmanager
    async def get_session(self) -> AsyncGenerator[AsyncSession]:
        """Асинхронный контекстный менеджер для получения сессии БД.

        Гарантирует закрытие сессии после выхода из контекста.

        Yields:
            AsyncSession: Активная асинхронная сессия базы данных.

        """
        async with self._session() as session:
            yield session


session_factory = SessionFactory(engine=DataBaseEngine(settings.db))
