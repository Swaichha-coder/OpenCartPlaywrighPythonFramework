import pytest
import time
from playwright.sync_api import expect
from pages.home_page import HomePage
from pages.login_page import LoginPage
from pages.my_account_page import MyAccountPage
from config import Config

@pytest.mark.login
def test_invalidlogin(page):
    Home_page =HomePage(page)
    Login_page =LoginPage(page)


    Home_page.click_my_account()
    Home_page.click_login()
    Login_page.set_email(Config.invalid_email)
    Login_page.set_password(Config.invalid_password)
    Login_page.click_login()
    expect(Login_page.txt_error_message).to_be_visible(timeout=3000)

@pytest.mark.regression
def test_valid_login(page):
    Home_page = HomePage(page)
    Login_page = LoginPage(page)
    MyAccount_Page = MyAccountPage(page)

    Home_page.click_my_account()
    Home_page.click_login()
    Login_page.set_email(Config.email)
    Login_page.set_password(Config.password)
    Login_page.click_login()
    page.wait_for_timeout(5000)
    expect(MyAccount_Page.get_my_account_page_heading()).to_be_visible(timeout=3000)



