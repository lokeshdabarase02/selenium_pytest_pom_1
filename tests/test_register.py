import pytest

from pages.account_success_page import AccountSuccessPage
from pages.home_page import HomePage
from pages.register_page import RegisterPage
from utilities.helpers import read_json
from utilities.logger import get_logger

logger = get_logger("test_register")

def test_valid_register(driver):
    creds = read_json("./test_data/credentials.json")
    user = creds["valid_user"]

    home = HomePage(driver)
    home.go_to_register()

    register = RegisterPage(driver)
    register.register(user["firstName"], user["lastName"],user["email"],
                      user["telephone"],user["password"],user["confirmpassword"])

    registersuccess = AccountSuccessPage(driver)
    assert registersuccess.is_register_successfully()

def test_invalid_register(driver):
    creds = read_json("./test_data/credentials.json")
    user = creds["valid_user"]

    home = HomePage(driver)
    home.go_to_register()

    register = RegisterPage(driver)
    register.register(user["firstName"], user["lastName"],user["email"],
                      user["telephone"],user["password"],user["confirmpassword"])

    Warning = RegisterPage(driver)
    assert Warning.get_warning()