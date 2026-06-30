# TaskManagerNomad

Базовая архитектура DRF-проекта (стартовая аппка `users` с кастомной моделью
пользователя).

## Структура

```
src/                 — код (config + apps/users)
Dockerfile           — образ backend (pip + requirements.txt)
docker-compose.yml   — локальный запуск (backend + postgres)
requirements.txt     — зависимости
```

## Локальный запуск

```bash
cp .env.example .env
docker compose up --build
```

Backend поднимается на http://localhost:8002

## API

- `POST /api/register/` — регистрация
- `GET  /api/users/` · `GET /api/users/me/`
- Документация: `/api/docs/` · схема: `/api/schema/`
