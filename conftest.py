import pytest
from helpers.api_client import ApiClient
from helpers.courier_helper import create_courier
from endpoints import CREATE_COURIER, LOGIN_COURIER

@pytest.fixture
def api_client():
    client = ApiClient()
    yield client
    client.session.close()

@pytest.fixture
def courier(api_client):
    payload, response = create_courier(api_client)
    if response.status_code != 201:
        pytest.fail(f"Не удалось создать курьера: {response.status_code}, {response.text}")
    login = api_client.post(LOGIN_COURIER, {
        "login": payload["login"], "password": payload["password"]
    })
    if login.status_code != 200:
        pytest.fail(f"Не удалось авторизовать курьера: {login.status_code}, {login.text}")
    courier_id = login.json()["id"]
    yield payload, courier_id
    api_client.delete(f"{CREATE_COURIER}/{courier_id}")
