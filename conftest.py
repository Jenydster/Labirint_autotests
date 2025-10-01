import pytest
import requests
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

# --- UI: фикстура для браузера ---
@pytest.fixture(scope="function")
def browser():
    """
    Фикстура для запуска браузера Chrome.
    Возвращает экземпляр WebDriver.
    """
    options = Options()
    options.add_argument("--start-maximized")
    # options.add_argument("--headless")  # Раскомментируй для headless-режима
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")

    driver = webdriver.Chrome(options=options)
    yield driver
    driver.quit()

# --- API: фикстура для requests.Session ---
@pytest.fixture(scope="function")
def api_session():
    """
    Фикстура для API-сессии с базовыми заголовками.
    Удобна для повторного использования в API-тестах.
    """
    session = requests.Session()
    session.headers.update({
        "User-Agent": "PostmanRuntime/7.32.3",
        "Referer": "https://www.labirint.ru"
    })
    yield session
    session.close()
