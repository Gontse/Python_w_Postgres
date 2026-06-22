# Python with PostgreSQL

An async Python CLI app demonstrating CRUD operations against PostgreSQL using SQLAlchemy (async), asyncpg, and Pydantic.

## Stack

- **Python 3.13**
- **SQLAlchemy** (async ORM) + **asyncpg** driver
- **Pydantic v2** — schema validation and settings management
- **PostgreSQL 16** via Docker

## Project structure

```
.
├── main.py               # Entry point — runs a full CRUD demo
├── docker-compose.yml    # Postgres container
└── app/
    ├── config.py         # Settings loaded from environment / .env
    ├── database.py       # Engine, session factory, init_db
    ├── models.py         # SQLAlchemy ORM model (Task)
    ├── schemas.py        # Pydantic schemas (TaskCreate, UpdateTask, TaskRead)
    └── crud.py           # create / get / list / update / delete helpers
```

## Getting started

### 1. Start Postgres

```bash
docker compose up -d
```

### 2. Activate the virtual environment

```bash
source venv/bin/activate
```

### 3. Run the app

```bash
python main.py
```

`main.py` will create the `tasks` table on first run, then exercise each CRUD operation and print the results.

### 4. Stop Postgres

```bash
docker compose down          # keep data
docker compose down -v       # wipe data volume too
```

## Configuration

Settings are read from environment variables or an optional `.env` file in the project root.

| Variable            | Default       | Description              |
|---------------------|---------------|--------------------------|
| `POSTGRES_USER`     | `todo_user`   | Database user            |
| `POSTGRES_PASSWORD` | `todo_password` | Database password      |
| `POSTGRES_HOST`     | `localhost`   | Database host            |
| `POSTGRES_PORT`     | `5432`        | Database port            |
| `POSTGRES_DB`       | `todo_db`     | Database name            |
| `DB_ECHO`           | `false`       | Log all SQL statements   |

## Task model

| Field         | Type        | Notes                        |
|---------------|-------------|------------------------------|
| `id`          | UUID v7     | Auto-generated primary key   |
| `title`       | str (≤250)  | Required                     |
| `description` | str \| None | Optional, up to 2000 chars   |
| `completed`   | bool        | Defaults to `false`          |
| `created_at`  | datetime    | Set by the database          |
| `updated_at`  | datetime    | Updated automatically        |
