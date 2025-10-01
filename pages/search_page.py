from selenium.webdriver.common.by import By
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.keys import Keys


class SearchPage:
    """
    PageObject для страницы поиска на Labirint.ru
    """

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.url = "https://www.labirint.ru"

    # --- Элементы ---
    SEARCH_INPUT = (By.ID, "search-field")
    SEARCH_BUTTON = (By.CLASS_NAME, "b-header-b-search-e-srch-icon")
    LOGO = (By.CLASS_NAME, "b-header-b-logo-e-logo")
    COOKIE_ACCEPT_BUTTON = (By.CSS_SELECTOR, ".cookie-policy__button.js-cookie-policy-agree")

    # --- Методы страницы ---
    def open(self) -> None:
        self.driver.get(self.url)

    def accept_cookies(self) -> None:
        try:
            button = self.driver.find_element(*self.COOKIE_ACCEPT_BUTTON)
            if button.is_displayed():
                button.click()
        except:
            pass

    def clear_search_input(self) -> None:
        input_field = self.driver.find_element(*self.SEARCH_INPUT)
        input_field.clear()

    def search_by_enter(self, query: str) -> None:
        input_field = self.driver.find_element(*self.SEARCH_INPUT)
        input_field.send_keys(query + Keys.ENTER)

    def search_input_has_hover_effect(self) -> bool:
        wrapper = self.driver.find_element(By.CLASS_NAME, "b-search-e-input-wrapper")
        before = wrapper.value_of_css_property("opacity")
        ActionChains(self.driver).move_to_element(wrapper).perform()

        WebDriverWait(self.driver, 5).until(
            lambda driver: wrapper.value_of_css_property("opacity") != before
        )

        after = wrapper.value_of_css_property("opacity")
        return before != after

    def click_logo(self) -> None:
        self.driver.find_element(*self.LOGO).click()

    def is_homepage_opened(self) -> bool:
        return "labirint.ru" in self.driver.current_url

    def is_search_button_disabled(self) -> bool:
        button = self.driver.find_element(By.CLASS_NAME, "b-header-b-search-e-btn")
        cursor = button.value_of_css_property("cursor")
        opacity = button.value_of_css_property("opacity")
        return cursor != "pointer" or float(opacity) < 0.5
