from selenium.webdriver.common.by import By

import config
from pages.base_page import BasePage


class ContactPage(BasePage):
    NAME_INPUT = (By.ID, "name")
    EMAIL_INPUT = (By.ID, "email")
    PHONE_INPUT = (By.ID, "phone")
    MESSAGE_INPUT = (By.ID, "message")
    AGREE_CHECKBOX = (By.ID, "agree")
    SUBMIT_BUTTON = (By.ID, "btn-submit")
    SUCCESS_MESSAGE = (By.ID, "success-message")
    CONTACT_FORM = (By.ID, "contact-form")

    ERROR_NAME = (By.ID, "error-name")
    ERROR_EMAIL = (By.ID, "error-email")
    ERROR_MESSAGE = (By.ID, "error-message")
    ERROR_AGREE = (By.ID, "error-agree")

    def open_contact_page(self) -> "ContactPage":
        self.open(config.CONTACT_URL)
        return self

    def fill_name(self, value: str) -> "ContactPage":
        field = self.find(self.NAME_INPUT)
        field.clear()
        field.send_keys(value)
        return self

    def fill_email(self, value: str) -> "ContactPage":
        field = self.find(self.EMAIL_INPUT)
        field.clear()
        field.send_keys(value)
        return self

    def fill_phone(self, value: str) -> "ContactPage":
        field = self.find(self.PHONE_INPUT)
        field.clear()
        field.send_keys(value)
        return self

    def fill_message(self, value: str) -> "ContactPage":
        field = self.find(self.MESSAGE_INPUT)
        field.clear()
        field.send_keys(value)
        return self

    def set_agree(self, checked: bool = True) -> "ContactPage":
        checkbox = self.find(self.AGREE_CHECKBOX)
        if checkbox.is_selected() != checked:
            checkbox.click()
        return self

    def submit(self) -> "ContactPage":
        self.click(self.SUBMIT_BUTTON)
        return self

    def fill_valid_form(
        self,
        name: str | None = None,
        email: str | None = None,
        phone: str | None = None,
        message: str | None = None,
        agree: bool = True,
    ) -> "ContactPage":
        self.fill_name(name or config.VALID_NAME)
        self.fill_email(email or config.VALID_EMAIL)
        if phone is not None:
            self.fill_phone(phone)
        elif config.VALID_PHONE:
            self.fill_phone(config.VALID_PHONE)
        self.fill_message(message or config.VALID_MESSAGE)
        self.set_agree(agree)
        return self

    def is_success_message_displayed(self) -> bool:
        elements = self.driver.find_elements(*self.SUCCESS_MESSAGE)
        if not elements:
            return False
        el = elements[0]
        return el.is_displayed() and el.get_attribute("hidden") is None

    def get_success_heading(self) -> str:
        return self.get_text((By.CSS_SELECTOR, "#success-message h2"))

    def get_field_error(self, field: str) -> str:
        locators = {
            "name": self.ERROR_NAME,
            "email": self.ERROR_EMAIL,
            "message": self.ERROR_MESSAGE,
            "agree": self.ERROR_AGREE,
        }
        locator = locators.get(field)
        if not locator:
            raise ValueError(f"Unknown field: {field}")
        return self.get_text(locator)

    def is_form_hidden(self) -> bool:
        form = self.find(self.CONTACT_FORM)
        return form.get_attribute("hidden") is not None
