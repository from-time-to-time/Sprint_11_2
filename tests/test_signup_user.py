import allure

from src.data import HTTPStatus, Messages
from src.doska_api import DoskaApi


class TestCreateUser:
    @allure.title('Проверка создания нового пользователя')
    def test_create_new_user(self, user_payload):
        api = DoskaApi()
        with allure.step(
                "Отправляем запрос на создание пользователя с данными из фикстуры"):
            resp = api.signup_user(json=user_payload)

        with allure.step("Проверяем, что пользователь успешно создан: есть статус-код и тело ответа"):
            assert resp.status_code == HTTPStatus.CREATED, f"Ожидали 201, получили {resp.status_code}: {resp.text}"

            body = resp.json()
            assert body["user"].get("email") == user_payload[
                "email"], f"email не совпадает: {body['user'].get('email')} != {user_payload['email']}"

            assert "access_token" in body, "Нет accessToken в ответе"

    @allure.title('Проверка создания нового пользователя с ранее зарегистрированным email')
    def test_create_user_with_existing_email(self, signup_user_and_return_data, user_payload):
        api = DoskaApi()
        with allure.step('Создаем пользователя и берем его login как уже существующий'):
            assert signup_user_and_return_data, "Фикстура не создала пользователя"
            existing_email = signup_user_and_return_data["email"]

        with allure.step('Готовим тело запроса: используем payload из фикстуры, но подставляем существующий email'):
            body = user_payload.copy()
            body["email"] = existing_email

        with allure.step('Отправляем POST-запрос с ранее зарегистрированным email'):
            response = api.signup_user(json=body)

        with allure.step('Проверяем, что в ответ получена ошибка 400'):
            assert response.status_code == HTTPStatus.BAD_REQUEST, f"{response.status_code}: {response.text}"
            payload = response.json()
            assert 'message' in payload and Messages.EXISTING in payload['message']
