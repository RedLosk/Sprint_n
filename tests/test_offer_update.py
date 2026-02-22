import allure
import pytest
from data import Data
from methods.offer_methods import OfferMethods


class TestOfferUpdate:

    @allure.title("Проверка успешного редактирования объявления о котике-акуле")
    @pytest.mark.parametrize("key, value, response_field, expected, comparator", [
        ("name", "Котик-акула: мягкая игрушка (обновлено)", "name", "Котик-акула: мягкая игрушка (обновлено)", str.__eq__),
        ("category", "Хобби", "category", "Хобби", str.__eq__),
        ("condition", "Б/У", "condition", "Б/У", str.__eq__),
        ("city", "Санкт-Петербург", "city", "Санкт-Петербург", str.__eq__),
        ("description", "Котик-акула, бережное использование", "description", "Котик-акула, бережное использование", str.__eq__),
        ("price", "1900", "price", "1900", str.__eq__)
    ])
    def test_offer_update_check_field(self, offer, key, value, response_field, expected, comparator):
        offer_data = dict(Data.OFFER)
        offer_data[key] = value
        offer_methods = OfferMethods()
        response = offer_methods.offer_update(offer_id=offer[0], data=offer_data, token=offer[1])
        response_json = response.json()
        assert (response.status_code == 200) and \
               (response_json["id"] == offer[0]) and \
               (comparator(str(response_json[response_field]), str(expected))), \
               f'status_code = {response.status_code}, text = {response.text}'

    @allure.title("Проверка невозможности редактирования чужого объявления о котике-акуле")
    def test_offer_update_for_other_user(self, user_1, offer):
        offer_data = dict(Data.OFFER)
        offer_methods = OfferMethods()
        response = offer_methods.offer_update(offer_id=offer[0], data=offer_data, token=user_1[1])
        response_json = response.json()
        assert (response.status_code == 401) and \
               (response_json == Data.CODE_401_TEXT_FOR_UNAUTHORIZED_USER), \
               f"status_code = {response.status_code}, text = {response.text}"
