
from playwright.sync_api import expect
from pages.reset_password import ResetPasswordPage
from utils.links import FORGETPASSWORDNPAGE, LOGINPAGE
from utils.security_questions import CITY,PET,SCHOOL
from utils.helper import expect_visible
    
def test_reset_password_page_elements_and_actions(page):

    reset = ResetPasswordPage(page)
    page.goto(FORGETPASSWORDNPAGE)

    expect_visible(reset.email_input, "Email Address input should be visible")
    expect_visible(reset.security_question, "Security Question dropdown should be visible")
    expect_visible(reset.security_answer, "Security Answer input should be visible")

    reset.select_security_question(CITY)
    reset.select_security_question(PET)
    reset.select_security_question(SCHOOL)

    
    expect_visible(
        reset.send_reset_link_button,
        "Send Reset Link button should be visible"
    )

    reset.create_account_link.click()
    expect(page).to_have_url(lambda url: FORGETPASSWORDNPAGE in url)

    # --- Navigate back to login ---
    page.goto(FORGETPASSWORDNPAGE)
    reset.back_to_login_link.click()
    expect(reset.login_heading).to_be_visible()