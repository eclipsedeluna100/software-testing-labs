# Установка и настройка k6 (Windows)

## 1. Установка

**Вариант A — winget (рекомендуется):**

```powershell
winget install GrafanaLabs.k6 -e --accept-package-agreements --accept-source-agreements
```

**Вариант B — MSI:** https://github.com/grafana/k6/releases

Проверка:

```powershell
k6 version
```

Ожидается, например: `k6.exe v2.0.0`.

## 2. Структура скрипта

- Скрипты на **JavaScript** (движок goja).
- Функция `export default function()` — логика одной итерации виртуального пользователя (VU).
- `export const options` — число VU, длительность, пороги (thresholds).

## 3. Запуск сценариев ЛР-8

Из корня `lab08-load-testing`:

```powershell
# Сценарий 1: 10 VU, 30 секунд (API)
k6 run --vus 10 --duration 30s scripts/load_get.js

# Сценарий 2: 50 VU, 10 секунд (API)
k6 run --vus 50 --duration 10s scripts/load_get.js

# Оба сценария подряд
.\run-tests.ps1
```

**Объект по умолчанию:** `GET https://jsonplaceholder.typicode.com/posts/1`

Переопределение URL:

```powershell
$env:BASE_URL = "https://jsonplaceholder.typicode.com"
$env:ENDPOINT = "/users/1"
k6 run --vus 10 --duration 30s scripts/load_get.js
```

## 4. Локальная статическая страница (опционально)

Терминал 1:

```powershell
.\scripts\start-static-server.ps1
```

Терминал 2:

```powershell
k6 run --vus 10 --duration 30s scripts/load_static.js
```

## 5. Интерпретация вывода

| Метрика k6 | Значение |
|------------|----------|
| `http_reqs` | Количество HTTP-запросов |
| `http_req_duration` | Время ответа (avg, med, p95) |
| `http_req_failed` | Доля неуспешных запросов (таймауты, 5xx) |
| `checks` | Результаты `check()` в скрипте |
| `iterations` | Число итераций VU |
| `vus` | Активные виртуальные пользователи |

JSON-сводка сохраняется в `results/summary_<vus>vu_<duration>.json` (функция `handleSummary`).
