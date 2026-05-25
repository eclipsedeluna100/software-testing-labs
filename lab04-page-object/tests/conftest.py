import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import pytest

from driver_factory import create_driver
from pages.contact_page import ContactPage


@pytest.fixture
def driver():
    drv = create_driver()
    yield drv
    drv.quit()


@pytest.fixture
def contact_page(driver):
    page = ContactPage(driver)
    page.open_contact_page()
    return page
