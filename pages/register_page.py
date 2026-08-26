from pages.base_page import BasePage
from locators.register_locators import RegisterLocators

class RegisterPage(BasePage):
    def click_create_account_link(self):
        self.click(RegisterLocators.CREATE_ACCOUNT_LINK)

    def fill_registration_form(self, user_data: dict):
        self.type_text(RegisterLocators.EMAIL_INPUT, user_data["email"])
        self.type_text(RegisterLocators.USERNAME_INPUT, user_data["username"])
        self.type_text(RegisterLocators.FIRST_NAME_INPUT, user_data["first_name"])
        self.type_text(RegisterLocators.LAST_NAME_INPUT, user_data["last_name"])
        self.type_text(RegisterLocators.PASSWORD_INPUT, user_data["password"])
        self.click(RegisterLocators.SUBMIT_REGISTER_BUTTON)

    def is_auth_form_displayed(self) -> bool:
        return self.is_element_displayed(RegisterLocators.AUTH_FORM_HEADER)