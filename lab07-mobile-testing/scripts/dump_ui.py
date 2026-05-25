import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from appium.webdriver.common.appiumby import AppiumBy

from appium_driver import create_calculator_driver


def main() -> None:
    driver = None
    try:
        driver, package = create_calculator_driver()
        print(f"Пакет: {package}\n")

        for class_name in ("android.widget.Button", "android.widget.ImageButton"):
            items = driver.find_elements(AppiumBy.CLASS_NAME, class_name)
            if not items:
                continue
            print(f"=== {class_name} ({len(items)}) ===")
            for i, el in enumerate(items[:30]):
                text = el.text or ""
                desc = el.get_attribute("contentDescription") or ""
                res_id = el.get_attribute("resourceId") or ""
                print(f"[{i}] text={text!r} desc={desc!r} id={res_id}")
            print()

        print("Сохрани вывод и найди строку с цифрой 5 (text/desc/id).")
    finally:
        if driver:
            driver.quit()


if __name__ == "__main__":
    main()
