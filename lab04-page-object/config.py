from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent
STAND_DIR = PROJECT_ROOT / "stand"
CONTACT_PAGE = STAND_DIR / "contact.html"
CONTACT_URL = CONTACT_PAGE.as_uri()

EXPLICIT_WAIT = 10
BROWSER = "chrome"

VALID_NAME = "Иван Петров"
VALID_EMAIL = "ivan.petrov@example.com"
VALID_PHONE = "+7 (999) 123-45-67"
VALID_MESSAGE = "Здравствуйте! Хочу уточнить условия доставки заказа."

SUCCESS_HEADING = "Спасибо!"
ERROR_NAME_REQUIRED = "Поле «Имя» обязательно для заполнения"
