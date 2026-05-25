# Лабораторная работа № 8 — Нагрузочное тестирование (k6)

## Быстрый старт

1. Установите k6: `winget install GrafanaLabs.k6 -e`
2. **Обновите PATH в текущем терминале** (если `k6` не находится):

```powershell
.\refresh-path.ps1
# или закройте терминал и откройте новый
```

Прямой запуск: `& "C:\Program Files\k6\k6.exe" version`

3. Перейдите в папку лабораторной:

```powershell
cd lab08-load-testing
```

4. Запустите оба сценария (по умолчанию — **локальная страница**, без таймаутов сети):

```powershell
.\run-tests.ps1
```

Прогон по **внешнему API** (как в отчёте; возможны таймауты):

```powershell
.\run-tests.ps1 -Api
# или
.\run-tests-api.ps1
```

> Если PowerShell ругается на `Request Failed` — это предупреждения k6 в stderr; обновлённый `run-tests.ps1` не обрывается на них.

Или по отдельности:

```powershell
k6 run --vus 10 --duration 30s scripts/load_static.js
k6 run --vus 50 --duration 10s scripts/load_get.js
```

5. Откройте **`ОТЧЕТ.md`**, вставьте скриншоты в места 📸, подставьте ФИО и группу.

## Файлы

| Файл | Назначение |
|------|------------|
| `ОТЧЕТ.md` | **Главный отчёт для сдачи** |
| `scripts/load_get.js` | Основной скрипт k6 (GET API) |
| `scripts/load_static.js` | Скрипт для локальной статической страницы |
| `config.js` | URL и endpoint |
| `docs/k6-setup.md` | Установка k6 |
| `docs/test-goals.md` | Цели теста (ручная часть) |
| `run-tests.ps1` | Запуск сценариев 1 и 2 |
| `results/` | JSON-сводки и логи прогонов |

## Объект тестирования

**API:** https://jsonplaceholder.typicode.com/posts/1  
(тот же сервис, что в ЛР-5)
