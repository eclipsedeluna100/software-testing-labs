APPIUM_SERVER_URL = "http://127.0.0.1:4723"

PLATFORM_NAME = "Android"
AUTOMATION_NAME = "UiAutomator2"
DEVICE_NAME = "Android Emulator"

CALCULATOR_PACKAGES = [
    ("com.google.android.calculator", "com.android.calculator2.Calculator"),
    ("com.android.calculator2", "com.android.calculator2.Calculator"),
]

KNOWN_ACTIVITIES = {
    "com.google.android.calculator": "com.android.calculator2.Calculator",
    "com.android.calculator2": "com.android.calculator2.Calculator",
    "com.sec.android.app.popupcalculator": "com.sec.android.app.popupcalculator.Calculator",
}

TAP_DIGIT = "5"
DISPLAY_RESOURCE_IDS = [
    "com.google.android.calculator:id/formula",
    "com.android.calculator2:id/formula",
    "com.sec.android.app.popupcalculator:id/formula",
    "com.google.android.calculator:id/result_preview",
]

IMPLICIT_WAIT_SEC = 10
COMMAND_TIMEOUT_SEC = 120
