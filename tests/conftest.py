import random
import string

import allure
import pytest

from src.data import HTTPStatus, AdData
from src.doska_api import DoskaApi


def _rnd(n=10):
    return ''.join(random.choice(string.ascii_lowercase) for _ in range(n))


@pytest.fixture
def signup_user_and_return_data():
    api = DoskaApi()

    password = _rnd(12)
    payload = {
        "email": f"{_rnd(8)}_{_rnd(6)}@yandex.ru",
        "password": password,
        "submitPassword": password,
    }

    with allure.step("Регистрируем пользователя через API"):
        resp = api.signup_user(json=payload)
        assert resp.status_code == HTTPStatus.CREATED, f"Регистрация упала: {resp.status_code} {resp.text}"
        body = resp.json()

    access_token = body["access_token"]["access_token"]
    assert isinstance(access_token, str) and access_token, "Неверный формат access_token"

    user_info = body.get("user") or {}

    creds = {
        "email": payload["email"],
        "password": payload["password"],
        "name": user_info.get("name"),
        "user_id": user_info.get("id"),
        "access_token": access_token,
        "response": body,
    }

    yield creds


@pytest.fixture
def user_payload():
    password = _rnd(12)
    payload = {
        "email": f"{_rnd(8)}_{_rnd(6)}@yandex.ru",
        "password": password,
        "submitPassword": password,
    }
    return payload


@pytest.fixture
def auth_headers(signup_user_and_return_data):
    api = DoskaApi()

    with allure.step("Берем email/password созданного пользователя"):
        email = signup_user_and_return_data["email"]
        password = signup_user_and_return_data["password"]

    with allure.step("Логинимся и получаем токен"):
        resp = api.signin_user(json={"email": email, "password": password})
        assert resp.status_code == HTTPStatus.CREATED, f"Логин упал: {resp.status_code} {resp.text}"

        body = resp.json()
        assert "token" in body and "access_token" in body["token"], "Нет access_token в ответе логина"

        token = body["token"]["access_token"]

    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def created_ad(auth_headers):
    api = DoskaApi()

    with allure.step("Создаем объявление для дальнейшего редактирования"):
        data = {
            "name": AdData.TITLE,
            "category": AdData.CATEGORY,
            "condition": AdData.CONDITION,
            "city": AdData.CITY,
            "description": AdData.DESCRIPTION,
            "price": AdData.PRICE,
        }
        files = {"images": ("elka.jpg", AdData.IMAGE_1)}

        resp = api.create_listing(headers=auth_headers, data=data, files=files)
        assert resp.status_code == HTTPStatus.CREATED, f"{resp.status_code}: {resp.text}"
        body = resp.json()

        assert "id" in body, "Нет id объявления"

    return {
        "id": body["id"],
        "body": body,
        "data": data,
    }
