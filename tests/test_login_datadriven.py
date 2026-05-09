import os
import pytest

from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.my_account_page import MyAccountPage
from playwright.sync_api import expect
from utils.data_reader_util import read_json_data

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

json_path = os.path.join(BASE_DIR, "testdata", "logindata.json")

json_data = read_json_data(json_path)

print(json_data)


@pytest.mark.parametrize(
    "testName,email,password,expected",
    json_data
)
def test_login_data_driven(
        testName,
        email,
        password,
        expected,
        page):

    home_page = HomePage(page)
    login_page = LoginPage(page)
    my_account = MyAccountPage(page)

    home_page.click_my_account()
    home_page.click_login()

    login_page.set_email(email)
    login_page.set_password(password)
    login_page.click_login()

    if expected == "success":
        expect(
            my_account.get_my_account_page_heading()
        ).to_be_visible(timeout=3000)

    else:
        expect(
            login_page.txt_error_message
        ).to_be_visible(timeout=3000)