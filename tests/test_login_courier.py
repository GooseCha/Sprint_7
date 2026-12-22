import allure
import pytest
from endpoints import LOGIN_COURIER
from helpers.courier_helper import generate_courier_payload

class TestLoginCourier:
    @allure.title("Успешная авторизация возвращает id")
    def test_login_success(self, api_client, courier):
        payload, courier_id = courier
        response = api_client.post(LOGIN_COURIER, {
            "login": payload["login"], "password": payload["password"]
        })
        assert response.status_code == 200
        assert response.json()["id"] == courier_id

    @allure.title("Авторизация без обязательного поля возвращает ошибку")
    @pytest.mark.parametrize("missing", ["login", "password"])
    def test_login_without_required_field(self, api_client, courier, missing):
        payload, _ = courier
        data = {"login": payload["login"], "password": payload["password"]}
        data.pop(missing)
        response = api_client.post(LOGIN_COURIER, data)
        assert response.status_code == 400
        assert "message" in response.json()

    @allure.title("Неверные учётные данные не позволяют авторизоваться")
    @pytest.mark.parametrize("changed", ["login", "password"])
    def test_invalid_credentials(self, api_client, courier, changed):
        payload, _ = courier
        data = {"login": payload["login"], "password": payload["password"]}
        data[changed] = "invalid_" + generate_courier_payload()["login"]
        response = api_client.post(LOGIN_COURIER, data)
        assert response.status_code == 404
        assert "message" in response.json()

    @allure.title("Несуществующий пользователь не может авторизоваться")
    def test_nonexistent_user(self, api_client):
        data = generate_courier_payload()
        response = api_client.post(LOGIN_COURIER, {
            "login": data["login"], "password": data["password"]
        })
        assert response.status_code == 404
        assert "message" in response.json()
