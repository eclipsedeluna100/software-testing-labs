# Подробная настройка Appium — пошагово (Windows)

Порядок: **Android Studio → эмулятор → переменные среды → Node.js → Appium → Python → запуск скрипта**.

Держи открытыми **два терминала**:
- **Терминал 1** — всегда работает `appium`
- **Терминал 2** — команды `adb`, `python scripts/tap_button.py`

---

## Шаг 0. Что должно получиться в конце

1. На экране — эмулятор Android с открытым **Калькулятором** и цифрой **5**.
2. В терминале — текст «Скрипт завершён успешно».
3. `adb devices` показывает `emulator-5554   device`.
4. Appium слушает порт `4723`.

---

## Шаг 1. Установить Android Studio

1. Открой: https://developer.android.com/studio  
2. Скачай **Android Studio** для Windows.  
3. Запусти установщик → **Next** → оставь галочки **Android Studio** + **Android Virtual Device** → **Install**.  
4. После установки нажми **Finish** → если предложит импорт настроек — **Do not import settings** → **OK**.

**Первый запуск мастера:**
1. **Next** → Standard → **Next**  
2. Примите лицензии (Accept) → **Next** → **Finish**  
3. Дождись загрузки SDK (может занять 10–30 минут).

---

## Шаг 2. Создать виртуальный телефон (эмулятор)

1. На стартовом экране Android Studio нажми **More Actions** (три точки) → **Virtual Device Manager**  
   *(или: верхнее меню **Tools** → **Device Manager**)*  

2. Нажми **+** (**Create Virtual Device**).

3. Категория **Phone** → выбери **Pixel 6** (или Pixel 5) → **Next**.

4. Вкладка **Recommended** → выбери образ системы с **API 34** (или 33), статус **Download** если ещё не скачан → дождись загрузки → **Next**.

5. Имя AVD оставь по умолчанию → **Finish**.

6. В списке устройств нажми **▶ Play** (треугольник) напротив созданного AVD.

7. Дождись полной загрузки Android (рабочий стол, как на телефоне). **Не закрывай** это окно эмулятора.

> Если Play серый — сначала дозагрузи System Image (шаг 4, кнопка Download).

---

## Шаг 3. Проверить, что эмулятор виден в системе

1. Открой **PowerShell** (Win → напиши `PowerShell` → Enter).

2. Введи:

```powershell
adb devices
```

3. **Ожидаемый результат:**

```text
List of devices attached
emulator-5554   device
```

| Что видишь | Что делать |
|------------|------------|
| `device` | Всё ок, иди дальше |
| `offline` | Перезапусти эмулятор (закрой → Play снова) |
| пустой список | Эмулятор не запущен или нет `platform-tools` в PATH (шаг 4) |
| `adb` не найден | Шаг 4 — настрой PATH |

**Где лежит adb:**  
`C:\Users\ТВОЙ_ЛОГИН\AppData\Local\Android\Sdk\platform-tools\adb.exe`

Можно проверить напрямую:

```powershell
& "$env:LOCALAPPDATA\Android\Sdk\platform-tools\adb.exe" devices
```

---

## Шаг 4. Переменные среды ANDROID_HOME и PATH

Нужно, чтобы `adb` работал из любого терминала.

### 4.1. ANDROID_HOME

1. Win → напиши **переменные среды** → **Изменение системных переменных среды**  
2. Кнопка **Переменные среды…**  
3. В блоке **Переменные среды пользователя** → **Создать…**  
   - Имя: `ANDROID_HOME`  
   - Значение: `C:\Users\ТВОЙ_ЛОГИН\AppData\Local\Android\Sdk`  
     *(подставь свой логин; путь можно скопировать из Android Studio → **Settings** → **Languages & Frameworks** → **Android SDK** → поле **Android SDK Location**)*  
4. **OK**

### 4.2. PATH

1. В тех же переменных выбери **Path** (пользователь) → **Изменить** → **Создать** и добавь **две** строки:

```text
%ANDROID_HOME%\platform-tools
%ANDROID_HOME%\emulator
```

2. **OK** → **OK** → **OK**

3. **Закрой все терминалы** и открой PowerShell заново.

4. Снова:

```powershell
adb devices
```

---

## Шаг 5. Установить Node.js (для Appium Server)

1. https://nodejs.org/ → скачай **LTS** (рекомендуется).  
2. Установи: **Next** → галочка **Automatically install necessary tools** (можно снять) → **Next** → **Install**.  
3. Закрой и открой PowerShell.

4. Проверка:

```powershell
node -v
npm -v
```

Должны показать версии (например `v22.x`, `10.x`).

---

## Шаг 6. Установить Appium Server и драйвер Android

В **PowerShell** по очереди:

```powershell
npm install -g appium
```

Подожди окончания (без красных `ERR!`).

```powershell
appium driver install uiautomator2
```

Проверка:

```powershell
appium --version
```

Должна появиться версия Appium 2.x.

| Ошибка | Решение |
|--------|---------|
| `npm` не найден | Переустанови Node.js, перезапусти терминал |
| Права доступа | PowerShell **от администратора** или `npm install -g appium --force` |
| Скрипты заблокированы | `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` |

---

## Шаг 7. Запустить Appium Server (Терминал 1)

1. Открой **новое** окно PowerShell.  
2. Введи:

```powershell
appium
```

3. **Не закрывай** это окно. Должны появиться строки вроде:

```text
Appium REST http interface listener started on http://0.0.0.0:4723
```

Это значит сервер ждёт команды от Python-скрипта.

> Для остановки: **Ctrl + C** в этом окне.

---

## Шаг 8. Python и библиотеки (Терминал 2)

1. Открой **второе** окно PowerShell.  
2. Перейди в папку лабораторной:

```powershell
cd C:\Users\artyo\OneDrive\Desktop\TEST\lab07-mobile-testing
```

*(путь замени на свой, если папка в другом месте)*

3. Виртуальное окружение (один раз):

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

Если ошибка про ExecutionPolicy:

```powershell
Set-ExecutionPolicy -Scope CurrentUser RemoteSigned
```

Потом снова `.\venv\Scripts\Activate.ps1` — в начале строки появится `(venv)`.

4. Установка пакетов:

```powershell
pip install -r requirements.txt
```

---

## Шаг 9. Перед запуском — чеклист

| № | Проверка | Команда / действие |
|---|----------|-------------------|
| 1 | Эмулятор включён | Окно с Android на экране |
| 2 | adb видит устройство | `adb devices` → `device` |
| 3 | Appium запущен | Терминал 1: `appium` работает |
| 4 | venv активен | Терминал 2: `(venv)` в начале строки |

---

## Шаг 10. Запустить скрипт (тап по кнопке 5)

В **Терминале 2** (где venv):

```powershell
python scripts/tap_button.py
```

**Ожидаемый вывод:**

```text
Appium: http://127.0.0.1:4723
Действие: тап по цифре 5
Запущено приложение: com.google.android.calculator
Выполнен тап по кнопке 5
Дисплей: 5
Скрипт завершён успешно.
Сессия Appium закрыта.
```

На **эмуляторе** должен открыться калькулятор с цифрой **5** — это скриншот для отчёта.

**Альтернатива через pytest:**

```powershell
pytest tests/test_calculator_tap.py -v -m integration
```

---

## Шаг 11. Если калькулятор не запускается

### 11.0. Ошибка `provide 'app' option to install 'com.sec.android...'`

Это значит: на **твоём** эмуляторе нет Samsung-калькулятора, а скрипт пытался открыть чужой package.

**Что сделать:**

1. Обнови файлы проекта (в `appium_driver.py` уже есть автопоиск и `noReset`).
2. Проверь, есть ли калькулятор на эмуляторе:

```powershell
python scripts/find_calculator.py
```

3. Если список пустой — на эмуляторе открой **Play Store** → найди **Calculator** (Google) → **Install**.
4. Снова:

```powershell
adb devices
python scripts/tap_button.py
```

### 11.1. Узнать package своего калькулятора

1. На эмуляторе **вручную** открой приложение **Калькулятор**.  
2. В PowerShell:

```powershell
adb shell dumpsys window | findstr mCurrentFocus
```

Пример строки:

```text
mCurrentFocus=Window{... com.google.android.calculator/com.android.calculator2.Calculator}
```

- До `/` — **app_package**  
- После `/` — **app_activity**

3. Или автоматически: `python scripts/find_calculator.py`

### 11.2. Connection refused 4723

- Appium не запущен → в Терминале 1 выполни `appium`.

### 11.3. Could not find a connected Android device

- Запусти эмулятор → `adb devices` → должно быть `device`.

### 11.4. Кнопка «5» не найдена (калькулятор уже открылся)

Приложение запустилось, но локатор кнопки другой. Сделай:

1. Обнови `appium_driver.py` (в проекте уже расширенный поиск).
2. На эмуляторе **вручную** открой калькулятор на главном экране (не в меню).
3. Запусти:

```powershell
python scripts/dump_ui.py
```

В выводе найди строку с цифрой `5` — поля `text`, `desc`, `id`.

4. Снова:

```powershell
python scripts/tap_button.py
```

Если снова ошибка — пришли 5–10 строк из `dump_ui.py` где есть `5`.

---

## Шаг 12. Appium Inspector (по желанию, для отчёта)

Помогает «увидеть» элементы, как в DevTools для веба.

1. Скачай: https://github.com/appium/appium-inspector/releases  
2. Установи **Appium Inspector**.  
3. Remote Host: `127.0.0.1`, Port: `4723`.  
4. Capability Builder (пример):

| Key | Value |
|-----|-------|
| platformName | Android |
| appium:automationName | UiAutomator2 |
| appium:deviceName | Android Emulator |
| appium:appPackage | com.google.android.calculator |
| appium:appActivity | com.android.calculator2.Calculator |

5. **Start Session** — откроется дерево UI, можно найти кнопку `5`.

---

## Схема: что куда нажимать (кратко)

```text
[Android Studio] → Device Manager → ▶ Play  →  эмулятор ON
        ↓
[PowerShell] adb devices  →  emulator-5554 device
        ↓
[PowerShell #1] appium  →  Server on :4723  (не закрывать)
        ↓
[PowerShell #2] cd lab07 → venv → pip install → python scripts/tap_button.py
        ↓
[Эмулятор] Калькулятор, на дисплее 5
```

---

## Для отчёта — какие скриншоты сделать при настройке

| Скрин | Что снять |
|-------|-----------|
| 1 | Android Studio → Device Manager → список AVD |
| 2 | Рабочий стол эмулятора |
| 3 | `adb devices` с `device` |
| 4 | Терминал с `appium` (порт 4723) |
| 5 | Вывод `python scripts/tap_button.py` |
| 6 | Калькулятор с цифрой 5 на эмуляторе |

---

## iOS

Только на Mac: Xcode + Simulator + `appium driver install xcuitest`. Для ЛР-7 на Windows достаточно Android.
