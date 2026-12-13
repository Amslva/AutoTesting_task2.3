"""Генерация result.json: раздаём книги из books.csv пользователям из users.json.

Принцип распределения — «максимально поровну»: если книг 10, а пользователей 3,
то 4 3 3. Остаток всегда достаётся первым пользователям списка.
"""

import csv
import json
from pathlib import Path
from typing import Any

BASE_DIR = Path(__file__).resolve().parent
BOOKS_PATH = BASE_DIR / "v3" / "books.csv"
USERS_PATH = BASE_DIR / "v3" / "users.json"
RESULT_PATH = BASE_DIR / "result.json"

BOOK_FIELDS = ("title", "author", "pages", "genre")


def load_books(path: Path = BOOKS_PATH) -> list[dict[str, Any]]:
    """Читает books.csv и приводит строковые значения к нужным типам."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        return [
            {
                "title": row["Title"].strip(),
                "author": row["Author"].strip(),
                "pages": int(row["Pages"]),
                "genre": row["Genre"].strip(),
            }
            for row in reader
        ]


def load_users(path: Path = USERS_PATH) -> list[dict[str, Any]]:
    """Читает список пользователей из JSON."""
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def split_evenly(items: list[Any], parts: int) -> list[list[Any]]:
    """Делит список на parts частей, разница размеров не больше единицы."""
    if parts <= 0:
        raise ValueError("Количество частей должно быть положительным")

    base_size, remainder = divmod(len(items), parts)
    chunks: list[list[Any]] = []
    start = 0
    for index in range(parts):
        size = base_size + (1 if index < remainder else 0)
        chunks.append(items[start : start + size])
        start += size
    return chunks


def build_result(
    users: list[dict[str, Any]], books: list[dict[str, Any]]
) -> list[dict[str, Any]]:
    """Собирает итоговую структуру, не изменяя входные данные."""
    distribution = split_evenly(books, len(users))
    return [
        {
            "name": user["name"],
            "gender": user["gender"],
            "address": user["address"],
            "age": user["age"],
            "books": chunk,
        }
        for user, chunk in zip(users, distribution)
    ]


def validate_result(
    result: list[dict[str, Any]],
    users: list[dict[str, Any]],
    books: list[dict[str, Any]],
) -> None:
    """Проверяет инварианты результата перед записью файла."""
    assert len(result) == len(users), "Потерян пользователь"
    distributed = [book for user in result for book in user["books"]]
    assert len(distributed) == len(books), "Потеряна или продублирована книга"
    assert sorted(map(json.dumps, distributed)) == sorted(map(json.dumps, books)), (
        "Содержимое книг изменилось при распределении"
    )
    sizes = [len(user["books"]) for user in result]
    assert max(sizes) - min(sizes) <= 1, "Распределение неравномерное"


def main() -> None:
    books = load_books()
    users = load_users()
    result = build_result(users, books)
    validate_result(result, users, books)

    with open(RESULT_PATH, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(
        f"result.json: {len(result)} пользователей, "
        f"{len(books)} книг, "
        f"по {min(len(u['books']) for u in result)}–"
        f"{max(len(u['books']) for u in result)} книг на пользователя"
    )


if __name__ == "__main__":
    main()
