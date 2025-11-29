import pytest
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.account_page import AccountPage
from utilities.helpers import read_json
from utilities.logger import get_logger

logger = get_logger("test_login")

def test_valid_login(driver):
    creds = read_json("./test_data/credentials.json")
    user = creds["valid_user"]

    home = HomePage(driver)
    home.go_to_login()

    login = LoginPage(driver)
    login.login(user["email"], user["password"])

    account = AccountPage(driver)
    assert account.is_logged_in()

@pytest.mark.regression
def test_invalid_login(driver):
    creds = read_json("./test_data/credentials.json")
    user = creds["invalid_user"]

    home = HomePage(driver)
    home.go_to_login()

    login = LoginPage(driver)
    login.login(user["email"], user["password"])

    assert "Warning" in login.get_warning()
