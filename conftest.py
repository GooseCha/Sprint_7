import pytest

from endpoints import CREATE_COURIER, LOGIN_COURIER
from helpers.api_client import ApiClient
from helpers.courier_helper import generate_courier_payload


@pytest.fixture
def api_client():
    client = ApiClient()
    yield client
    client.session.close()


@pytest.fixture
def courier_cleanup(api_client):
    couriers_to_delete = []
    yield couriers_to_delete

    for payload in couriers_to_delete:
        login = api_client.post(
            LOGIN_COURIER,
            {
                "login": payload["login"],
                "password": payload["password"],
            },
        )
        if login.status_code == 200:
            courier_id = login.json().get("id")
            if courier_id is not None:
                api_client.delete(f"{CREATE_COURIER}/{courier_id}")


@pytest.fixture
def courier(api_client, courier_cleanup):
    payload = generate_courier_payload()
    courier_cleanup.append(payload)

    response = api_client.post(CREATE_COURIER, payload)
    if response.status_code != 201:
        pytest.fail(f"Не удалось создать курьера: {response.status_code}, {response.text}")

    login = api_client.post(
        LOGIN_COURIER,
        {
            "login": payload["login"],
            "password": payload["password"],
        },
    )
    if login.status_code != 200:
        pytest.fail(f"Не удалось авторизовать курьера: {login.status_code}, {login.text}")

    courier_id = login.json()["id"]
    return payload, courier_id
