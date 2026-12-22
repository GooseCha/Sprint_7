import requests
import allure
from endpoints import BASE_URL

class ApiClient:
    def __init__(self, base_url=BASE_URL):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()

    @allure.step("POST {endpoint}")
    def post(self, endpoint, data=None, params=None):
        return self.session.post(f"{self.base_url}{endpoint}", json=data, params=params, timeout=30)

    @allure.step("GET {endpoint}")
    def get(self, endpoint, params=None):
        return self.session.get(f"{self.base_url}{endpoint}", params=params, timeout=30)

    @allure.step("DELETE {endpoint}")
    def delete(self, endpoint):
        return self.session.delete(f"{self.base_url}{endpoint}", timeout=30)
