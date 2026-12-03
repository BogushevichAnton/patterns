"""Корневой пакет исходного кода приложения.

Объединяет бизнес-модули, общие компоненты и реэкспортирует базовый класс
и все ORM-модели для регистрации в метаданных SQLAlchemy (например, для Alembic).

Exports:
    Base: Базовый декларативный класс моделей SQLAlchemy.
    Note: ORM-модель заметки.
"""

__all__ = ("Base", "Note")

from .common import Base
from .notes import Note
