import os

from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager

import config


def _chrome_options() -> webdriver.ChromeOptions:
    options = webdriver.ChromeOptions()
    if os.environ.get("CI") or os.environ.get("GITHUB_ACTIONS"):
        options.add_argument("--headless=new")
        options.add_argument("--no-sandbox")
        options.add_argument("--disable-dev-shm-usage")
        options.add_argument("--window-size=1920,1080")
    else:
        options.add_argument("--start-maximized")
    return options


def create_driver(browser: str | None = None) -> webdriver.Remote:
    browser = (browser or config.BROWSER).lower()

    if browser == "firefox":
        service = FirefoxService(GeckoDriverManager().install())
        return webdriver.Firefox(service=service)

    service = ChromeService(ChromeDriverManager().install())
    return webdriver.Chrome(service=service, options=_chrome_options())
