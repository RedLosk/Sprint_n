import allure
from data import Data
from helpers import Helpers
from methods.user_methods import UserMethods


class TestUserRegister:

    @allure.title("Проверка успешной регистрации пользователя для витрины котика-акулы")
    def test_user_register_for_new_email(self):
        user_methods = UserMethods()
        user_data, token, response = user_methods.user_register()
        response_json = response.json()
        assert (response.status_code == 201) and \
               ("access_token" in response_json) and \
               ("access_token" in response_json["access_token"]) and \
               (response_json["access_token"]["access_token"] == token), \
               f"status_code = {response.status_code}, text = {response.text}"

    @allure.title("Проверка невозможности регистрации уже зарегистрированного пользователя")
    def test_user_register_for_existing_email(self):
        user_methods = UserMethods()
        user_data, _, _ = user_methods.user_register()
        user_data_2 = {
            'email': user_data['email'],
            'password': Helpers.generate_random_string(8),
            'name': Helpers.generate_random_string(8)
        }
        _, _, response = user_methods.user_register(data=user_data_2)
        response_json = response.json()
        assert (response.status_code == 400) and \
               (response_json == Data.CODE_400_TEXT_FOR_EXISTING_EMAIL), \
               f"status_code = {response.status_code}, text = {response.text}"
