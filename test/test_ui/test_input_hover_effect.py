import allure
from pages.search_page import SearchPage

@allure.feature("UI: Формы")
@allure.story("NF-UI-005: Наведение на поле ввода")
def test_input_hover_effect(browser):
    page = SearchPage(browser)
    page.open()
    page.accept_cookies()
    with allure.step("Наводим курсор на поле ввода"):
        assert page.search_input_has_hover_effect()
