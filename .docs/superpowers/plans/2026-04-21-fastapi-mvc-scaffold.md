# FastAPI MVC Scaffold Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Scaffold a FastAPI project with flat MVC structure and a `GET /health` route using uv as package manager.

**Architecture:** Flat MVC — controllers handle routing, services hold logic, models define schemas, core holds config. `main.py` is the app factory that registers routers.

**Tech Stack:** Python 3.11+, FastAPI, Uvicorn, Pydantic v2, pydantic-settings, uv

---

## File Map

| File | Action | Responsibility |
|------|--------|----------------|
| `pyproject.toml` | Create | uv project config + dependencies |
| `.env.example` | Create | Example env vars |
| `.gitignore` | Create | Python/uv ignores |
| `app/core/config.py` | Create | App settings via pydantic-settings |
| `app/models/health_model.py` | Create | `HealthResponse` schema |
| `app/services/health_service.py` | Create | `get_health()` logic |
| `app/controllers/health_controller.py` | Create | `GET /health` router |
| `app/main.py` | Create | App factory, router registration |
| `tests/test_health.py` | Create | Health route integration test |

---

### Task 1: Init uv project

**Files:**
- Create: `pyproject.toml`
- Create: `.python-version`

- [ ] **Step 1: Init uv project**

Run from `agent/` directory:
```bash
uv init --no-readme
```
Expected: `pyproject.toml` and `.python-version` created.

- [ ] **Step 2: Add dependencies**

```bash
uv add fastapi uvicorn pydantic-settings
uv add --dev pytest httpx pytest-asyncio
```
Expected: `uv.lock` created, `.venv/` populated.

- [ ] **Step 3: Verify**

```bash
uv run python -c "import fastapi; print(fastapi.__version__)"
```
Expected: prints a version string like `0.115.x`

- [ ] **Step 4: Commit**

```bash
git init
git add pyproject.toml uv.lock .python-version
git commit -m "chore: init uv project with fastapi deps"
```

---

### Task 2: Create .gitignore and .env.example

**Files:**
- Create: `.gitignore`
- Create: `.env.example`

- [ ] **Step 1: Create .gitignore**

```
.venv/
__pycache__/
*.pyc
*.pyo
.env
.pytest_cache/
dist/
*.egg-info/
```
Save to `.gitignore`.

- [ ] **Step 2: Create .env.example**

```
APP_NAME=upsc-essay-evaluator
APP_VERSION=0.1.0
```
Save to `.env.example`.

- [ ] **Step 3: Commit**

```bash
git add .gitignore .env.example
git commit -m "chore: add gitignore and env example"
```

---

### Task 3: Core config

**Files:**
- Create: `app/__init__.py`
- Create: `app/core/__init__.py`
- Create: `app/core/config.py`

- [ ] **Step 1: Create package init files**

Create empty `app/__init__.py` and `app/core/__init__.py`.

- [ ] **Step 2: Write config**

```python
# app/core/config.py
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "upsc-essay-evaluator"
    app_version: str = "0.1.0"

    model_config = {"env_file": ".env"}


settings = Settings()
```

- [ ] **Step 3: Verify import**

```bash
uv run python -c "from app.core.config import settings; print(settings.app_version)"
```
Expected: `0.1.0`

- [ ] **Step 4: Commit**

```bash
git add app/
git commit -m "feat: add core config with pydantic-settings"
```

---

### Task 4: Health model

**Files:**
- Create: `app/models/__init__.py`
- Create: `app/models/health_model.py`

- [ ] **Step 1: Create package init**

Create empty `app/models/__init__.py`.

- [ ] **Step 2: Write model**

```python
# app/models/health_model.py
from pydantic import BaseModel


class HealthResponse(BaseModel):
    status: str
    version: str
```

- [ ] **Step 3: Verify**

```bash
uv run python -c "from app.models.health_model import HealthResponse; print(HealthResponse(status='ok', version='0.1.0').model_dump())"
```
Expected: `{'status': 'ok', 'version': '0.1.0'}`

- [ ] **Step 4: Commit**

```bash
git add app/models/
git commit -m "feat: add HealthResponse pydantic model"
```

---

### Task 5: Health service

**Files:**
- Create: `app/services/__init__.py`
- Create: `app/services/health_service.py`

- [ ] **Step 1: Write failing test first**

```python
# tests/test_health_service.py
from app.services.health_service import get_health
from app.models.health_model import HealthResponse


def test_get_health_returns_ok_status():
    result = get_health()
    assert isinstance(result, HealthResponse)
    assert result.status == "ok"


def test_get_health_returns_version():
    result = get_health()
    assert result.version == "0.1.0"
```
Save to `tests/test_health_service.py`. Also create empty `tests/__init__.py`.

- [ ] **Step 2: Run test to verify it fails**

```bash
uv run pytest tests/test_health_service.py -v
```
Expected: FAIL with `ModuleNotFoundError: No module named 'app.services.health_service'`

- [ ] **Step 3: Create package init**

Create empty `app/services/__init__.py`.

- [ ] **Step 4: Write service**

```python
# app/services/health_service.py
from app.core.config import settings
from app.models.health_model import HealthResponse


def get_health() -> HealthResponse:
    return HealthResponse(status="ok", version=settings.app_version)
```

- [ ] **Step 5: Run test to verify it passes**

```bash
uv run pytest tests/test_health_service.py -v
```
Expected: 2 PASSED

- [ ] **Step 6: Commit**

```bash
git add app/services/ tests/
git commit -m "feat: add health service with tests"
```

---

### Task 6: Health controller

**Files:**
- Create: `app/controllers/__init__.py`
- Create: `app/controllers/health_controller.py`

- [ ] **Step 1: Create package init**

Create empty `app/controllers/__init__.py`.

- [ ] **Step 2: Write controller**

```python
# app/controllers/health_controller.py
from fastapi import APIRouter
from app.models.health_model import HealthResponse
from app.services.health_service import get_health

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    return get_health()
```

- [ ] **Step 3: Commit**

```bash
git add app/controllers/
git commit -m "feat: add health controller"
```

---

### Task 7: App factory and integration test

**Files:**
- Create: `app/main.py`
- Create: `tests/test_health.py`

- [ ] **Step 1: Write failing integration test**

```python
# tests/test_health.py
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_returns_200():
    response = client.get("/health")
    assert response.status_code == 200


def test_health_response_body():
    response = client.get("/health")
    body = response.json()
    assert body["status"] == "ok"
    assert "version" in body
```

- [ ] **Step 2: Run test to verify it fails**

```bash
uv run pytest tests/test_health.py -v
```
Expected: FAIL with `ModuleNotFoundError: No module named 'app.main'`

- [ ] **Step 3: Write app factory**

```python
# app/main.py
from fastapi import FastAPI
from app.core.config import settings
from app.controllers.health_controller import router as health_router

app = FastAPI(title=settings.app_name, version=settings.app_version)

app.include_router(health_router)
```

- [ ] **Step 4: Run all tests**

```bash
uv run pytest -v
```
Expected: all tests PASSED

- [ ] **Step 5: Smoke test server**

```bash
uv run uvicorn app.main:app --reload
```
Open `http://localhost:8000/health` — expect `{"status":"ok","version":"0.1.0"}`.  
Also check `http://localhost:8000/docs` for auto-generated Swagger UI.

Stop server with Ctrl+C.

- [ ] **Step 6: Commit**

```bash
git add app/main.py tests/test_health.py
git commit -m "feat: wire up app factory and add integration test"
```

---

## Done State

- `uv run pytest` → all green
- `uv run uvicorn app.main:app` starts without error
- `GET /health` returns `{"status": "ok", "version": "0.1.0"}`
- MVC layers separated: controller → service → model ← config
