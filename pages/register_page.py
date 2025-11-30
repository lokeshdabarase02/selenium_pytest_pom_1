from selenium.webdriver.common.by import By
from pages.base_page import BasePage


class RegisterPage(BasePage):
    FIRSTNAME = (By.ID, "input-firstname")
    LASTNAME = (By.ID, "input-lastname")
    EMAIL = (By.ID, "input-email")
    TELEPHONE = (By.ID, "input-telephone")
    PASSWORD = (By.ID, "input-password")
    PASSWORDCONFIRM = (By.ID, "input-confirm")
    PRIVACYPOLICY = (By.XPATH, "//input[@name='agree']")
    CONTINUE = (By.XPATH, "//input[contains(@class,'btn btn-primary')]")
    WARNING = (By.XPATH, "//div[text()='Warning: E-Mail Address is already registered!']")


    def __init__(self, driver):
        super().__init__(driver)

    def register(self,firstname,lastname,email,telephone,password,confirmpassword):
        self.type(self.FIRSTNAME,firstname)
        self.type(self.LASTNAME,lastname)
        self.type(self.EMAIL,email)
        self.type(self.TELEPHONE,telephone)
        self.type(self.PASSWORD,password)
        self.type(self.PASSWORDCONFIRM,confirmpassword)
        self.click(self.PRIVACYPOLICY)
        self.click(self.CONTINUE)

    def get_warning(self):
        return self.get_text(self.WARNING)


