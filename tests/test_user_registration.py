import pytest
from pages.home_page import HomePage
from pages.registration_page import RegistrationPage
from utils.random_data_util import RandomDataUtil
from playwright.sync_api import expect

def test_user_registration(page):
    home_page=HomePage(page)
    registration_page=RegistrationPage(page)

    home_page.click_my_account()
    home_page.click_register()

    random_data = RandomDataUtil()

    registration_page.set_first_name(random_data.get_first_name())
    registration_page.set_last_name(random_data.get_last_name())
    registration_page.set_email(random_data.get_email())
    registration_page.set_telephone(random_data.get_phone_number())
    password = random_data.get_password()
    registration_page.set_password(password)
    registration_page.set_confirm_password(password)
    registration_page.set_privacy_policy()
    registration_page.click_continue()
    confirmationmsg=registration_page.get_confirmation_msg()

    expect(confirmationmsg).to_have_text("Your Account Has Been Created!")
