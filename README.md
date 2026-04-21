# UPSC Essay Evaluator — Agent

FastAPI backend + LangGraph agent that evaluates UPSC Civil Services essays across multiple dimensions (topic, structure, depth, coherence, language, originality, balance, conclusion).

## Stack

- **FastAPI** — HTTP API
- **LangGraph** — multi-node essay evaluation graph
- **LangChain + OpenAI** — LLM-backed structured evaluation (`gpt-4.1`)
- **Pydantic Settings** — config via env
- **uv** — dependency management
- **pytest** — tests

## Requirements

- Python `>=3.11`
- [`uv`](https://docs.astral.sh/uv/) installed
- OpenAI API key

## Setup

```bash
make install
```

`.env` keys:

```
OPENAI_API_KEY=sk-...
LOG_LEVEL=INFO
```

## Make Commands

| Command        | Description                                |
|----------------|--------------------------------------------|
| `make help`    | List all targets                           |
| `make install` | Install dependencies via `uv sync`         |
| `make dev`     | Run server with auto-reload (port 8000)    |
| `make run`     | Run server (no reload)                     |
| `make test`    | Run pytest suite                           |
| `make lint`    | Run ruff linter                            |
| `make format`  | Auto-format code with ruff                 |
| `make clean`   | Clear caches and `.pyc` files              |

Server runs at `http://localhost:8000`. Health check: `GET /health`.

## Project Structure

```
app/
├── main.py                 # FastAPI app entry
├── core/
│   ├── config.py           # Settings (env-driven)
│   └── logger.py           # Centralized logger
├── controllers/            # HTTP route handlers
├── services/               # Business logic
├── models/                 # Pydantic response models
├── schema/                 # LLM output schemas
├── agents/
│   ├── state.py            # LangGraph state (TypedDict)
│   ├── nodes.py            # Evaluation node functions
│   ├── graph.py            # Graph wiring
│   └── prompts/
│       └── system_prompt.py  # Evaluation prompts per dimension
├── graphs/
├── routes/
└── tools/
tests/                      # Pytest suite
```

## Evaluation Dimensions

The agent evaluates an essay across 13 fields (each yields `feedback` + `rating`):

| Dimension | Description |
|-----------|-------------|
| `topic` | Topic understanding & relevance |
| `keywords` | Coverage of topic keywords |
| `scope` | Scope & boundary management |
| `introduction_style` | Opening hook quality |
| `introduction` | Introduction quality overall |
| `thesis_line` | Thesis clarity |
| `body_dimensions` | Multi-dimensional body coverage |
| `interlinking_points` | Cross-dimension connections |
| `counter_arguments` | Balance & opposing views |
| `way_forward` | Practical solutions |
| `conclusion` | Closing effectiveness |
| `writing_style_notes` | Language & expression |
| `overall` | Holistic assessment |

Scoring: `0–3` very poor · `4–6` average · `7–8` good · `9–10` excellent.

## Logging

All modules use `app.core.logger.get_logger(__name__)`. Log level configurable via `LOG_LEVEL` env var (default `INFO`).

## Config

See `app/core/config.py`. All settings override via environment variables or `.env` file.
