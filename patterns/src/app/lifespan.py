"""Модуль lifespan."""

import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI
from sqlalchemy import text

from patterns.core.db.config import session_factory

logger = logging.getLogger()


async def db_lifespan():
    try:
        async with session_factory.get_session() as session:
            await session.execute(text("SELECT 1"))
        logger.info("Подключение к БД настроено успешно")
    except Exception as e:
        msg = f"Ошибка подключения к БД: {e}"
        logger.error(msg)
        raise


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Запуск приложения...")
    await db_lifespan()
    yield
    logger.info("Приложение остановлено!")
