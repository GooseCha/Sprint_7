import allure
import pytest

from endpoints import CREATE_COURIER, LOGIN_COURIER
from helpers.courier_helper import generate_courier_payload


class TestCreateCourier:
    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self, api_client):
        payload = generate_courier_payload()
        courier_id = None

        try:
            response = api_client.post(CREATE_COURIER, payload)
            assert response.status_code == 201
            assert response.json() == {"ok": True}

            login = api_client.post(
                LOGIN_COURIER,
                {
                    "login": payload["login"],
                    "password": payload["password"],
                },
            )
            assert login.status_code == 200
            courier_id = login.json()["id"]
        finally:
            # Удаляем созданного курьера даже если одна из проверок выше упала.
            # ID можно получить только после успешной авторизации.
            if courier_id is not None:
                api_client.delete(f"{CREATE_COURIER}/{courier_id}")

    @allure.title("Нельзя создать повторного курьера")
    def test_duplicate_courier_returns_error(self, api_client, courier):
        payload, _ = courier
        response = api_client.post(CREATE_COURIER, payload)
        assert response.status_code == 409
        assert "message" in response.json()

    @allure.title("Создание без обязательного поля возвращает ошибку")
    @pytest.mark.parametrize("missing", ["login", "password"])
    def test_create_without_required_field(self, api_client, missing):
        payload = generate_courier_payload()
        payload.pop(missing)
        response = api_client.post(CREATE_COURIER, payload)
        assert response.status_code == 400
        assert "message" in response.json()

    @allure.title("Логин, который уже существует, нельзя использовать повторно")
    def test_existing_login_returns_error(self, api_client, courier):
        payload, _ = courier
        another = generate_courier_payload()
        another["login"] = payload["login"]
        response = api_client.post(CREATE_COURIER, another)
        assert response.status_code == 409
        assert "message" in response.json()
