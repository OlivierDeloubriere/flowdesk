# Flowdesk

A self-hosted project and task manager built with FastAPI, HTMX, SQLModel, and Pydantic.

## Setup

```bash
# Create and activate a virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install the project with dev dependencies
pip install -e ".[dev]"

# Download Pico.css
curl -o static/pico.min.css https://cdn.jsdelivr.net/npm/@picocss/pico@2/css/pico.min.css

# Run the app
flowdesk
```

Then open http://127.0.0.1:8000 in your browser.

## Run tests

```bash
pytest
```

## Lint & type check

```bash
ruff check .
mypy flowdesk/
```
