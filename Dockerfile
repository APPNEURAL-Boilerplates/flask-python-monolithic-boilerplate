FROM python:3.12-slim AS runtime

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1

WORKDIR /app

RUN useradd --create-home --shell /usr/sbin/nologin appuser

COPY pyproject.toml README.md ./
COPY app ./app

RUN pip install --upgrade pip && pip install .

USER appuser

EXPOSE 5000

CMD ["sh", "-c", "gunicorn app:create_app() --bind ${SERVICE_HOST:-0.0.0.0}:${SERVICE_PORT:-5000} --workers 2 --threads 2"]
