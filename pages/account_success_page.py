from selenium.webdriver.common.by import By
from pages.base_page import BasePage

class AccountSuccessPage(BasePage):
    successmessege=(By.XPATH,"//h1[text()='Your Account Has Been Created!']")

    def __init__(self,driver):
        super().__init__(driver)

    def is_register_successfully(self):
        return self.is_displayed(self.successmessege)
