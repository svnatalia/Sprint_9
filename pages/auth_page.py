from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.auth_locators import AuthLocators


class AuthPage(BasePage):
    def login(self, username: str, password: str):
        self.type_text(AuthLocators.EMAIL_INPUT, username)
        self.type_text(AuthLocators.PASSWORD_INPUT, password)
        self.click(AuthLocators.LOGIN_BUTTON)

    def is_logout_button_displayed(self) -> bool:
        try:
            WebDriverWait(self.driver, 10).until(
                EC.visibility_of_element_located(AuthLocators.LOGOUT_BUTTON)
            )
            return True
        except Exception:
            return False

    def go_to_create_recipe(self):
        self.click(AuthLocators.HEADER_CREATE_RECIPE_TAB)