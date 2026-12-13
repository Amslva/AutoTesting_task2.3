import requests

def test_get_single_post():
    # Шаг 1: Формирование эндпоинта без хардкода
    base_url = "https://jsonplaceholder.typicode.com/"
    endpoint = f"{base_url}/posts/1"
    
    # Шаг 2: Выполнение запроса (Act)
    response = requests.get(endpoint)
    
    # Шаг 3: Проверка статус-кода и тела (Assert)
    assert response.status_code == 200
    
    data = response.json()
    assert data["id"] == 1
    assert "title" in data
