from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BasePage:
    def __init__(self, driver, timeout=10):
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)

    def open(self, url: str):
        self.driver.get(url)

    def find_element(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    def click(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def type_text(self, locator, text: str):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        element.clear()
        element.send_keys(text)

    def upload_file(self, locator, file_path: str):
        # Загрузка файла через input[@type='file']
        element = self.wait.until(EC.presence_of_element_located(locator))
        element.send_keys(file_path)

    def get_text(self, locator) -> str:
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    def is_element_displayed(self, locator, timeout=10) -> bool:
        wait_driver = (WebDriverWait(self.driver, timeout) if timeout else self.wait)
        try:
            return wait_driver.until(EC.visibility_of_element_located(locator)).is_displayed()
        except Exception:
            return False

    def get_current_url(self) -> str:
        return self.driver.current_url
    
    def wait_for_url_contains(self, url_part: str):
        # Ждет, пока в адресной строке браузера появится указанный фрагмент URL
        return self.wait.until(EC.url_contains(url_part))