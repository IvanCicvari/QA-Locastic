
from playwright.sync_api import expect
def expect_visible(element, message=None):
    try:
        expect(element).to_be_visible(timeout=5000)
    except Exception:
        if message is None:
            message = f"Element {element} is not visible"
        raise AssertionError(f"❌ {message}")

def expect_alert(page: Page, expected_message: str):
    def handle_dialog(dialog):
        assert dialog.message == expected_message, (
            f"Expected alert message '{expected_message}', "
            f"but got '{dialog.message}'"
        )
        dialog.accept()

    page.once("dialog", handle_dialog)