from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

import config


def test_successful_login_shows_logout(driver):
    wait = WebDriverWait(driver, config.EXPLICIT_WAIT)

    driver.get(config.LOGIN_URL)

    username = wait.until(EC.presence_of_element_located((By.ID, "username")))
    password = driver.find_element(By.ID, "password")
    login_btn = driver.find_element(By.ID, "btn-login")

    username.clear()
    username.send_keys(config.VALID_USERNAME)
    password.clear()
    password.send_keys(config.VALID_PASSWORD)
    login_btn.click()

    logout_btn = wait.until(
        EC.visibility_of_element_located((By.ID, "logout-btn"))
    )

    assert logout_btn.is_displayed()
    assert logout_btn.text.strip() == "Logout"
    assert "dashboard" in driver.current_url.lower() or "dashboard.html" in driver.current_url
