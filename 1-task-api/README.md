# Task Manager API

A REST API for managing tasks, built with **FastAPI**, **SQLAlchemy** and **PostgreSQL**.

## Features
- Full CRUD: create, read, update, delete tasks
- Filtering by status and priority, title search, pagination
- Input validation with Pydantic (clear 422 errors)
- Auto-generated interactive docs at `/docs` (Swagger UI)
- Test suite with pytest

## Run
```bash
pip install -r requirements.txt
export DATABASE_URL=postgresql+psycopg2://user:pass@localhost/tasks   # optional, SQLite by default
uvicorn app.main:app --reload
```
Open http://localhost:8000/docs

## Endpoints
| Method | Path | Description |
|---|---|---|
| POST | /tasks | Create a task |
| GET | /tasks?done=&priority=&search=&skip=&limit= | List tasks |
| GET | /tasks/{id} | Get one task |
| PATCH | /tasks/{id} | Update fields |
| DELETE | /tasks/{id} | Delete a task |

## Tests
```bash
pytest -q
```
