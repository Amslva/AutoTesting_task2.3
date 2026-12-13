from faker import Faker

from assertions import Assertions
from base_case import BaseCase


class TestDynamicData(BaseCase):
    def test_create_user_post_with_faker(self):
        # Инициализируем генератор Faker с поддержкой русской локали
        fake = Faker("ru_RU")

        # ЗАДАНИЕ 7: динамический payload для POST-запроса
        payload = {
            "title": fake.unique.name(),
            "body": fake.text(),
            "userId": 99,
        }

        endpoint = f"{self.base_url}/posts"
        # Отправляем сгенерированное тело в POST-запросе к API
        response = self.session.post(endpoint, json=payload)

        # Валидируем создание сущности (статус 201 Created для POST операций)
        Assertions.assert_code_status(response, 201)
        Assertions.assert_json_has_key(response, "id")

        # Логируем сгенерированные данные, защищая фреймворк от "Faker Seed Amnesia"
        print(f"\n[Faker Log] Успешно создан пост. Сгенерированный Title: {payload['title']}")
