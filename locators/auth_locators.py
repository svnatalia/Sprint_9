from selenium.webdriver.common.by import By

class AuthLocators:
    EMAIL_INPUT = (By.NAME, "email")
    PASSWORD_INPUT = (By.NAME, "password")
    LOGIN_BUTTON = (By.XPATH, "//button[contains(text(), 'Войти')]")
    LOGOUT_BUTTON = (By.XPATH, "//a[contains(text(), 'Выход')]")
    HEADER_CREATE_RECIPE_TAB = (By.XPATH, "//a[contains(text(), 'Создать рецепт')]")