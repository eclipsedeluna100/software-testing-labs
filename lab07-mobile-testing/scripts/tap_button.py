import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import config
from appium_driver import (
    create_calculator_driver,
    get_display_text,
    tap_calculator_digit,
)


def main() -> None:
    print(f"Appium: {config.APPIUM_SERVER_URL}")
    print(f"Действие: тап по цифре {config.TAP_DIGIT}")

    driver = None
    package = ""
    try:
        driver, package = create_calculator_driver()
        print(f"Запущено приложение: {package}")

        tap_calculator_digit(driver, config.TAP_DIGIT)
        print(f"Выполнен тап по кнопке {config.TAP_DIGIT}")

        display = get_display_text(driver)
        if display:
            print(f"Дисплей: {display}")
        else:
            print("Дисплей: (текст не прочитан — проверьте визуально на эмуляторе)")

        print("Скрипт завершён успешно.")
    finally:
        if driver:
            driver.quit()
            print("Сессия Appium закрыта.")


if __name__ == "__main__":
    main()
