from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
STAND_DIR = PROJECT_ROOT / "stand"
LOGIN_PAGE = STAND_DIR / "login.html"
DASHBOARD_PAGE = STAND_DIR / "dashboard.html"

LOGIN_URL = LOGIN_PAGE.as_uri()

VALID_USERNAME = "admin"
VALID_PASSWORD = "secret123"

EXPLICIT_WAIT = 10
BROWSER = "chrome"
