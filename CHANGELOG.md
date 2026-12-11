# Changelog

Усі суттєві зміни в цьому проєкті документуються у цьому файлі.
Формат базується на [Keep a Changelog](https://keepachangelog.com/uk/1.0.0/).

## [0.2.0] - 2026-12-11
### Added
- Додано ендпоінт `GET /version` з інформацією про версію сервісу.
- Налаштовано CI/CD пайплайни GitHub Actions для збірки пакета, перевірки SHA-256 та автоматичного створення релізів.

## [0.1.0] - 2026-12-11
### Added
- Базова структура REST-сервісу на FastAPI (`main.py`, `pyproject.toml`).
- Ендпоінти `GET /`, `GET /health`, `GET /info`, `GET /items`, `GET /items/{item_id}`.
