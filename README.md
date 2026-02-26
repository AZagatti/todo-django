# Todo App — Django Study Project

A simple CRUD todo application built with Django and Tailwind CSS for learning purposes.

## Tech Stack

- **Python 3.11** with **Django 4.2**
- **PostgreSQL 15** (via Docker) or SQLite as fallback
- **Tailwind CSS 3** for styling
- **Make** for dev workflow

## Project Structure

```
config/             → Django project settings, URLs, WSGI/ASGI
  settings/
    base.py         → Shared settings (SQLite default)
    local.py        → Local dev overrides (PostgreSQL)
todos/              → Main app: models, views, forms, templates
static/src/         → Tailwind source CSS
static/css/         → Compiled CSS output
templates/          → Global base templates
```

## Prerequisites

- [uv](https://docs.astral.sh/uv/) (Python package manager)
- Node.js (for Tailwind CSS)
- Docker & Docker Compose (for PostgreSQL)

## Setup

1. **Clone the repository**

```bash
git clone <repo-url>
cd todo-django
```

2. **Create a virtual environment and install Python dependencies**

```bash
uv venv
source .venv/bin/activate
uv pip install -r requirements.txt
```

To recompile pinned dependencies from `config/requirements/base.in`:

```bash
uv pip compile config/requirements/base.in -o requirements.txt
```

3. **Install Node dependencies** (for Tailwind)

```bash
npm install
```

4. **Start PostgreSQL**

```bash
docker compose up -d
```

5. **Run migrations**

```bash
python manage.py migrate
```

6. **Start the dev server**

```bash
make dev
```

This runs both the Django server and the Tailwind watcher in parallel. The app will be available at [http://localhost:8000](http://localhost:8000).

### Running individually

```bash
make server    # Django dev server only
make tailwind  # Tailwind watcher only
```

## Features

- Create, read, update, and delete todos
- Toggle todo completion status
- Form validation with user-friendly messages
- Responsive UI with Tailwind CSS

## Django Settings

The project uses a split settings layout:

| File | Purpose |
|---|---|
| `config/settings/base.py` | Common settings, uses SQLite by default |
| `config/settings/local.py` | Local development, overrides DB to PostgreSQL |

The dev server uses `config.settings.local` by default (set in `manage.py`).
