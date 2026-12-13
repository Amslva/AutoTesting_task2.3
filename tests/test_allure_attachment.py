import allure

from assertions import Assertions
from base_case import BaseCase


@allure.feature("Отчётность")
@allure.story("Вложения в Allure")
class TestAllureAttachments(BaseCase):
    @allure.title("Создание поста с вложением payload и ответа в отчёт")
    def test_create_post_with_attachment(self):
        payload = {"title": "allure demo", "body": "attachment", "userId": 7}

        with allure.step("Отправить POST /posts"):
            response = self.session.post(f"{self.base_url}/posts", json=payload)

        with allure.step("Приложить данные запроса и ответа"):
            allure.attach(
                str(payload),
                name="request-payload",
                attachment_type=allure.attachment_type.JSON,
            )
            allure.attach(
                response.text,
                name="response-body",
                attachment_type=allure.attachment_type.JSON,
            )

        Assertions.assert_code_status(response, 201)
        Assertions.assert_json_has_key(response, "id")
