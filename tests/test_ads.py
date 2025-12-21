import allure

from src.data import Messages, HTTPStatus, AdData, AdUpdateData
from src.doska_api import DoskaApi


class TestAds:
    @allure.title("Проверка успешного создания объявления")
    def test_create_listing_success(self, auth_headers):
        api = DoskaApi()

        with allure.step("Готовим тело запроса для создания объявления"):
            data = {
                "name": AdData.TITLE,
                "category": AdData.CATEGORY,
                "condition": AdData.CONDITION,
                "city": AdData.CITY,
                "description": AdData.DESCRIPTION,
                "price": AdData.PRICE,
            }
            files = {
                "images": ("elka.jpg", AdData.IMAGE_1)
            }

        with allure.step("Отправляем POST-запрос на создание объявления"):
            response = api.create_listing(headers=auth_headers, data=data, files=files)

        with allure.step("Проверяем успешный ответ 201 и коректность тела ответа"):
            assert response.status_code == HTTPStatus.CREATED, f"{response.status_code}: {response.text}"
            body = response.json()

            assert "id" in body, "Нет id объявления"
            assert body.get("name") == data["name"], "Название не совпадает"
            assert body.get("category") == data["category"], "Категория не совпадает"
            assert body.get("condition") == data["condition"], "Состояние товара не совпадает"
            assert body.get("city") == data["city"], "Город не совпадает"
            assert body.get("description") == data["description"], "Описание товара не совпадает"
            assert int(body.get("price")) == int(data["price"]), "Стоимость товара не совпадает"
            assert body.get("img1"), "img1 пустой (картинка не загрузилась)"

    @allure.title("Проверка успешного редактирования любого поля объявления")
    def test_update_ad_any_field_success(self, auth_headers, created_ad):
        api = DoskaApi()
        offer_id = created_ad["id"]

        current_data = {
            "name": created_ad["data"]["name"],
            "category": created_ad["data"]["category"],
            "condition": created_ad["data"]["condition"],
            "city": created_ad["data"]["city"],
            "description": created_ad["data"]["description"],
            "price": created_ad["data"]["price"],
            "img1": created_ad["body"].get("img1"),
        }

        files = {"images": ("elka2.jpg", AdUpdateData.IMAGE_2)}

        for field, new_value in AdUpdateData.UPD_DATA:
            with allure.step(f"Обновляем поле '{field}' -> '{new_value}'"):
                payload = current_data.copy()
                payload[field] = new_value

                resp = api.update_ad_data(offer_id, headers=auth_headers, data=payload, files=files)
                assert resp.status_code == HTTPStatus.OK, f"{resp.status_code}: {resp.text}"
                body = resp.json()

                assert body.get("id") == offer_id, "Вернулся не тот id объявления"
                assert str(body.get(field)) == str(new_value), f"Поле {field} не обновилось"

                # обновляем текущие значения, чтобы следующее обновление шло от актуального состояния
                current_data["name"] = body.get("name")
                current_data["category"] = body.get("category")
                current_data["condition"] = body.get("condition")
                current_data["city"] = body.get("city")
                current_data["description"] = body.get("description")
                current_data["price"] = str(body.get("price"))
                # img1 сохраняем/обновляем, если сервер его возвращает
                if body.get("img1"):
                    current_data["img1"] = body["img1"]

    @allure.title("Проверка редактирования объявления, созданного другим пользователем")
    def test_update_ad_not_owner(self, created_ad, user_payload):
        api = DoskaApi()
        offer_id = created_ad["id"]

        with allure.step("Регистрируем второго пользователя (не владельца объявления)"):
            r_signup = api.signup_user(json=user_payload)
            assert r_signup.status_code == HTTPStatus.CREATED, f"{r_signup.status_code}: {r_signup.text}"

        with allure.step("Логиним второго пользователя и получаем токен"):
            r_signin = api.signin_user(json={"email": user_payload["email"], "password": user_payload["password"]})
            assert r_signin.status_code == HTTPStatus.CREATED, f"{r_signin.status_code}: {r_signin.text}"

            login_body = r_signin.json()
            assert "token" in login_body and "access_token" in login_body["token"], "Нет access_token в ответе логина"
            token = login_body["token"]["access_token"]
            other_user_token = {"Authorization": f"Bearer {token}"}

        with allure.step("Пробуем отредактировать чужое объявление"):
            payload = {
                "name": created_ad["data"]["name"],
                "category": created_ad["data"]["category"],
                "condition": created_ad["data"]["condition"],
                "city": created_ad["data"]["city"],
                "description": created_ad["data"]["description"],
                "price": created_ad["data"]["price"],
                "img1": created_ad["body"].get("img1"),
            }
            payload["name"] = AdUpdateData.NEW_TITLE

            resp = api.update_ad_data(offer_id, headers=other_user_token, data=payload)

            body = resp.json()

        with allure.step("Проверяем, что редактирование запрещено"):
            assert resp.status_code == HTTPStatus.UNAUTHORIZED, f"Ожидали запрет на редактирование, получили {resp.status_code}: {resp.text}"
            assert 'message' in body and Messages.RESTRICTED in body['message'], "Сообщения нет или текст отличается"

    @allure.title("Проверка успешного удаления объявления")
    def test_delete_ad_success(self, auth_headers, created_ad):
        api = DoskaApi()
        offer_id = created_ad["id"]

        resp = api.delete_listing(offer_id, headers=auth_headers)
        assert resp.status_code == HTTPStatus.OK, f"{resp.status_code}: {resp.text}"
        assert 'message' in resp.json() and Messages.DELETE in resp.json()[
            'message'], "Сообщения нет или текст отличается"
