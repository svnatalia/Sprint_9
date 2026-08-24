from selenium.webdriver.common.by import By

class RegisterLocators:
    CREATE_ACCOUNT_LINK = (By.XPATH, "//a[contains(text(), 'Создать аккаунт')]")
    EMAIL_INPUT = (By.NAME, "email")
    USERNAME_INPUT = (By.NAME, "username")
    FIRST_NAME_INPUT = (By.NAME, "first_name")
    LAST_NAME_INPUT = (By.NAME, "last_name")
    PASSWORD_INPUT = (By.NAME, "password")
    SUBMIT_REGISTER_BUTTON = (By.XPATH, "//button[contains(text(), 'Создать аккаунт')]")
    AUTH_FORM_HEADER = (By.XPATH, "//h1[contains(text(), 'Войти на сайт')]")