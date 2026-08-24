import uuid

class TestData:
    BASE_URL = "https://foodgram-frontend-1.foodgram.education-services.ru"
    LOGIN_URL = f"{BASE_URL}/signin"
    REGISTER_URL = f"{BASE_URL}/signup"
    RECIPE_CREATE_URL = f"{BASE_URL}/recipes/create"

    @staticmethod
    def generate_user():
        unique_id = uuid.uuid4().hex[:6]
        return {
            "email": f"tester_{unique_id}@example.com",
            "username": f"user_{unique_id}",
            "first_name": "Test",
            "last_name": "User",
            "password": "Password123!"
        }