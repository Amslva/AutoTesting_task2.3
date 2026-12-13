from api_data import PATCH_PAYLOAD, POST_ID, POST_PAYLOAD, PUT_PAYLOAD
from assertions import Assertions
from base_case import BaseCase


class TestApiLifecycle(BaseCase):
    def test_get_method(self):
        url = f"{self.base_url}/posts/{POST_ID}"
        # ЗАДАНИЕ 5: GET-запрос через сессию базового класса
        response = self.session.get(url)
        Assertions.assert_code_status(response, 200)

    def test_post_method(self):
        url = f"{self.base_url}/posts"
        response = self.session.post(url, json=POST_PAYLOAD)
        # ЗАДАНИЕ 6: ожидаемый статус-код для POST
        Assertions.assert_code_status(response, 201)
        Assertions.assert_json_has_key(response, "id")

    def test_put_method(self):
        url = f"{self.base_url}/posts/{POST_ID}"
        response = self.session.put(url, json=PUT_PAYLOAD)
        Assertions.assert_code_status(response, 200)

    def test_patch_method(self):
        url = f"{self.base_url}/posts/{POST_ID}"
        response = self.session.patch(url, json=PATCH_PAYLOAD)
        Assertions.assert_code_status(response, 200)

    def test_delete_method(self):
        url = f"{self.base_url}/posts/{POST_ID}"
        response = self.session.delete(url)
        Assertions.assert_code_status(response, 200)
