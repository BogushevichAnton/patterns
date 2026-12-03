"""Настройка и регистрация промежуточного ПО (middleware) для приложения FastAPI."""

import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

logger = logging.getLogger()


def setup_cors(app: FastAPI) -> None:
    """Подключает и настраивает CORSMiddleware для приложения FastAPI.

    Разрешает кросс-доменные запросы с любых источников, методов и заголовков.

    Args:
        app: Экземпляр приложения `FastAPI`.

    """
    logger.info("Установка middleware...")
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    logger.info("Установка middleware успешна!")
