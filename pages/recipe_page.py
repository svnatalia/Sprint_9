from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from locators.recipe_locators import RecipeLocators

class RecipePage(BasePage):

    def create_recipe(
        self,
        name: str,
        ingredient_query: str,
        ingredient_amount: str,
        cooking_time: str,
        description: str,
        image_path: str,
    ):
        # 1. Ввод названия
        self.type_text(RecipeLocators.NAME_INPUT, name)

        # 2. Выбор тега
        self.click(RecipeLocators.TAG_BREAKFAST)

        # 3. Добавление ингредиента
        self.type_text(RecipeLocators.INGREDIENT_INPUT, ingredient_query)
        dropdown_option = (By.XPATH, f"//div[contains(@class, 'styles_container')]//div[text()='{ingredient_query.lower()}']")
        self.click(dropdown_option)
        self.type_text(RecipeLocators.INGREDIENT_AMOUNT_INPUT, ingredient_amount)
        self.click(RecipeLocators.ADD_INGREDIENT_BUTTON)

        # 4. Время приготовления и описание
        self.type_text(RecipeLocators.COOKING_TIME_INPUT, cooking_time)
        self.type_text(RecipeLocators.DESCRIPTION_INPUT, description)

        # 6. Загрузка файла
        file_input = self.wait.until(EC.presence_of_element_located(RecipeLocators.FILE_INPUT))
        file_input.send_keys(image_path)

        # 6. Отправка формы
        self.click(RecipeLocators.SUBMIT_RECIPE_BUTTON)

    def get_created_recipe_title(self) -> str:
        return self.get_text(RecipeLocators.RECIPE_TITLE)

    def is_recipe_card_displayed(self) -> bool:
        return self.is_element_displayed(RecipeLocators.RECIPE_CARD)