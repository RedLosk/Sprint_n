class Data:

    BASE_API_URL = "https://qa-desk.stand.praktikum-services.ru/api"
    REQUEST_TIMEOUT = 20

    CODE_200_TEXT_FOR_OFFER_DELETE = {"message": "Объявление удалено успешно"}
    CODE_400_TEXT_FOR_EXISTING_EMAIL = {"statusCode": 400, "message": "Почта уже используется"}
    CODE_401_TEXT_FOR_UNAUTHORIZED_USER = {
        "message": "Оффер не найден или у вас нет прав на его редактирование",
        "error": "Unauthorized",
        "statusCode": 401
    }

    OFFER = {
        "name": "Котик-акула: мягкая игрушка",
        "category": "Хобби",
        "condition": "Новый",
        "city": "Екатеринбург",
        "description": "Плюшевый котик-акула, в отличном состоянии",
        "price": "2500",
        "images": ["image_1.jpg"]
    }
