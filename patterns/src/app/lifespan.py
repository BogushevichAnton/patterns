"""Управление жизненным циклом приложения FastAPI и проверка ресурсов при старте."""

import logging
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text

from patterns.core.db.config import session_factory

logger = logging.getLogger()


async def db_lifespan() -> None:
    """Проверяет доступность подключения к базе данных при старте приложения.

    Выполняет тестовый запрос `SELECT 1` через фабрику сессий. В случае ошибки
    логирует её и пробрасывает исключение дальше.

    Raises:
        Exception: При невозможности установить соединение или выполнить запрос к БД.

    """
    try:
        async with session_factory.get_session() as session:
            await session.execute(text("SELECT 1"))
        logger.info("Подключение к БД настроено успешно")
    except Exception as e:
        msg = f"Ошибка подключения к БД: {e}"
        logger.error(msg)
        raise


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None]:
    """Управляет жизненным циклом приложения FastAPI (запуск и остановка).

    Args:
        app: Экземпляр приложения `FastAPI`.

    Yields:
        None: Передает управление приложению после завершения стартовых проверок.

    """
    logger.info("Запуск приложения...")
    await db_lifespan()
    yield
    logger.info("Приложение остановлено!")
