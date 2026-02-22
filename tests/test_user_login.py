import allure
from methods.user_methods import UserMethods


class TestUserLogin:

    @allure.title("Проверка успешной авторизации пользователя витрины котика-акулы")
    def test_user_login_after_registration(self, user_1):
        user_data = user_1[0]
        user_methods = UserMethods()
        token, response = user_methods.user_login(data=user_data)
        response_json = response.json()
        assert (response.status_code == 201) and \
               ("token" in response_json) and \
               ("access_token" in response_json["token"]) and \
               (response_json["token"]["access_token"] == token), \
               f"status_code = {response.status_code}, text = {response.text}"
