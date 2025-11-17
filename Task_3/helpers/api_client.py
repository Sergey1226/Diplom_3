import requests

class ApiClient:
    def __init__(self, base_url="https://stellarburgers.education-services.ru/api"):  # Исправляем URL
        self.base_url = base_url
    
    def create_user(self, email, password, name):
        data = {
            "email": email,
            "password": password,
            "name": name
        }
        response = requests.post(f"{self.base_url}/auth/register", json=data)
        return response.json()
    
    def login_user(self, email, password):
        data = {
            "email": email,
            "password": password
        }
        response = requests.post(f"{self.base_url}/auth/login", json=data)
        return response.json()
    
    def delete_user(self, access_token):
        headers = {"Authorization": access_token}
        response = requests.delete(f"{self.base_url}/auth/user", headers=headers)
        return response.status_code