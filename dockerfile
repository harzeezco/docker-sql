FROM python:3.13.11-slim

# Copy uv binary from official uv image (multi-stage build pattern)
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/

COPY pyproject.toml .python-versions uv.lock ./
RUN uv sync --locked

WORKDIR /app
COPY ./pipeline.py .

ENTRYPOINT [ "python", "pipeline.py" ]