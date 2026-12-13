"""Автотесты валидации result.json для дополнительного задания 3.3.1."""

import json
from collections import Counter
from pathlib import Path

import pytest

import build_result

RESULT_PATH = Path("result.json")


@pytest.fixture(scope="module")
def data():
    """Генерирует result.json и возвращает результат вместе с исходными данными."""
    build_result.main()
    with open(RESULT_PATH, "r", encoding="utf-8") as f:
        result = json.load(f)
    return result, build_result.load_users(), build_result.load_books()


def test_result_file_is_valid_json(data):
    with open(RESULT_PATH, "r", encoding="utf-8") as f:
        parsed = json.load(f)
    assert isinstance(parsed, list) and parsed, "result.json должен содержать непустой список"
    assert parsed == data[0]


def test_all_users_present(data):
    result, users, _ = data
    assert len(result) == len(users)
    for item, user in zip(result, users):
        assert item["name"] == user["name"]
        assert item["gender"] == user["gender"]
        assert item["address"] == user["address"]
        assert item["age"] == user["age"]


def test_each_book_distributed_exactly_once(data):
    result, _, books = data
    expected = Counter(json.dumps(book, sort_keys=True, ensure_ascii=False) for book in books)
    actual = Counter(
        json.dumps(book, sort_keys=True, ensure_ascii=False)
        for user in result
        for book in user["books"]
    )
    assert actual == expected


def test_distribution_is_even(data):
    result, _, books = data
    sizes = [len(user["books"]) for user in result]
    assert sum(sizes) == len(books)
    assert max(sizes) - min(sizes) <= 1, f"Размеры пачек отличаются больше чем на 1: {sizes}"


def test_book_structure(data):
    result, _, _ = data
    for user in result:
        for book in user["books"]:
            assert set(book) == set(build_result.BOOK_FIELDS)
            assert isinstance(book["title"], str) and book["title"]
            assert isinstance(book["author"], str)
            assert isinstance(book["pages"], int) and book["pages"] > 0
            assert isinstance(book["genre"], str) and book["genre"]


@pytest.mark.parametrize(
    "total, parts, expected",
    [
        (10, 3, [4, 3, 3]),
        (9, 3, [3, 3, 3]),
        (2, 3, [1, 1, 0]),
        (0, 2, [0, 0]),
    ],
)
def test_split_evenly(total, parts, expected):
    sizes = [len(chunk) for chunk in build_result.split_evenly(list(range(total)), parts)]
    assert sizes == expected
