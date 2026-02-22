import pytest
from data import Data
from helpers import Helpers
from methods.user_methods import UserMethods
from methods.offer_methods import OfferMethods


# Фикстура для регистрации пользователя
@pytest.fixture
def user_1():
    user_methods = UserMethods()
    user_data, token, _ = user_methods.user_register(raise_error=True)
    return user_data, token

# Фикстура для регистрации и авторизации пользователя
@pytest.fixture
def user_2():
    user_methods = UserMethods()
    user_data, _, _ = user_methods.user_register(raise_error=True)
    token, _ = user_methods.user_login(data=user_data)
    return token

# Фикстура для создания объявления
@pytest.fixture
def offer(user_2):
    offer_data = dict(Data.OFFER)
    offer_data['name'] += " " + Helpers.get_datetime_now()
    offer_methods = OfferMethods()
    offer_id, _ = offer_methods.offer_create(data=offer_data, token=user_2, raise_error=True)
    return offer_id, user_2
