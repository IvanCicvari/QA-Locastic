# pages/reset_password_page.py
from playwright.sync_api import Page, expect
from pages.base_page import BasePage  # Assuming you have a BasePage

class ResetPasswordPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

        self.email_input = page.get_by_role("textbox", name="Email Address")
        self.security_question = page.get_by_label("Security Question (Optional)")
        self.security_answer = page.get_by_role("textbox", name="Security Answer")

        self.send_reset_link_button = page.get_by_role("button", name="Send Reset Link")
        self.create_account_link = page.get_by_role("link", name="Create New Account")
        self.back_to_login_link = page.get_by_role("link", name="Back to Login")

        self.login_heading = page.get_by_role("heading", name="Welcome Back")

    def select_security_question(self, value):
        self.security_question.select_option(value)

    def submit_reset(self):
        self.send_reset_link_button.click()