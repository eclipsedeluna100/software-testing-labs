import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from appium_driver import discover_calculator_targets, resolve_launcher_activity, _run_adb


def main() -> None:
    print("=== adb devices ===")
    print(_run_adb("devices").strip() or "(пусто)")

    print("\n=== Пакеты с 'calcul' на устройстве ===")
    output = _run_adb("shell", "pm", "list", "packages")
    packages = [
        line.replace("package:", "").strip()
        for line in output.splitlines()
        if "calcul" in line.lower()
    ]

    if not packages:
        print("Не найдено. Установи Calculator из Play Store на эмуляторе.")
        return

    for pkg in packages:
        activity = resolve_launcher_activity(pkg)
        print(f"  {pkg}")
        print(f"    activity: {activity or 'не определён'}")

    print("\n=== Что использует скрипт tap_button.py ===")
    targets = discover_calculator_targets()
    for pkg, act in targets:
        print(f"  {pkg} / {act}")


if __name__ == "__main__":
    main()
