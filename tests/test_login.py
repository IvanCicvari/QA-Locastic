from pages.login_page import LoginPage
from utils.test_data import VALID_EMAIL, VALID_PASSWORD, INVALID_EMAIL
from utils.links import FORGETPASSWORDNPAGE, LOGINPAGE, REGISTRATIONPAGE,DASHBOARD
from playwright.sync_api import expect
from utils.helper import expect_alert,expect_visible


def test_open_login_page(browser_page):
    login = LoginPage(browser_page)
    login.navigate_to(LOGINPAGE)
    expect(browser_page.get_by_role("heading", name="Welcome Back")).to_be_visible()

def test_login_success(browser_page):
    login = LoginPage(browser_page)
    login.navigate_to(LOGINPAGE)
    login.login(VALID_EMAIL, VALID_PASSWORD)
    login.click_login()
    assert DASHBOARD in browser_page.url
    expect_visible(login.dashboard_homepage,"We need to se dashboard homepage")
    

def test_remember_me_checkbox(browser_page):
    login = LoginPage(browser_page)
    login.navigate_to(LOGINPAGE)
    login.check_remember_me(True)
    expect(login.remember_me).to_be_checked()
    login.check_remember_me(False)
    expect(login.remember_me).not_to_be_checked()

def test_forgot_password_link(browser_page):
    login = LoginPage(browser_page)
    login.navigate_to(LOGINPAGE)
    login.click_forgot_password()
    expect(browser_page.get_by_text("Reset Your Password")).to_be_visible()

def test_create_new_account_link(browser_page):
    login = LoginPage(browser_page)
    login.navigate_to(LOGINPAGE)
    login.click_create_account()
    assert REGISTRATIONPAGE in browser_page.url
