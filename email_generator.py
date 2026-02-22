import random
import string


def generate_email(length=7):
    letters = string.ascii_lowercase
    name = ''.join(random.choice(letters) for _ in range(length))
    domain = random.choice(['mail.ru', 'rambler.ru', 'yandex.ru'])
    return f"{name}@{domain}"
