# Лабораторная работа № 5 — REST API (Postman + Python)

## API

**JSONPlaceholder:** https://jsonplaceholder.typicode.com  
(в методичке указан reqres.in — он теперь требует API key; для ЛР используем JSONPlaceholder)

## Postman

1. Import → `postman/JSONPlaceholder_API_Lab5.postman_collection.json`
2. Run collection → ожидается **11/11** tests passed

## Python

```powershell
cd lab05-rest-api
pip install -r requirements.txt
pytest tests/ -v
```

Ожидается **7 passed**.

## Файлы

| Файл | Назначение |
|------|------------|
| `ОТЧЕТ.md` | Отчёт для сдачи |
| `api_client.py` | HTTP-клиент |
| `tests/test_users_api.py` | Автотесты |
