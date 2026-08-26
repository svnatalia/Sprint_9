import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

from data import TestData
from pages.register_page import RegisterPage
from pages.auth_page import AuthPage
from urls import Urls

def pytest_addoption(parser):
    parser.addoption(
        "--selenoid-uri",
        action="store",
        default=None,
        help="URL Selenoid для удалённого запуска тестов (например, http://selenoid:4444/wd/hub)"
    )

@pytest.fixture
def driver(request):
    selenoid_uri = request.config.getoption("--selenoid-uri")
    options = Options()
    options.add_argument("--window-size=1920,1080")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")

    if selenoid_uri:
        capabilities = {
            "browserName": "chrome",
            "browserVersion": "128.0",
            "selenoid:options": {
                "enableVNC": True,
                "enableVideo": False
            }
        }
        options.set_capability("selenoid:options", capabilities["selenoid:options"])
        driver_instance = webdriver.Remote(
            command_executor=selenoid_uri,
            options=options
        )
    else:
        driver_instance = webdriver.Chrome(options=options)

    yield driver_instance
    driver_instance.quit()


@pytest.fixture
def registered_user(driver):
    register_page = RegisterPage(driver)
    user_data = TestData.generate_user()
    register_page.open(Urls.REGISTER_URL)
    
    # Заполняем и отправляем форму
    register_page.fill_registration_form(user_data)
    
    # Дожидаемся, пока сайт завершит обработку регистрации (например, редирект на страницу входа)
    register_page.wait_for_url_contains(Urls.LOGIN_URL) 
    
    return user_data


@pytest.fixture
def authenticated_user(driver, registered_user):
    # Фикстура логинит зарегистрированного пользователя
    auth_page = AuthPage(driver)
    auth_page.open(Urls.LOGIN_URL)
    auth_page.login(registered_user["username"], registered_user["password"])
    return registered_user