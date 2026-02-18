# tests/test_registration.py
from playwright.sync_api import expect
from pages.registration_page import RegistrationPage
from utils.test_data import VALID_EMAIL, VALID_PASSWORD
from utils.links import REGISTRATIONPAGE
from utils.helper import expect_alert, expect_visible


def test_registration_page_elements(page):
    """Verify that all important elements exist on the registration page"""
    reg = RegistrationPage(page)
    reg.page.goto(REGISTRATIONPAGE)
    reg.page.wait_for_load_state("networkidle")
    # Headings and labels
    expect_visible(reg.heading)
    expect_visible(reg.first_name_label,"Heading 'Create Account' should be visible")
    expect_visible(reg.first_name_textbox,"Heading 'Create Account' should be visible")
    expect_visible(reg.last_name_label,"Textbox for 'First Name' should be visible")
    expect_visible(reg.last_name_textbox,"Label 'Last Name' should be visible")
    expect_visible(reg.email_label,"Textbox for 'Last Name' should be visible")
    expect_visible(reg.email_textbox,"Label 'Email Address' should be visible")
    expect_visible(reg.phone_number_label,"Textbox for 'Email Address' should be visible")
    expect_visible(reg.phone_number_textbox,"Label 'Phone Number' should be visible")
    expect_visible(reg.street_address_label, "Textbox for 'Phone Number' should be visible")
    expect_visible(reg.street_address_textbox,"Label 'Street Address' should be visible")
    expect_visible(reg.city_label,"Textbox for 'Street Address' should be visible")
    expect_visible(reg.city_textbox,"Label 'City' should be visible")
    expect_visible(reg.zip_code_label,"Textbox for 'City' should be visible")
    expect_visible(reg.zip_code_textbox,"Label 'ZIP Code' should be visible")
    expect_visible(reg.password_label,"Label 'Password' should be visible")
    expect_visible(reg.password_textbox,"Textbox for 'Password' should be visible")
    expect_visible(reg.confirm_password_label, "Label 'Confirm Password' should be visible")
    expect_visible(reg.confirm_password_textbox, "Textbox for 'Confirm Password' should be visible")

    
    # Terms, newsletter, buttons, links
    expect_visible(reg.terms_and_conditions_text, "Text 'I agree to the Terms and Conditions' should be visible")
    expect_visible(reg.terms_and_conditions_checkbox, "Checkbox for accepting Terms and Conditions should be visible")
    expect_visible(reg.newsletter_text, "Text 'Subscribe to newsletter' should be visible")
    expect_visible(reg.newsletter_checkbox, "Checkbox for newsletter subscription should be visible")
    expect_visible(reg.register_button, "Button 'Register' should be visible")
    expect_visible(reg.already_have_an_account_text, "Link 'Already have an account? Login' should be visible")


def test_registration_success(page):
    reg = RegistrationPage(page)
    reg.page.goto(REGISTRATIONPAGE)

    reg.register(
        first_name="Ivan",
        last_name="Cicvaric",
        email=VALID_EMAIL,
        phone="123456789",
        street="Main Street 1",
        city="Zagreb",
        zip_code="10000",
        password=VALID_PASSWORD,
        confirm=VALID_PASSWORD,
        accept_terms=True,
        subscribe_newsletter=True
    )
    reg.register_button.click()
    # Check success message
    success_message = page.get_by_text("Registration Successful")
    expect_visible(success_message, "Registration success message should be visible")


def test_missing_first_name(page):
    reg = RegistrationPage(page)
    reg.page.goto(REGISTRATIONPAGE)
    reg.register(
        first_name="",
        last_name="Cicvaric",
        email=VALID_EMAIL,
        phone="123456789",
        street="Main Street 1",
        city="Zagreb",
        zip_code="10000",
        password=VALID_PASSWORD,
        confirm=VALID_PASSWORD
    )
    expect_alert(page, "First Name is required")

def test_missing_last_name(page):
    reg = RegistrationPage(page)
    reg.page.goto(REGISTRATIONPAGE)
    reg.register(
        first_name="Ivan",
        last_name="",
        email=VALID_EMAIL,
        phone="123456789",
        street="Main Street 1",
        city="Zagreb",
        zip_code="10000",
        password=VALID_PASSWORD,
        confirm=VALID_PASSWORD
    )
    expect_alert(page, "Last Name is required")

def test_missing_email(page):
    reg = RegistrationPage(page)
    reg.page.goto(REGISTRATIONPAGE)
    reg.register(
        first_name="Ivan",
        last_name="Cicvaric",
        email="",
        phone="123456789",
        street="Main Street 1",
        city="Zagreb",
        zip_code="10000",
        password=VALID_PASSWORD,
        confirm=VALID_PASSWORD
    )
    expect_alert(page, "Email is required")

def test_missing_password(page):
    reg = RegistrationPage(page)
    reg.page.goto(REGISTRATIONPAGE)
    reg.register(
        first_name="Ivan",
        last_name="Cicvaric",
        email=VALID_EMAIL,
        phone="123456789",
        street="Main Street 1",
        city="Zagreb",
        zip_code="10000",
        password="",
        confirm=""
    )
    expect_alert(page, "Password is required")

def test_password_mismatch(page):
    reg = RegistrationPage(page)
    reg.page.goto(REGISTRATIONPAGE)
    reg.register(
        first_name="Ivan",
        last_name="Cicvaric",
        email=VALID_EMAIL,
        phone="123456789",
        street="Main Street 1",
        city="Zagreb",
        zip_code="10000",
        password=VALID_PASSWORD,
        confirm="WrongPassword123!"
    )
    expect_alert(page, "Passwords do not match")

def test_missing_terms_checkbox(page):
    reg = RegistrationPage(page)
    reg.page.goto(REGISTRATIONPAGE)
    reg.register(
        first_name="Ivan",
        last_name="Cicvaric",
        email=VALID_EMAIL,
        phone="123456789",
        street="Main Street 1",
        city="Zagreb",
        zip_code="10000",
        password=VALID_PASSWORD,
        confirm=VALID_PASSWORD,
        accept_terms=False  
    )
    expect_alert(page, "You must accept the Terms and Conditions")


def test_registration_without_phone_and_zip(page):
    reg = RegistrationPage(page)
    reg.page.goto(REGISTRATIONPAGE)
    reg.register(
        first_name="Ivan",
        last_name="Cicvaric",
        email=VALID_EMAIL,
        phone="",
        street="Main Street 1",
        city="Zagreb",
        zip_code="",
        password=VALID_PASSWORD,
        confirm=VALID_PASSWORD,
        accept_terms=True
    )
    reg.register_button.click()
    success_message = page.get_by_text("Registration Successful")
    expect_visible(success_message, "Registration should succeed without phone/ZIP")
def test_invalid_email_format(page):
    reg = RegistrationPage(page)
    reg.page.goto(REGISTRATIONPAGE)
    reg.register(
        first_name="Ivan",
        last_name="Cicvaric",
        email="invalid-email",
        phone="123456789",
        street="Main Street 1",
        city="Zagreb",
        zip_code="10000",
        password=VALID_PASSWORD,
        confirm=VALID_PASSWORD
    )
    expect_alert(page, "Invalid email address")

def test_invalid_phone_format(page):
    reg = RegistrationPage(page)
    reg.page.goto(REGISTRATIONPAGE)
    reg.register(
        first_name="Ivan",
        last_name="Cicvaric",
        email=VALID_EMAIL,
        phone="abcd123",
        street="Main Street 1",
        city="Zagreb",
        zip_code="10000",
        password=VALID_PASSWORD,
        confirm=VALID_PASSWORD
    )
    expect_alert(page, "Invalid phone number")

def test_invalid_zip_format(page):
    reg = RegistrationPage(page)
    reg.page.goto(REGISTRATIONPAGE)
    reg.register(
        first_name="Ivan",
        last_name="Cicvaric",
        email=VALID_EMAIL,
        phone="123456789",
        street="Main Street 1",
        city="Zagreb",
        zip_code="ABCD",
        password=VALID_PASSWORD,
        confirm=VALID_PASSWORD
    )
    expect_alert(page, "Invalid ZIP code")

def test_short_password(page):
    reg = RegistrationPage(page)
    reg.page.goto(REGISTRATIONPAGE)
    reg.register(
        first_name="Ivan",
        last_name="Cicvaric",
        email=VALID_EMAIL,
        phone="123456789",
        street="Main Street 1",
        city="Zagreb",
        zip_code="10000",
        password="123",
        confirm="123"
    )
    expect_alert(page, "Password must be at least 4 characters")

def test_registration_without_newsletter(page):
    reg = RegistrationPage(page)
    reg.page.goto(REGISTRATIONPAGE)
    reg.register(
        first_name="Ivan",
        last_name="Cicvaric",
        email=VALID_EMAIL,
        phone="123456789",
        street="Main Street 1",
        city="Zagreb",
        zip_code="10000",
        password=VALID_PASSWORD,
        confirm=VALID_PASSWORD,
        accept_terms=True,
        subscribe_newsletter=False
    )
    reg.register_button.click()
    success_message = page.get_by_text("Registration Successful")
    expect_visible(success_message, "Registration should succeed without subscribing to newsletter")
def test_registration_without_phone(page):
    """Verify that registration succeeds without phone number"""
    reg = RegistrationPage(page)
    reg.page.goto(REGISTRATIONPAGE)
    reg.register(
        first_name="Ana",
        last_name="Kovac",
        email="ana.kovac@example.com",
        phone="",
        street="Main Street 1",
        city="Zagreb",
        zip_code="10000",
        password=VALID_PASSWORD,
        confirm=VALID_PASSWORD,
        accept_terms=True
    )
    reg.register_button.click()
    success_message = page.get_by_text("Registration Successful")
    expect_visible(success_message, "Registration should succeed without phone number")


def test_registration_without_zip(page):
    """Verify that registration succeeds without ZIP code"""
    reg = RegistrationPage(page)
    reg.page.goto(REGISTRATIONPAGE)
    reg.register(
        first_name="Marko",
        last_name="Petrovic",
        email="marko.petrovic@example.com",
        phone="123456789",
        street="Main Street 1",
        city="Zagreb",
        zip_code="",
        password=VALID_PASSWORD,
        confirm=VALID_PASSWORD,
        accept_terms=True
    )
    reg.register_button.click()
    success_message = page.get_by_text("Registration Successful")
    expect_visible(success_message, "Registration should succeed without ZIP code")


def test_registration_without_phone_and_zip(page):
    """Verify that registration succeeds without phone and ZIP code"""
    reg = RegistrationPage(page)
    reg.page.goto(REGISTRATIONPAGE)
    reg.register(
        first_name="Luka",
        last_name="Horvat",
        email="luka.horvat@example.com",
        phone="",
        street="Main Street 1",
        city="Zagreb",
        zip_code="",
        password=VALID_PASSWORD,
        confirm=VALID_PASSWORD,
        accept_terms=True
    )
    reg.register_button.click()
    success_message = page.get_by_text("Registration Successful")
    expect_visible(success_message, "Registration should succeed without phone and ZIP code")
def test_registration_duplicate_email(page):
    """Verify that registering with an already used email shows an error"""
    reg = RegistrationPage(page)
    reg.page.goto(REGISTRATIONPAGE)

    # First registration attempt (should succeed)
    reg.register(
        first_name="Ivan",
        last_name="Cicvaric",
        email=VALID_EMAIL,
        phone="123456789",
        street="Main Street 1",
        city="Zagreb",
        zip_code="10000",
        password=VALID_PASSWORD,
        confirm=VALID_PASSWORD,
        accept_terms=True
    )
    reg.register_button.click()
    success_message = page.get_by_text("Registration Successful")
    expect_visible(success_message, "First registration should succeed")

    # Second registration attempt with the same email
    reg.page.goto(REGISTRATIONPAGE)
    reg.register(
        first_name="Ivan",
        last_name="Cicvaric",
        email=VALID_EMAIL,  # Duplicate email
        phone="987654321",
        street="Another Street 2",
        city="Split",
        zip_code="21000",
        password=VALID_PASSWORD,
        confirm=VALID_PASSWORD,
        accept_terms=True
    )
    reg.register_button.click()
    expect_alert(page, "Email already exists")
