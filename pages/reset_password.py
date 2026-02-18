# pages/reset_password_page.py
from playwright.sync_api import Page, expect
from pages.base_page import BasePage  # Assuming you have a BasePage

class ResetPasswordPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)


