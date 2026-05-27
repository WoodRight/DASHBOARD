# SMB Analytics — Локальный запуск

## Быстрый старт
1. Установите Docker Desktop.
2. `docker compose up -d --build`
3. `docker compose exec api alembic upgrade head`
4. `docker compose exec api python -m app.scripts.seed`
5. Откройте http://localhost:3000

## Демо-аккаунт
Зарегистрируйтесь на /register — будет создана организация и админ-аккаунт.

## Сервисы
- Web: http://localhost:3000
- API: http://localhost:8000/docs
- MinIO: http://localhost:9001 (minio / minio12345)
- MailHog: http://localhost:8025 
