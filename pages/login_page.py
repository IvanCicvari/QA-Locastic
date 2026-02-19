# pages/login_page.py
from playwright.sync_api import Page, expect
from pages.base_page import BasePage

class LoginPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)
        self.email_input = page.get_by_role("textbox", name="Email Address")
        self.password_input = page.get_by_role("textbox", name="Password")
        self.remember_me = page.get_by_role("checkbox", name="Remember Me")
        self.login_button = page.get_by_role("button", name="Login")
        self.forgot_link = page.get_by_role("link", name="Forgot Password?")
        self.create_account_link = page.get_by_role("link", name="Create New Account")
        self.dashboard_homepage = page.get_by_role("heading", name="Welcome, Ivan!")

    def login(self, email: str, password: str, remember=False):
        self.email_input.fill(email)
        expect(self.email_input).to_have_value(email)
        self.password_input.fill(password)
        expect(self.password_input).to_have_value(password)
        if remember:
            self.remember_me.check()
        else:
            self.remember_me.uncheck()
        self.login_button.click()
        self.page.wait_for_load_state("networkidle")

    def check_remember_me(self, check=True):
        if check:
            self.remember_me.check()
        else:
            self.remember_me.uncheck()

    def click_forgot_password(self):
        self.forgot_link.click()
        self.page.wait_for_load_state("networkidle")

    def click_create_account(self):
        self.create_account_link.click()
        self.page.wait_for_load_state("networkidle")
    def click_login(self):
        self.login_button.click()
        self.page.wait_for_load_state("networkidle")

