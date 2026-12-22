import allure
import pytest

from endpoints import CREATE_COURIER
from helpers.courier_helper import generate_courier_payload


class TestCreateCourier:
    @allure.title("Успешное создание курьера")
    def test_create_courier_success(self, api_client, courier_cleanup):
        payload = generate_courier_payload()
        courier_cleanup.append(payload)

        response = api_client.post(CREATE_COURIER, payload)

        assert response.status_code == 201
        assert response.json() == {"ok": True}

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
