import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..')))
import allure
from pages.search_page import SearchPage

@allure.feature("UI: Поведение форм")
@allure.story("NF-UI-011: Кнопка поиска неактивна при пустом поле")
def test_search_button_disabled_on_empty_input(browser):
    page = SearchPage(browser)
    page.open()
    page.accept_cookies()
    with allure.step("Очищаем поле ввода и проверяем состояние кнопки"):
        page.clear_search_input()
        assert page.is_search_button_disabled()
