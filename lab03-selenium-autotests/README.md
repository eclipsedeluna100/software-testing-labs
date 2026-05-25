# Лабораторная работа № 3 — Selenium + pytest

## Быстрый старт

```powershell
cd lab03-selenium-autotests
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt

# Задание 2 — скрипт браузера
python scripts/open_browser.py

# Задание 3 — автотесты
pytest tests/ -v
```

## Учётные данные стенда

| Логин | Пароль |
|-------|--------|
| admin | secret123 |

## Файлы

| Файл | Назначение |
|------|------------|
| `ОТЧЕТ.md` | Отчёт для сдачи |
| `stand/` | HTML-стенд логина |
| `tests/test_login.py` | Автотест Logout |
| `scripts/open_browser.py` | Открыть/закрыть браузер |

## Firefox (опционально)

В `config.py` установите `BROWSER = "firefox"`.
