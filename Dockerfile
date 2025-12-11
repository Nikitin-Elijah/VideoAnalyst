FROM python:3.12-slim

WORKDIR /app

RUN apt-get update && apt-get install -y \
    gcc g++ \
    && rm -rf /var/lib/apt/lists/*

# Установка poetry
RUN pip install poetry


COPY pyproject.toml poetry.lock* ./


# Настройка poetry
RUN poetry config virtualenvs.create false

# Устанавливаем зависимости
RUN poetry install --no-root

COPY . .

# Проверяем наличие файлов
RUN ls -la && \
    echo "=== alembic.ini exists ===" && \
    [ -f alembic.ini ] && cat alembic.ini || echo "alembic.ini not found" && \
    echo "=== Checking alembic dir ===" && \
    [ -d migrations ] && ls -la migrations/ || echo "alembic directory not found"

# Копируем entrypoint скрипт
CMD ["sh", "-c", "alembic upgrade head && python -m src.seed_data && python -m src.main"]