import allure
import requests
from data import Data
from helpers import Helpers


class UserMethods:

    @staticmethod
    @allure.step("Зарегистрировать пользователя")
    def user_register(data=None, raise_error=False):
        user_data = Helpers.generate_random_user() if data is None else dict(data)
        response = requests.post(
            url=f"{Data.BASE_API_URL}/signup",
            data=user_data,
            timeout=Data.REQUEST_TIMEOUT
        )
        if response.status_code == 201:
            token = response.json()['access_token']['access_token']
        elif not raise_error:
            user_data = {}
            token = None
        else:
            raise AssertionError("Не удалось зарегистрировать пользователя")
        return user_data, token, response

    @staticmethod
    @allure.step("Авторизовать пользователя")
    def user_login(data, raise_error=False):
        user_data = dict(data)
        if 'name' in user_data.keys():
            del user_data['name']
        response = requests.post(
            url=f"{Data.BASE_API_URL}/signin",
            data=user_data,
            timeout=Data.REQUEST_TIMEOUT
        )
        if response.status_code == 201:
            token = response.json()['token']['access_token']
        elif not raise_error:
            token = None
        else:
            raise AssertionError("Не удалось авторизовать пользователя")
        return token, response
