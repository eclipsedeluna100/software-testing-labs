# Лабораторная работа № 4 — Page Object

## Запуск

```powershell
cd lab04-page-object
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
pytest tests/ -v
```

## Структура POM

| Класс | Файл |
|-------|------|
| `BasePage` | `pages/base_page.py` |
| `ContactPage` | `pages/contact_page.py` |

## Тесты

| Тест | Тип |
|------|-----|
| `test_submit_valid_form_shows_success_message` | Позитивный |
| `test_empty_name_shows_required_error` | Негативный |
| `test_empty_message_shows_error` | Негативный |

## Отчёт

См. `ОТЧЕТ.md` — матрица решений, листинги, скриншоты.
