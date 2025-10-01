import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from pages.search_page import SearchPage


@allure.feature("UI: Поиск")
@allure.story("NF-UI-006: Поиск по Enter")
def test_search_triggers_on_enter(browser):
    page = SearchPage(browser)
    page.open()
    page.accept_cookies()
    with allure.step("Вводим запрос и нажимаем Enter"):
        page.search_by_enter("книга")
    with allure.step("Проверяем, что URL содержит 'search' или 'labsearch'"):
        current_url = browser.current_url
        assert "search" in current_url or "labsearch" in current_url
    with allure.step("Проверяем, что появились карточки товаров"):
        WebDriverWait(browser, 10).until(
            EC.presence_of_element_located((By.CLASS_NAME, "product-card__link-mobile"))
        )
        results = browser.find_elements(By.CLASS_NAME, "product-card__link-mobile")
        assert len(results) > 0
