# FastAPI MVC Scaffold Design

**Date:** 2026-04-21  
**Status:** Approved

## Overview

FastAPI repo with flat MVC structure and health route. Clean scaffold for `upsc-essay-evaluator/agent`. User adds domain routes later.

## Structure

```
agent/
├── app/
│   ├── controllers/
│   │   └── health_controller.py   # GET /health route handler
│   ├── models/
│   │   └── health_model.py        # HealthResponse pydantic schema
│   ├── services/
│   │   └── health_service.py      # health check business logic
│   ├── core/
│   │   └── config.py              # app settings via pydantic-settings
│   └── main.py                    # app factory, router registration
├── pyproject.toml                 # uv-managed dependencies
├── .env.example
└── .gitignore
```

## Stack

- **Runtime:** Python 3.11+
- **Framework:** FastAPI
- **Server:** Uvicorn
- **Schemas:** Pydantic v2
- **Config:** pydantic-settings
- **Package manager:** uv

## Health Route

- **Endpoint:** `GET /health`
- **Response:** `{ "status": "ok", "version": "0.1.0" }`
- **Status code:** 200

## Layer Responsibilities

| Layer | File | Responsibility |
|-------|------|----------------|
| Controller | `controllers/health_controller.py` | Route definition, request/response wiring |
| Model | `models/health_model.py` | `HealthResponse` pydantic schema |
| Service | `services/health_service.py` | Health check logic (status, version) |
| Core | `core/config.py` | App name, version from env/defaults |

## Data Flow

```
GET /health
  → health_controller
    → health_service.get_health()
      → reads Settings from config.py
    → returns HealthResponse
  → 200 JSON
```

## Out of Scope

- Database
- Authentication
- Essay evaluation routes (user adds later)
