from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class AccountPage(BasePage):
    HEADER = (By.XPATH, "//h2[text()='My Account']")

    def __init__(self, driver):
        super().__init__(driver)

    def is_logged_in(self):
        return self.is_displayed(self.HEADER)
