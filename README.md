# AutoTesting — задание 2.3

Практика по CI/CD и Allure: API-тесты на `jsonplaceholder.typicode.com`, JUnit-отчёт,
Allure-результаты и параллельный запуск через `pytest-xdist`.

## Состав

```
.
├─ .github/workflows/tests.yml   # CI: pytest + артефакты
├─ .gitignore
├─ pytest.ini
├─ requirements.txt
├─ base_case.py                  # базовый класс с сессией
├─ assertions.py                 # слой проверок
├─ api_data.py                   # данные для API-тестов
├─ build_result.py               # доп. задание: сборка result.json
├─ catalog_books.csv             # данные для DDT-CSV
├─ user_matrix.json              # данные для DDT-JSON
├─ result.json                   # результат доп. задания
├─ config/                       # dev/stage окружения
├─ tests/                        # 7 файлов, 23 теста
└─ v3/                           # books.csv, users.json
```

## Запуск

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt

# последовательно + JUnit + Allure
pytest -v --junitxml=report.xml --alluredir=allure-results

# параллельно
pytest -n 2 -v --junitxml=report-parallel.xml --alluredir=allure-results-parallel

# HTML-отчёт Allure (нужен Allure CLI)
allure generate allure-results -o allure-report --clean
allure open allure-report
```

## CI

`.github/workflows/tests.yml` запускается на push и pull request: ставит зависимости,
прогоняет pytest, затем всегда (даже при падении) загружает `report.xml` и `allure-results/`
как артефакт `test-results`.
