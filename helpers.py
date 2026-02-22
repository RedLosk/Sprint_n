import random
import string
from datetime import datetime
from requests_toolbelt import MultipartEncoder
from email_generator import generate_email


class Helpers:

    @staticmethod
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for _ in range(length))
        return random_string

    @staticmethod
    def generate_random_user():
        name = Helpers.generate_random_string(7)
        user = {
            'email': generate_email(),
            'password': Helpers.generate_random_string(7),
            'name': name
        }
        return user

    @staticmethod
    def get_datetime_now():
        return datetime.now().strftime("%d.%m.%Y %H:%M:%S")

    @staticmethod
    def prepare_form_data(data):
        fields, files = [], []
        for key, value in data.items():
            if key != "images":
                fields.append((key, value))
            else:
                for image in value:
                    file = open(f"images/{image}", "rb")
                    fields.append(("images", (image, file)))
                    files.append(file)
        form_data = MultipartEncoder(fields=fields)
        return form_data, files

    @staticmethod
    def close_files(files):
        for file in files:
            file.close()
