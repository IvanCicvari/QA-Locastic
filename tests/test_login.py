from pages.login_page import LoginPage
from utils.test_data import VALID_EMAIL, VALID_PASSWORD, INVALID_EMAIL
from utils.links import FORGETPASSWORDNPAGE, LOGINPAGE, REGISTRATIONPAGE
from playwright.sync_api import expect
from pages.base_page import BasePage


def test_open_login_page(page):
    login = LoginPage(page)
    login.navigate_to(LOGINPAGE)
    expect(page.get_by_role("heading", name="Welcome Back")).to_be_visible()

def test_login_success(page):
    login = LoginPage(page)
    login.navigate_to(LOGINPAGE)
    login.login(VALID_EMAIL, VALID_PASSWORD)
    assert "/dashboard" in page.url

def test_remember_me_checkbox(page):
    login = LoginPage(page)
    login.navigate_to(LOGINPAGE)
    login.check_remember_me(True)
    expect(login.remember_me).to_be_checked()
    login.check_remember_me(False)
    expect(login.remember_me).not_to_be_checked()

def test_forgot_password_link(page):
    login = LoginPage(page)
    login.navigate_to(LOGINPAGE)
    login.click_forgot_password()
    expect(page.get_by_text("Reset Your Password")).to_be_visible()

def test_create_new_account_link(page):
    login = LoginPage(page)
    login.navigate_to(LOGINPAGE)
    login.click_create_account()
    assert REGISTRATIONPAGE in page.url
