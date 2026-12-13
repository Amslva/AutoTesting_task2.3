import csv

import pytest

from assertions import Assertions
from base_case import BaseCase


def load_books_from_csv():
    """Функция парсинга текстовой таблицы CSV с явным приведением типов"""
    matrix = []
    with open("catalog_books.csv", "r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            # При чтении из CSV все элементы являются строками.
            # Приводим id и userId к int, чтобы сравнивать с ответом бэкенда.
            matrix.append((int(row["id"]), row["title"], int(row["userId"])))
    return matrix


class TestCsvDDT(BaseCase):
    @pytest.mark.parametrize("book_id, expected_title, user_id", load_books_from_csv())
    def test_validate_book_catalog_api(self, book_id, expected_title, user_id):
        endpoint = f"{self.base_url}/posts/{book_id}"
        response = self.session.get(endpoint)

        # Сначала проверяем ответ сервера
        Assertions.assert_code_status(response, 200)

        # Затем сверяем данные из матрицы с ответом бэкенда
        Assertions.assert_json_value_equals(response, "title", expected_title)
        Assertions.assert_json_value_is_int(response, "userId")
        Assertions.assert_json_value_equals(response, "userId", user_id)
