import json
import os

import pytest
import requests


class BaseCase:
    @pytest.fixture(autouse=True)
    def setup(self):
        # ЗАДАНИЕ 1: читаем стенд из переменной окружения, по умолчанию stage
        env = os.getenv("TEST_ENV", "stage")

        # ЗАДАНИЕ 2: строим путь к конфигу выбранного стенда
        config_path = os.path.join("config", f"{env}_config.json")

        # Чтение конфигурационного файла
        with open(config_path, "r", encoding="utf-8") as f:
            config = json.load(f)

        # Запись базового URL в свойства класса
        self.base_url = config["base_url"]
        self.env = env

        # ЗАДАНИЕ 3: единая сессия requests для сквозного удержания состояния
        self.session = requests.Session()

        # Добавление технического заголовка среды
        self.session.headers.update({"X-Environment": env})

        yield

        # Teardown: закрываем сессию и освобождаем соединения
        self.session.close()
