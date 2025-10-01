from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver

class MainPage:
    def __init__(self, driver: WebDriver):
        self.driver = driver

    def open(self):
        self.driver.get("https://www.labirint.ru")

    def get_logo(self):
        return self.driver.find_element(By.CLASS_NAME, "b-header-b-logo-e-logo")

    def get_search_field(self):
        return self.driver.find_element(By.ID, "search-field")

    def get_modal_close_area(self):
        return self.driver.find_element(By.CLASS_NAME, "modal__overlay")

    def get_hover_buttons(self):
        return self.driver.find_elements(By.CLASS_NAME, "buy-link")
