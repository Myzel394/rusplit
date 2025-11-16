FROM python:3.12-slim-trixie AS builder

RUN apt-get update && apt-get install -y --no-install-recommends curl ca-certificates
ADD https://astral.sh/uv/install.sh /uv-installer.sh
RUN sh /uv-installer.sh && rm /uv-installer.sh
ENV PATH="/root/.local/bin/:$PATH"

WORKDIR /app
COPY .python-version .
COPY pyproject.toml .
COPY uv.lock .

RUN uv sync --frozen --no-dev --no-install-project

COPY . .

FROM ghcr.io/astral-sh/uv:python3.12-alpine AS final

WORKDIR /app

# COPY --from=builder --chown=python:python /python /python
COPY --from=builder --chown=app:app /app /app

# # Place executables in the environment at the front of the path
# ENV PATH="/app/.venv/bin:$PATH"

ENTRYPOINT ["/app/.venv/bin/python", "main.py"]

