import random
import string
import allure
from endpoints import CREATE_COURIER

def generate_random_string(length=10):
    return "".join(random.choice(string.ascii_lowercase) for _ in range(length))

def generate_courier_payload():
    return {"login": generate_random_string(), "password": generate_random_string(),
            "firstName": generate_random_string()}

@allure.step("Создать уникального курьера")
def create_courier(api_client):
    payload = generate_courier_payload()
    return payload, api_client.post(CREATE_COURIER, payload)
