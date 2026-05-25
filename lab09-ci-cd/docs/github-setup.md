# Публикация репозитория и запуск GitHub Actions

## 1. Создать публичный репозиторий на GitHub

1. https://github.com/new
2. Имя, например: `software-testing-labs`
3. **Public**
4. Без README (код уже локально)

## 2. Инициализировать git в папке TEST

```powershell
cd C:\Users\artyo\OneDrive\Desktop\TEST
git init
git add .
git commit -m "Add labs 1-9 with CI workflow"
git branch -M main
git remote add origin https://github.com/<USERNAME>/<REPO>.git
git push -u origin main
```

Или скрипт:

```powershell
cd lab09-ci-cd\scripts
.\init-and-push.ps1 -GitHubUser <USERNAME> -RepoName <REPO>
```

## 3. Проверить workflow

1. GitHub → репозиторий → вкладка **Actions**
2. Workflow **Run tests** должен запуститься после push
3. Статус **зелёная галочка** = все шаги pytest прошли

## 4. Структура CI

| Шаг | Лабораторная | Тесты |
|-----|--------------|-------|
| Unit | ЛР-6 | `lab06-unit-tests/tests` |
| API | ЛР-5 | `lab05-rest-api/tests` |
| UI | ЛР-3 | `lab03-selenium-autotests/tests` |
| UI POM | ЛР-4 | `lab04-page-object/tests` |

Файл workflow: `.github/workflows/run-tests.yml` (в **корне** репозитория).
