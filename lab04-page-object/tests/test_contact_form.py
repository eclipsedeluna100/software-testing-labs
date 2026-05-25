import config


class TestContactFormPositive:
    def test_submit_valid_form_shows_success_message(self, contact_page):
        contact_page.fill_valid_form().submit()

        assert contact_page.is_success_message_displayed()
        assert contact_page.get_success_heading() == config.SUCCESS_HEADING
        assert contact_page.is_form_hidden()


class TestContactFormNegative:
    def test_empty_name_shows_required_error(self, contact_page):
        contact_page.fill_email(config.VALID_EMAIL)
        contact_page.fill_message(config.VALID_MESSAGE)
        contact_page.set_agree(True)
        contact_page.submit()

        error_text = contact_page.get_field_error("name")
        assert error_text == config.ERROR_NAME_REQUIRED
        assert not contact_page.is_success_message_displayed()

    def test_empty_message_shows_error(self, contact_page):
        contact_page.fill_name(config.VALID_NAME)
        contact_page.fill_email(config.VALID_EMAIL)
        contact_page.set_agree(True)
        contact_page.submit()

        error_text = contact_page.get_field_error("message")
        assert "обязательно" in error_text.lower()
        assert not contact_page.is_success_message_displayed()
