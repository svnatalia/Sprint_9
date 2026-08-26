import allure
from data import TestData
from pages.register_page import RegisterPage
from urls import Urls


@allure.feature("Регистрация")
class TestRegistration:

    @allure.story("Успешное создание аккаунта")
    @allure.title("Проверка создания нового аккаунта и перехода на форму авторизации")
    def test_successful_registration(self, driver):
        register_page = RegisterPage(driver)
        user_data = TestData.generate_user()

        with allure.step("Открыть страницу регистрации"):
            register_page.open(Urls.REGISTER_URL)

        with allure.step("Заполнить форму регистрации и отправить данные"):
            register_page.fill_registration_form(user_data)

        with allure.step("Проверить переход на страницу авторизации и отображение формы"):
            assert register_page.is_auth_form_displayed(), "Форма авторизации не отображается после регистрации"
            assert "signin" in register_page.get_current_url(), "Не произошел редирект на страницу авторизации"