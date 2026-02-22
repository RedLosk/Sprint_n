import allure
import requests
from data import Data
from helpers import Helpers


class OfferMethods:

    @staticmethod
    @allure.step("Создать объявление")
    def offer_create(data, token, raise_error=False):
        form_data, files = Helpers.prepare_form_data(data=data)
        headers = {'Authorization': 'Bearer ' + token, 'Content-Type': form_data.content_type}
        try:
            response = requests.post(
                url=f"{Data.BASE_API_URL}/create-listing",
                headers=headers,
                data=form_data,
                timeout=Data.REQUEST_TIMEOUT
            )
        finally:
            Helpers.close_files(files=files)
        if response.status_code == 201:
            offer_id = response.json()['id']
        elif not raise_error:
            offer_id = -1
        else:
            raise AssertionError("Не удалось создать объявление")
        return offer_id, response

    @staticmethod
    @allure.step("Изменить объявление")
    def offer_update(offer_id, data, token):
        form_data, files = Helpers.prepare_form_data(data=data)
        headers = {'Authorization': 'Bearer ' + token, 'Content-Type': form_data.content_type}
        try:
            response = requests.patch(
                url=f"{Data.BASE_API_URL}/update-offer/{offer_id}",
                headers=headers,
                data=form_data,
                timeout=Data.REQUEST_TIMEOUT
            )
        finally:
            Helpers.close_files(files=files)
        return response

    @staticmethod
    @allure.step("Удалить объявление")
    def offer_delete(offer_id, token):
        headers = {'Authorization': 'Bearer ' + token}
        response = requests.delete(
            url=f"{Data.BASE_API_URL}/listings/{offer_id}",
            headers=headers,
            timeout=Data.REQUEST_TIMEOUT
        )
        return response
