import allure
import pytest
from data import Data
from helpers import Helpers
from methods.offer_methods import OfferMethods


class TestOfferCreate:

    @allure.title("Проверка успешного создания объявления о котике-акуле в любой категории")
    @pytest.mark.parametrize("category", ["Авто", "Книги", "Садоводство", "Хобби", "Технологии"])
    def test_offer_create_check_category(self, user_2, category):
        offer_data = dict(Data.OFFER)
        offer_data['name'] += " " + Helpers.get_datetime_now()
        offer_data['category'] = category
        offer_methods = OfferMethods()
        offer_id, response = offer_methods.offer_create(data=offer_data, token=user_2)
        response_json = response.json()
        assert (response.status_code == 201) and \
               (response_json["id"] == offer_id) and \
               (response_json["category"] == category), \
               f"status_code = {response.status_code}, text = {response.text}"
