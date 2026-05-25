import pytest

from appium_driver import (
    create_calculator_driver,
    get_display_text,
    tap_calculator_digit,
)

import config


@pytest.fixture
def calculator_driver():
    driver, _package = create_calculator_driver()
    yield driver
    driver.quit()


@pytest.mark.integration
def test_launch_calculator_and_tap_digit(calculator_driver):
    tap_calculator_digit(calculator_driver, config.TAP_DIGIT)
    display = get_display_text(calculator_driver)
    if display:
        assert config.TAP_DIGIT in display.replace(" ", "")
