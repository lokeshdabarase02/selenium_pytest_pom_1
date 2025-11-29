from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class LoginPage(BasePage):
    EMAIL = (By.ID, "input-email")
    PASSWORD = (By.ID, "input-password")
    LOGIN_BTN = (By.XPATH, "//input[@value='Login']")
    WARNING = (By.XPATH, "//div[contains(@class,'alert-danger')]")

    def __init__(self, driver):
        super().__init__(driver)

    def login(self, email, password):
        self.type(self.EMAIL, email)
        self.type(self.PASSWORD, password)
        self.click(self.LOGIN_BTN)

    def get_warning(self):
        return self.get_text(self.WARNING)
