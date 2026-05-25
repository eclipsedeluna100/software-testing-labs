import config
from driver_factory import create_driver


def test_browser_opens_and_closes():
    driver = create_driver()
    try:
        driver.get(config.LOGIN_URL)
        assert "AuthStand" in driver.title or "Вход" in driver.title
        assert driver.current_url.startswith("file:")
    finally:
        driver.quit()
