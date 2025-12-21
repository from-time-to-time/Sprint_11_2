import allure

from src.data import HTTPStatus
from src.doska_api import DoskaApi


class TestLogin:
    @allure.title('Проверка авторизации зарегистрированного пользователя')
    def test_login_existing_user(self, signup_user_and_return_data):
        api = DoskaApi()
        with allure.step('Получаем из фикстуры данные созданного пользователя'):
            assert signup_user_and_return_data, "Фикстура не создала пользователя"

            email, password = signup_user_and_return_data['email'], signup_user_and_return_data['password']

            body = {
                "email": email,
                "password": password
            }
        with allure.step('Отправляем POST-запрос с данными зарегистрированного пользователя'):
            response = api.signin_user(json=body)

        with allure.step("Проверяем, что пользователь успешно залогинен: получен статус 201 и тело ответа"):
            assert response.status_code == HTTPStatus.CREATED, f"Ожидали 201, получили {response.status_code}: {response.text}"

            body = response.json()

            assert "id" in body["user"], "Нет id в ответе"

            assert "name" in body["user"], "Нет name в ответе"

            assert "email" in body["user"], "Нет email в ответе"

            assert "avatar" in body["user"], "Нет avatar в ответе"

            assert "admin" in body["user"], "Нет admin в ответе"

            assert "token" in body and "access_token" in body["token"], "Нет access_token в ответе"

            assert isinstance(body["token"]["access_token"], str) and body["token"][
                "access_token"], "access_token пустой или не строка"
