.PHONY: help install run dev test lint format clean

help:
	@echo "Available targets:"
	@echo "  install   - Install dependencies via uv"
	@echo "  run       - Run server (production-style, no reload)"
	@echo "  dev       - Run server with auto-reload"
	@echo "  test      - Run pytest suite"
	@echo "  lint      - Run ruff linter"
	@echo "  format    - Auto-format with ruff"
	@echo "  clean     - Remove caches and build artifacts"

install:
	uv sync

run:
	uv run uvicorn app.main:app --host 0.0.0.0 --port 8000

dev:
	uv run uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

test:
	uv run pytest

lint:
	uv run ruff check app tests

format:
	uv run ruff format app tests

clean:
	rm -rf .pytest_cache .ruff_cache __pycache__ .venv/__pycache__
	find . -type d -name __pycache__ -not -path "./.venv/*" -exec rm -rf {} +
	find . -type f -name "*.pyc" -not -path "./.venv/*" -delete
