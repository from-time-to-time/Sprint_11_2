import allure
import requests

BASE_URL = "https://qa-desk.stand.praktikum-services.ru/"


class DoskaApi:
    def __init__(self, base_url=BASE_URL, default_headers=None):
        self.base_url = base_url
        self.default_headers = default_headers or {}

    @allure.step('POST signup')
    def signup_user(self, **kwargs):
        return requests.post(f'{BASE_URL}/api/signup', **kwargs)

    @allure.step('POST signin user')
    def signin_user(self, **kwargs):
        return requests.post(f'{BASE_URL}/api/signin', **kwargs)

    @allure.step('PATCH update ad')
    def update_ad_data(self, offer_id, **kwargs):
        return requests.patch(f'{BASE_URL}/api/update-offer/{offer_id}', **kwargs)

    @allure.step('POST create listing')
    def create_listing(self, **kwargs):
        return requests.post(f'{BASE_URL}/api/create-listing', **kwargs)

    @allure.step('DELETE listing')
    def delete_listing(self, offer_id, **kwargs):
        return requests.delete(f'{BASE_URL}/api/listings/{offer_id}', **kwargs)
