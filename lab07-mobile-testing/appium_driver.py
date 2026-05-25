import subprocess
import time

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import config


def _run_adb(*args: str) -> str:
    result = subprocess.run(
        ["adb", *args],
        capture_output=True,
        text=True,
        timeout=15,
        check=False,
    )
    return (result.stdout or "") + (result.stderr or "")


def resolve_launcher_activity(package: str) -> str | None:
    output = _run_adb("shell", "cmd", "package", "resolve-activity", "--brief", package)
    lines = [line.strip() for line in output.splitlines() if line.strip()]
    if not lines:
        return None
    last = lines[-1]
    if "/" in last:
        return last.split("/", 1)[1]
    return None


def discover_calculator_targets() -> list[tuple[str, str]]:
    output = _run_adb("shell", "pm", "list", "packages")
    found: list[tuple[str, str]] = []

    for line in output.splitlines():
        if not line.startswith("package:"):
            continue
        package = line.replace("package:", "").strip()
        if "calcul" not in package.lower():
            continue
        activity = resolve_launcher_activity(package)
        if not activity:
            activity = config.KNOWN_ACTIVITIES.get(package)
        if activity:
            found.append((package, activity))

    if found:
        return found

    return list(config.CALCULATOR_PACKAGES)


def build_android_options(app_package: str, app_activity: str) -> UiAutomator2Options:
    options = UiAutomator2Options()
    options.platform_name = config.PLATFORM_NAME
    options.automation_name = config.AUTOMATION_NAME
    options.device_name = config.DEVICE_NAME
    options.app_package = app_package
    options.app_activity = app_activity
    options.set_capability("appium:newCommandTimeout", config.COMMAND_TIMEOUT_SEC)
    options.set_capability("appium:autoGrantPermissions", True)
    options.set_capability("appium:noReset", True)
    options.set_capability("appium:fullReset", False)
    options.set_capability("appium:dontStopAppOnReset", True)
    return options


def create_calculator_driver():
    targets = discover_calculator_targets()
    errors: list[str] = []

    for package, activity in targets:
        try:
            options = build_android_options(package, activity)
            driver = webdriver.Remote(config.APPIUM_SERVER_URL, options=options)
            driver.implicitly_wait(2)
            time.sleep(2)
            return driver, package
        except Exception as exc:
            errors.append(f"{package}/{activity}: {exc}")

    hint = (
        "На эмуляторе не найден калькулятор. Открой Play Store → установи «Calculator» "
        "или выполни: python scripts/find_calculator.py"
    )
    details = "\n".join(errors) if errors else "нет попыток"
    raise RuntimeError(f"Не удалось запустить калькулятор.\n{hint}\n\n{details}")


def _digit_locators(digit: str) -> list[tuple[str, str]]:
    pkg = "com.google.android.calculator"
    return [
        (AppiumBy.ID, f"{pkg}:id/digit_{digit}"),
        (AppiumBy.ID, f"{pkg}:id/op_digit_{digit}"),
        (AppiumBy.ACCESSIBILITY_ID, digit),
        (AppiumBy.XPATH, f"//android.widget.Button[@text='{digit}']"),
        (AppiumBy.XPATH, f"//android.widget.ImageButton[@content-desc='{digit}']"),
        (AppiumBy.XPATH, f"//*[@content-desc='{digit}']"),
        (AppiumBy.XPATH, f"//*[contains(@resource-id,'digit_{digit}')]"),
        (
            AppiumBy.ANDROID_UIAUTOMATOR,
            f'new UiSelector().resourceId("{pkg}:id/digit_{digit}")',
        ),
        (
            AppiumBy.ANDROID_UIAUTOMATOR,
            f'new UiSelector().description("{digit}")',
        ),
        (
            AppiumBy.ANDROID_UIAUTOMATOR,
            f'new UiSelector().text("{digit}")',
        ),
    ]


def _tap_from_buttons(driver, digit: str) -> bool:
    for class_name in (
        "android.widget.Button",
        "android.widget.ImageButton",
        "android.view.View",
    ):
        try:
            buttons = driver.find_elements(AppiumBy.CLASS_NAME, class_name)
        except Exception:
            continue
        for btn in buttons:
            try:
                text = (btn.text or "").strip()
                desc = (btn.get_attribute("contentDescription") or "").strip()
                res_id = btn.get_attribute("resourceId") or ""
                if (
                    text == digit
                    or desc == digit
                    or f"digit_{digit}" in res_id
                    or desc.endswith(f" {digit}")
                ):
                    btn.click()
                    return True
            except Exception:
                continue
    return False


def tap_calculator_digit(driver, digit: str) -> None:
    time.sleep(1)
    short_wait = WebDriverWait(driver, 3)

    for by, value in _digit_locators(digit):
        try:
            element = short_wait.until(EC.element_to_be_clickable((by, value)))
            element.click()
            return
        except Exception:
            try:
                elements = driver.find_elements(by, value)
                if elements:
                    elements[0].click()
                    return
            except Exception:
                continue

    if _tap_from_buttons(driver, digit):
        return

    raise RuntimeError(
        f'Кнопка "{digit}" не найдена. Запусти: python scripts/dump_ui.py — посмотри content-desc и resource-id.'
    )


def get_display_text(driver) -> str:
    for resource_id in config.DISPLAY_RESOURCE_IDS:
        try:
            element = driver.find_element(AppiumBy.ID, resource_id)
            text = element.text or ""
            if text:
                return text.replace("\u2212", "-").strip()
        except Exception:
            continue
    try:
        elements = driver.find_elements(
            AppiumBy.ANDROID_UIAUTOMATOR,
            'new UiSelector().resourceIdMatches(".*:id/formula|.*:id/result.*")',
        )
        for element in elements:
            text = (element.text or "").strip()
            if text:
                return text.replace("\u2212", "-")
    except Exception:
        pass
    return ""
