import requests


class Assertions:
    @staticmethod
    def assert_code_status(response: requests.Response, expected_code: int):
        """Проверка соответствия HTTP статус-кода ответа"""
        actual_code = response.status_code
        assert actual_code == expected_code, (
            f"Ожидался статус-код {expected_code}, но получен {actual_code}. "
            f"Тело ответа: {response.text[:300]}"
        )

    @staticmethod
    def assert_json_has_key(response: requests.Response, expected_key: str):
        """Проверка физического наличия обязательного ключа в JSON-контракте"""
        try:
            data = response.json()
        except ValueError:
            raise AssertionError(
                f"Ответ не является валидным JSON. Тело ответа: {response.text[:300]}"
            )
        assert expected_key in data, (
            f"В JSON-ответе отсутствует ключ '{expected_key}'. "
            f"Доступные ключи: {list(data.keys())}"
        )

    @staticmethod
    def assert_json_value_equals(response: requests.Response, key: str, expected_value):
        """Проверка значения конкретного поля JSON-контракта"""
        Assertions.assert_json_has_key(response, key)
        actual_value = response.json()[key]
        assert actual_value == expected_value, (
            f"Поле '{key}': ожидалось {expected_value!r}, получено {actual_value!r}"
        )

    @staticmethod
    def assert_json_value_is_int(response: requests.Response, key: str):
        """Проверка, что значение поля является целым числом (bool не считается int)"""
        Assertions.assert_json_has_key(response, key)
        actual_value = response.json()[key]
        assert isinstance(actual_value, int) and not isinstance(actual_value, bool), (
            f"Поле '{key}' должно быть int, получено {type(actual_value).__name__}: "
            f"{actual_value!r}"
        )
