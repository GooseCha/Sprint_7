import random
import string
from datetime import date, timedelta

def generate_order_payload(color=None):
    delivery_date = (date.today() + timedelta(days=7)).isoformat()
    payload = {
        "firstName": "Тест",
        "lastName": "Автотест",
        "address": "Москва, тестовый адрес, 1",
        "metroStation": 4,
        "phone": "+7" + "".join(random.choice(string.digits) for _ in range(10)),
        "rentTime": 2,
        "deliveryDate": delivery_date,
        "comment": "Sprint 7 API test"
    }
    if color is not None:
        payload["color"] = color
    return payload
