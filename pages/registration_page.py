
from playwright.sync_api import Page, expect
from pages.base_page import BasePage

class RegistrationPage(BasePage):
    def __init__(self, page: Page):
        super().__init__(page)

        self.heading = page.get_by_role("heading", name="Create Account")

        self.first_name_label = page.get_by_text("First Name")
        self.first_name_textbox = page.get_by_role("textbox", name="First Name")

        self.last_name_label = page.get_by_text("Last Name")
        self.last_name_textbox = page.get_by_role("textbox", name="Last Name")

        self.email_label = page.get_by_text("Email Address")
        self.email_textbox = page.get_by_role("textbox", name="Email")

        self.phone_number_label = page.get_by_text("Phone Number")
        self.phone_number_textbox = page.get_by_role("textbox", name="Phone Number")

        self.street_address_label = page.get_by_text("Street Address")
        self.street_address_textbox = page.get_by_role("textbox", name="Street Address")

        self.city_label = page.get_by_text("City")
        self.city_textbox = page.get_by_role("textbox", name="City")

        self.zip_code_label = page.get_by_text("ZIP Code")
        self.zip_code_textbox = page.get_by_role("textbox", name="ZIP Code")
        
        self.password_label = page.get_by_text("Password", exact=True)
        self.password_textbox = page.get_by_role("textbox", name="Password", exact=True)

        self.confirm_password_label = page.get_by_text("Confirm Password", exact=True)
        self.confirm_password_textbox = page.get_by_role("textbox", name="Confirm Password", exact=True)

        self.terms_and_conditions_text = page.get_by_text("I agree to the Terms and")
        self.terms_and_conditions_checkbox = page.get_by_role("checkbox",name="I agree to the Terms and")

        self.newsletter_text = page.get_by_text("Subscribe to newsletter")
        self.newsletter_checkbox = page.get_by_role("checkbox", name="Subscribe to newsletter")


        self.register_button = page.get_by_role("button", name="Create Account")
        self.already_have_an_account_text = page.get_by_text("Already have an account? Login")




    def register(
        self,
        first_name="",
        last_name="",
        email="",
        phone="",
        street="",
        city="",
        zip_code="",
        password="",
        confirm="",
        accept_terms=False,
        subscribe_newsletter=False
    ):
        if first_name:
            self.first_name_textbox.fill(first_name)
        if last_name:
            self.last_name_textbox.fill(last_name)
        if email:
            self.email_textbox.fill(email)
        if phone:
            self.phone_number_textbox.fill(phone)
        if street:
            self.street_address_textbox.fill(street)
        if city:
            self.city_textbox.fill(city)
        if zip_code:
            self.zip_code_textbox.fill(zip_code)
        if password:
            self.password_textbox.fill(password)
        if confirm:
            self.confirm_password_textbox.fill(confirm)

        if accept_terms:
            self.terms_and_conditions_checkbox.check()

        if subscribe_newsletter:
            self.newsletter_checkbox.check()

        # 🚨 Always click Register
        self.register_button.click()


        