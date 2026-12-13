import json

import pytest

# ЗАДАНИЕ 4: подключаем базовый класс и слой проверок
from assertions import Assertions
from base_case import BaseCase


def load_auth_data():
    """Вспомогательная функция-генератор для чтения JSON-матрицы"""
    with open("user_matrix.json", "r", encoding="utf-8") as f:
        data = json.load(f)

    # Трансформируем список словарей в компактный список кортежей для Pytest
    return [(row["user_role"], row["expected_status"]) for row in data]


# ЗАДАНИЕ 5: наследуемся от BaseCase
class TestJsonDDT(BaseCase):
    # ЗАДАНИЕ 6: нативная параметризация Pytest
    @pytest.mark.parametrize("role, status", load_auth_data())
    def test_gate_authentication(self, role, status):
        # JSONPlaceholder не различает роли, поэтому эндпоинт один,
        # а матрица симулирует разные сценарии доступа
        endpoint = f"{self.base_url}/posts/1"

        # Выполняем запрос через сессию родительского класса
        response = self.session.get(endpoint)

        # Глубокая проверка через слой ассертов
        Assertions.assert_code_status(response, status)
        Assertions.assert_json_has_key(response, "userId")
