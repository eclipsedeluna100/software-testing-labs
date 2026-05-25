# Лабораторная работа № 6 — Unit Tests

## Запуск

```powershell
cd lab06-unit-tests
pip install -r requirements.txt
pytest tests/test_calculator.py -v
```

Ожидается: **27 passed**.

## unittest (опционально)

```powershell
python -m unittest tests.test_calculator_unittest -v
```

## Объект тестирования

`calculator.py` — класс `Calculator`:
- `add(a, b)`
- `divide(a, b)` → `ZeroDivisionError` при b=0
- `is_prime_number(n)`

## Отчёт

`ОТЧЕТ.md`
