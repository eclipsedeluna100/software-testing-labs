# Лабораторная работа № 9 — CI/CD (GitHub Actions)

## Суть

При каждом **push** в репозиторий GitHub Actions автоматически:

1. Поднимает **Ubuntu** runner
2. Устанавливает **Python 3.12** и зависимости
3. Запускает **pytest** из лабораторных 3, 4, 5, 6

## Файлы

| Путь | Назначение |
|------|------------|
| **`../.github/workflows/run-tests.yml`** | Рабочий workflow (корень репозитория) |
| `workflow/run-tests.yml` | Копия для отчёта |
| `ОТЧЕТ.md` | Отчёт для сдачи |
| `docs/github-setup.md` | Публикация на GitHub |
| `scripts/init-and-push.ps1` | Помощник push |

## Локальная проверка (как в CI)

```powershell
cd C:\Users\artyo\OneDrive\Desktop\TEST
$env:CI = 'true'
pip install -r lab06-unit-tests/requirements.txt -r lab05-rest-api/requirements.txt
pytest lab06-unit-tests/tests lab05-rest-api/tests -v
```

## GitHub

См. `docs/github-setup.md` — создать **public** repo и выполнить `git push`.
