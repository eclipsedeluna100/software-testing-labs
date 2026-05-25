import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import config
from driver_factory import create_driver


def main() -> None:
    print(f"Браузер: {config.BROWSER}")
    print(f"URL: {config.LOGIN_URL}")

    driver = create_driver()
    try:
        driver.get(config.LOGIN_URL)
        print("Страница открыта. Ожидание 3 сек...")
        time.sleep(3)
        print(f"Заголовок: {driver.title}")
    finally:
        driver.quit()
        print("Браузер закрыт.")


if __name__ == "__main__":
    main()
