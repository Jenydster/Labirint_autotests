import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
import allure
from pages.search_page import SearchPage


@allure.feature("UI: Навигация")
@allure.story("NF-UI-005: Логотип ведет на главную")
def test_logo_redirects_to_home(browser):
    page = SearchPage(browser)
    page.open()
    page.accept_cookies()
    with allure.step("Кликаем по логотипу"):
        page.click_logo()
    with allure.step("Проверяем, что открылась главная страница"):
        assert page.is_homepage_opened()
