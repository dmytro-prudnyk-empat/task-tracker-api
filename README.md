# FastAPI Tasks API
Simple CRUD API for tasks (FastAPI + PostgreSQL + Alembic) running in Docker.

## Run
docker compose up --build

## Swagger
API docs are available at `/docs` (for example: `http://localhost:8000/docs`).

## Migrations
Create migration: `docker compose exec api alembic revision --autogenerate -m "message"`
Apply migrations: `docker compose exec api alembic upgrade head`
