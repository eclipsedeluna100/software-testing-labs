# Лабораторная работа № 7 — Мобильное тестирование

## Ручная часть

Чек-лист для приложения **«Заметки»** (Keep / встроенные Notes):  
`docs/checklist.md` и раздел 3 в `ОТЧЕТ.md`.

## Автоматическая часть (Appium)

**Требуется:** Android Emulator, Appium Server, `adb`.

```powershell
appium
```

В другом терминале:

```powershell
cd lab07-mobile-testing
pip install -r requirements.txt
adb devices
python scripts/tap_button.py
```

Скрипт открывает **Калькулятор** на эмуляторе и нажимает **5**.

Настройка: `docs/appium-setup.md`

## Отчёт

`ОТЧЕТ.md`
