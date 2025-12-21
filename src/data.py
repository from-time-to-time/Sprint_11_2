from pathlib import Path

_ASSETS = Path(__file__).resolve().parent / "assets"
class Messages:
    RESTRICTED = "Оффер не найден или у вас нет прав на его редактирование"
    EXISTING = "Почта уже используется"
    DELETE = "Объявление удалено успешно"


class HTTPStatus:
    CREATED = 201
    OK = 200
    UNAUTHORIZED = 401
    BAD_REQUEST = 400
    INTERNAL_SERVER_ERROR = 500


class AdData:

    TITLE = 'Новогодняя ёлка'
    CATEGORY = 'Хобби'
    CONDITION = 'Б/У'
    CITY = 'Новосибирск'
    DESCRIPTION = 'Красивая, пышная, наряжать одно удовольствие. Подарит радость всей семье'
    PRICE = 2999
    IMAGE_1 = (_ASSETS / "elka.jpg").read_bytes()


class AdUpdateData:
    NEW_TITLE = 'Новогодняя ёлка (отредактировано)'
    NEW_CATEGORY = 'Книги'
    NEW_CONDITION = 'Новый'
    NEW_CITY = 'Санкт-Петербург'
    NEW_DESCRIPTION = '(отредактировано) Красивая, пышная, наряжать одно удовольствие. Подарит радость всей семье'
    NEW_PRICE = 1500
    IMAGE_2 = (_ASSETS / "elka2.jpg").read_bytes()

    UPD_DATA = [
        ("name", NEW_TITLE),
        ("category", NEW_CATEGORY),
        ("condition", NEW_CONDITION),
        ("city", NEW_CITY),
        ("description", NEW_DESCRIPTION),
        ("price", NEW_PRICE),
    ]
