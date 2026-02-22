import allure
from data import Data
from methods.offer_methods import OfferMethods


class TestOfferDelete:

    @allure.title("Проверка успешного удаления объявления о котике-акуле")
    def test_offer_delete_positive(self, offer):
        offer_methods = OfferMethods()
        response = offer_methods.offer_delete(offer_id=offer[0], token=offer[1])
        response_json = response.json()
        assert (response.status_code == 200) and \
               (response_json == Data.CODE_200_TEXT_FOR_OFFER_DELETE), \
               f'status_code = {response.status_code}, text = {response.text}'
