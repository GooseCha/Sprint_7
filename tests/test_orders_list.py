import allure
from endpoints import ORDERS_LIST

class TestOrdersList:
    @allure.title("Список заказов возвращается в виде списка")
    def test_orders_list_is_list(self, api_client):
        response = api_client.get(ORDERS_LIST)
        assert response.status_code == 200
        assert "orders" in response.json()
        assert isinstance(response.json()["orders"], list)
