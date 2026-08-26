import uuid

class TestData:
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