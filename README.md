# Selenium Pytest POM - Demo

## Setup

1. Clone repository
2. `python -m venv venv` (optional)
3. `pip install -r requirements.txt`

## Run tests

- Single process:

  ```bash
  pytest -q
  ```

- Generate pytest-html report:

  ```bash
  pytest -q --html=reports/report.html
  ```

- Parallel execution (4 workers) + HTML report:

  ```bash
  pytest -q -n 4 --html=reports/report.html
  ```

- Allure (if you install Allure and want allure results):

  ```bash
  pytest -q --alluredir=reports/allure-results
  # then generate report using allure commandline
  allure serve reports/allure-results
  ```

## Notes
- Logs are stored in `logs/`
- Screenshots will be stored in `reports/screenshots/` on failure
