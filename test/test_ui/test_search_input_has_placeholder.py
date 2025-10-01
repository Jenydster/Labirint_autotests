import allure
from selenium.webdriver.common.by import By
from pages.search_page import SearchPage

@allure.feature("UI: Поиск")
@allure.story("NF-UI-009: Placeholder в поле поиска")
def test_search_input_has_placeholder(browser):
    page = SearchPage(browser)
    page.open()
    page.accept_cookies()
    with allure.step("Проверяем placeholder в поле поиска"):
        input_field = browser.find_element(By.ID, "search-field")
        placeholder = input_field.get_attribute("placeholder")
        assert placeholder == "Поиск по Лабиринту"
