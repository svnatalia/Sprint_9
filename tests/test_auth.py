import allure
from data import TestData
from pages.auth_page import AuthPage
from urls import Urls


@allure.feature("Авторизация")
class TestAuth:

    @allure.story("Успешный вход в систему")
    @allure.title("Проверка входа зарегистрированным пользователем и наличия кнопки 'Выход'")
    def test_successful_login(self, driver, registered_user):
        auth_page = AuthPage(driver)

        with allure.step("Открыть страницу авторизации"):
            auth_page.open(Urls.LOGIN_URL)

        with allure.step("Заполнить форму входа и нажать 'Войти'"):
            auth_page.login(registered_user["username"], registered_user["password"])

        with allure.step("Проверить переход на главную страницу и наличие кнопки 'Выход'"):
            assert auth_page.is_logout_button_displayed(), "Кнопка 'Выход' не отображается после авторизации"
            assert auth_page.wait_for_url_contains("/recipes"), "Пользователь не на главной странице"