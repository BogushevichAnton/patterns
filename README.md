# Notes API — Backend (FastAPI)

Бэкенд-сервис для управления заметками (CRUD, фильтрация, пагинация), построенный на FastAPI с применением архитектурных паттернов **Repository**, **Unit of Work (UoW)** и **Service Layer**.

## Стек технологий
* **Python 3.14+** & **FastAPI**
* **SQLAlchemy** & **Alembic** (работа с БД и миграции)
* **Pydantic** (валидация схем данных)
* **uv** (управление зависимостями и виртуальным окружением)
* **Docker & Docker Compose** (инфраструктура и база данных)

## Установка и запуск

1. **Клонируйте репозиторий:**
   ```bash
   git clone https://github.com/BogushevichAnton/patterns.git
   cd patterns
   ```

2. **Установите зависимости через `uv`:**
   ```bash
   uv sync
   ```

3. **Настройте переменные окружения и конфигурацию:**
   ```bash
   cp .env.example .env
   cp config.yaml.example config.yaml
   ```

4. **Запустите базу данных через Docker:**
   ```bash
   docker-compose up -d
   ```

5. **Примените миграции Alembic:**
   ```bash
   uv run alembic upgrade head
   ```

6. **Запустите сервер FastAPI:**
   ```bash
   uv run .\patterns\main.py
   ```

После запуска интерактивная документация API (Swagger) для работы с заметками будет доступна по адресу:  
`http://localhost:8080`
