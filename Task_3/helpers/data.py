class TestUserData:
    BASE_EMAIL = "test_user"
    PASSWORD = "Password123"
    NAME = "Test User"
    
    @staticmethod
    def generate_email():
        import random
        import string
        random_string = ''.join(random.choices(string.ascii_lowercase + string.digits, k=10))
        return f"{TestUserData.BASE_EMAIL}_{random_string}@example.com"
    
class RealUserData:
    EMAIL = "tt_1@ya.ru"  
    PASSWORD = "Tt1123"