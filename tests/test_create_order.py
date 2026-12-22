import allure
import pytest
from endpoints import CREATE_ORDER
from helpers.order_helper import generate_order_payload

class TestCreateOrder:
    @allure.title("Создание заказа с вариантами цвета")
    @pytest.mark.parametrize("color", [["BLACK"], ["GREY"], ["BLACK", "GREY"], None],
                             ids=["black", "grey", "both-colors", "without-color"])
    def test_create_order_returns_track(self, api_client, color):
        response = api_client.post(CREATE_ORDER, generate_order_payload(color))
        assert response.status_code == 201
        assert "track" in response.json()
        assert isinstance(response.json()["track"], int)
