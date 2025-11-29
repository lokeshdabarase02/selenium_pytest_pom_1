from selenium import webdriver
from selenium.webdriver.chrome.service import Service as ChromeService
from selenium.webdriver.firefox.service import Service as FirefoxService
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
import yaml

def load_config():
    return yaml.safe_load(open("./config/config.yaml"))

class DriverFactory:
    def __init__(self, browser=None):
        cfg = load_config()
        self.browser = browser or cfg.get("browser", "chrome")
        self.headless = cfg.get("headless", False)
        self.implicit_wait = cfg.get("implicit_wait", 5)
        self.page_load_timeout = cfg.get("page_load_timeout", 30)

    def get_driver(self):
        if self.browser.lower() == "chrome":
            options = webdriver.ChromeOptions()
            if self.headless:
                options.add_argument("--headless=new")
                options.add_argument("--window-size=1920,1080")
            options.add_argument("--disable-gpu")
            options.add_argument("--no-sandbox")
            service = ChromeService(ChromeDriverManager().install())
            driver = webdriver.Chrome(service=service, options=options)

        elif self.browser.lower() in ("firefox", "ff"):
            options = webdriver.FirefoxOptions()
            if self.headless:
                options.headless = True
            service = FirefoxService(GeckoDriverManager().install())
            driver = webdriver.Firefox(service=service, options=options)

        else:
            raise ValueError(f"Browser '{self.browser}' is not supported")

        driver.implicitly_wait(self.implicit_wait)
        driver.set_page_load_timeout(self.page_load_timeout)
        driver.maximize_window()
        return driver
