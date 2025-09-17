# syntax=docker/dockerfile:1.7

ARG PYTHON_VERSION=3.12
FROM ghcr.io/astral-sh/uv:latest AS uv

FROM python:${PYTHON_VERSION}-slim AS base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=on \
    UV_LINK_MODE=copy \
    PORT=8501

WORKDIR /app

# Install system deps
RUN apt-get update -y && apt-get install -y --no-install-recommends \
    ca-certificates curl build-essential git && \
    rm -rf /var/lib/apt/lists/*

# Install uv
COPY --from=uv /uv /bin/uv

# Copy project files
COPY pyproject.toml /app/pyproject.toml
COPY uv.lock /app/uv.lock

# Install dependencies to a venv at /.venv
RUN uv sync --frozen --no-dev && \
    uv run python -V && \
    uv pip list | head -n 50 | cat

# Copy the rest of the application
COPY . /app

EXPOSE 8501

# Health check: try to fetch the Streamlit health endpoint
HEALTHCHECK --interval=30s --timeout=5s --retries=5 CMD curl -f http://localhost:${PORT}/_stcore/health || exit 1

# Default timezone (can be overridden)
ENV TZ=UTC

# Entrypoint: run Streamlit with uv
CMD ["uv", "run", "streamlit", "run", "app.py", "--server.port=8501", "--server.address=0.0.0.0"]


