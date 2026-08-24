import allure
from data import TestData
from pages.auth_page import AuthPage
from pages.recipe_page import RecipePage
from utils.path_helper import get_asset_path


@allure.feature("Создание рецепта")
class TestRecipe:

    @allure.story("Создание нового рецепта с изображением")
    @allure.title("Заполнение формы создания рецепта и проверка карточки")
    def test_create_recipe(self, driver, authenticated_user):
        auth_page = AuthPage(driver)
        recipe_page = RecipePage(driver)

        recipe_name = "Тестовый Паста-Карбонара"
        image_path = get_asset_path("recipe_image.jpg")

        with allure.step("Перейти на страницу создания рецепта"):
            auth_page.go_to_create_recipe()

        with allure.step("Заполнить все поля формы и загрузить изображение"):
            recipe_page.create_recipe(
                name=recipe_name,
                ingredient_query="сахар",
                ingredient_amount="100",
                cooking_time="15",
                description="Вкусное описание рецепта для автотеста.",
                image_path=image_path
            )

        with allure.step("Проверить отображение карточки созданного рецепта и его названия"):
            assert recipe_page.is_recipe_card_displayed(), "Карточка созданного рецепта не отображается"
            assert recipe_page.get_created_recipe_title() == recipe_name, "Название созданного рецепта не совпадает"