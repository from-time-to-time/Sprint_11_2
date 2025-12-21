# Sprint_11_2 — API автотесты

Набор автотестов для учебного сервиса «Доска».  
Тесты запускаются через `pytest`, запросы отправляются через `requests`, отчёт формируется в `allure`.
В тестах проверяется создание и авторизация пользователя; создание, редактирование и удаление объявлений.

---

## Структура проекта

```text
Sprint_11_2/
├─ allure_results/           # результаты прогонов Allure
├─ src/
│  ├─ assets/                # тестовые картинки
│  │  ├─ elka.jpg
│  │  └─ elka2.jpg
│  ├─ __init__.py
│  ├─ data.py                # данные для тестов
│  └─ doska_api.py           # API-клиент
├─ tests/
│  ├─ __init__.py
│  ├─ conftest.py            # фикстуры
│  ├─ test_ads.py
│  ├─ test_signup_user.py
│  └─ test_user_auth.py
├─ requirements.txt
└─ README.md