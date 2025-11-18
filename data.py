CREATE_COURIER_DUPLICATION_ERROR = "Этот логин уже используется. Попробуйте другой."
CREATE_COURIER_EMPTY_FIELD_ERROR = "Недостаточно данных для создания учетной записи"
LOGIN_WITH_INCORRECT_CREDENTIALS_ERROR = "Учетная запись не найдена"
LOGIN_WITH_EMPTY_FIELD_ERROR = "Недостаточно данных для входа"


def order_data(color=''):
    data = {
        "firstName": "Василий",
        "lastName": "Ступ",
        "address": "г.Москва",
        "metroStation": "Павелецкая",
        "phone": "+7 800 555 3535",
        "rentTime": 5,
        "deliveryDate": "2025-11-18",
        "comment": "Океу",
    }
    if color:
        data["color"] = color

    return data
