# Flowdesk — Project Documentation

## Overview

Flowdesk is a self-hosted project and task manager running in the browser, built entirely in Python. It is designed as a lightweight alternative to heavyweight tools like Jira, with no cloud account required and no external dependencies beyond a local Python environment.

The project was built as a Python learning exercise for an experienced software designer, deliberately chosen to mirror the event-driven, stateful UI patterns of desktop application development — but using a modern web stack.

---

## What it does

- Create and manage projects
- Create tasks within projects, with status, priority, due date, and owner
- Visualise tasks on a kanban board (To Do / In Progress / Done)
- Update task status live without full page reloads
- Filter tasks by project
- Export project data as CSV or JSON

---

## Tech stack

| Layer | Tool | Role |
|---|---|---|
| Web framework | [FastAPI](https://fastapi.tiangolo.com/) | Route handling, request/response, async support |
| Database | SQLite + [SQLModel](https://sqlmodel.tiangolo.com/) | Data persistence, ORM, Pydantic integration |
| Templating | [Jinja2](https://jinja.palletsprojects.com/) | Server-side HTML rendering |
| Interactivity | [HTMX](https://htmx.org/) | Partial page updates without JavaScript |
| Styling | [Pico.css](https://picocss.com/) | Minimal, semantic CSS — no design work required |
| Server | [Uvicorn](https://www.uvicorn.org/) | ASGI server with hot reload in development |
| Validation | [Pydantic v2](https://docs.pydantic.dev/) | Type-safe request models (via SQLModel) |
| Testing | [pytest](https://pytest.org/) + httpx2 | Route and data logic test suite |
| Linting | [Ruff](https://docs.astral.sh/ruff/) | Linting and formatting |
| Type checking | [Mypy](https://mypy.readthedocs.io/) | Static type analysis |
| Packaging | [Hatchling](https://hatch.pypa.io/) + pyproject.toml | Installable Python package |

---

## Project structure

```
flowdesk/
├── pyproject.toml              # Project metadata, dependencies, tool config
├── README.md                   # Setup and usage instructions
├── docs/
│   └── project.md              # This file
├── static/
│   └── pico.min.css            # UI stylesheet
├── flowdesk/                   # Python package
│   ├── __init__.py
│   ├── main.py                 # FastAPI app, lifespan, top-level routes
│   ├── models.py               # SQLModel data models (Project, Task)
│   ├── database.py             # DB engine, session management
│   ├── routers/
│   │   ├── projects.py         # Project CRUD routes
│   │   └── tasks.py            # Task CRUD and status update routes
│   └── templates/
│       ├── base.html           # Shared layout (nav, head)
│       ├── index.html          # Home page
│       ├── projects.html       # Projects list and creation form
│       ├── tasks.html          # Kanban board
│       └── partials/
│           ├── project_list.html   # HTMX fragment — project list
│           └── task_list.html      # HTMX fragment — task list
└── tests/
    ├── conftest.py             # Shared fixtures (in-memory DB, test client)
    └── test_projects.py        # Project route tests
```

---

## Architecture

Flowdesk follows a classic server-side rendering pattern, augmented with HTMX for interactivity:

1. The browser sends a request (page load or user action)
2. FastAPI routes the request to the appropriate handler
3. The handler reads or writes data via a SQLModel session
4. Jinja2 renders an HTML response — either a full page or a partial fragment
5. HTMX swaps the fragment into the page without a full reload

This mirrors an event-driven desktop UI model: user action → business logic → UI update.

---

## Data models

### Project
| Field | Type | Description |
|---|---|---|
| `id` | int | Primary key |
| `name` | str | Project name |
| `description` | str | Optional description |

### Task
| Field | Type | Description |
|---|---|---|
| `id` | int | Primary key |
| `title` | str | Task title |
| `description` | str | Optional description |
| `status` | Status | `todo`, `in_progress`, `done` |
| `priority` | Priority | `low`, `medium`, `high` |
| `due_date` | date | Optional due date |
| `owner` | str | Optional owner name |
| `project_id` | int | Foreign key to Project |

---

## Development setup

```bash
# Clone the repository
git clone <repo-url>
cd flowdesk

# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install with dev dependencies
pip install -e ".[dev]"

# Download Pico.css
curl -o static/pico.min.css https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css

# Start the development server
flowdesk
```

Open http://127.0.0.1:8000 in your browser.

---

## Running tests

```bash
pytest
```

Tests use an in-memory SQLite database — they never touch the development database.

---

## Code quality

```bash
# Lint and format
ruff check .
ruff format .

# Type checking
mypy flowdesk/
```

---

## Roadmap

- [ ] Task dependencies (blocking / blocked-by relationships)
- [ ] Due date overdue highlighting
- [ ] Per-project task creation form
- [ ] CSV / JSON export
- [ ] Pagination for large task lists
- [ ] Optional: Rust extension via PyO3 for dependency graph resolution
