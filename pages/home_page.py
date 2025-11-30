from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class HomePage(BasePage):
    MY_ACCOUNT = (By.XPATH, "//span[text()='My Account']")
    LOGIN = (By.LINK_TEXT, "Login")
    REGISTER = (By.LINK_TEXT, "Register")

    def __init__(self, driver):
        super().__init__(driver)

    def go_to_login(self):
        self.click(self.MY_ACCOUNT)
        self.click(self.LOGIN)

    def go_to_register(self):
        self.click(self.MY_ACCOUNT)
        self.click(self.REGISTER)
