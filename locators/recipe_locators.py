from selenium.webdriver.common.by import By

class RecipeLocators:
    NAME_INPUT = (By.XPATH, "//label[contains(., 'Название рецепта')]//input")
    TAG_BREAKFAST = (By.XPATH, "//span[text()='Завтрак']/ancestor::div[contains(@class, 'checkbox-container')]//button")
    INGREDIENT_INPUT = (By.XPATH, "//div[contains(@class, 'ingredientsNameInput')]//input")
    INGREDIENT_DROPDOWN_OPTION = (By.XPATH, "//div[contains(@class, 'styles_container')]//div[text()='сахар']")
    INGREDIENT_AMOUNT_INPUT = (By.XPATH,"//div[contains(@class, 'ingredientsAmountInputContainer')]//input",)
    ADD_INGREDIENT_BUTTON = (By.XPATH, "//div[contains(@class, 'styles_ingredientAdd')]")
    COOKING_TIME_INPUT = (By.XPATH, "//label[contains(., 'Время приготовления')]//input")
    DESCRIPTION_INPUT = (By.XPATH, "//label[contains(., 'Описание рецепта')]//textarea")

    # Элемент из ТЗ — строгий input[@type='file']
    FILE_INPUT = (By.XPATH, "//input[@type='file']")
    
    SUBMIT_RECIPE_BUTTON = (By.XPATH,"//button[contains(text(), 'Создать рецепт')]",)
    RECIPE_TITLE = (By.XPATH, "//h1[contains(@class, 'single-card__title')]")
    RECIPE_CARD = (By.XPATH, "//div[contains(@class, 'card')]")
    @staticmethod
    def get_ingredient_dropdown_option(ingredient_name: str) -> tuple:
        return(By.XPATH, "//div[contains(@class, 'styles_container')]" f"//div[text()='{ingredient_name.lower()}']")